import asyncio
import json
from types import SimpleNamespace

import pytest

from vstudio import controls, mixes, server


@pytest.fixture(autouse=True)
def local(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "runs"))
    monkeypatch.setenv("VSTUDIO_CONFIG", str(tmp_path / "empty"))


def test_discover_typed_controls_and_preserve_legacy():
    q = [dict(plugin="@filter"), dict(plugin="@delay", keys=["delay_seconds", "unknown"])]
    result = json.loads(asyncio.run(server.discover(controls=q)))
    assert result[0]["controls"]["cutoff_frequency_hz"]["unit"] == "Hz"
    delay = result[1]["controls"]
    assert delay["delay_seconds"]["unit"] == "s" and "error" in delay["unknown"]
    assert json.loads(asyncio.run(server.discover(plugin="@delay")))["mix"] == [0, 1]


def test_check_all_local_settings_without_starting_jobs(monkeypatch, tmp_path):
    async def forbidden(*args):
        pytest.fail("unexpected provider job")

    monkeypatch.setattr(mixes, "fanout", forbidden)
    plan = mixes.Batch(
        preflight=True,
        jobs={"x": {"module": "disabled", "calls": [{"tool": "never"}]}},
        tracks={"T": {"source": "$x", "chain": [{"plugin": "@delay", "params": {"mix": 0.4}}]}},
        mixes={
            "a": {},
            "b": {"T": {"db": -2}},
            "bad": {"T": {"knobs": {"0": {"mix": 4, "unknown": 0}}}},
        },
    )
    result, audio = asyncio.run(mixes.run(plan))
    assert audio is None and not result["rendered"] and not result["ok"]
    assert result["skipped_jobs"] == ["x"] and not (tmp_path / "runs").exists()
    assert result["errors"] == 2 and len(result["stages"]) == 2
    assert result["stages"][0]["uses"] == 2
    assert result["stages"][0]["readback"]["mix"] == pytest.approx(0.4)
    assert result["stages"][1]["first_use"] == ["bad", "T", 0]


def test_midi_effect_mismatch_and_valid_effect():
    plan = mixes.Batch(
        preflight=True,
        tracks={s: dict(source=s, chain=[dict(plugin="@drive")]) for s in ["midi", "lead"]},
    )
    report, _ = asyncio.run(mixes.run(plan))
    assert report["errors"] == 1
    assert "instrument" in report["stages"][0]["error"]
    assert not report["stages"][1]["errors"]


def test_enum_paging_types_and_final_readback():
    class Plugin:
        is_instrument = False
        parameters = {
            "wave": SimpleNamespace(
                type=str,
                range=(None, None, None),
                label="",
                valid_values=list("abcdefghijklmnopqrst"),
            ),
            "switch": SimpleNamespace(type=bool, range=(False, True, 1), label=""),
            "gain": SimpleNamespace(type=float, range=(0, 10, 1), label="dB"),
        }
        switch = True
        wave = "b"

        @property
        def gain(self):
            return self.level

        @gain.setter
        def gain(self, v):
            self.level = round(v)

    plugin = Plugin()
    q = controls.Query(plugin="dummy", keys=["wave", "switch"], option_start=16)
    page = controls.describe(plugin, {"controls": q.model_dump()})["controls"]
    assert page["wave"]["options"] == list("qrst") and page["switch"]["current"] is True
    result = controls.rehearse(
        plugin, dict(instrument=False, params={"wave": "missing", "switch": 1.0, "gain": 2.7})
    )
    assert set(result["errors"]) == {"switch", "wave"}
    assert result["different"] == ["gain"] and result["readback"]["gain"] == 3.0
