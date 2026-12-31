import asyncio
import json
from contextlib import asynccontextmanager
from pathlib import Path
from types import SimpleNamespace

import numpy as np
import pytest
import soundfile as sf

from vstudio import mixes, modules, providers
from vstudio.config import RATE
from vstudio.session import decide


@pytest.fixture(autouse=True)
def local(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "audio"))
    monkeypatch.setenv("VSTUDIO_CONFIG", str(tmp_path / "config.toml"))


def run(spec):
    return asyncio.run(mixes.run(mixes.Batch.model_validate(spec)))


def test_a_mix_is_a_sum_and_recall_is_exact():
    spec = json.loads(Path("examples/batch-mix.json").read_text())
    out, preview = run(spec)
    assert preview.startswith(b"RIFF")
    assert out["stats"]["printed_stems"] == 5
    assert out["stats"]["mixes"] == 3 and out["stats"]["tracks"] == 2
    assert "long response" not in json.dumps(out)
    folder = Path(out["folder"])
    info = json.loads((folder / "run.json").read_text())
    for code, s in info["slots"].items():
        signal = sum(sf.read(folder / v["file"])[0] * v["gains"] for v in s["stems"].values())
        np.testing.assert_allclose(signal, sf.read(folder / f"{code}.wav")[0], atol=1e-6)
    replay, a = run(dict(recall=out["run"], slots=["A", "B"], listen="solo"))
    assert a and replay["stats"]["plugin_calls"] == 0
    assert [t[0] for t in replay["timeline"]] == ["A/1", "A/2", "A/3", "B/1", "B/2", "B/3"]
    both, _ = run(dict(recall=out["run"]))
    assert Path(both["wav"]).read_bytes() == Path(out["wav"]).read_bytes()
    assert decide(out["run"], "C")["selection"] == info["slots"]["C"]["changes"]


def test_joint_changes_not_cartesian():
    tracks = {
        f"T{i}": {
            "source": "lead",
            "chain": [{"plugin": "@filter", "params": {"cutoff_frequency_hz": 2000}}],
            "db": -25,
        }
        for i in range(12)
    }
    changes = {f"T{i}": {"knobs": {"0": {"cutoff_frequency_hz": 350 + i * 10}}} for i in range(12)}
    out, _ = run(dict(tracks=tracks, seconds=0.75, mixes={"A": {}, "B": changes}, fresh=True))
    assert out["stats"]["mixes"] == 2
    assert out["stats"]["plugin_calls"] == 13
    assert out["stats"]["printed_stems"] == 13


def test_output_budget_defers_audio_not_work(tmp_path):
    (tmp_path / "config.toml").write_text("inline_seconds=1.5")
    s, p = run(dict(tracks={"K": {"source": "drums"}}, seconds=2))
    assert not p and "hint" in s and (Path(s["folder"]) / "A.wav").is_file()
    clip, p = run(
        dict(recall=s["run"], listen="points", points=[dict(start=0.1, end=0.6, cue="hat")])
    )
    assert p and clip["timeline"] == [["A/1", 0, 0.5]]


def test_invalid_inputs_do_not_run_jobs(monkeypatch):
    async def wrong(*args, **kwargs):
        raise AssertionError("launched")

    monkeypatch.setattr(modules, "execute", wrong)
    for options in [
        dict(points=[dict(start=0, end=2, cue="what", tracks=["unknown"])]),
        dict(mixes={"x": {"K": {"knobs": {"0": {"drive": 2}}}}}),
        dict(mixes={"x": {"unknown": {"db": 0}}}),
        dict(mixes={"x": {"K": {"source": "$missing"}}}),
    ]:
        with pytest.raises(ValueError):
            run(
                dict(
                    tracks={"K": {"source": "drums"}},
                    jobs={"aux": {"module": "external", "calls": [{"tool": "never"}]}},
                    **options,
                )
            )


def test_daw_writes_ordered_independent_providers_can_overlap(tmp_path, monkeypatch):
    (tmp_path / "config.toml").write_text("""active_daw="ableton"
[modules.ableton]
allow=["get_session_info"]
[modules.cubase]
allow=["project_overview"]
[modules.vital]
allow=["list_presets"]
""")
    trace = []
    a = asyncio.Event()
    b = asyncio.Event()

    async def call(name, cfg, calls, desc, *, chars):
        trace.append((name, calls[0]["tool"]))
        if name == "ableton":
            a.set()
            await asyncio.wait_for(b.wait(), 1)
        elif name == "vital":
            await asyncio.wait_for(a.wait(), 1)
            b.set()
        else:
            assert b.is_set()
        return [dict(error=False)]

    monkeypatch.setattr(modules, "execute", call)
    result, _ = run(
        dict(
            jobs={
                "A": dict(module="daw", calls=[dict(tool="@song")]),
                "B": dict(module="cubase", calls=[dict(tool="@song")]),
                "C": dict(module="vital", calls=[dict(tool="@presets")]),
            }
        )
    )
    assert not result["failed"]
    assert trace == [
        ("ableton", "get_session_info"),
        ("vital", "list_presets"),
        ("cubase", "project_overview"),
    ]
    with pytest.raises(ValueError):
        run(
            dict(
                jobs={
                    "ok": dict(module="ableton", calls=[dict(tool="@song")]),
                    "bad": dict(module="cubase", calls=[dict(tool="edit")]),
                }
            )
        )
    assert len(trace) == 3


def test_provider_wav_handoff(tmp_path, monkeypatch):
    (tmp_path / "config.toml").write_text('[modules.mock]\nallow=["sound"]')
    path = tmp_path / "audio" / "file.wav"
    path.parent.mkdir()
    sf.write(path, np.sin(np.arange(RATE) * 0.1) * 0.1, RATE)

    async def call(*args, **kw):
        return [dict(error=False, sources=[str(path)])]

    monkeypatch.setattr(modules, "execute", call)
    result, _ = run(
        dict(
            seconds=1,
            jobs={"s": dict(module="mock", calls=[dict(tool="sound")])},
            tracks={"piano": dict(source="$s:1")},
        )
    )
    assert result["completed_jobs"] == ["s"]


def test_reuse_evict_expire_and_cancel():
    history = []

    @asynccontextmanager
    async def connect(cfg):
        history.append("open")
        try:
            yield object()
        finally:
            history.append("close")

    async def exercise():
        async with providers.lifespan() as pool:
            pool.capacity = 1
            async with pool.acquire("a", {}, connect) as one:
                pass
            async with pool.acquire("a", {}, connect) as two:
                assert one is two
            async with pool.acquire("b", {"idle_seconds": 0.01}, connect):
                pass
            await asyncio.sleep(0.04)
            assert history == ["open", "close"] * 2
            with pytest.raises(asyncio.CancelledError):
                async with pool.acquire("b", {}, connect):
                    raise asyncio.CancelledError()
            async with pool.acquire("b", {}, connect):
                pass

    asyncio.run(exercise())
    assert history == ["open", "close"] * 4


def test_pagination():
    class Client:
        async def list_tools(self, cursor=None):
            return SimpleNamespace(tools=[cursor], nextCursor="more" if cursor is None else None)

    assert asyncio.run(modules.list_upstream(Client())) == [None, "more"]
