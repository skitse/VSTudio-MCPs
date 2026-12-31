"""Style skills: optional musical advice plus data-only, composable note material."""

import re
from copy import deepcopy
from functools import lru_cache
from pathlib import Path
from typing import Annotated, Literal

from pydantic import Field, model_validator

from .config import settings
from .plan import Model
from .voices import Voice

ROOT = Path(__file__).with_name("skills")
Id = Annotated[str, Field(pattern=r"^[a-z0-9][a-z0-9-]{0,48}$")]


class Lane(Model):
    voice: Voice
    group: str
    db: float = Field(ge=-60, le=0)
    pan: float = Field(0, ge=-1, le=1)
    beats: float = Field(ge=1, le=512)
    notes: list[tuple[int, float, float, int]] = Field(min_length=1, max_length=4096)

    @model_validator(mode="after")
    def check(self):
        if any(
            not (
                0 <= k <= 127 and 0 <= t < self.beats and 0.005 <= d <= self.beats and 1 <= v <= 127
            )
            for k, t, d, v in self.notes
        ):
            raise ValueError("Use valid MIDI note tuples within this phrase")
        return self


class SourceNote(Model):
    url: str = Field(pattern=r"^https?://")
    start: float = Field(ge=0)
    end: float = Field(ge=0)
    claim: str
    kind: Literal["observed", "interpretation", "reproduced"]

    @model_validator(mode="after")
    def end_after_start(self):
        if self.end <= self.start:
            raise ValueError("End time must be after start time")
        return self


class Style(Model):
    version: Literal[1]
    id: Id
    title: str
    tags: list[str] = Field(default_factory=list, max_length=20)
    sources: list[SourceNote] = Field(default_factory=list, max_length=64)
    tempo: float = Field(ge=40, le=300)
    key: str
    listen_for: str = Field(max_length=300)
    roles: dict[Id, Lane] = Field(min_length=1, max_length=64)


class Layer(Model):
    style: Id
    roles: list[Id] | None = Field(None, min_length=1)
    sections: list[str] | None = Field(None, min_length=1)
    targets: dict[Id, str] = Field(default_factory=dict)
    prefix: str = ""
    replace: bool = False
    merge: bool = False
    transpose: int = Field(0, ge=-48, le=48)
    velocity: float = Field(1, gt=0, le=3)
    rate: float = Field(1, ge=0.25, le=4)
    shift: float = Field(0, ge=-256, le=256)
    swing: float = Field(0, ge=-0.12, le=0.12)


def directories():
    result = {}
    for path in [ROOT, *(Path(p).expanduser() for p in settings().get("style_dirs", []))]:
        for folder in sorted(path.glob("vstudio-*")):
            if not folder.is_dir() or folder.is_symlink():
                continue
            slug = folder.name.removeprefix("vstudio-")
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,48}", slug):
                raise ValueError(f"Invalid skill name: {folder.name}")
            if slug in result:
                raise ValueError(f"Duplicate style {slug}")
            result[slug] = folder
    return result


@lru_cache(maxsize=128)
def _load(path, mtime):
    return Style.model_validate_json(path.read_bytes())


def load(folder):
    path = folder / "assets" / "pattern.json"
    if not path.resolve().is_relative_to(folder.resolve()) or path.stat().st_size > 1_000_000:
        raise ValueError("Use a small local pattern.json")
    style = _load(path, path.stat().st_mtime_ns)
    if folder.name != "vstudio-" + style.id:
        raise ValueError(f"Style ID differs from folder: {folder.name}")
    return style


def describe(name="*", query="", start=0, limit=12):
    folders = directories()
    if name not in ("*", ""):
        if name not in folders:
            raise ValueError("Use style=* to see style IDs")
        folder = folders[name]
        style = load(folder)
        path = folder / "SKILL.md"
        if not path.resolve().is_relative_to(folder.resolve()) or path.stat().st_size > 24000:
            raise ValueError("Keep SKILL.md local and under 24 kB")
        return {
            **style.model_dump(exclude={"roles"}),
            "roles": list(style.roles),
            "guide": path.read_text(encoding="utf-8"),
        }
    rows = []
    for key, folder in folders.items():
        style = load(folder)
        if query.casefold() in " ".join([key, style.title, *style.tags, *style.roles]).casefold():
            rows.append([key, style.title, style.tempo, list(style.roles)])
    return dict(
        total=len(rows),
        columns=["id", "title", "example_bpm", "roles"],
        items=rows[start : None if limit is None else start + limit],
    )


def material(lane, layer):
    beats = lane.beats / layer.rate
    notes = []
    for k, t, d, v in lane.notes:
        if lane.voice != "kit":
            k += layer.transpose
        if not 0 <= k <= 127:
            raise ValueError("Style transposition exceeds MIDI range")
        # Move only on-grid odd sixteenths. Preserve hand-placed pickup timings.
        step = round(t * 4)
        if step % 2 and abs(t * 4 - step) < 1e-6:
            t += layer.swing
        t = round((t / layer.rate + layer.shift) % beats, 7)
        notes.append(
            [
                k,
                0 if t == beats else t,
                round(d / layer.rate, 7),
                max(1, min(127, round(v * layer.velocity))),
            ]
        )
    return dict(beats=beats, notes=sorted(notes, key=lambda n: n[1]))


def compose(base, layers, sections):
    """New lanes get defaults. Existing destinations retain instruments, mix and other parts."""
    song = deepcopy(base)
    song["sections"] = sections
    tracks = song.setdefault("tracks", {})
    libraries = directories()
    history = []
    written = set()
    for item in layers:
        layer = Layer.model_validate(item)
        if layer.merge and layer.replace:
            raise ValueError("Choose either merge or replace for a layer")
        if layer.style not in libraries:
            raise ValueError(f"Unknown style {layer.style}")
        style = load(libraries[layer.style])
        song.setdefault("bpm", style.tempo)
        selected = layer.sections or list(sections)
        roles = layer.roles or list(style.roles)
        if set(selected) - sections.keys():
            raise ValueError(f"Use sections in {list(sections)}")
        if set(roles) - style.roles.keys() or layer.targets.keys() - set(roles):
            raise ValueError(f"Choose roles from {list(style.roles)}")
        for role in roles:
            lane = style.roles[role]
            name = layer.targets.get(role, layer.prefix + role)
            tr = tracks.setdefault(
                name, dict(parts={}, voice=lane.voice, db=lane.db, pan=lane.pan, group=lane.group)
            )
            part = material(lane, layer)
            for section in selected:
                existing = tr["parts"].get(section)
                if existing is not None and layer.merge:
                    if existing["beats"] != part["beats"]:
                        raise ValueError(
                            "Merge needs the same pattern length. Use a separate track for cross-rhythms."
                        )
                    tr["parts"][section] = {
                        "beats": part["beats"],
                        "notes": sorted(existing["notes"] + part["notes"], key=lambda n: n[1]),
                    }
                    written.add((name, section))
                    continue
                if (name, section) in written:
                    raise ValueError(
                        f"Multiple roles write {name}/{section}. Use merge=true or separate targets"
                    )
                if existing is not None and not layer.replace:
                    raise ValueError(
                        f"{name}/{section} already contains notes. Give a prefix, target or replace=true."
                    )
                tr["parts"][section] = part
                written.add((name, section))
        history.append(layer.model_dump(exclude_defaults=True))
    return song, history
