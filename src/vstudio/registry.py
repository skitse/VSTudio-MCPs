"""Capability names are routing hints. The local allowlist always wins."""

import csv
import json
import re
from functools import cache
from pathlib import Path

from .config import settings

MASCHINE_ENDPOINT = "http://maschine-plus.local:3019/mcp"


@cache
def registry():
    """Load packaged hints once. Permissions always come from the live user configuration."""
    with Path(__file__).with_name("catalog.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    result = {}
    for row in rows:
        name = row.pop("id")
        if name in result:
            raise ValueError("Duplicate module ID " + name)
        pairs = [pair.split("=", 1) for pair in row["bindings"].split() if pair != "-"]
        row["bindings"] = dict(pairs)
        if len(row["bindings"]) != len(pairs):
            raise ValueError("Duplicate capability in " + name)
        if not re.fullmatch("[a-z0-9-]+", name):
            raise ValueError("Invalid module ID")
        source = row["repository"]
        row["url"] = source if source.startswith("https://") else "https://github.com/" + source
        result[name] = row
    defaults = json.loads(Path(__file__).with_name("module_args.json").read_text(encoding="utf-8"))
    if unknown := defaults.keys() - result.keys():
        raise ValueError(f"Unknown profiles with fixed arguments: {unknown}")
    for name, row in result.items():
        row["provider"] = row["launcher"][4:] if row["launcher"].startswith("via:") else name
        if row["provider"] not in result or result[row["provider"]]["launcher"].startswith("via:"):
            raise ValueError(f"Invalid shared backend: {name}")
        if name in defaults:
            fixed = defaults[name]
            if fixed.keys() - row["bindings"].keys() or not all(
                isinstance(v, dict) for v in fixed.values()
            ):
                raise ValueError(f"Invalid fixed arguments: {name}")
            row["fixed"] = fixed
    return result


def routes(query=""):
    active = settings().get("modules", {})
    tokens = query.casefold().split()
    result = []
    for key, row in registry().items():
        haystack = " ".join(
            [
                key,
                row["product"],
                row["family"],
                row["provider"],
                *row["bindings"],
                *row["bindings"].values(),
            ]
        ).casefold()
        if all(t in haystack for t in tokens):
            result.append([key, row["product"], row["provider"] in active, list(row["bindings"])])
    return result


def template(*names):
    """Emit one opt-in configuration block for each distinct backend."""
    directory = registry()
    grouped = {}
    for key in names:
        if key not in directory:
            raise ValueError(f"Unknown profile {key}. Search vstudio catalog first.")
        row = directory[key]
        grouped.setdefault(row["provider"], []).append(row)
    return "\n\n".join(_template(backend, rows, directory) for backend, rows in grouped.items())


def _template(name, rows, directory):
    cmd = directory[name]["launcher"]
    if cmd.startswith("http://"):
        cfg = dict(url=cmd)
        if cmd == MASCHINE_ENDPOINT:
            cfg["device"] = "maschine-plus"
    elif cmd == "socket":
        cfg = dict(type="plugshell", port=8767)
    elif cmd == "cli":
        cfg = dict(type="plugprobe", command="/path/to/plugprobe")
    else:
        path, *args = cmd.split()
        cfg = dict(command="/path/to/" + (name if path == "LOCAL" else path), args=args)
    return "\n".join(
        [
            *(
                f"# {url}"
                for url in dict.fromkeys([directory[name]["url"], *(r["url"] for r in rows)])
            ),
            f"[modules.{name}]",
            *(f"{k} = {json.dumps(v)}" for k, v in cfg.items()),
            "allow = []",
            "# Review and allow only the operations you trust: "
            + ", ".join(dict.fromkeys(tool for r in rows for tool in r["bindings"].values())),
        ]
    )


def resolve(name, tool, conf=None):
    if not tool or not tool.startswith("@"):
        return tool
    hints = registry().get(name, {}).get("bindings", {})
    overrides = (
        (settings() if conf is None else conf).get("modules", {}).get(name, {}).get("bindings", {})
    )
    try:
        return (hints | overrides)[tool[1:]]
    except KeyError as error:
        raise ValueError(f"Unknown capability {name}/{tool}") from error


def binding(name, label, conf):
    """Attach a selector only to the catalog alias for which it was reviewed."""
    tool = resolve(name, label, conf)
    if not label or not label.startswith("@"):
        return tool, {}
    key = label[1:]
    entry = registry().get(name, {})
    if tool != entry.get("bindings", {}).get(key):
        return tool, {}
    return tool, entry.get("fixed", {}).get(key, {})


def guide():
    lines = [
        "# DAW and plugin MCP directory",
        "",
        "Search with `vstudio catalog cubase` or `vstudio catalog 'synth presets'`. "
        "Generate a local configuration with `vstudio config ID`. Use upstream installation instructions, "
        "review the real executable and allow selected tools. Then run `vstudio probe ID`. "
        "Use `@song`, `@tracks` and other aliases inside module calls. Arguments retain upstream units and names.",
        "",
        "**These are integration profiles, not bundled servers or a list of passed tests.** "
        "LOCAL in the registry means supply the executable or interpreter yourself. Rows sharing a provider reuse one connection. Check which extensions are installed. An empty mapping means discovery only. "
        "Check [support levels](support.md), [tool name sources](research/tool-sources.tsv), [local testing](modules.md) and [DAW setup](daws.md). No profile grants access.",
        "",
        "Module | Target and upstream | Type | Provider | Capability → tool",
        "---|---|---|---|---",
    ]
    for name, row in registry().items():

        def display(k, v, profile=row):
            args = profile.get("fixed", {}).get(k)
            suffix = " " + json.dumps(args, ensure_ascii=False) if args else ""
            return f"`@{k}` → `{v}{suffix}`"

        aliases = ", ".join(display(k, v) for k, v in row["bindings"].items())
        lines.append(
            f"`{name}` | [{row['product']}]({row['url']}) | {row['family']} | `{row['provider']}` | {aliases or 'discover'}"
        )
    return "\n".join(lines)
