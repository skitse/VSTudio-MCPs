"""Musical invariants: clip ownership, timing, aligned prints and sparse edits."""

import io
import json
import xml.etree.ElementTree as ET
from pathlib import Path
from zipfile import ZipFile

import mido
import numpy as np
import pytest
import soundfile as sf
from PIL import Image

from vstudio import styles
from vstudio.config import RATE
from vstudio.mixes import Batch, stage_plan
from vstudio.song import Song, arrange


@pytest.fixture(autouse=True)
def local(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "audio"))
    monkeypatch.setenv("VSTUDIO_CONFIG", str(tmp_path / "empty"))


def test_every_skill_example_is_playable():
    folders = styles.directories()
    assert len(folders) >= 36
    for key, folder in folders.items():
        card = styles.describe(key)
        assert f"name: vstudio-{key}\n" in card["guide"]
        assert card["roles"] and "TODO" not in card["guide"]
        song, _ = styles.compose({}, [dict(style=key)], {"Loop": 4})
        score = Song.model_validate(song)
        assert score.tracks and all(score.expand(t) for t in score.tracks.values())
        assert folder.name == "vstudio-" + key


def test_style_application_does_not_replace_other_instruments():
    base = {
        "bpm": 126,
        "sections": {"First": 1, "Second": 2},
        "tracks": {
            "Keys": {"voice": "keys", "parts": {"First": {"beats": 4, "notes": [[60, 0, 1, 100]]}}}
        },
    }
    original = arrange(changes=base)[0]
    layers = [
        dict(style="uk-garage", roles=["kick", "snare", "hats"], sections=["Second"]),
        dict(style="drum-and-bass", roles=["bass", "answer"], sections=["Second"], transpose=2),
    ]
    result = arrange(revision=original["revision"], layers=layers)[0]
    assert result["bpm"] == 126 and result["reused"] == ["Keys"]

    def signal(rev):
        return sf.read(Path(rev["folder"]) / "mix.wav")[0]

    np.testing.assert_array_equal(
        signal(original)[: int(240 / 126 * RATE)], signal(result)[: int(240 / 126 * RATE)]
    )
    expanded = json.loads((Path(result["folder"]) / "song.json").read_text())
    assert list(expanded["tracks"]["bass"]["parts"]) == ["Second"]
    assert expanded["tracks"]["bass"]["parts"]["Second"]["notes"][0][0] == 31


def test_explicit_kit_merge_or_refuse_multiple_writes():
    tracks = ["kick", "snare", "hats"]
    layer = dict(style="uk-garage", roles=tracks, targets=dict.fromkeys(tracks, "One kit"))
    with pytest.raises(ValueError, match="Multiple roles"):
        styles.compose({}, [layer | dict(replace=True)], {"Hook": 4})
    song, _ = styles.compose({}, [layer | dict(merge=True)], {"Hook": 4})
    notes = song["tracks"]["One kit"]["parts"]["Hook"]["notes"]
    assert {p[0] for p in notes} == {36, 39, 42}
    assert len(notes) == sum(
        len(styles.load(styles.directories()["uk-garage"]).roles[t].notes) for t in tracks
    )


def test_meter_is_in_timeline_and_both_score_files():
    s = dict(
        meter=[7, 8],
        bpm=120,
        sections={"Odd": 3},
        tracks={"Keys": dict(parts={"Odd": dict(beats=3.5, notes=[[62, 0, 0.17, 80]])})},
    )
    res, img, wav = arrange(changes=s, first=2, bars=1)
    assert res["frames"] == round(5.25 * RATE)
    assert sf.info(io.BytesIO(wav)).frames == 42000
    assert Image.open(io.BytesIO(img)).width == 1240
    folder = Path(res["folder"])
    meter = next(
        m for m in mido.MidiFile(folder / "score.mid").tracks[0] if m.type == "time_signature"
    )
    assert (meter.numerator, meter.denominator) == (7, 8)
    reread, _, _ = arrange(project=str(folder / "score.mid"), mode="score")
    assert tuple(reread["meter"]) == (7, 8) and reread["sections"] == {"Import": 3}
    assert reread["notes"] == 3
    changing = mido.MidiFile(folder / "score.mid")
    changing.tracks[0].insert(
        -1, mido.MetaMessage("time_signature", numerator=5, denominator=8, time=960)
    )
    changing.save(folder / "map.mid")
    with pytest.raises(ValueError, match="single supported MIDI meter"):
        arrange(project=str(folder / "map.mid"), mode="score")
    with ZipFile(folder / "score.dawproject") as archive:
        xml = ET.fromstring(archive.read("project.xml"))
        assert xml.find(".//TimeSignature").get("numerator") == "7"
        assert [float(n.get("time")) for n in xml.iter("Note")] == [0, 3.5, 7]


