"""Exercise the real stdio MCP boundary on a synthetic 128-track session."""

import argparse
import asyncio
import base64
import io
import json
import os
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import soundfile as sf
from mcp import ClientSession, StdioServerParameters, stdio_client


def project():
    sections = {f"Scene {i + 1}": 16 for i in range(16)}
    tracks = {}
    for i in range(128):
        track = dict(
            parts={},
            db=-35,
            pan=(i % 15 - 7) / 10,
            group=f"Group {1 + i // 16}",
            voice=["keys", "glass", "marimba", "bass"][i % 4],
        )
        pitch = 43 + [0, 3, 7, 10, 14][i % 5] + (i % 3) * 12
        for j, label in enumerate(sections):
            if j % 4 == i % 4 or 6 <= j <= 8:
                track["parts"][label] = dict(
                    beats=4, notes=[[pitch, (i % 16) / 4, 0.161 + (i % 4) * 0.03, 66 + i % 31]]
                )
        tracks[f"Part {i + 1}"] = track
    return dict(
        changes={"bpm": 172, "sections": sections, "tracks": tracks},
        first=105,
        bars=4,
        inline=False,
    )


def experiment(revision, vst):
    settings = (
        [
            ("OTT.vst3", "depth", 20, 60),
            ("Neutron 4 Equalizer.vst3", "eq_b2_gain_db", 4, -3),
            ("Neutron 4 Exciter.vst3", "exc_b1_drive", 6, 9),
        ]
        if vst
        else [
            ("@filter", "cutoff_frequency_hz", 2200, 740),
            ("@drive", "drive_db", 4, 9),
            ("@delay", "mix", 0.16, 0.44),
        ]
    )
    variants = []
    for index in (2, 3):
        variants.append(
            {
                f"Part {n}": {"chain": [{"plugin": stage[0], "params": {stage[1]: stage[index]}}]}
                for n, stage in enumerate(settings, 1)
            }
        )
    faders = {
        f"Part {i}": {"db": 1.7 if i % 2 == 0 else -2.2, "pan": 0.21 if i % 2 == 0 else -0.18}
        for i in range(4, 129)
    }
    points = [
        dict(
            start=i * 0.96,
            end=i * 0.96 + 0.8,
            tracks=[f"Part {i * 16 + j}" for j in range(1, 17)],
            cue=f"Group {i + 1} against the whole mix",
        )
        for i in range(5)
    ]
    return dict(
        first=105,
        bars=4,
        revision=revision,
        mixes={
            "Printed": {},
            "First": variants[0],
            "Second": variants[1],
            "Wide": variants[0] | faders,
        },
        points=points,
    )


async def exercise(client, vst):
    async def call(tool, args):
        start = time.perf_counter()
        reply = await client.call_tool(tool, args)
        elapsed = time.perf_counter() - start
        if reply.isError:
            raise RuntimeError(reply.content[0].text[:700])
        data = json.loads(reply.content[0].text)
        if tool == "batch":
            audio, sr = sf.read(io.BytesIO(base64.b64decode(reply.content[1].data)))
            assert sr == 24000 and np.isfinite(audio).all()
            assert data["song_bars"] == [105, 108]
        return data, round(elapsed, 3)

    source, compose_time = await call("arrange", project())
    assert source["track_count"] == 128 and source["notes"] == 12800
    assert source["mode"] == "window"
    spec = experiment(source["revision"], vst)
    first, cold = await call("batch", {"plan": spec})
    second, warm = await call("batch", {"plan": spec})
    assert first["stats"]["plugin_calls"] == 6 and second["stats"]["cache_hits"] == 6
    assert second["stats"]["plugin_calls"] == 0
    assert first["stats"]["printed_stems"] == 134 and len(first["timeline"]) == 4
    folder = Path(first["folder"])
    # Use local manifests only for the check. Blind order differs between requests.
    info = json.loads((folder / "run.json").read_text())
    arrays = {s["name"]: sf.read(folder / (code + ".wav"))[0] for code, s in info["slots"].items()}
    np.testing.assert_array_equal(arrays["Printed"], sf.read(Path(source["folder"]) / "mix.wav")[0])
    for i, x in enumerate(arrays.values()):
        assert all(not np.array_equal(x, y) for y in list(arrays.values())[:i])
    report = dict(
        effects="VST3" if vst else "built-ins",
        tracks=source["track_count"],
        notes=source["notes"],
        bars=first["song_bars"],
        prints=first["stats"]["printed_stems"],
        calls=first["stats"]["plugin_calls"],
        cache_hits=second["stats"]["cache_hits"],
        arrange_s=compose_time,
        first_batch_s=cold,
        repeat_batch_s=warm,
    )
    for kind in ["points", "solo"]:
        result, elapsed = await call("batch", {"plan": {"recall": first["run"], "listen": kind}})
        assert result["stats"]["plugin_calls"] == 0 and len(result["timeline"]) == 20
        report[kind + "_s"] = elapsed
    print(json.dumps(report, indent=2))


async def main(vst):
    with tempfile.TemporaryDirectory() as tmp:
        server = StdioServerParameters(
            command=sys.executable,
            args=["-c", "from vstudio.server import main; main()"],
            env={"VSTUDIO_HOME": tmp, "VSTUDIO_CONFIG": os.path.join(tmp, "none")},
        )
        async with stdio_client(server) as streams, ClientSession(*streams) as client:
            await client.initialize()
            await exercise(client, vst)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--vst",
        action="store_true",
        help="Use installed OTT, Neutron 4 Equalizer and Neutron 4 Exciter VST3 builds",
    )
    asyncio.run(main(parser.parse_args().vst))
