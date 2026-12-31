"""Build both support guides from reviewed data. Never inspect the host's installations."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path

from vstudio import compatibility, support

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
FAMILIES = {
    "host": ("VST3, Audio Unit and CLAP hosts", "VST3、Audio Unit、CLAP 宿主及封装器"),
    "synth": ("Synths, instruments and presets", "合成器、乐器和预设"),
    "fx": ("Effects, EQ and guitar tones", "效果器、EQ 和吉他音色"),
    "daw": ("DAWs, editors and project bridges", "DAW、编辑器和工程桥接"),
    "analysis": ("Audio analysis and stems", "音频分析和分轨"),
    "vocal": ("Vocals, tuning and voice synthesizers", "人声、修音和歌声合成器"),
    "midi": ("MIDI, hardware and parts", "MIDI、硬件和声部"),
    "samples": ("Sample management", "采样管理"),
    "tools": ("Plugin development, search and audio routing", "插件开发、搜索和音频路由"),
    "dj": ("DJ sets", "DJ 曲库"),
}
LEVELS = {
    "audio": ("WAV received", "已收到 WAV"),
    "read": ("Data read", "已读取数据"),
    "listed": ("Listed tools", "已列工具"),
    "fixture": ("Fixture only", "样例转换"),
    "mapped": ("Name mapped", "有工具映射"),
    "discovery": ("Discovery only", "仅发现模板"),
}


def read_rows(stem):
    with (DOCS / "research" / f"{stem}.tsv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def guide(data, zh=False):
    profiles = data["profiles"]
    by_family = Counter(p["family"] for p in profiles)
    for family in by_family:
        if family not in FAMILIES:
            raise ValueError(f"Add a translated heading for {family}")
    checked = [p for p in profiles if p["level"] not in ("mapped", "discovery")]
    mapped = sum(bool(p["aliases"]) for p in profiles)
    providers = len({p["provider"] for p in profiles})
    links = sum(len(p["aliases"]) for p in profiles)
    total = len(profiles)

    def t(en, cn):
        return cn if zh else en

    lines = [
        t(
            "# Which VST plugins and DAWs work with VSTudio MCPs?",
            "# VSTudio MCPs 支持哪些 VST 插件和 DAW？",
        ),
        "",
        t(
            "[中文](support.zh-CN.md) · [Searchable data](support.json) · [All aliases](catalog.md) · [Upstream references](research/tool-sources.tsv) · [Contribution guide](../CONTRIBUTING.md)",
            "[English](support.md) · [结构化数据](support.json) · [工具别名](catalog.md) · [上游出处](research/tool-sources.tsv) · [贡献方法](../CONTRIBUTING.md)",
        ),
        "",
        t(
            "Run `uv run vstudio support serum` to check one product. The first table measures sound on one Apple Silicon Mac. The following tables describe independent servers and adapters. They require separate setup.",
            "用 `uv run vstudio support serum` 查一个产品。第一张表是 Apple Silicon Mac 上的发声测试。后面的表记录独立服务和适配器，需要单独安装配置。",
        ),
        "",
        t("## Installed VST3 and Audio Unit builds", "## 本机 VST3 和 Audio Unit 发声测试"),
        "",
        t(
            "A pass means the tested settings produced measurably distinct audio across two fresh passes. [Method and known limitations](compatibility.md).",
            "「实测出声」表示两轮独立渲染中，不同设置的音频差异都超过了重复渲染的波动。[测试方法和适用范围](compatibility.zh-CN.md)。",
        ),
        "",
        compatibility.table(zh),
        "",
        t("## What was run through the external providers?", "## 外部服务实际跑到了哪一步？"),
        "",
        t(
            "Read the exact local result. A provider can advertise tools when its DAW is closed. ALS and FLP file reads are a separate [offline workflow](arrange.md).",
            "MCP 能列工具时，DAW 仍可能处于关闭状态。本机另行读过 ALS 和 FLP 文件，见[离线工程读取](arrange.md)。",
        ),
        "",
        t("Profile | Check | Observed result", "配置 | 检查层级 | 观察到的结果"),
        "---|---|---",
    ]
    for row in checked:
        lines.append(
            f"[`{row['id']}`]({row['url']}) | {t(*LEVELS[row['level']])} | {row['zh' if zh else 'en']}"
        )
    lines += [
        "",
        t(
            "[Provider versions](modules.md) · [Ableton and Vital PR tests](upstream.md) · [DAW adapter setup](daws.md)",
            "[服务版本](modules.md) · [Ableton 和 Vital 未合并 PR 实验](upstream.md) · [DAW 接入](daws.md)",
        ),
        "",
        t(
            "## Where can I connect a DAW, synth, effect or specialist MCP?",
            "## 哪些 DAW、乐器、效果器和专用 MCP 有接入配置？",
        ),
        "",
        t(
            f"{total} profiles use {providers} backend IDs. {mapped} profiles have {links} named mappings in total. The other {total - mapped} are discovery templates. Multiple rows can share one backend or one repository. A mapping gives you a tool name to check on your installation. It grants no permissions.",
            f"{total} 个配置使用 {providers} 个后端标识。其中 {mapped} 个配置一共有 {links} 条工具映射，另有 {total - mapped} 个只有发现模板。一个后端可服务多个配置，一个仓库也可包含多个服务。工具映射只给出需在本机核对的名字，不赋予调用权限。",
        ),
        "",
        t(
            "Follow a product link for the upstream project. Use `uv run vstudio config ID` to print a template, review your local executable and allowlist, then use `uv run vstudio probe ID`. Click a family below or search within this page.",
            "点产品名看上游，运行 `uv run vstudio config ID` 生成模板，核对程序路径和白名单后运行 `uv run vstudio probe ID`。可以按下面的分类跳转，也可以直接在页内搜索。",
        ),
        "",
        " · ".join(
            f"[{t(*FAMILIES[k])} ({by_family[k]})](#family-{k})" for k in FAMILIES if k in by_family
        ),
    ]
    for key, names in FAMILIES.items():
        if not by_family[key]:
            continue
        lines += [
            "",
            f'<a id="family-{key}"></a>',
            "",
            f"### {t(*names)}",
            "",
            t(
                "Product and upstream | Profile | Local evidence | Capabilities",
                "产品和上游 | 配置 ID | 验证层级 | 映射的能力",
            ),
            "---|---|---|---",
        ]
        for p in sorted(
            (r for r in profiles if r["family"] == key), key=lambda x: x["product"].casefold()
        ):
            product = p["product"].replace("|", "\\|")
            route = f"`{p['id']}`"
            if p["provider"] != p["id"]:
                route += f" → `{p['provider']}`"
            terms = ", ".join("`@" + x + "`" for x in p["aliases"]) or "—"
            lines.append(f"[{product}]({p['url']}) | {route} | {t(*LEVELS[p['level']])} | {terms}")
    lines += [
        "",
        t(
            "Missing your tool? [Search other candidates](research/README.md) or [contribute a reproducible check](../CONTRIBUTING.md).",
            "缺了你用的工具？查[同类项目和候选清单](research/README.md)，或[补一份可复现的测试](../CONTRIBUTING.md)。",
        ),
    ]
    return "\n".join(lines) + "\n"


def generate(check):
    data = support.report()
    files = {
        "support.json": json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        "support.md": guide(data),
        "support.zh-CN.md": guide(data, True),
    }
    for name, content in files.items():
        path = DOCS / name
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Regenerate {name} with python scripts/support.py")
        else:
            path.write_text(content, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    generate(parser.parse_args().check)