def test_group_automation_duck_and_return_are_observable():
    plan = dict(
        sections={"A": 2},
        bpm=120,
        tracks={
            "Kick": dict(voice="kit", parts={"A": dict(beats=4, notes=[[36, 0, 0.25, 101]])}),
            "Low": dict(
                group="Low end", voice="sub", parts={"A": dict(beats=4, notes=[[36, 0, 3, 102]])}
            ),
        },
        returns={
            "Echo": dict(
                sends={"Kick": -10},
                chain=[dict(plugin="@delay", params=dict(delay_seconds=0.25, mix=1))],
            )
        },
    )
    original = arrange(changes=plan)[0]
    new = arrange(
        revision=original["revision"],
        changes={
            "groups": {
                "Low end": {
                    "gain": [[0, 0], [4, -6]],
                    "duck": {"source": "Kick", "depth_db": 10, "release": 1},
                }
            }
        },
    )[0]
    assert new["reused"] == ["Kick"]

    def stem(output, n):
        return sf.read(Path(output["folder"]) / output["tracks"][n]["stem"])[0]

    def level(a):
        return np.linalg.norm(a[:2000])

    assert level(stem(new, "Low")) < 0.5 * level(stem(original, "Low"))
    assert new["tracks"]["Echo"]["peak"] > 0
    np.testing.assert_allclose(
        sum(stem(new, k) for k in new["tracks"]),
        sf.read(Path(new["folder"]) / "mix.wav")[0],
        atol=1e-6,
    )
    changed = arrange(
        revision=new["revision"], punches=[dict(track="Kick", first=1, bars=1, notes=[])]
    )[0]
    assert not changed["reused"]
    assert level(stem(changed, "Low")) > level(stem(new, "Low"))


def test_window_and_score_only():
    tracks = {
        str(i): dict(
            group=f"Group {i // 16}",
            parts={"Long": dict(beats=8, notes=[[50 + i % 12, 0.5, 0.25, 64]])},
        )
        for i in range(128)
    }
    plan = dict(sections={"Long": 256}, bpm=180, tracks=tracks)
    a, img, _ = arrange(changes=plan, mode="score", first=85, bars=1)
    assert a["mix"] is None and a["notes"] == 16384
    assert Image.open(io.BytesIO(img)).height < 1200
    with pytest.raises(ValueError, match="Score-only"):
        stage_plan(Batch(revision=a["revision"]))
    # A short render from the same complete score.
    b, _, _ = arrange(revision=a["revision"], first=85, bars=1)
    assert b["mode"] == "window" and b["notes"] == a["notes"]
    assert b["frames"] == round(85 * 240 / 180 * RATE) - round(84 * 240 / 180 * RATE)
    assert len(b["tracks"]) == 128 and b["mix_peak"] > 0


def test_sample_stays_in_allowed_roots(tmp_path):
    sample = tmp_path / "hat.wav"
    sf.write(sample, 0.1 * np.cos(np.arange(16000) * 0.18), 16000)
    plan = dict(
        sections={"One": 1},
        tracks={
            "Sample": dict(
                voice="sample",
                sample=dict(path=str(sample)),
                parts={"One": dict(beats=4, notes=[[60, 0, 1, 90]])},
            )
        },
    )
    with pytest.raises(ValueError, match="audio_roots"):
        arrange(changes=plan)
    (tmp_path / "empty").write_text("audio_roots=" + json.dumps([str(tmp_path)]))
    out, _, _ = arrange(changes=plan)
    assert out["tracks"]["Sample"]["peak"] > 0
