"""Render an arrangement on a shared sample clock, retaining only a few stems in RAM."""

import json
import shutil
from dataclasses import dataclass

import numpy as np
import soundfile as sf

from . import voices
from .config import RATE, run_dir, settings


@dataclass(frozen=True)
class Region:
    start: int
    end: int
    warmup: int
    mode: str

    @property
    def length(self):
        return self.end - self.start

    @property
    def frames(self):
        return self.length + self.warmup


def region(song, mode, first, last):
    if mode not in ("full", "window", "auto", "score"):
        raise ValueError("Use auto, full, window or score")
    cfg = settings()
    seconds = song.seconds
    count = len(song.tracks) + len(song.returns)
    if mode == "auto":
        mode = (
            "window"
            if seconds * count > float(cfg.get("auto_track_seconds", 720)) or seconds > 180
            else "full"
        )
    if mode == "score":
        return Region(0, 0, 0, mode)
    first_sample = round((first - 1) * song.bar_seconds * RATE)
    if mode == "window":
        start = first_sample
        end = round(last * song.bar_seconds * RATE)
        warm = min(start, round(song.bar_seconds * RATE))
    else:
        start, end, warm = 0, round(seconds * RATE), 0
    cost = (end - start) / RATE * (count + 1)
    limit = float(cfg.get("export_track_seconds", 12000))
    if not 0 < limit <= 72000 or cost > limit or (end - start + warm) > RATE * 600:
        raise ValueError(
            f"Print costs {cost:.1f} track-seconds. Budget {limit:g}, maximum 600s per print. Use mode=window or score."
        )
    return Region(start, end, warm, mode)


def lanes(song, score, span):
    beat = (span.start - span.warmup) * song.bpm / 60 / RATE
    end = span.end * song.bpm / 60 / RATE
    out = {}
    for name, notes, voice, _ in score:
        extra = 1 if voice != "sample" else 60
        out[name] = [
            (k, t - beat, d, v)
            for k, t, d, v in notes
            if t < end and t + d + extra * song.bpm / 60 > beat
        ]
    return out


def automation(points, span, bpm):
    if not points:
        return 1.0
    t, db = zip(*points, strict=True)
    indexes = np.asarray(t) * 60 * RATE / bpm - (span.start - span.warmup)
    return np.power(10.0, np.interp(np.arange(span.frames), indexes, db) / 20).astype(np.float32)


def duck(spec, score, span, bpm):
    if not spec:
        return 1.0
    curve = np.ones(span.frames, dtype=np.float32)
    seconds = spec.release * 60 / bpm
    width = round(seconds * RATE)
    fall = round(0.003 * RATE)
    depth = 1 - 10 ** (-spec.depth_db / 20)
    for k, t, _, _ in score[spec.source]:
        if spec.pitch is not None and spec.pitch != k:
            continue
        at = round(t * 60 * RATE / bpm) - (span.start - span.warmup)
        start, end = max(0, at - fall), min(span.frames, at + width)
        if start >= end:
            continue
        x = np.arange(start - at, end - at)
        env = np.where(x < 0, 1 + x / fall, (1 - x / max(1, width)) ** 2)
        np.minimum(curve[start:end], 1 - depth * env, out=curve[start:end])
    return curve


def finish(x, strip, song, score, span):
    x *= automation(strip.gain, span, song.bpm)
    x *= duck(strip.duck, score, span, song.bpm)
    x *= 10 ** (strip.db / 20)
    x[0] *= min(1, 1 - strip.pan)
    x[1] *= min(1, 1 + strip.pan)


def reusable(song, base, revision, span):
    if (
        not revision
        or list(base["sections"].items()) != list(song.sections.items())
        or base["bpm"] != song.bpm
        or base.get("meter", [4, 4]) != list(song.meter)
    ):
        return {}
    old = run_dir(revision)
    info = json.loads((old / "manifest.json").read_text())
    if info.get("engine") != 3 or info.get("mode") == "score":
        return {}
    skip = span.start - info["start_frame"]
    if skip < 0 or skip + span.length > info["frames"]:
        return {}
    saved = {}
    for i, (name, t) in enumerate(base["tracks"].items(), 1):
        now = song.tracks.get(name)
        if not now or now.model_dump(mode="json") != t or now.sample:
            continue
        group = song.groups.get(now.group)
        if (group.model_dump(mode="json") if group else None) != base.get("groups", {}).get(
            now.group
        ):
            continue
        if any(
            d and song.tracks[d.source].model_dump(mode="json") != base["tracks"].get(d.source)
            for d in (now.duck, group.duck if group else None)
        ):
            continue
        file = old / f"stem-{i:02d}.wav"
        if file.is_file():
            saved[name] = (file, skip)
    return saved


