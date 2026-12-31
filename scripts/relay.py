"""Rebuild the original Relay Bloom assets. Uses built-in instruments and effects only."""

import asyncio
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

from vstudio.exchange import midi_tracks
from vstudio.mixes import Batch, run
from vstudio.song import arrange

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def encode(source, destination, filters):
    subprocess.run(
        [
            "ffmpeg",
            "-nostdin",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(source),
            "-map_metadata",
            "-1",
            "-af",
            filters,
            "-codec:a",
            "libmp3lame",
            "-b:a",
            "144k",
            str(destination),
        ],
        check=True,
    )


def example(name):
    return json.loads((ROOT / "examples" / name).read_text(encoding="utf-8"))


def verify(folder, details):
    if not all(t["peak"] > 0 for t in details["tracks"].values()):
        raise RuntimeError("An expected part is silent")
    if sum(len(t) for t in midi_tracks(folder / "score.mid")[1].values()) != details["notes"]:
        raise RuntimeError("Some notes did not round-trip")
    error = sf.read(folder / "mix.wav")[0]
    for entry in details["tracks"].values():
        error -= sf.read(folder / entry["stem"])[0]
    peak = float(np.abs(error).max())
    if not peak < 1e-6:
        raise RuntimeError(f"Stem sum differs by {peak}")
    print(details["notes"], "notes,", len(details["tracks"]), "stems, residual", peak, flush=True)


def make():
    plan = example("relay-bloom.json")
    plan.update(mode="full", inline=False)
    details, _, _ = arrange(**plan)
    folder = Path(details["folder"])
    verify(folder, details)
    compare = Batch(
        **(
            example("relay-mixes.json")
            | dict(revision=details["revision"], blind=False, inline=False)
        )
    )
    result, _ = asyncio.run(run(compare))
    print(result["stats"], result["timeline"], flush=True)
    start = round(result["offset"] * 44100)
    reference = sf.read(
        folder / "mix.wav", start=start, frames=round(result["seconds"] * 44100), dtype="float32"
    )[0]
    print_a = sf.read(Path(result["folder"]) / "A.wav", dtype="float32")[0]
    np.testing.assert_array_equal(print_a, reference)
    for name in ("points", "solo"):
        replay, _ = asyncio.run(run(Batch(recall=result["run"], listen=name, inline=False)))
        assert replay["stats"]["plugin_calls"] == 0 and len(replay["timeline"]) == 9
    for suffix in ["mid", "dawproject"]:
        shutil.copyfile(folder / f"score.{suffix}", DOCS / f"relay-bloom.{suffix}")
    shutil.copyfile(folder / "timeline.png", DOCS / "relay-bloom.png")
    encode(folder / "mix.wav", DOCS / "relay-bloom.mp3", "volume=1.58,afade=t=out:st=198.8:d=2.1")
    encode(result["wav"], DOCS / "relay-mixes.mp3", "anull")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["VSTUDIO_HOME"] = tmp
        os.environ["VSTUDIO_CONFIG"] = str(Path(tmp) / "empty")
        make()
