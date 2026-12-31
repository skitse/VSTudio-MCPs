"""Versioned arrangements in beats. Render tracks on the same sample clock."""

import json
import math
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Literal

from pydantic import Field, model_validator

from . import audio, host, production, styles
from .config import RATE, run_dir, workspace
from .exchange import project_path, read_music, write_score
from .plan import Model, Stage
from .timeline import draw_timeline
from .voices import Voice

Note = tuple[int, float, float, int]


class Part(Model):
    beats: float = Field(gt=0, le=16384)
    notes: list[Note] = Field(max_length=8192)

    @model_validator(mode="after")
    def check(self):
        if self.beats < 0.25:
            raise ValueError("Pattern must last at least a sixteenth")
        for k, t, d, v in self.notes:
            if not (0 <= k <= 127 and 0 <= t < self.beats and 0.001 <= d <= 512 and 1 <= v <= 127):
                raise ValueError(
                    "Use [pitch, start beat, length beats, velocity] within the pattern"
                )
        return self


class Duck(Model):
    source: str
    depth_db: float = Field(5, ge=0, le=60)
    release: float = Field(0.65, ge=0.01, le=16)
    pitch: int | None = Field(None, ge=0, le=127)


class Sample(Model):
    path: str
    root: int = Field(60, ge=0, le=127)
    seconds: float = Field(8, gt=0, le=60)
    offset: float = Field(0, ge=0, le=7200)
    gated: bool = False


class Strip(Model):
    gain: list[tuple[float, float]] = Field(default_factory=list, max_length=4096)
    duck: Duck | None = None
    db: float = Field(0, ge=-100, le=12)
    pan: float = Field(0, ge=-1, le=1)
    mute: bool = False

    @model_validator(mode="after")
    def validate_curve(self):
        prev = -1
        for t, db in self.gain:
            if t < 0 or t <= prev or not -120 <= db <= 24:
                raise ValueError("Use increasing gain points [beat, dB], -120..24 dB")
            prev = t
        return self


class Return(Strip):
    sends: dict[str, float] = Field(min_length=1, max_length=256)
    chain: list[Stage] = Field(min_length=1, max_length=32)


class Track(Strip):
    db: float = Field(-9, ge=-100, le=12)
    parts: dict[str, Part] = Field(max_length=256)
    group: str | None = None
    voice: Voice | Literal["plugin", "sample"] = "keys"
    chain: list[Stage] = Field(default_factory=list, max_length=32)
    sample: Sample | None = None
    transpose: int = Field(0, ge=-48, le=48)


class Song(Model):
    meter: tuple[int, int] = (4, 4)
    groups: dict[str, Strip] = Field(default_factory=dict, max_length=256)
    returns: dict[str, Return] = Field(default_factory=dict, max_length=32)
    bpm: float = Field(140, ge=40, le=300)
    sections: dict[str, int] = Field(min_length=1, max_length=256)
    tracks: dict[str, Track] = Field(min_length=1, max_length=256)

    @model_validator(mode="after")
    def check(self):
        if any(n < 1 for n in self.sections.values()) or sum(self.sections.values()) > 1024:
            raise ValueError("Use 1..1024 bars total")
        if not 1 <= self.meter[0] <= 16 or self.meter[1] not in (2, 4, 8, 16):
            raise ValueError("Use a meter such as [4,4] or [7,8]")
        if self.returns.keys() & self.tracks.keys():
            raise ValueError("Use unique return names")
        for bus in self.returns.values():
            if bus.sends.keys() - self.tracks.keys() or any(
                not -120 <= db <= 6 for db in bus.sends.values()
            ):
                raise ValueError("Send from an existing track at -120..6 dB")
            if any(stage.sweep for stage in bus.chain):
                raise ValueError("Use fixed return parameters")
        for ctrl in [*self.tracks.values(), *self.groups.values(), *self.returns.values()]:
            if ctrl.duck and ctrl.duck.source not in self.tracks:
                raise ValueError("Unknown duck key track")
        for name in [*self.sections, *self.tracks, *self.groups, *self.returns]:
            if not name.strip() or len(name) > 70 or not name.isprintable():
                raise ValueError("Use printable track and section names (1..70 characters)")
        for track in self.tracks.values():
            if bool(track.sample) != (track.voice == "sample"):
                raise ValueError("Sample voice requires sample.path")
            if track.parts.keys() - self.sections.keys():
                raise ValueError("Part refers to a missing section")
            if track.voice == "plugin" and not track.chain:
                raise ValueError("Select a plugin instrument")
            if any(stage.sweep for stage in track.chain):
                raise ValueError("Use play for sweeps, fixed params in arrangements")
        return self

    @property
    def beats_per_bar(self):
        return self.meter[0] * 4 / self.meter[1]

    @property
    def bar_seconds(self):
        return self.beats_per_bar * 60 / self.bpm

    @property
    def seconds(self):
        return sum(self.sections.values()) * self.bar_seconds

    def offsets(self):
        beat = 0
        for label, bars in self.sections.items():
            yield label, beat
            beat += bars * self.beats_per_bar

    def expand(self, track):
        rows = []
        for label, base in self.offsets():
            if label not in track.parts or track.mute:
                continue
            part = track.parts[label]
            end = self.sections[label] * self.beats_per_bar
            for i in range(math.ceil(end / part.beats)):
                for key, at, length, velocity in part.notes:
                    t = at + i * part.beats
                    if t >= end:
                        continue
                    if not 0 <= key + track.transpose <= 127:
                        raise ValueError("Transposed note is outside MIDI")
                    rows.append((key + track.transpose, t + base, min(length, end - t), velocity))
                    if len(rows) > 16384:
                        raise ValueError("Too many notes")
        return sorted(rows, key=lambda row: row[1])


