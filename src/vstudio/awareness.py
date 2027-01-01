"""Small observations. Never infer who made a change from a pair of reads."""

import hashlib
import json
import secrets
from collections import OrderedDict

from . import modules
from .config import run_dir, settings

# Cursor IDs belong to callers, so concurrent readers never consume one another's diff.
_snapshots = OrderedDict()


def label(value):
    return str(value)[:48]


def revision_summary(revision, start):
    folder = run_dir(revision)
    manifest = json.loads((folder / "manifest.json").read_text())
    parent = manifest.get("parent")
    result = {k: manifest[k] for k in ("revision", "parent", "preview_bars", "bpm", "meter")}
    result["track_count"] = len(manifest["tracks"])
    if not parent:
        return result
    before = json.loads((run_dir(parent) / "song.json").read_text())
    after = json.loads((folder / "song.json").read_text())
    changes = []
    for kind in ("tracks", "groups", "returns"):
        a, b = before.get(kind, {}), after.get(kind, {})
        for name in sorted(a.keys() | b.keys()):
            if name not in a or name not in b:
                fields = ["added" if name in b else "removed"]
            else:
                fields = sorted(k for k in a[name] | b[name] if a[name].get(k) != b[name].get(k))
            if fields:
                changes.append([kind, label(name), fields])
    result["project_changes"] = [k for k in ("bpm", "meter", "sections") if before[k] != after[k]]
    result["changed"] = changes[start : start + 6]
    result["total_changed"] = len(changes)
    return result


def observe(view, transport):
    state = {}
    for key in ("is_playing", "current_song_time", "tempo", "loop", "loop_start", "loop_length"):
        value = transport.get(key)
        if isinstance(value, (bool, int, float)):
            state[key] = value
    for flag in ("track_solo", "track_mute"):
        if isinstance(view.get(flag), bool):
            state[flag] = view[flag]
    if view.get("focused_document_view"):
        state["view"] = label(view["focused_document_view"])
    for key in ("selected_track", "selected_device", "detail_clip", "selected_parameter"):
        item = view.get(key)
        if isinstance(item, dict):
            state[key] = {k: label(item[k]) for k in ("name", "target_id") if k in item}
            for k in ("track_index", "value"):
                if isinstance(item.get(k), (int, float)):
                    state[key][k] = item[k]
    clip = view.get("focus_clip")
    if not isinstance(clip, dict):
        return state
    if isinstance(clip.get("selection"), list) and not clip.get("notes_may_not_match_ui"):
        notes = clip["selection"]
        state["selected_notes"] = len(notes)
        if notes:
            encoded = sorted(json.dumps(n, sort_keys=True, separators=(",", ":")) for n in notes)
            state["selection_id"] = hashlib.sha256("\n".join(encoded).encode()).hexdigest()[:12]
    return state


def summary(scope, state, since):
    if not isinstance(scope, str) or not 0 < len(scope) <= 64:
        return {
            "snapshot": state,
            "delta_unavailable": "Requires get_view and the session-aware Live extension",
        }
    previous = _snapshots.get(since)
    cursor = secrets.token_hex(8)
    _snapshots[cursor] = (scope, state)
    if len(_snapshots) > 64:
        _snapshots.popitem(last=False)
    if not previous or previous[0] != scope:
        result = {"cursor": cursor, "snapshot": state}
        if since:
            result["reset"] = True
        return result
    old = previous[1]
    return {
        "cursor": cursor,
        "changed": {k: v for k, v in state.items() if old.get(k) != v},
        "no_longer_observed": sorted(old.keys() - state.keys()),
    }


async def live(since):
    conf = settings()
    name = modules.active_daw(conf)
    cfg = conf.get("modules", {}).get(name, {})
    if (
        name != "ableton-plus"
        or conf.get("aliases", {}).get(name, name) != name
        or cfg.get("type", "mcp") != "mcp"
    ):
        raise ValueError(
            "Live awareness requires the ableton-plus MCP. For offline use give a revision."
        )
    calls = [{"tool": k} for k in ("get_view", "get_transport") if k in cfg.get("allow", [])]
    if not calls:
        raise ValueError("Allow get_view or get_transport for awareness")
    rows = await modules.batch(name, calls, raw_notes=True)
    if len(rows) != len(calls) or any(
        row["error"] or not isinstance(row["result"], dict) for row in rows
    ):
        raise ValueError("DAW read failed. Check the Live bridge and permissions.")
    data = {row["tool"]: row["result"] for row in rows}
    view = data.get("get_view", {})
    state = observe(view, data.get("get_transport", {}))
    if not state:
        raise ValueError("No supported DAW fields available")
    return summary(view.get("vstudio_session"), state, since)
