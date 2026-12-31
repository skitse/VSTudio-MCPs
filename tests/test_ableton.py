import asyncio
from types import SimpleNamespace as Obj
from unittest.mock import patch

import pytest

from vstudio import ableton, bridges, modules
from vstudio.live_extension import adapted


class Surface:
    def __init__(self, notes):
        self.clip = Obj(get_selected_notes_extended=lambda: notes)
        self._song = Obj(view=Obj(detail_clip=self.clip))

    def application(self):
        return Obj(view=Obj(focused_document_view="Arranger"))

    def _cmd_get_view(self, params):
        return {"highlighted_clip_slot": {"clip_index": 9}}

    def _clip_record(self, clip):
        return dict(target_id="x", is_midi_clip=True, loop_start=8, loop_end=12)

    def _clip_type_info(self, clip):
        return {"notes_may_not_match_ui": False}

    def _native_note_dict(self, n):
        return vars(n)


def test_focus_uses_detail_clip_and_preserves_selected_ids():
    selection = [
        Obj(pitch=k, note_id=i, velocity=90, start_time=t, duration=0.2)
        for i, k, t in [(5, 60, 8.5), (8, 64, 9.26), (9, 64, 9.28)]
    ]
    surface = adapted(Surface)(selection)
    raw = surface._cmd_get_view({})
    assert raw["focused_document_view"] == "Arranger"
    assert raw["highlighted_clip_slot"]["clip_index"] == 9
    assert raw["focus_clip"]["loop_start"] == 8
    assert ableton.focused_notes(raw)["origin"] == 8.5
    report = ableton.context(raw, {})["selected_grid"]
    assert report["grid"][64][3] == "+"
    assert [n[0] for n in report["events"]] == [5, 8, 9]
    assert selection[1].start_time == 9.26
    assert (
        ableton.note_grid(ableton.focused_notes(raw, anchor="clip"), start=8, beats=1)["outside"]
        == 2
    )


def test_absent_or_untrusted_selection_never_falls_back_to_whole_clip():
    surface = adapted(Surface)([])
    with pytest.raises(ValueError, match="No selected"):
        ableton.focused_notes(surface._cmd_get_view({}))
    surface._clip_type_info = lambda clip: {"notes_may_not_match_ui": True}
    with pytest.raises(ValueError, match="unreliable"):
        ableton.focused_notes(surface._cmd_get_view({}))
    surface._song.view.detail_clip = None
    with pytest.raises(ValueError, match="No Detail"):
        ableton.focused_notes(surface._cmd_get_view({}))


def test_provider_envelope_shape_and_permission(tmp_path, monkeypatch):
    cfg = tmp_path / "config.toml"
    cfg.write_text(
        'active_daw="ableton-plus"\n[modules.ableton-plus]\nallow=["get_view","get_clip_envelope"]'
    )
    monkeypatch.setenv("VSTUDIO_CONFIG", str(cfg))
    _, _, calls, _ = modules.prepare(
        "daw", [dict(tool="@focus"), dict(tool="@envelope", args={"points": 12})]
    )
    assert calls == [
        dict(tool="get_view", args={"params": {}}),
        dict(tool="get_clip_envelope", args={"params": {"points": 12}}),
    ]
    with pytest.raises(ValueError):
        modules.prepare("daw", [dict(tool="set_clip_envelope")])


def test_focus_to_arrangement():
    async def fake(name, calls, raw_notes):
        assert calls == [dict(tool="get_view", args={})] and raw_notes
        return [
            dict(
                error=False,
                result={
                    "focus_clip": {
                        "selection": [dict(pitch=63, start_time=12, duration=0.5, velocity=87)]
                    }
                },
            )
        ]

    with patch.object(modules, "batch", fake):
        data = asyncio.run(
            bridges.pull([dict(module="ableton-plus", name="Selected", selection=True)])
        )
        assert data["tracks"]["Selected"]["parts"]["Import"]["notes"] == [[63, 0, 0.5, 87]]


def test_reject_unpinned_remote_script(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "new"))
    for p in ("AbletonMCP_Remote_Script/__init__.py", "MCP_Server/integration_tools.py"):
        file = tmp_path / p
        file.parent.mkdir()
        file.write_text("not the approved source")
    with pytest.raises(ValueError, match="exact"):
        ableton.stage(tmp_path)
    assert not (tmp_path / "new").exists()
