"""Capability names are routing hints. The local allowlist always wins."""

import csv
import json
from pathlib import Path

from .config import settings


def registry():
    with Path(__file__).with_name("catalog.tsv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    result = {}
    for row in rows:
        name = row.pop("id")
        if name in result:
            raise ValueError("Duplicate module ID " + name)
        row["bindings"] = dict(
            pair.split("=", 1) for pair in row["bindings"].split() if pair != "-"
        )
        result[name] = row
    return result


def routes(query=""):
    active = settings().get("modules", {})
    tokens = query.casefold().split()
    result = []
    for key, row in registry().items():
        haystack = " ".join([key, row["product"], row["family"], *row["bindings"]]).casefold()
        if all(t in haystack for t in tokens):
            result.append([key, row["product"], key in active, list(row["bindings"])])
    return result


def template(name):
    row = registry()[name]
    cmd = row["launcher"]
    if cmd.startswith("http://"):
        cfg = dict(url=cmd)
    elif cmd == "socket":
        cfg = dict(type="plugshell", port=8767)
    elif cmd == "cli":
        cfg = dict(type="plugprobe", command="/path/to/plugprobe")
    else:
        path, *args = cmd.split()
        cfg = dict(command="/path/to/" + (name if path == "LOCAL" else path), args=args)
    return "\n".join(
        [
            f"# https://github.com/{row['repository']}",
            f"[modules.{name}]",
            *(f"{k} = {json.dumps(v)}" for k, v in cfg.items()),
            "allow = []",
            "# Review and allow only the operations you trust: "
            + ", ".join(row["bindings"].values()),
        ]
    )


def resolve(name, tool):
    if not tool or not tool.startswith("@"):
        return tool
    hints = registry().get(name, {}).get("bindings", {})
    overrides = settings().get("modules", {}).get(name, {}).get("bindings", {})
    try:
        return (hints | overrides)[tool[1:]]
    except KeyError as error:
        raise ValueError(f"Unknown capability {name}/{tool}") from error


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
        "LOCAL means supply the executable or interpreter yourself. An empty mapping means discovery only. "
        "Check [local testing](modules.md), [DAW setup](daws.md) and upstream versions. No profile grants access.",
        "",
        "Module | Target and upstream | Type | Capability → tool",
        "---|---|---|---",
    ]
    for name, row in registry().items():
        aliases = ", ".join(f"`@{k}` → `{v}`" for k, v in row["bindings"].items())
        lines.append(
            f"`{name}` | [{row['product']}](https://github.com/{row['repository']}) | {row['family']} | {aliases or 'discover'}"
        )
    return "\n".join(lines)