def starter():
    def part(notes, beats=4):
        return dict(beats=beats, notes=notes)

    drums = part(
        [[36, i, 0.24, 114] for i in range(4)]
        + [[42, i + 0.5, 0.14, 77] for i in range(4)]
        + [[39, 1, 0.18, 86], [39, 3, 0.18, 89]]
    )
    bass = part(
        [[k, i + 0.23, 0.62, 99] for i, k in enumerate([29, 29, 32, 27, 25, 25, 27, 32])], 8
    )
    lead = part(
        audio.phrase()
        + [
            [72, 4, 0.56, 86],
            [68, 4.75, 0.2, 72],
            [65, 5, 0.47, 101],
            [63, 6, 0.3, 75],
            [67, 6.5, 0.34, 85],
            [68, 7, 0.6, 86],
        ],
        8,
    )
    return dict(
        bpm=140,
        sections={"Intro": 2, "Hook": 4, "Break": 2},
        tracks={
            "Drums": dict(voice="kit", parts={"Intro": drums, "Hook": drums}, db=-6),
            "Bass": dict(voice="bass", parts={"Hook": bass, "Break": bass}, db=-9),
            "Lead": dict(
                voice="pluck",
                parts={"Intro": lead, "Hook": lead, "Break": lead},
                db=-8,
                chain=[
                    dict(plugin="@delay", params=dict(delay_seconds=0.321, feedback=0.24, mix=0.24))
                ],
            ),
        },
    )


def imported(path, number):
    bpm, tracks, meta = read_music(path, number)
    end = max((n[1] + n[2] for notes in tracks.values() for n in notes), default=0)
    if end <= 0:
        raise ValueError("No playable notes")
    meter = meta.get("meter", [4, 4])
    beats_per_bar = meter[0] * 4 / meter[1]
    bars = math.ceil(max(end, meta.get("length_beats", 0)) / beats_per_bar)
    return dict(
        bpm=bpm or 120,
        meter=meter,
        sections={"Import": bars},
        tracks={
            label: dict(
                voice="kit" if label.endswith(" ch10") else "keys",
                parts={"Import": dict(beats=bars * beats_per_bar, notes=notes)},
            )
            for label, notes in tracks.items()
            if notes
        },
    ), meta


def patch(base, changes):
    """Edits are copy-on-write. Arrays such as notes replace, never concatenate."""
    result = base.copy()
    for key, value in changes.items():
        if value is None:
            if key not in result:
                raise ValueError(f"Nothing to remove: {key}")
            del result[key]
        elif isinstance(value, dict) and isinstance(base.get(key), dict):
            result[key] = patch(base[key], value)
        else:
            result[key] = value
    return result


class Punch(Model):
    track: str
    first: int = Field(ge=1)
    bars: int = Field(ge=1, le=1024)
    notes: list[Note] = Field(max_length=4096)


def punch(song, edit):
    if edit.track not in song.tracks or edit.first - 1 + edit.bars > sum(song.sections.values()):
        raise ValueError("Punch outside arrangement or unknown track")
    track = song.tracks[edit.track]
    begin = (edit.first - 1) * song.beats_per_bar
    end = begin + edit.bars * song.beats_per_bar
    part = Part(beats=edit.bars * song.beats_per_bar, notes=edit.notes)
    expanded = song.expand(track.model_copy(update={"transpose": 0, "mute": False}))
    for section, base in song.offsets():
        duration = song.sections[section] * song.beats_per_bar
        if base >= end or base + duration <= begin:
            continue
        keep = [
            (k, t - base, d, v)
            for k, t, d, v in expanded
            if base <= t < base + duration and not begin <= t < end
        ]
        add = [
            (k, t + begin - base, d, v)
            for k, t, d, v in part.notes
            if base <= t + begin < base + duration
        ]
        track.parts[section] = Part(beats=duration, notes=keep + add)


