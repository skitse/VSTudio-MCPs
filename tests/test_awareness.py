import asyncio
import json
from types import SimpleNamespace as Obj

import pytest

from vstudio import awareness, modules, song
from vstudio.live_extension import extend_view
from vstudio.server import discover


def read(**kwargs):
    return json.loads(asyncio.run(discover(awareness=True, **kwargs)))


@pytest.fixture(autouse=True)
def isolate(tmp_path, monkeypatch):
    monkeypatch.setenv("VSTUDIO_HOME", str(tmp_path / "home"))
    cfg = tmp_path / "config.toml"
    monkeypatch.setenv("VSTUDIO_CONFIG", str(cfg))
    cfg.write_text(
        'active_daw="ableton-plus"\n[modules.ableton-plus]\nallow=["get_view","get_transport","set_view"]'
    )
    return cfg


def test_focus_cursor_and_project_switch(monkeypatch):
    selected = Obj(selected_track=Obj(solo=False, mute=False), selected_parameter=Obj(value=0.25))
    surface = Obj(
        _song=Obj(view=selected),
        application=lambda: Obj(view=Obj(focused_document_view="Session")),
        _target_record=lambda parameter, **fields: dict(name="Filter", target_id="p", **fields),
    )
    notes = [{"pitch": 60, "note_id": i} for i in range(1000)]

    async def fake(name, calls, raw_notes):
        assert raw_notes and name == "ableton-plus"
        assert calls == [{"tool": "get_view"}, {"tool": "get_transport"}]
        view = extend_view(surface, {"selected_track": {"name": "Bass", "target_id": "bass"}})
        view["focus_clip"] = {"selection": notes}
        return [
            dict(tool="get_view", result=view, error=False),
            dict(
                tool="get_transport", result={"current_song_time": 100, "loop": True}, error=False
            ),
        ]

    monkeypatch.setattr(modules, "batch", fake)
    initial = read()
    assert initial["snapshot"]["selected_notes"] == 1000
    assert len(json.dumps(initial)) < 600 and "note_id" not in str(initial)
    assert read(since=initial["cursor"])["changed"] == {}
    notes[0]["pitch"] = 62
    selected.selected_track.solo = True
    selected.selected_parameter.value = 0.9
    changed = read(since=initial["cursor"])
    assert set(changed["changed"]) == {"track_solo", "selected_parameter", "selection_id"}
    assert changed["changed"]["selected_parameter"]["value"] == 0.9
    selected.selected_parameter = None
    assert read(since=changed["cursor"])["no_longer_observed"] == ["selected_parameter"]
    surface._song = Obj(view=selected)
    assert read(since=initial["cursor"])["reset"]


def test_permissions_and_legacy(isolate, monkeypatch):
    async def fake(name, calls, raw_notes):
        assert calls == [{"tool": "get_transport"}]
        return [dict(tool="get_transport", result={"tempo": 123}, error=False)]

    monkeypatch.setattr(modules, "batch", fake)
    isolate.write_text('[modules.ableton-plus]\nallow=["set_view"]')
    with pytest.raises(ValueError, match="Allow"):
        read()
    isolate.write_text('[modules.ableton-plus]\nallow=["get_transport"]')
    result = read()
    assert result["snapshot"] == {"tempo": 123} and "cursor" not in result
    isolate.write_text('[modules.fl]\nallow=["get_view"]')
    with pytest.raises(ValueError, match="ableton-plus"):
        read()


def test_revision_delta():
    root, _, _ = song.arrange(inline=False)
    child, _, _ = song.arrange(
        revision=root["revision"], changes={"tracks": {"Bass": {"pan": 0.3}}}, inline=False
    )
    assert "changed" not in read(revision=root["revision"])
    report = read(revision=child["revision"])
    assert report["changed"] == [["tracks", "Bass", ["pan"]]]
    assert report["parent"] == root["revision"]
    assert read(revision=child["revision"], start=1)["changed"] == []
    with pytest.raises(ValueError, match="parent"):
        read(revision=child["revision"], since="bad")


def test_cursor_bound():
    cursor = awareness.summary("project", {"tempo": 100}, None)["cursor"]
    for i in range(64):
        awareness.summary("project", {"tempo": i}, None)
    assert awareness.summary("project", {"tempo": 101}, cursor)["reset"]
