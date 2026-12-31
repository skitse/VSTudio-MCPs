import asyncio
import io
import json
import time
from pathlib import Path

import numpy as np
import pytest
import soundfile as sf
from mcp import ClientSession, StdioServerParameters, stdio_client

from vstudio import audio, host, modules, profiles
from vstudio.config import RATE, audio_path, run_dir
from vstudio.plan import Session
from vstudio.session import decide, render


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "runs"))
    monkeypatch.setenv("VSTUDIO_CONFIG", str(tmp_path / "config.toml"))


def test_profiles():
    assert "echo" in profiles.cards()
    assert (
        json.loads(Path("docs/plugin-card.schema.json").read_text())
        == profiles.Card.model_json_schema()
    )
    bad = profiles.cards()["echo"].model_dump()
    for invalid in [
        dict(version=2),
        dict(recipe={"unknown": [0.2]}),
        dict(plugin="/tmp/bad.vst3"),
        dict(command="shell"),
        dict(helpers=["../outside"]),
        dict(recipe={"mix": [0.2] * 37}),
    ]:
        with pytest.raises(ValueError):
            profiles.Card.model_validate(bad | invalid)


@pytest.mark.parametrize(
    "args",
    [
        {"takes": []},
        {"takes": [dict(source="midi")]},
        {"seconds": -1},
        {"limit": 9},
        {"repeat": True, "blind": False},
        {"source": "midi", "takes": [{"chain": [{"plugin": "a"}]}], "notes": [[61, 0, 25, 100]]},
        {"takes": [{"chain": [dict(plugin="x", sweep={"cutoff": []})]}]},
        {"takes": [{"chain": [dict(plugin="x", sweep={"gain": [0.5]}, params={"gain": 0.3})]}]},
        {"takes": [{"chain": [dict(plugin="x", sweep={"a": [1] * 6, "b": [1] * 7})]}]},
        {"bpm": float("inf")},
        {"notes": [[60, 1, 1, 100]]},
    ],
)
def test_reject(args):
    with pytest.raises(ValueError):
        Session(**({"takes": [{}]} | args))


def test_midi():
    p = Session(
        takes=[dict(chain=[{"plugin": "x"}])],
        bpm=120,
        source="midi",
        notes=[[64, 1, 1, 96], [64, 0, 1, 100]],
    )
    assert p.events()[1:3] == [([128, 64, 0], 0.5), ([144, 64, 96], 0.5)]


def test_blind_reel_and_vote():
    plan = profiles.session(profile="echo", repeat=True, reference="demo", bed="bed", audit=True)
    result, preview = render(plan)
    assert "slots" not in result and "delay" not in json.dumps(result)
    assert result["requested"] == 5 and result["failed"] == 0
    assert result["timeline"][0][0] == "ref"
    assert sf.info(io.BytesIO(preview)).samplerate == 24000
    master, rate = sf.read(result["wav"])
    assert rate == RATE and np.abs(master).max() < 0.9
    scores = {label: i for i, (label, _, _) in enumerate(result["timeline"][1:])}
    run = result["run"]
    with pytest.raises(ValueError):
        decide(run, ratings={"A": 1})
    with pytest.raises(ValueError):
        decide(run, winner="../")
    review = decide(run, ratings=scores, winner="A", note="snappy")
    assert review["source"] == run + ":A"
    assert review["slots"]["A"]["audit"]["identical"]
    a, b = review["duplicate"]
    assert review["score_gap"] == scores[b] - scores[a]
    clips = {k: master[round(t * rate) : round(u * rate)] for k, t, u in result["timeline"]}
    np.testing.assert_array_equal(clips[a], clips[b])
    y = audio.source(review["source"], 2 * rate, 140)
    np.testing.assert_array_equal(y.T, sf.read(review["raw_wav"])[0])
    again = render(plan)[0]
    assert again["cache_hits"] == 4 and again["plugin_calls"] == 0


def test_partial_failure_and_prefix_reuse():
    chain = [
        dict(plugin="@drive", sweep={"drive_db": [1, 3]}),
        dict(plugin="@delay", sweep={"mix": [0.2, 0.7]}),
    ]
    p = Session(
        takes=[{}, {"chain": chain}, {"chain": [{"plugin": "@room", "params": {"bad": 0.4}}]}],
        inline=False,
        fresh=True,
        blind=False,
        limit=3,
    )
    msg, preview = render(p)
    assert msg["failed"] == 1 and msg["distinct"] == 5 and msg["requested"] == 6
    assert len(msg["slots"]) == 3 and preview is None
    assert msg["prefix_reuses"] == 2
    assert msg["slots"]["A"]["take"] == {"source": "demo"}