def render(folder, song, score, engine, span, saved):
    if span.mode == "score":
        return None, {}
    required = (len(score) + 1 + len(song.returns)) * span.length * 8
    if shutil.disk_usage(folder).free < required + 64 * 1024**2:
        raise ValueError("Not enough disk for aligned float stems. Request mode=window or score.")
    from .host import resolve

    scoped = lanes(song, score, span)
    notes = {name: events for name, events, *_ in score}
    mix = np.zeros((2, span.length), dtype=np.float32)
    widths = max(1, min(8, len(engine.hosts), int(120 / max(1, span.frames / RATE))))
    peaks = {}

    def store(name, x, index):
        if not np.isfinite(x).all():
            raise ValueError(f"Non-finite output on {name}")
        sf.write(folder / f"stem-{index:02d}.wav", x.T, RATE, subtype="FLOAT")
        mix[:] += x
        peaks[name] = float(abs(x).max())

    def effects(signals, chains, events, frames):
        for i in range(max((len(c) for c in chains.values()), default=0)):
            jobs = {}
            for name, chain in chains.items():
                if i >= len(chain):
                    continue
                stage = chain[i]
                jobs[name] = dict(
                    path=resolve(stage.plugin),
                    member=stage.member,
                    params=stage.params,
                    input=signals[name],
                    events=events.get(name, []),
                    frames=frames,
                )
            outputs, failures, _ = engine.render(jobs, fresh=True, store=False)
            if failures:
                raise ValueError(f"Track render failed: {failures}")
            for name, (x, _) in outputs.items():
                if abs(x).max() < 1e-7 and span.mode == "full":
                    raise ValueError(f"Silent instrument or effect on {name}")
                signals[name] = x

    for pos in range(0, len(score), widths):
        block = score[pos : pos + widths]
        signals, chains, events = {}, {}, {}
        for j, (name, _, voice, _) in enumerate(block, pos + 1):
            if name in saved:
                file, skip = saved[name]
                with sf.SoundFile(file) as f:
                    if f.samplerate != RATE or f.channels != 2 or len(f) < skip + span.length:
                        raise ValueError("Damaged stem")
                    f.seek(skip)
                    store(name, f.read(span.length, dtype="float32").T, j)
                continue
            track = song.tracks[name]
            group = song.groups.get(track.group)
            rows = scoped[name]
            if not rows or (group and group.mute):
                store(name, np.zeros_like(mix), j)
                continue
            if voice == "plugin":
                messages = []
                for k, t, d, v in rows:
                    start = max(0, t * 60 / song.bpm)
                    end = min((t + d) * 60 / song.bpm, (span.frames - 1) / RATE)
                    if start < end:
                        messages.extend([([144, k, v], start), ([128, k, 0], end)])
                if not messages:
                    store(name, np.zeros_like(mix), j)
                    continue
                events[name] = sorted(messages, key=lambda row: (row[1], row[0][0]))
                signals[name] = None
            else:
                signals[name] = voices.synth(track, rows, span.frames, song.bpm)
            chains[name] = track.chain
        effects(signals, chains, events, span.frames)
        for j, (name, *_) in enumerate(block, pos + 1):
            if name not in signals:
                continue
            x = signals[name]
            track = song.tracks[name]
            finish(x, track, song, notes, span)
            group = song.groups.get(track.group)
            if group:
                finish(x, group, song, notes, span)
            store(name, 0.5 * x[:, span.warmup :], j)
    locations = {key: i for i, key in enumerate(song.tracks, 1)}
    for j, (name, bus) in enumerate(song.returns.items(), len(score) + 1):
        buffer = np.zeros_like(mix)
        if not bus.mute:
            for key, db in bus.sends.items():
                x = sf.read(folder / f"stem-{locations[key]:02d}.wav", dtype="float32")[0].T
                buffer += x * (10 ** (db / 20))
            if np.any(buffer):
                signals = {name: buffer}
                effects(signals, {name: bus.chain}, {}, span.length)
                buffer = signals[name]
                finish(buffer, bus, song, notes, Region(span.start, span.end, 0, span.mode))
        store(name, buffer, j)
    if not np.isfinite(mix).all():
        raise ValueError("Invalid mix samples")
    sf.write(folder / "mix.wav", mix.T, RATE, subtype="FLOAT")
    return mix, peaks
