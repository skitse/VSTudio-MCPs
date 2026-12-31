"""Regenerate the public genre index and optional audio from bundled, original notes only."""

import argparse
import json
import os
import subprocess
import tempfile
from pathlib import Path

from vstudio import styles

ROOT = Path(__file__).resolve().parents[1]
URL = "https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/audio"
FAMILIES = {
    "Pop & bands · 流行和乐队": "pop mandopop j-pop k-pop synth-pop dance-pop pop-rock pop-punk",
    "Club · 舞曲": "house deep-house tech-house progressive-house big-room techno melodic-techno trance psytrance hardstyle",
    "Bass & breaks · 低音和碎拍": "uk-garage drum-and-bass dubstep breakcore future-bass hyperflip hi-tech jersey-club",
    "Beats · 节拍": "trap boom-bap lofi-hip-hop drift-phonk",
    "Groove · 律动": "rnb funk disco afrobeats amapiano reggaeton",
}


def index():
    by_id = {
        s.id: s
        for s in (styles.load(f) for f in sorted(styles.ROOT.glob("vstudio-*")) if f.is_dir())
    }
    groups = {label: slugs.split() for label, slugs in FAMILIES.items()}
    groups["More studies · 新增玩法"] = sorted(
        set(by_id) - {k for ids in groups.values() for k in ids}
    )
    items = []
    for category, ids in groups.items():
        for key in ids:
            pack = by_id[key]
            items.append(
                dict(
                    category=category,
                    id=key,
                    title=pack.title,
                    tags=pack.tags,
                    tempo=pack.tempo,
                    key=pack.key,
                    roles=list(pack.roles),
                    listen_for=pack.listen_for,
                    skill=f"../src/vstudio/skills/vstudio-{key}/SKILL.md",
                    audio=f"audio/{key}.mp3",
                )
            )
    return items


def page(items):
    text = [
        "# Electronic music, pop and beat-making skills for VSTudio MCPs",
        "",
        "Play an original four-bar study, open its skill, or borrow just one role from it. "
        "Each tempo and key belongs to the example. Keep your own project tempo and instruments when layering.",
        "",
        "点 ▶ 听原创四小节，点曲风名查看可复用的编曲方法与音符。速度和调性只属于示例。可以单独借用鼓、Bass、和弦或旋律。",
        "",
        "[Combine genres in one song](layers.md) · [JSON index](styles.json) · [Share a skill](../CONTRIBUTING.md)",
        "",
    ]
    previous = None
    for item in items:
        if item["category"] != previous:
            previous = item["category"]
            text.extend(
                [
                    "",
                    f"## {previous}",
                    "",
                    "Preview | Skill and ID | BPM / key | Listen for",
                    "---|---|---|---",
                ]
            )
        name = item["title"].replace("|", "\\|")
        label = next((t for t in item["tags"] if any(ord(ch) > 255 for ch in t)), "")
        text.append(
            f"[▶]({URL}/{item['id']}.mp3) | [{name} {label}]({item['skill']}) · `{item['id']}` | {item['tempo']:g} / {item['key']} | "
            + item["listen_for"].replace("|", "\\|")
        )
    return "\n".join(text) + "\n"


def print_audio():
    from vstudio.song import arrange

    with tempfile.TemporaryDirectory() as tmp:
        os.environ["VSTUDIO_HOME"] = tmp
        os.environ["VSTUDIO_CONFIG"] = str(Path(tmp) / "none")
        for item in index():
            song, _, _ = arrange(
                changes={"sections": {"Demo": 4}},
                layers=[{"style": item["id"]}],
                mode="full",
                inline=False,
            )
            if not all(row["peak"] > 0 for row in song["tracks"].values()):
                raise ValueError(f"Silent lane: {item['id']}")
            mix = Path(song["folder"]) / "mix.wav"
            dest = ROOT / "docs" / item["audio"]
            dest.parent.mkdir(exist_ok=True)
            end = 960 / song["bpm"] - 0.09
            gain = 0.82 / max(song["mix_peak"], 0.05)
            subprocess.run(
                [
                    "ffmpeg",
                    "-nostdin",
                    "-loglevel",
                    "error",
                    "-y",
                    "-i",
                    str(mix),
                    "-map_metadata",
                    "-1",
                    "-af",
                    f"volume={gain},afade=t=out:st={end}:d=0.09",
                    "-codec:a",
                    "libmp3lame",
                    "-b:a",
                    "112k",
                    str(dest),
                ],
                check=True,
            )
            print(item["id"], song["notes"], len(song["tracks"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--audio", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = {
        "styles.md": page(index()),
        "styles.json": json.dumps(index(), ensure_ascii=False, indent=2) + "\n",
    }
    for filename, data in files.items():
        file = ROOT / "docs" / filename
        if args.check:
            if not file.is_file() or file.read_text() != data:
                raise SystemExit(f"Stale {file}")
        else:
            file.write_text(data)
    if args.audio:
        print_audio()
