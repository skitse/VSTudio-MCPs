"""Versioned arrangements in beats. Render tracks on the same sample clock."""

import io
import json
import math
import secrets
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Literal

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont
from pydantic import Field, model_validator

from . import audio, host
from .config import RATE, run_dir, workspace
from .exchange import project_path, read_music, write_score
from .plan import Model, Stage

Note = tuple[int, float, float, int]


class Part(Model):
    beats: float = Field(gt=0, le=512)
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


class Track(Model):
    parts: dict[str, Part] = Field(max_length=32)
    voice: Literal["keys", "bass", "kit", "pluck", "plugin"] = "keys"
    chain: list[Stage] = Field(default_factory=list, max_length=6)
    db: float = Field(-9, ge=-60, le=6)
    pan: float = Field(0, ge=-1, le=1)
    mute: bool = False
    transpose: int = Field(0, ge=-48, le=48)


class Song(Model):
    bpm: float = Field(140, ge=40, le=300)
    sections: dict[str, int] = Field(min_length=1, max_length=32)
    tracks: dict[str, Track] = Field(min_length=1, max_length=16)

    @model_validator(mode="after")
    def check(self):
        if any(n < 1 for n in self.sections.values()) or sum(self.sections.values()) > 128:
            raise ValueError("Use 1..128 bars total")
        if self.seconds > 180 or self.seconds * len(self.tracks) > 720:
            raise ValueError("Use <=180 seconds and <=720 track-seconds per sketch")
        for name in [*self.sections, *self.tracks]:
            if not name.strip() or len(name) > 70 or not name.isprintable():
                raise ValueError("Use printable track and section names (1..70 characters)")
        for track in self.tracks.values():
            if track.parts.keys() - self.sections.keys():
                raise ValueError("Part refers to a missing section")
            if track.voice == "plugin" and not track.chain:
                raise ValueError("Select a plugin instrument")
            if any(stage.sweep for stage in track.chain):
                raise ValueError("Use play for sweeps, fixed params in arrangements")
        return self

    @property
    def seconds(self):
        return sum(self.sections.values()) * 240 / self.bpm

    def offsets(self):
        beat = 0
        for label, bars in self.sections.items():
            yield label, beat
            beat += bars * 4

    def expand(self, track):
        rows = []
        for label, base in self.offsets():
            if label not in track.parts or track.mute:
                continue
            part = track.parts[label]
            end = self.sections[label] * 4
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
    bars = math.ceil(end / 4)
    return dict(
        bpm=bpm or 120,
        sections={"Import": bars},
        tracks={
            label: dict(
                voice="kit" if label.endswith(" ch10") else "keys",
                parts={"Import": dict(beats=bars * 4, notes=notes)},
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


def synth(voice, events, frames, bpm):
    y = np.zeros(frames, dtype=np.float32)
    rng = np.random.default_rng(141)
    for key, at, d, velocity in events:
        start = round(at * 60 / bpm * RATE)
        hold = min(d * 60 / bpm, 0.34 if voice == "kit" else frames / RATE)
        x = np.arange(min(frames - start, round((hold + 0.12) * RATE))) / RATE
        phase = 2 * np.pi * 440 * 2 ** ((key - 69) / 12) * x
        if voice == "kit":
            if key in (35, 36):
                sound = np.sin(2 * np.pi * (50 * x + 3 * (1 - np.exp(-57 * x)))) * np.exp(-14 * x)
            elif key in (38, 39, 40):
                sound = (
                    rng.normal(size=len(x)) * 0.4 + 0.3 * np.sin(2 * np.pi * 188 * x)
                ) * np.exp(-18 * x)
            else:
                sound = np.diff(rng.normal(size=len(x)), prepend=0) * 0.24 * np.exp(-55 * x)
        elif voice == "bass":
            sound = 0.85 * np.tanh(1.5 * np.sin(phase) + 0.42 * np.sin(2 * phase))
        elif voice == "pluck":
            sound = np.sin(phase + 1.45 * np.sin(phase * 2) * np.exp(-22 * x)) * np.exp(-6 * x)
        else:
            sound = (
                0.68 * np.sin(phase) + 0.21 * np.sin(phase * 2) + 0.08 * np.sin(phase * 3)
            ) * np.exp(-1.4 * x)
        y[start : start + len(x)] += (
            sound
            * (velocity / 127)
            * (1 - np.exp(-900 * x))
            * np.exp(-42 * np.maximum(x - hold, 0))
        )
    return np.stack([y, y])


def reuse(song, base, revision):
    if (
        not revision
        or list(base["sections"].items()) != list(song.sections.items())
        or base["bpm"] != song.bpm
    ):
        return {}
    root = run_dir(revision)
    manifest = json.loads((root / "manifest.json").read_text())
    if manifest.get("fixed_trim") != 0.5:
        return {}
    saved = {}
    for i, (name, t) in enumerate(base["tracks"].items(), 1):
        if name in song.tracks and Track.model_validate(t) == song.tracks[name]:
            file = root / f"stem-{i:02d}.wav"
            if file.is_file():
                with sf.SoundFile(file) as f:
                    if (
                        f.samplerate == RATE
                        and f.channels == 2
                        and len(f) == round(song.seconds * RATE)
                    ):
                        saved[name] = f.read(dtype="float32").T
    return saved


def perform(song, score, engine, saved):
    frames = round(song.seconds * RATE)
    stems = {}
    events = {}
    for name, notes, voice, _ in score:
        if name in saved:
            stems[name] = saved[name]
        elif voice == "plugin" and notes:
            events[name] = sorted(
                [
                    ([cmd, k, vel], min((t + off) * 60 / song.bpm, (frames - 1) / RATE))
                    for k, t, d, v in notes
                    for cmd, vel, off in ((144, v, 0), (128, 0, d))
                ],
                key=lambda pair: (pair[1], pair[0][0]),
            )
            stems[name] = None
        else:
            stems[name] = synth(voice, notes, frames, song.bpm)
    for depth in range(max(len(t.chain) for t in song.tracks.values())):
        jobs = {}
        for name, notes, _, _ in score:
            track = song.tracks[name]
            if name in saved or not notes or depth >= len(track.chain):
                continue
            stage = track.chain[depth]
            jobs[name] = dict(
                path=host.resolve(stage.plugin),
                member=stage.member,
                params=stage.params,
                input=stems[name],
                events=events.get(name),
                frames=frames,
            )
        if jobs:
            out, fail, _ = engine.render(jobs, fresh=True, store=False)
            if fail:
                raise ValueError(f"Track render failed: {fail}")
            for name, (x, _) in out.items():
                if abs(x).max() < 1e-7:
                    raise ValueError(f"Silent instrument or effect on {name}")
                stems[name] = x
    mix = np.zeros((2, frames), dtype=np.float32)
    for name, x in stems.items():
        if name in saved:
            mix += x
            continue
        tr = song.tracks[name]
        x *= np.array([[min(1, 1 - tr.pan)], [min(1, 1 + tr.pan)]], dtype=np.float32) * 10 ** (
            tr.db / 20
        )
        x *= 0.5
        mix += x
    return mix, stems


def timeline(song, score, stems, first, last):

    w, h = 1120, 104 + len(score) * 104
    image = Image.new("RGB", (w, h), "#10171f")
    draw = ImageDraw.Draw(image)

    def label(x, y, text, color="#e2e9f0", size=15):
        try:
            font = ImageFont.truetype("DejaVuSans.ttf", size)
        except OSError:
            font = ImageFont.load_default(size)
        draw.text((x, y), text, fill=color, font=font)

    label(20, 13, f"VSTudio  /  {song.bpm:g} BPM    4/4    |    bars {first} - {last}", size=20)
    bars = sum(song.sections.values())

    def pos(beat):
        return 160 + int(940 * beat / (4 * bars))

    for i, (name, notes, voice, _) in enumerate(score):
        y = 90 + i * 104
        color = ["#5de5bd", "#ffb568", "#ab9bff", "#7ccaff"][i % 4]
        label(18, y + 14, f"{i + 1}  {name[:14]}", color)
        label(18, y + 42, voice, "#a6b5c0")
        draw.rectangle((160, y, 1100, y + 94), fill="#182432")
        for b in range(bars):
            draw.line((pos(b * 4), y, pos(b * 4), y + 94), fill="#32404e")
        bottom = min((a[0] for a in notes), default=36)
        span = max(12, max((a[0] for a in notes), default=64) - bottom)
        for k, t, d, _ in notes:
            yy = y + 54 - int((k - bottom) * 46 / span)
            draw.rectangle((pos(t), yy, max(pos(t) + 1, pos(t + d) - 1), yy + 3), fill=color)
        env = abs(stems[name]).max(axis=0)
        env /= max(1e-7, float(env.max()))
        for j, chunk in enumerate(np.array_split(env, 470)):
            v = int(chunk.max() * 12)
            draw.line((160 + j * 2, y + 77 - v, 160 + j * 2, y + 77 + v), fill=color)
    for section, beat in song.offsets():
        label(pos(beat), 51, f"{int(beat // 4) + 1} {section[:14]}", "#d2dde7", 13)
    draw.rectangle((pos((first - 1) * 4), 78, pos(last * 4), h - 10), outline="#f7e560", width=2)
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()


class Punch(Model):
    track: str
    first: int = Field(ge=1)
    bars: int = Field(ge=1, le=128)
    notes: list[Note] = Field(max_length=4096)


def punch(song, edit):
    if edit.track not in song.tracks or edit.first - 1 + edit.bars > sum(song.sections.values()):
        raise ValueError("Punch outside arrangement or unknown track")
    track = song.tracks[edit.track]
    begin = (edit.first - 1) * 4
    end = begin + edit.bars * 4
    part = Part(beats=edit.bars * 4, notes=edit.notes)
    expanded = song.expand(track.model_copy(update={"transpose": 0, "mute": False}))
    for section, base in song.offsets():
        duration = song.sections[section] * 4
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


def arrange(
    revision=None,
    changes=None,
    project=None,
    number=None,
    first=1,
    bars=4,
    inline=True,
    punches=None,
):
    if revision and project:
        raise ValueError("Choose revision or project")
    info = {}
    if revision:
        base = json.loads((run_dir(revision) / "song.json").read_text())
    elif project:
        base, info = imported(project_path(project), number)
    elif changes and {"sections", "tracks"} <= changes.keys():
        base = {}
    else:
        base = starter()
    song = Song.model_validate(patch(base, changes or {}))
    if punches and len(punches) > 32:
        raise ValueError("Up to 32 punch edits")
    for edit in punches or []:
        punch(song, Punch.model_validate(edit))
    total = sum(song.sections.values())
    if not 1 <= first <= total or not 1 <= bars <= 16:
        raise ValueError("Use a valid first bar and 1..16 preview bars")
    last = min(first + bars - 1, total)
    if (last - first + 1) * 240 / song.bpm > 36:
        raise ValueError("Shorten preview to <=36s")
    score = [(name, song.expand(t), t.voice, total * 4) for name, t in song.tracks.items()]
    if sum(n[2] for _, notes, _, _ in score for n in notes) > 12000:
        raise ValueError("Excessive polyphony")
    saved = reuse(song, base, revision)
    mix, stems = perform(song, score, host.engine(), saved)
    image = timeline(song, score, stems, first, last)
    window = mix[
        :, round((first - 1) * 240 * RATE / song.bpm) : round(last * 240 * RATE / song.bpm)
    ]
    from scipy.signal import resample_poly

    preview = resample_poly(window, 80, 147, axis=1)
    preview *= 0.95 / max(0.95, float(abs(preview).max()))
    key = secrets.token_hex(8)
    root = run_dir(key)
    details = dict(
        revision=key,
        parent=revision,
        fixed_trim=0.5,
        reused=list(saved),
        mix_peak=float(np.max(abs(mix))),
        bpm=song.bpm,
        sections=song.sections,
        tracks={
            k: dict(notes=len(ns), stem=f"stem-{i + 1:02d}.wav")
            for i, (k, ns, _, _) in enumerate(score)
        },
        preview_bars=[first, last],
        folder=str(root),
        import_info=info,
        score="score.mid",
        interchange="score.dawproject",
        mix="mix.wav",
        timeline="timeline.png",
    )
    with TemporaryDirectory(dir=workspace()) as tmp:
        folder = Path(tmp)
        (folder / "song.json").write_text(song.model_dump_json(indent=2))
        (folder / "manifest.json").write_text(json.dumps(details, indent=2))
        (folder / "timeline.png").write_bytes(image)
        write_score(folder, song.bpm, list(song.offsets()), score)
        for i, x in enumerate(stems.values()):
            sf.write(folder / f"stem-{i + 1:02d}.wav", x.T, RATE, subtype="FLOAT")
        sf.write(folder / "mix.wav", mix.T, RATE, subtype="FLOAT")
        folder.rename(root)
    return details, image, audio.encode(preview, 24000) if inline else None
