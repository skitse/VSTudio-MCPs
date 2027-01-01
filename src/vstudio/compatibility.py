"""Offline, opt-in verification. Only reviewed reports go in the public index."""

import hashlib
import json
import platform
import plistlib
from datetime import UTC, datetime
from itertools import combinations
from pathlib import Path

import numpy as np

from . import audio, host
from .config import settings
from .profiles import CARDS, Card, read_card
from .session import process

REPORTS = Path(__file__).with_name("plugin_reports.json")


def fingerprint(card: Card) -> str:
    spec = card.session().model_dump()
    return hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def version_of(bundle):
    try:
        info = plistlib.loads((Path(bundle) / "Contents" / "Info.plist").read_bytes())
        return str(info["CFBundleShortVersionString"])
    except (OSError, KeyError, plistlib.InvalidFileException):
        return None


def distance(a, b):
    scale = max(float(np.linalg.norm(a)), float(np.linalg.norm(b)), 1e-10)
    return round(20 * np.log10(max(1e-9, float(np.linalg.norm(a - b)) / scale)), 2)


def measure(card, engine):
    """Two uncached passes. Ignore dry-vs-wet differences alone for a knob sweep."""
    plan = card.session()
    takes = list(plan.expand())
    all_audio = []
    for _ in range(2):
        states, errors, _ = process(takes, plan, engine, True)
        if errors:
            raise ValueError(f"Render failed: {next(iter(errors.values()))}")
        all_audio.append([audio.match(state[1])[0] for state in states])
    a, b = all_audio
    spread = min(distance(x, y) for run in (a, b) for x, y in combinations(run, 2))
    repeat = max(distance(x, y) for x, y in zip(a, b, strict=True))
    return dict(
        takes=len(takes),
        min_difference_db=float(spread),
        max_repeat_db=float(repeat),
        result="distinct" if spread > max(-70, repeat) else "inconclusive",
    )


def verify(card: Card):
    import pedalboard

    version = None if card.plugin.startswith("@") else version_of(host.resolve(card.plugin))
    timeout = float(settings().get("timeout", 60))
    if not 1 <= timeout <= 180:
        raise ValueError("Use timeout 1..180")
    engine = host.Engine([host.Host(timeout)])
    try:
        return dict(
            id=card.id,
            recipe=fingerprint(card),
            date=datetime.now(UTC).date().isoformat(),
            platform=f"{platform.system()} {platform.machine()}",
            host=pedalboard.__version__,
            version=version,
            **measure(card, engine),
        )
    finally:
        engine.close()


def index(query=""):
    """Public data only. Never enumerate a contributor's installed plugins or local cards here."""
    reports = json.loads(REPORTS.read_text(encoding="utf-8"))
    by_id = {r["id"]: r for r in reports}
    if len(reports) != len(by_id):
        raise ValueError("Duplicate plugin report")
    result = []
    for file in sorted(CARDS.glob("*.json")):
        card = read_card(file)
        if card.plugin.startswith("@"):
            continue
        report = by_id.pop(card.id, None)
        if report is None:
            report = dict(id=card.id, product=Path(card.plugin).stem, result="unverified")
        elif report.get("recipe") != fingerprint(card):
            raise ValueError(f"Recipe changed: recheck {card.id} before claiming support")
        result.append(
            {
                **report,
                "plugin": card.plugin,
                "profile": card.id,
                "source": card.source,
                "recipe_values": card.recipe,
            }
        )
    for report in by_id.values():
        if report["result"] == "distinct" or "plugin" not in report:
            raise ValueError("A verified recipe must have a bundled card")
        result.append(report)
    for row in result:
        row["format"] = "AU" if row["plugin"].endswith(".component") else "VST3"
    terms = query.casefold().split()
    return [
        row
        for row in result
        if all(t in json.dumps(row, ensure_ascii=False).casefold() for t in terms)
    ]


def table(zh=False):
    """A reproducible section inside the hand-written compatibility guide."""
    labels = {
        "distinct": "实测出声" if zh else "Distinct audio",
        "unverified": "待验证" if zh else "Unverified",
        "inconclusive": "差异未确认" if zh else "Inconclusive",
        "silent": "静音" if zh else "Silent",
        "timeout": "超时" if zh else "Timed out",
        "exited": "进程退出" if zh else "Worker exited",
        "unavailable": "加载失败" if zh else "Load failed",
    }
    lines = [
        "| 插件及版本 | 格式 | 测试结果 | 实测内容 | 复现 |"
        if zh
        else "| Plugin and version | Format | Result | Tested control or limitation | Reproduce |",
        "|---|---|---|---|---|",
    ]
    for row in sorted(
        index(), key=lambda r: (r["result"] != "distinct", r["product"], r["format"])
    ):
        name = row["product"]
        cmd = "—"
        if k := row.get("profile"):
            name = f"[{name}](../src/vstudio/cards/{k}.json)"
            cmd = f"`vstudio play {k}`"
        notes = row.get("zh" if zh else "en", ", ".join(row.get("recipe_values", {})))
        lines.append(
            f"| {name} {row.get('version') or ''} | {row['format']} | {labels[row['result']]} | {notes} | {cmd} |"
        )
    return "\n".join(lines)