def track_page(revision, query="", start=0):
    """Address a large session without regenerating any notes, audio or preview."""
    folder = run_dir(revision)
    info = json.loads((folder / "manifest.json").read_text())
    tracks = info["tracks"]
    rows = [
        [name, row.get("group"), row["notes"], row.get("stem")]
        for name, row in tracks.items()
        if query.casefold() in (name + " " + (row.get("group") or "")).casefold()
    ]
    return {
        "revision": revision,
        "bpm": info["bpm"],
        "meter": info.get("meter", [4, 4]),
        "mode": info.get("mode", "full"),
        "preview_bars": info["preview_bars"],
        "total": len(rows),
        "columns": ["track", "group", "notes", "stem"],
        "rows": rows[start : start + 16],
    }


def arrange(
    revision=None,
    changes=None,
    project=None,
    number=None,
    first=1,
    bars=4,
    inline=True,
    punches=None,
    mode="auto",
    focus=None,
    layers=None,
):
    if revision and project:
        raise ValueError("Choose revision or project")
    info = {}
    if revision:
        base = json.loads((run_dir(revision) / "song.json").read_text())
    elif project:
        base, info = imported(project_path(project), number)
    elif layers or (changes and {"sections", "tracks"} <= changes.keys()):
        base = {}
    else:
        base = starter()
    applied = []
    draft = base
    if layers:
        sections = patch(base.get("sections", {}), (changes or {}).get("sections", {})) or {"A": 8}
        draft, applied = styles.compose(base, layers, sections)
        changes = {k: v for k, v in (changes or {}).items() if k != "sections"}
    song = Song.model_validate(patch(draft, changes or {}))
    if punches and len(punches) > 32:
        raise ValueError("Up to 32 punch edits")
    for edit in punches or []:
        punch(song, Punch.model_validate(edit))
    total = sum(song.sections.values())
    if not 1 <= first <= total or not 1 <= bars <= 1024:
        raise ValueError("Choose a valid first bar and positive length")
    last = min(first + bars - 1, total)
    span = production.region(song, mode, first, last)
    if (last - first + 1) * song.bar_seconds > 36 and inline and mode != "score":
        raise ValueError("Use inline=false or shorten the listening window to 36s")
    score = []
    count = 0
    for name, t in song.tracks.items():
        events = song.expand(t)
        count += len(events)
        if count > 300000:
            raise ValueError("Score exceeds 300000 MIDI notes")
        score.append((name, events, t.voice, total * song.beats_per_bar))
    if sum(n[2] for _, notes, _, _ in score for n in notes) > 100000:
        raise ValueError("Excessive polyphony")
    key = secrets.token_hex(8)
    root = run_dir(key)
    saved = production.reusable(song, base, revision, span)
    preview = None
    with TemporaryDirectory(dir=workspace()) as tmp:
        folder = Path(tmp)
        mix, peaks = production.render(folder, song, score, host.engine(), span, saved)
        window = None
        if mix is not None:
            left = round((first - 1) * song.bar_seconds * RATE) - span.start
            right = round(last * song.bar_seconds * RATE) - span.start
            window = mix[:, left:right]
            if inline:
                from scipy.signal import resample_poly

                x = resample_poly(window, 80, 147, axis=1)
                x *= 0.95 / max(0.95, float(abs(x).max()))
                preview = audio.encode(x, 24000)
        image = draw_timeline(song, score, first, last, focus, window)
        names = [*song.tracks, *song.returns]
        track_info = {
            name: dict(
                group=song.tracks[name].group if name in song.tracks else "Returns",
                notes=len(score[i][1]) if i < len(score) else None,
                peak=peaks.get(name),
                stem=f"stem-{i + 1:02d}.wav" if mix is not None else None,
            )
            for i, name in enumerate(names)
        }
        details = dict(
            revision=key,
            parent=revision,
            engine=3,
            fixed_trim=0.5,
            mode=span.mode,
            start_frame=span.start,
            frames=span.length,
            reused=list(saved),
            mix_peak=float(abs(mix).max()) if mix is not None else None,
            bpm=song.bpm,
            meter=song.meter,
            sections=song.sections,
            tracks=track_info,
            notes=count,
            preview_bars=[first, last],
            styles=list(dict.fromkeys(item["style"] for item in applied)),
            folder=str(root),
            import_info=info,
            score="score.mid",
            interchange="score.dawproject",
            mix="mix.wav" if mix is not None else None,
            timeline="timeline.png",
        )
        (folder / "song.json").write_text(song.model_dump_json(indent=2))
        (folder / "manifest.json").write_text(
            json.dumps(details | {"layers": applied}, indent=2, allow_nan=False)
        )
        (folder / "timeline.png").write_bytes(image)
        write_score(folder, song.bpm, list(song.offsets()), score, song.meter)
        folder.rename(root)
    return details, image, preview
