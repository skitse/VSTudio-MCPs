"""Optional Ableton PR-stack adapter. No background downloads, no Live installation."""

import hashlib
import math
import shutil
from pathlib import Path

from .config import workspace

PIN = "ad0473766e607a7586e8333ff55439972e29613c"
SCRIPT_HASH = "56edc673a89fe00a6a04cbd4314cfcc3acbd0cb2967a6393057a56aae2e953e0"
TOOLS_HASH = "a8e9d67ea860c615b5d70d8a57886142737f66ee2b8f340e97b7742bf21bb00a"


def stage(checkout):
    """Generate a new script copy only, with upstream license next to it."""
    source = checkout / "AbletonMCP_Remote_Script" / "__init__.py"
    tools = checkout / "MCP_Server" / "integration_tools.py"
    license_file = checkout / "LICENSE"
    script = source.read_bytes()
    if (
        hashlib.sha256(script).hexdigest() != SCRIPT_HASH
        or hashlib.sha256(tools.read_bytes()).hexdigest() != TOOLS_HASH
    ):
        raise ValueError(f"Use the exact LF checkout at {PIN}. No files staged.")
    if not license_file.is_file() or license_file.is_symlink():
        raise ValueError("Missing upstream license")
    target = workspace() / "bridges" / PIN[:12] / "VStudioMCP"
    target.mkdir(mode=0o700, parents=True, exist_ok=False)
    shutil.copyfile(license_file, target / "LICENSE.upstream")
    shutil.copyfile(Path(__file__).with_name("live_extension.py"), target / "vstudio_selection.py")
    (target / "__init__.py").write_bytes(
        script
        + b"""

# Optional VSTudio extension: only adds readback fields to get_view.
from .vstudio_selection import adapted as _vstudio_extend
_VStudioSurface = _vstudio_extend(AbletonMCP)

def create_instance(c_instance):
    return _VStudioSurface(c_instance)
"""
    )
    return dict(staged=str(target), installed=False, source_commit=PIN)


def focused_notes(view, anchor="selection"):
    """Return a copy of selected events with optional time-origin conversion."""
    clip = view.get("focus_clip")
    if not clip:
        raise ValueError(
            "No Detail clip. Open a MIDI clip and check the optional selection bridge."
        )
    if clip.get("notes_may_not_match_ui"):
        raise ValueError("Live reports hidden or unreliable notes")
    notes = clip.get("selection")
    if notes is None:
        raise ValueError(clip.get("selection_error") or "Selection unavailable")
    if not notes:
        raise ValueError("No selected notes. The whole clip was not substituted.")
    if anchor == "selection":
        origin = min(n["start_time"] for n in notes)
    elif anchor == "clip":
        origin = 0
    else:
        raise ValueError("Use selection or clip as anchor")
    return {
        "notes": [dict(n, start_time=n["start_time"] - origin) for n in notes],
        "clip_id": clip.get("target_id"),
        "origin": origin,
    }


def note_grid(payload, start=0, beats=4, steps=4):
    """A compact view only. Keep IDs, off-grid positions and a dropped-count warning."""
    if not all(isinstance(v, (int, float)) and math.isfinite(v) for v in (start, beats, steps)):
        raise ValueError("Use finite beats")
    if not isinstance(steps, int) or not 1 <= steps <= 96 or not 0 < beats * steps <= 1024:
        raise ValueError("Use 1..96 steps per beat and at most 1024 cells")
    if payload.get("notes_may_not_match_ui"):
        raise ValueError("Notes may differ from the Live UI")
    length = math.ceil(beats * steps)
    rows = {}
    details = []
    outside = 0
    for note in payload["notes"]:
        pos = (note["start_time"] - start) * steps
        if not 0 <= pos < beats * steps:
            outside += 1
            continue
        k = note["pitch"]
        row = rows.setdefault(k, ["."] * length)
        cell = math.floor(pos)
        row[cell] = "+" if row[cell] != "." else ("m" if note.get("mute") else "x")
        details.append(
            [note.get("note_id"), k, cell, round(pos - cell, 5), note["duration"], note["velocity"]]
        )
    return dict(
        start=start,
        steps=steps,
        beats=beats,
        grid={k: "".join(rows[k]) for k in sorted(rows, reverse=True)},
        outside=outside,
        columns=["note_id", "pitch", "cell", "offset_in_cell", "duration", "velocity"],
        events=details,
    )


def context(data, grid=None):
    if grid is None:
        return data
    if not isinstance(grid, dict):
        raise ValueError("grid takes start, beats, steps")
    if "focus_clip" in data:
        info = focused_notes(data)
        clip = dict(data["focus_clip"])
        clip.pop("selection", None)
        return dict(
            data, focus_clip=clip, selected_grid=note_grid(info, **grid), origin=info["origin"]
        )
    return note_grid(data, **grid)
