"""Build an offline, bilingual music directory from public data and original audio."""

import argparse
import base64
import csv
import hashlib
import json
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"
PREFIX = "const LIBRARY="


def rows(name):
    with (DOCS / "research" / (name + ".tsv")).open(encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def source(path):
    return (DOCS / path).read_text(encoding="utf-8")


def clip(asset, old):
    path = (DOCS / asset).resolve()
    if not path.is_relative_to(DOCS) or path.suffix != ".mp3":
        raise ValueError("Preview must be a local MP3")
    stamp = hashlib.sha256(path.read_bytes()).hexdigest()[:16]
    if old.get("hash") == stamp:
        return old
    import numpy as np
    import soundfile as sf

    with sf.SoundFile(path) as f:
        duration = len(f) / f.samplerate
        signal = f.read(dtype="float32")
    volume = np.abs(signal)
    values = np.array([np.quantile(b, 0.96) for b in np.array_split(volume, 160)])
    if not np.isfinite(values).all() or min(values.shape) < 1 or values.max() <= 0:
        raise ValueError("Invalid audio for " + asset)
    return dict(
        hash=stamp,
        seconds=round(duration, 4),
        levels=np.rint(np.sqrt(values / values.max()) * 100).astype(int).tolist(),
    )


def library(old):
    data = json.loads(source("support.json"))
    data["styles"] = json.loads(source("styles.json"))
    data["leads"] = [
        {k: r[k] for k in ("id", "reference", "screening_note", "profiles", "archived")}
        for r in rows("leads")
    ]
    sources = {}
    for r in rows("tool-sources"):
        sources.setdefault(r["profile"], {})[r["capability"]] = r["reference"]
    data["refs"] = sources
    assets = ["relay-bloom.mp3", "relay-mixes.mp3", *[s["audio"] for s in data["styles"]]]
    data["media"] = {key: clip(key, old.get(key, {})) for key in assets}
    return data


def write_js(data):
    return (
        PREFIX
        + json.dumps(data, ensure_ascii=False, separators=(",", ":"), allow_nan=False).replace(
            "<", "\\u003c"
        )
        + ";\n"
    )


def portable(data, dest):
    for filename, meta in data["media"].items():
        meta["src"] = "data:audio/mpeg;base64," + base64.b64encode(
            (DOCS / filename).read_bytes()
        ).decode("ascii")
    page = source("index.html").replace(
        '<link rel="stylesheet" href="explore.css">', "<style>" + source("explore.css") + "</style>"
    )
    page = page.replace(
        '<script src="explore-data.js"></script>', "<script>" + write_js(data) + "</script>"
    )
    page = page.replace(
        '<script src="explore.js"></script>', "<script>" + source("explore.js") + "</script>"
    )
    dest.write_text(page, encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument(
        "--portable", type=Path, help="Embed all audio and scripts into a standalone HTML file"
    )
    args = parser.parse_args()
    output = DOCS / "explore-data.js"
    prior = (
        json.loads(source(output).removeprefix(PREFIX).removesuffix(";\n"))
        if output.is_file()
        else {}
    )
    content = library(prior.get("media", {}))
    if args.check:
        if not output.is_file() or source(output) != write_js(content):
            raise SystemExit("Regenerate the offline explorer with python scripts/explorer.py")
    else:
        output.write_text(write_js(content), encoding="utf-8")
    if args.portable:
        portable(content, args.portable)
