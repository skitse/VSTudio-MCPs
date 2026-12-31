import gzip
import json
import struct
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pytest
import soundfile as sf

from vstudio import registry
from vstudio.exchange import als_clip, fl_pattern, midi_tracks
from vstudio.song import Song, arrange, starter


@pytest.fixture(autouse=True)
def isolated(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "home"))
    monkeypatch.setenv("VSTUDIO_CONFIG", str(tmp_path / "empty"))


def test_every_module_has_a_unique_opt_in_recipe():
    for name, profile in registry.registry().items():
        cfg = tomllib.loads(registry.template(name))["modules"][profile["provider"]]
        assert cfg["allow"] == []
        for alias, tool in profile["bindings"].items():
            assert registry.resolve(name, "@" + alias) == tool
    assert Path("docs/catalog.md").read_text() == registry.guide() + "\n"
    assert registry.routes("cubase")
    with pytest.raises(ValueError):
        registry.resolve("fl", "@unknown")


@pytest.mark.parametrize(
    "module,tool",
    [
        ("ableton", "get_session_info"),
        ("fl", "fl_status"),
        ("cubase", "project_overview"),
        ("bitwig", "bitwig_snapshot"),
        ("reaper", "get_project_snapshot"),
    ],
)
def test_song_intent(module, tool):
    assert registry.resolve(module, "@song") == tool


def test_focused_revision_and_exchange():
    original, view, wav = arrange()
    assert view.startswith(b"\x89PNG") and wav.startswith(b"RIFF")
    old = Path(original["folder"])
    new, _, _ = arrange(
        revision=original["revision"],
        punches=[dict(track="Bass", first=3, bars=1, notes=[[32, 0.25, 2, 110]])],
        first=3,
        bars=1,
    )
    folder = Path(new["folder"])
    assert set(new["reused"]) == {"Drums", "Lead"}
    assert original["tracks"]["Bass"]["notes"] == 24 and new["tracks"]["Bass"]["notes"] == 21
    assert json.loads((old / "song.json").read_text()) == Song.model_validate(starter()).model_dump(
        mode="json"
    )
    for i in (1, 3):
        np.testing.assert_allclose(
            sf.read(old / f"stem-0{i}.wav")[0], sf.read(folder / f"stem-0{i}.wav")[0], atol=1e-6
        )
    stems = [sf.read(f)[0] for f in folder.glob("stem*.wav")]
    np.testing.assert_allclose(sum(stems), sf.read(folder / "mix.wav")[0], atol=1e-6)
    with ZipFile(folder / "score.dawproject") as z:
        xml = ET.fromstring(z.read("project.xml"))
        assert len(xml.findall(".//Note")) == 137
    bpm, parts, _ = midi_tracks(folder / "score.mid")
    assert bpm == pytest.approx(140, abs=0.001)
    assert sum(len(v) for v in parts.values()) == 137
    assert [32, 8.25, 2.0, 110] in list(parts.values())[1]
    assert new["parent"] == original["revision"]
    with pytest.raises(ValueError):
        arrange(revision=new["revision"], punches=[dict(track="Bass", first=12, bars=1, notes=[])])


def test_flp_pattern_reader(tmp_path):
    target = tmp_path / "test.flp"
    note = struct.pack("<IHHIHH8B", 96, 0, 7, 48, 64, 0, 0, 0, 0, 0, 0, 89, 0, 0)
    events = bytes([156]) + struct.pack("<I", 150000) + bytes([65, 5, 0, 224, len(note)]) + note
    data = struct.pack("<4sIHHH4sI", b"FLhd", 6, 0, 8, 96, b"FLdt", len(events)) + events
    target.write_bytes(data)
    bpm, parts, meta = fl_pattern(target)
    assert bpm == 150 and meta["pattern"] == 5
    assert parts["Channel 7"] == [[64, 1, 0.5, 89]]
    target.write_bytes(data[:-1])
    with pytest.raises(ValueError):
        fl_pattern(target)


def test_live_set_reader(tmp_path):
    p = tmp_path / "demo.als"
    p.write_bytes(
        gzip.compress(b"""<Ableton><Tempo><Manual Value="142"/></Tempo><MidiClip>
    <KeyTrack><MidiKey Value="66"/><MidiNoteEvent Time="1" Duration="0.25" Velocity="83"/>
    <MidiNoteEvent Time="2" Duration="1" IsEnabled="false"/></KeyTrack></MidiClip></Ableton>""")
    )
    bpm, parts, meta = als_clip(p)
    assert bpm == 142 and parts["Live MIDI"] == [[66, 1, 0.25, 83]]
    assert meta["count"] == 1


def test_three_daw_adapters():
    import asyncio
    from unittest.mock import patch

    from vstudio.bridges import notes, pull

    data = {
        "ableton": {
            "notes": [dict(pitch=60, start_time=1, duration=0.25, velocity=64, mute=False)]
        },
        "fl": {"notes": [dict(pitch=60, start=1, length=0.25, velocity=0.5)]},
        "cubase": {
            "parts": [{"notes": [dict(pitch={"number": 60}, start=1, length=0.25, velocity=64)]}]
        },
    }

    async def fake(provider, calls, **kwargs):
        assert kwargs["raw_notes"]
        return [{"error": False, "result": data[provider]} for _ in calls]

    with patch("vstudio.modules.batch", fake):
        song = asyncio.run(pull([dict(module=m, name=m) for m in data]))
        for track in song["tracks"].values():
            assert track["parts"]["Import"]["notes"] == [[60, 1, 0.25, 64]]
    with pytest.raises(ValueError):
        notes("ableton", dict(notes_may_not_match_ui=True))
