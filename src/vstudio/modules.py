"""User-enabled providers with bounded descriptions and strict operation allowlists."""

import asyncio
import json
import secrets
from contextlib import asynccontextmanager
from pathlib import Path
from urllib.parse import urlsplit

from mcp import ClientSession, StdioServerParameters, stdio_client, types
from mcp.client.streamable_http import streamable_http_client

from . import handoff
from .config import settings, workspace
from .providers import ordered, transport
from .registry import MASCHINE_ENDPOINT, binding, registry


class Upstream:
    def __init__(self):
        self.client = None
        self.tools = None
        self.version = 0

    async def receive(self, message):
        if isinstance(getattr(message, "root", None), types.ToolListChangedNotification):
            self.tools = None
            self.version += 1

    async def catalog(self, refresh=False):
        if self.tools is None or refresh:
            version = self.version
            tools = await list_upstream(self.client)
            if self.version == version:
                self.tools = tools
            return tools
        return self.tools


@asynccontextmanager
async def mcp_client(cfg):
    if "url" in cfg:
        url = urlsplit(cfg["url"])
        device = cfg.get("device") == "maschine-plus" and cfg["url"] == MASCHINE_ENDPOINT
        if not device and (
            url.scheme != "http" or url.hostname not in {"127.0.0.1", "localhost", "::1"}
        ):
            raise ValueError("Use a loopback MCP URL")
        transport = streamable_http_client(cfg["url"])
    else:
        params = StdioServerParameters(
            command=str(Path(cfg["command"]).expanduser()),
            args=cfg.get("args", []),
            env=cfg.get("env"),
            cwd=cfg.get("cwd"),
        )
        transport = stdio_client(params)
    peer = Upstream()
    async with (
        transport as channels,
        ClientSession(*channels[:2], message_handler=peer.receive) as client,
    ):
        await client.initialize()
        peer.client = client
        yield peer


def substitute(value, out):
    if isinstance(value, dict):
        return {k: substitute(v, out) for k, v in value.items()}
    if isinstance(value, list):
        return [substitute(v, out) for v in value]
    if value == "$out":
        return str(out)
    if value == "$wav":
        return str(out / "output.wav")
    return value


