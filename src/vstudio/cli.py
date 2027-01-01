import argparse
import asyncio
import json
from pathlib import Path

from . import registry


def main():
    parser = argparse.ArgumentParser(prog="vstudio")
    cmd = parser.add_subparsers(dest="op", required=True)
    play = cmd.add_parser("play")
    play.add_argument("profile", nargs="?", default="echo")
    play.add_argument("--plan", type=Path)
    pick = cmd.add_parser("choose")
    pick.add_argument("run")
    pick.add_argument("letter", nargs="?")
    cmd.add_parser("check").add_argument("file", type=Path, nargs="?")
    cmd.add_parser("draft").add_argument("plugin")
    probe = cmd.add_parser("probe", help="Check named providers without invoking their tools")
    probe.add_argument("module", nargs="+")
    probe.add_argument(
        "--matrix",
        action="store_true",
        help="Report permissions and missing names for each profile",
    )
    cmd.add_parser("schema")
    cmd.add_parser("catalog").add_argument("query", nargs="?", default="")
    cmd.add_parser(
        "support", help="Find matching plugin checks and provider evidence"
    ).add_argument("query", nargs="?", default="")
    cmd.add_parser(
        "config", help="Generate a shared configuration for one or more profiles"
    ).add_argument("module", nargs="+")
    listing = cmd.add_parser(
        "plugins", help="Search published plugin checks without loading any plugin"
    )
    listing.add_argument("query", nargs="?", default="")
    listing.add_argument("--table", choices=("en", "zh"))
    cmd.add_parser("verify", help="Locally render a trusted card twice").add_argument("profile")
    music = cmd.add_parser("styles", help="List musical studies or open one style guide")
    music.add_argument("style", nargs="?", default="*")
    music.add_argument("--query", default="", help="Filter by name, tag or musical role")
    cmd.add_parser(
        "stage-ableton", help="Prepare a separate selection script, never install"
    ).add_argument("checkout", type=Path)
    cmd.add_parser("directory")
    cmd.add_parser("arrange").add_argument("--plan", type=Path)
    batch = cmd.add_parser("batch")
    batch.add_argument("plan", type=Path)
    batch.add_argument(
        "--preflight",
        action="store_true",
        help="Check local stages without rendering or starting providers",
    )
    cmd.add_parser(
        "controls", help="Read native control metadata from trusted plugins"
    ).add_argument("queries", type=Path)
    a = parser.parse_args()
    if a.op in {"play", "draft", "schema", "check", "verify"}:
        from . import profiles
    if a.op in {"verify", "plugins"}:
        from . import compatibility
    if a.op == "stage-ableton":
        from .ableton import stage

        item = stage(a.checkout)
    elif a.op == "controls":
        from .controls import inspect_many

        item = inspect_many(json.loads(a.queries.read_text()))
    elif a.op == "batch":
        from . import mixes

        data = json.loads(a.plan.read_text())
        if a.preflight:
            data["preflight"] = True
        spec = mixes.Batch.model_validate(data | {"inline": False})
        item = asyncio.run(mixes.run(spec))[0]
    elif a.op == "verify":
        item = compatibility.verify(profiles.cards()[a.profile])
    elif a.op == "plugins":
        if a.table:
            return print(compatibility.table(a.table == "zh"))
        item = compatibility.index(a.query)
    elif a.op == "arrange":
        from .song import arrange

        args = json.loads(a.plan.read_text()) if a.plan else {}
        item = arrange(**(args | {"inline": False}))[0]
    elif a.op == "styles":
        from . import styles

        item = styles.describe(a.style, a.query, limit=None)
    elif a.op == "catalog":
        item = registry.routes(a.query)
    elif a.op == "support":
        from . import support

        item = support.report(a.query)
    elif a.op == "directory":
        return print(registry.guide())
    elif a.op == "config":
        return print(registry.template(*a.module))
    elif a.op == "play":
        from .session import render

        args = json.loads(a.plan.read_text()) if a.plan else {"profile": a.profile}
        item = render(profiles.session(**(args | {"inline": False})))[0]
    elif a.op == "choose":
        from .session import decide

        item = decide(a.run, a.letter)
    elif a.op == "draft":
        return print(profiles.scaffold(a.plugin))
    elif a.op == "probe":
        from . import modules

        item = asyncio.run(
            modules.probe_profiles(a.module)
            if a.matrix or len(a.module) > 1
            else modules.batch(a.module[0])
        )
    elif a.op == "schema":
        item = profiles.Card.model_json_schema()
    else:
        item = profiles.read_card(a.file).model_dump() if a.file else list(profiles.cards())
    print(json.dumps(item, indent=2, ensure_ascii=False))
    if a.op == "batch" and item.get("preflight") and not item["ok"]:
        raise SystemExit(1)
