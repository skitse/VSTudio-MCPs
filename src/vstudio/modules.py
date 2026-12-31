"""Opt-in local providers. A batch shares one session, then releases the provider."""

import asyncio
import base64
import json
import secrets
from contextlib import asynccontextmanager
from pathlib import Path
from urllib.parse import urlsplit

from mcp import ClientSession, StdioServerParameters, stdio_client
from mcp.client.streamable_http import streamable_http_client

from .config import settings, workspace
from .registry import registry, resolve


@asynccontextmanager
async def mcp_client(cfg):
    if "url" in cfg:
        url = urlsplit(cfg["url"])
        if url.scheme != "http" or url.hostname not in {"127.0.0.1", "localhost", "::1"}:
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
    async with transport as channels, ClientSession(*channels[:2]) as client:
        await client.initialize()
        yield client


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


async def batch(name, calls=None, describe=None, chars=2400, *, raw_notes=False):
    config = settings().get("modules", {})
    if not calls and name not in config and name in registry():
        return dict(configured=False, **registry()[name])
    if name not in config:
        raise ValueError(f"Module is not configured. Choose from {list(config)}")
    cfg = config[name]
    allowed = cfg.get("allow", [])
    if not 200 <= chars <= 12000 or (calls is not None and not 1 <= len(calls) <= 12):
        raise ValueError("Use 1..12 operations and 200..12000 output characters")
    describe = resolve(name, describe)
    if calls:
        calls = [dict(c, tool=resolve(name, c.get("tool"))) for c in calls]
    for c in calls or []:
        if c.get("tool") not in allowed or not isinstance(c.get("args", {}), dict):
            raise ValueError(f"Expected an allowed tool and argument object. Allowed: {allowed}")
    native = cfg.get("type", "mcp") == "mcp"
    if not calls and not native:
        return {"tools": allowed, "type": cfg["type"]}
    async with asyncio.timeout(cfg.get("timeout", 90)):
        if not native:
            return await perform(None, cfg, calls, chars)
        async with mcp_client(cfg) as client:
            if not calls:
                tools = (await client.list_tools()).tools
                if describe:
                    target = next(
                        (t for t in tools if t.name == describe and t.name in allowed), None
                    )
                    if not target:
                        return {"error": "Unknown or disabled tool"}
                    return compact(json.dumps(target.inputSchema), chars)
                return {
                    "reported": len(tools),
                    "allowed": [t.name for t in tools if t.name in allowed],
                    "missing": sorted(set(allowed) - {t.name for t in tools}),
                }
            reported = {t.name for t in (await client.list_tools()).tools}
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
            return await perform(client, cfg, calls, chars, raw_notes)


async def perform(client, cfg, calls, chars, raw_notes=False):
    rows = []
    for c in calls:
        out = workspace() / "imports" / secrets.token_hex(8)
        out.mkdir(parents=True, mode=0o700)
        args = substitute(c.get("args", {}), out)
        op = c["tool"]
        if client is None:
            text = json.dumps(await other(cfg, op, args, out))
            error = False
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
            if not error and c.get("filter"):
                payload = json.loads(text)
                fields = payload.get("device", payload)["parameters"]
                matches = [p for p in fields if c["filter"].casefold() in p["name"].casefold()]
                text = json.dumps(dict(count=len(matches), parameters=matches[:24]))
            for i, block in enumerate(result.content):
                if block.type == "audio" and block.mimeType in ("audio/wav", "audio/x-wav"):
                    (out / f"inline-{i}.wav").write_bytes(
                        base64.b64decode(block.data, validate=True)
                    )
        files = [str(p) for p in sorted(out.rglob("*.wav")) if p.resolve().is_relative_to(out)]
        rows.append(
            dict(
                tool=op,
                error=error,
                result=json.loads(text)
                if raw_notes and not error
                else compact(text, max(200, chars // len(calls))),
                sources=files[:36],
            )
        )
        if error:
            break
    return rows