async def other(cfg, op, args, out):
    if cfg["type"] == "plugshell":
        reader, writer = await asyncio.open_connection(
            "127.0.0.1", cfg.get("port", 8767), limit=2**20
        )
        try:
            writer.write(json.dumps({**args, "op": op}).encode() + b"\n")
            await writer.drain()
            return json.loads(await reader.readline())
        finally:
            writer.close()
            await writer.wait_closed()
    if cfg["type"] != "plugprobe":
        raise ValueError("Expected mcp, plugshell or plugprobe")
    path = out / "request.json"
    path.write_text(json.dumps(args))
    proc = await asyncio.create_subprocess_exec(
        cfg["command"],
        op,
        "--json",
        str(path),
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout, stderr = await proc.communicate()
    finally:
        if proc.returncode is None:
            proc.kill()
            await proc.wait()
    if proc.returncode:
        raise ValueError(stderr.decode(errors="replace")[:500])
    return json.loads(stdout)


def compact(text, limit):
    if len(text) > limit:
        return {"preview": text[:limit], "truncated": True, "characters": len(text)}
    try:
        return json.loads(text)
    except ValueError:
        return text


def active_daw(conf):
    if conf.get("active_daw"):
        return conf["active_daw"]
    known = registry()
    choices = [k for k in conf.get("modules", {}) if known.get(k, {}).get("family") == "daw"]
    return choices[0] if len(choices) == 1 else None


def resource(name, cfg):
    daw = registry().get(name, {}).get("family") == "daw" or name == settings().get("active_daw")
    return cfg.get("resource", "daw" if daw else name)


def prepare(name, calls=None, describe=None, chars=2400):
    """Resolve aliases and permissions before any provider is launched."""
    conf = settings()
    config = conf.get("modules", {})
    if name == "daw":
        name = active_daw(conf)
        if not name:
            raise ValueError("Set active_daw to one configured module ID")
    name = conf.get("aliases", {}).get(name, name)
    profile = name
    name = registry().get(profile, {}).get("provider", profile)
    if name not in config:
        raise ValueError(f"Module is not configured. Choose from {list(config)}")
    cfg = config[name]
    allowed = cfg.get("allow", [])
    if not isinstance(allowed, list) or not all(isinstance(x, str) for x in allowed):
        raise ValueError("Provider allow must be a list of exact tool names")
    if not 200 <= chars <= 120000 or (calls is not None and not 1 <= len(calls) <= 128):
        raise ValueError("Use 1..128 operations and 200..120000 output characters")
    if describe:
        tool, _, pointer = describe.partition("#")
        target, fixed = binding(profile, tool, conf)
        describe = (target, pointer, fixed)
    if calls:
        bound = []
        for c in calls:
            if "describe" in c:
                if (
                    set(c) != {"describe"}
                    or not isinstance(c["describe"], str)
                    or cfg.get("type", "mcp") != "mcp"
                ):
                    raise ValueError("Use a standalone describe entry for an MCP tool")
                label, _, pointer = c["describe"].partition("#")
                target, fixed = binding(profile, label, conf)
                bound.append(dict(tool=target, describe=pointer, fixed=fixed))
                continue
            target, fixed = binding(profile, c.get("tool"), conf)
            args = c.get("args", {})
            if not isinstance(args, dict):
                raise ValueError("Use an argument object")
            if any(args[k] != fixed[k] for k in args.keys() & fixed.keys()):
                raise ValueError(f"Conflicting selector for {profile}/{c['tool']}: {fixed}")
            if "select_lines" in c:
                terms = c["select_lines"]
                if (
                    not isinstance(terms, list)
                    or not 1 <= len(terms) <= 24
                    or any(not isinstance(t, str) or not t.strip() or len(t) > 128 for t in terms)
                ):
                    raise ValueError("select_lines expects 1..24 short search strings")
            if "fork_preset" in c:
                field = c["fork_preset"]
                if (
                    cfg.get("type", "mcp") != "mcp"
                    or not isinstance(field, str)
                    or not field
                    or not isinstance(args.get(field), str)
                    or field in fixed
                ):
                    raise ValueError("fork_preset must name a supplied MCP path argument")
            entry = dict(c, tool=target)
            if fixed:
                entry["args"] = args | fixed
            bound.append(entry)
        calls = bound
    for c in calls or []:
        if c.get("tool") not in allowed or not isinstance(c.get("args", {}), dict):
            raise ValueError(f"Expected an allowed tool and argument object. Allowed: {allowed}")
        if (
            "describe" not in c
            and name == "ableton-plus"
            and c["tool"]
            not in {
                "get_session_info",
                "get_remote_script_info",
                "get_device_parameters",
                "get_clip_notes",
                "get_track_info",
                "get_arrangement_clips",
                "get_target_identity",
            }
            and "params" not in c.get("args", {})
        ):
            c["args"] = {"params": c.get("args", {})}
    return name, cfg, calls, describe


def bound_schema(target, pointer, fixed, chars):
    schema = target.inputSchema
    if fixed:
        properties = dict(schema.get("properties", {}))
        for field, value in fixed.items():
            properties[field] = {
                **properties.get(field, {}),
                "const": value,
                "default": value,
            }
        schema = {
            **schema,
            "properties": properties,
            "required": [key for key in schema.get("required", []) if key not in fixed],
        }
    return describe_schema(schema, pointer, chars)


def describe_schema(schema, pointer, limit):
    node = schema
    if pointer:
        if not pointer.startswith("/"):
            raise ValueError("Use a JSON pointer such as #/properties")
        for part in pointer[1:].split("/"):
            key = part.replace("~1", "/").replace("~0", "~")
            if isinstance(node, dict) and key in node:
                node = node[key]
            elif (
                isinstance(node, list) and key.isascii() and key.isdigit() and int(key) < len(node)
            ):
                node = node[int(key)]
            else:
                raise ValueError(f"Missing schema field: {key}")
    text = json.dumps(node, ensure_ascii=False, separators=(",", ":"))
    if len(text) <= limit:
        return node
    if isinstance(node, dict):
        summary = dict(
            truncated=True,
            characters=len(text),
            keys=list(node)[:60],
            properties=list(node.get("properties", {}))[:45],
            required=node.get("required", [])[:45],
            definitions=list(node.get("$defs", {}))[:45],
        )
        if len(json.dumps(summary)) < limit:
            return summary
    return compact(text, limit)


async def list_upstream(client):
    result = await client.list_tools()
    items = list(result.tools)
    seen = set()
    while result.nextCursor:
        if result.nextCursor in seen or len(seen) >= 100:
            raise ValueError("Invalid tools/list pagination")
        seen.add(result.nextCursor)
        result = await client.list_tools(cursor=result.nextCursor)
        items.extend(result.tools)
    return items


async def probe_profiles(names):
    """Explicit CLI checks. List each configured MCP once, never call an operation."""
    conf = settings()
    entries = registry()
    selected = {}
    groups = {}
    for key in dict.fromkeys(names):
        profile = active_daw(conf) if key == "daw" else key
        if not profile:
            raise ValueError("Set active_daw or specify a DAW profile")
        profile = conf.get("aliases", {}).get(profile, profile)
        entry = entries.get(profile, {})
        owner = entry.get("provider", profile)
        if owner not in conf.get("modules", {}):
            if not entry:
                raise ValueError(f"Unknown module {profile}")
            selected[key] = {"provider": owner, "status": "unconfigured"}
            continue
        name, cfg, _, _ = prepare(key)
        if cfg.get("type", "mcp") != "mcp":
            selected[key] = {"provider": name, "status": "no_mcp_discovery"}
            continue
        mappings = {
            alias: binding(profile, "@" + alias, conf)[0] for alias in entry.get("bindings", {})
        }
        selected[key] = {"provider": name}
        groups.setdefault(name, (cfg, {}))[1][key] = mappings

    slots = asyncio.Semaphore(max(1, min(32, int(conf.get("provider_slots", 3)))))
    locks = {}

    async def check(name, cfg, profiles):
        lock = locks.setdefault(resource(name, cfg), asyncio.Lock())
        try:
            async with (
                lock,
                slots,
                asyncio.timeout(cfg.get("timeout", 90)),
                mcp_client(cfg) as peer,
            ):
                reported = {t.name for t in await peer.catalog()}
            allowed = set(cfg.get("allow", []))
            for key, mapping in profiles.items():
                selected[key].update(
                    status="listed",
                    reported=len(reported),
                    ready=[k for k, t in mapping.items() if t in reported & allowed],
                    disabled=[k for k, t in mapping.items() if t in reported - allowed],
                    missing=[k for k, t in mapping.items() if t not in reported],
                    allowed_native=sorted(allowed & reported) if not mapping else [],
                )
        except Exception as exc:
            for key in profiles:
                selected[key].update(
                    status="unavailable", error=f"{type(exc).__name__}: {str(exc)[:260]}"
                )

    await asyncio.gather(*(check(name, *pair) for name, pair in groups.items()))
    return selected


async def batch(name, calls=None, describe=None, chars=2400, *, raw_notes=False):
    if (
        not calls
        and name in registry()
        and registry()[name]["provider"] not in settings().get("modules", {})
    ):
        return dict(configured=False, **registry()[name])
    resolved = prepare(name, calls, describe, chars)
    handoff.dependencies(resolved[2], {})
    return await execute(*resolved, chars=chars, raw_notes=raw_notes)


async def execute(name, cfg, calls, describe, *, chars, raw_notes=False, prior=None):
    allowed = cfg.get("allow", [])
    native = cfg.get("type", "mcp") == "mcp"
    if not calls and not native:
        return {"tools": allowed, "type": cfg["type"]}
    async with asyncio.timeout(cfg.get("timeout", 90)), ordered(resource(name, cfg)):
        if not native:
            return await perform(None, cfg, calls, chars, prior=prior)
        async with transport(name, cfg, mcp_client) as peer:
            # Keep discovery scoped to this provider, never forward its entire catalog.
            tools = await peer.catalog(refresh=not calls)
            reported = {t.name for t in tools}
            if not calls:
                if describe:
                    tool, pointer, fixed = describe
                    target = next((t for t in tools if t.name == tool and t.name in allowed), None)
                    if not target:
                        return {"error": "Unknown or disabled tool"}
                    return bound_schema(target, pointer, fixed, chars)
                return {
                    "reported": len(tools),
                    "allowed": [t.name for t in tools if t.name in allowed],
                    "missing": sorted(set(allowed) - reported),
                }
            missing = {call["tool"] for call in calls} - reported
            if missing:
                return [
                    {
                        "tool": str(sorted(missing)),
                        "error": True,
                        "result": "provider missing requested tools",
                        "sources": [],
                    }
                ]
            # Resolve all requested schema fragments before starting any writes.
            if any("describe" in c for c in calls):
                by_name = {t.name: t for t in tools}
                calls = [
                    c
                    | {
                        "fragment": bound_schema(
                            by_name[c["tool"]],
                            c["describe"],
                            c["fixed"],
                            max(200, chars // len(calls)),
                        )
                    }
                    if "describe" in c
                    else c
                    for c in calls
                ]
            return await perform(peer.client, cfg, calls, chars, raw_notes, prior=prior)


def failed_reply(data):
    return isinstance(data, dict) and (data.get("ok") is False or data.get("success") is False)


def select_parameters(payload, query, names_only=False):
    """Match Live parameter records, names keyed by a synth and Pazo/Surge lists."""
    device = payload.get("device", payload) if isinstance(payload, dict) else {}
    fields = device.get("parameters") if isinstance(device, dict) else None
    if isinstance(fields, dict):
        fields = [{"name": key, "definition": value} for key, value in fields.items()]
    if not isinstance(fields, list) or not isinstance(query, str):
        raise ValueError("Parameter filtering needs a parameters object or list and a text filter")
    found = []
    for param in fields:
        if not isinstance(param, dict):
            continue
        names = [
            param.get(k)
            for k in ("name", "key", "alias", "xml_tag")
            if isinstance(param.get(k), str)
        ]
        if any(query.casefold() in name.casefold() for name in names):
            found.append(names[0] if names_only else param)
    return {"count": len(found), "parameters": found[:24]}


async def perform(client, cfg, calls, chars, raw_notes=False, *, prior=None):
    rows = []
    for c in calls:
        if "describe" in c:
            rows.append(
                dict(
                    tool=c["tool"],
                    describe=c["describe"],
                    result=c["fragment"],
                    error=False,
                    sources=[],
                )
            )
            continue
        out = workspace() / "imports" / secrets.token_hex(8)
        out.mkdir(parents=True, mode=0o700)
        args = substitute(c.get("args", {}), out)
        args = await asyncio.to_thread(handoff.materialize, args, out, rows, prior or {})
        if "fork_preset" in c:
            args = await asyncio.to_thread(handoff.fork_preset, args, c["fork_preset"], out)
        op = c["tool"]
        if client is None:
            value = await other(cfg, op, args, out)
            text = json.dumps(value)
            error = failed_reply(value)
        else:
            result = await client.call_tool(op, args)
            error = result.isError
            text = "\n".join(b.text for b in result.content if b.type == "text")
            if text.lstrip().lower().startswith(("error getting", "error:", "error connecting")):
                error = True
            if not error and result.structuredContent and (raw_notes or not text):
                value = result.structuredContent
                if set(value) == {"result"}:
                    value = value["result"]
                text = value if isinstance(value, str) else json.dumps(value)
            if not error and failed_reply(result.structuredContent):
                error = True
            if not error:
                try:
                    status = json.loads(text)
                except ValueError:
                    status = None
                if failed_reply(status):
                    error = True
                elif isinstance(status, dict) and "wav_base64" in status:
                    await asyncio.to_thread(
                        handoff.inline_wav, status.pop("wav_base64"), out / "render.wav"
                    )
                    text = json.dumps(status, ensure_ascii=False)
            if not error and "grid" in c:
                from .ableton import context

                text = json.dumps(context(json.loads(text), c["grid"]))
            if not error and (c.get("filter") or c.get("names_only")):
                text = json.dumps(
                    select_parameters(
                        json.loads(text), c.get("filter", ""), c.get("names_only", False)
                    ),
                    separators=(",", ":"),
                )
            for i, block in enumerate(result.content):
                if (
                    not error
                    and block.type == "audio"
                    and block.mimeType in ("audio/wav", "audio/x-wav")
                ):
                    await asyncio.to_thread(handoff.inline_wav, block.data, out / f"inline-{i}.wav")
        if not error and "select_lines" in c:
            terms = [term.casefold() for term in c["select_lines"]]
            lines = text.splitlines()
            matches = [line for line in lines if any(term in line.casefold() for term in terms)]
            text = json.dumps(
                {"selected": matches, "omitted": len(lines) - len(matches)}, ensure_ascii=False
            )
        files = handoff.collect(out) if not error else []
        wavs = [path for path in files if path.lower().endswith(".wav")]
        rows.append(
            dict(
                tool=op,
                error=error,
                result=json.loads(text)
                if raw_notes and not error
                else compact(text, max(200, chars // len(calls))),
                sources=wavs[:36],
                **({"files": files[:36]} if files != wavs else {}),
            )
        )
        if error:
            break
    return rows
