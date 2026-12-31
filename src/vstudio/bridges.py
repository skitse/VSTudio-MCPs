"""Typed note transfer at the three primary DAW boundaries."""

import math
from typing import Literal

from pydantic import Field

from . import ableton, modules
from .plan import Model

READERS = {
    "ableton-plus": "get_notes",
    "ableton": "get_clip_notes",
    "fl": "fl_read_piano_roll",
    "cubase": "get_notes",
}


class Request(Model):
    module: Literal["ableton", "ableton-plus", "fl", "cubase"]
    name: str = Field(min_length=1, max_length=70)
    args: dict = Field(default_factory=dict)
    selection: bool = False


def notes(provider, payload):
    if not isinstance(payload, dict):
        raise ValueError(f"{provider} did not return a note object")
    if payload.get("notes_may_not_match_ui"):
        raise ValueError("Live reports hidden or unreliable notes. Export the MIDI clip instead")
    if provider == "fl" and payload.get("time_signature", [4, 4]) != [4, 4]:
        raise ValueError("Only 4/4 piano rolls supported")
    if provider == "cubase":
        rows = [n for group in payload["parts"] if not group.get("muted") for n in group["notes"]]
    else:
        rows = payload["notes"]
    out = []
    for n in rows:
        if n.get("mute") or n.get("muted"):
            continue
        key = n["pitch"]
        if isinstance(key, dict):
            key = key["number"]
        if provider in ("ableton", "ableton-plus"):
            start, duration = n["start_time"], n["duration"]
        else:
            start, duration = n["start"], n["length"]
        velocity = float(n["velocity"])
        if provider == "fl":
            if not 0 <= velocity <= 1:
                raise ValueError("Expected FL velocity 0..1")
            velocity *= 127
        if velocity > 0:
            out.append([key, start, duration, max(1, round(velocity))])
    if not out:
        raise ValueError(f"No playable notes from {provider}")
    return out


async def pull(items):
    if not 1 <= len(items) <= 16:
        raise ValueError("Request 1 to 16 tracks")
    requests = [Request.model_validate(i) for i in items]
    if len({r.name for r in requests}) != len(requests):
        raise ValueError("Use unique track names")
    tracks = {}
    for provider in dict.fromkeys(r.module for r in requests):
        group = [r for r in requests if r.module == provider]
        if any(r.selection and (provider != "ableton-plus" or r.args) for r in group):
            raise ValueError("Selection requires ableton-plus and uses the current Detail clip")
        calls = [
            {"tool": "get_view" if r.selection else READERS[provider], "args": r.args}
            for r in group
        ]
        rows = await modules.batch(provider, calls, raw_notes=True)
        if any(row["error"] for row in rows):
            raise ValueError(f"{provider} note read failed")
        for r, row in zip(group, rows, strict=True):
            data = row["result"]
            if r.selection:
                data = ableton.focused_notes(data)
            tracks[r.name] = notes(provider, data)
    bars = math.ceil(max(n[1] + n[2] for ns in tracks.values() for n in ns) / 4)
    return {
        "sections": {"Import": bars},
        "tracks": {
            r.name: {"parts": {"Import": {"beats": bars * 4, "notes": tracks[r.name]}}}
            for r in requests
        },
    }