def test_audio_limits(tmp_path):
    outside = tmp_path / "song.wav"
    sf.write(outside, np.ones(48000) * 0.5, 48000)
    with pytest.raises(ValueError):
        audio_path(outside.as_posix())
    (tmp_path / "config.toml").write_text("audio_roots=" + json.dumps([str(tmp_path)]))
    assert audio.source(str(outside), RATE, 120).shape == (2, RATE)
    with pytest.raises(ValueError):
        audio.source(str(outside), 2 * RATE, 120)
    with pytest.raises(ValueError):
        run_dir("../private")
    with pytest.raises(ValueError):
        audio.match(np.zeros((2, RATE)))
    x = audio.demo(RATE, 125)
    assert audio.match(audio.match(x)[0])[1] == pytest.approx(-20, abs=0.04)
    assert audio.select([[0], [0.1], [3], [10]], 3, np.array([0.08])) == [0, 1, 3]


def fake(pipe):
    while True:
        try:
            job = pipe.recv()
        except EOFError:
            return
        if job == "crash":
            return
        if job == "hang":
            time.sleep(20)
        pipe.send((True, job))


def test_worker_recovery():
    h = host.Host(15, fake)
    try:
        assert h.call(1) == 1
        with pytest.raises(RuntimeError):
            h.call("crash")
        assert h.call(2) == 2
        h.timeout = 0.1
        with pytest.raises(TimeoutError):
            h.call("hang")
    finally:
        h.stop()


def test_denied_before_launch(tmp_path):
    (tmp_path / "config.toml").write_text(
        '[modules.unknown]\ncommand="must-not-launch"\nallow=["ok"]'
    )
    with pytest.raises(ValueError, match="allowed"):
        asyncio.run(modules.batch("unknown", [dict(tool="bad")]))


def test_mcp_roundtrip(tmp_path):
    import sys

    async def exercise():
        params = StdioServerParameters(
            command=sys.executable,
            args=["-c", "from vstudio.server import main; main()"],
            env={"VSTUDIO_CONFIG": str(tmp_path / "none"), "VSTUDIO_HOME": str(tmp_path / "mcp")},
        )
        async with stdio_client(params) as streams, ClientSession(*streams) as s:
            await s.initialize()
            tools = (await s.list_tools()).tools
            assert {t.name for t in tools} == {
                "play",
                "choose",
                "module",
                "discover",
                "arrange",
                "batch",
            }
            r = await s.call_tool("play", dict(profile="echo", seconds=1))
            assert not r.isError and [b.type for b in r.content] == ["text", "audio"]
            a = json.loads(r.content[0].text)
            assert not a["failed"] and a["distinct"] == 5
            r = await s.call_tool("choose", dict(run=a["run"], winner="A"))
            assert not r.isError and json.loads(r.content[0].text)["source"].endswith(":A")

    asyncio.run(exercise())


def test_module_outputs(tmp_path):
    import sys

    from vstudio.server import module

    child = tmp_path / "fake.py"
    child.write_text("""from mcp.server.fastmcp import FastMCP
import numpy as np,soundfile as sf
m=FastMCP("tiny")
@m.tool()
def sound(frequency:int,path:str)->str:
    sf.write(path,.1*np.sin(2*np.pi*frequency*np.arange(48000)/48000),48000)
    return path
m.run()
""")
    (tmp_path / "config.toml").write_text(
        "[modules.tiny]\ncommand="
        + json.dumps(sys.executable)
        + "\nargs="
        + json.dumps([str(child)])
        + '\nallow=["sound"]'
    )
    rows = asyncio.run(
        module(
            "tiny",
            [dict(tool="sound", args=dict(frequency=k, path="$wav")) for k in [220, 440]],
            compare=dict(seconds=1),
        )
    )
    assert [b.type for b in rows] == ["text", "audio"]
    msg = json.loads(rows[0].text)
    assert msg["distinct"] == 2
    result = decide(msg["run"], winner="A")
    assert {v["origin"]["call"] for v in result["slots"].values()} == {1, 2}
    assert profiles.session(source=result["source"]).seconds == 1
