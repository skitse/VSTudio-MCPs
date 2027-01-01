"""Joint mix experiments. Evaluate just the proposed settings, then listen by time and stem."""

import asyncio
import json
import math
import secrets
import time
from graphlib import CycleError, TopologicalSorter
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated, Literal

import anyio
import numpy as np
import soundfile as sf
from pydantic import Field, model_validator

from . import audio, handoff, host, modules
from .config import RATE, RUN, SLOT, run_dir, settings, workspace
from .plan import Model, Stage, note_events
from .session import process

Key = Annotated[str, Field(min_length=1, max_length=72)]
Letter = Annotated[str, Field(pattern="^" + SLOT + "$")]


class Task(Model):
    module: str
    report: bool = False
    calls: list[dict] = Field(min_length=1, max_length=128)
    chars: int = Field(800, ge=200, le=120000)


class Point(Model):
    start: float = Field(ge=0)
    end: float = Field(gt=0)
    cue: str = Field(min_length=1, max_length=240)
    tracks: list[Key] = Field(default_factory=list, max_length=128)

    @model_validator(mode="after")
    def duration(self):
        if self.end - self.start < 0.05:
            raise ValueError("Observation windows must last at least 50 ms")
        return self


class Stem(Model):
    source: str
    chain: list[Stage] = Field(default_factory=list, max_length=32)
    db: float = Field(0, ge=-100, le=18)
    pan: float = Field(0, ge=-1, le=1)
    mute: bool = False
    notes: list[tuple[int, float, float, int]] | None = Field(None, min_length=1, max_length=32768)
    offset: float | None = Field(None, ge=0, le=86400)

    def print_key(self):
        # Fader, pan and mute are applied after the common audio print.
        return self.model_dump_json(exclude={"db", "pan", "mute"})

    @model_validator(mode="after")
    def valid(self):
        if self.source == "midi" and not self.chain:
            raise ValueError("MIDI needs an instrument as its first plugin")
        if self.source != "midi" and self.notes:
            raise ValueError("Specify source=midi to schedule notes")
        if any(s.sweep for s in self.chain):
            raise ValueError("Use explicit mixes for linked changes, or play for a parameter grid")
        return self

    def change(self, patch):
        data = self.model_dump()
        knobs = patch.get("knobs", {})
        if not isinstance(knobs, dict):
            raise ValueError("knobs maps zero-based stage indices to parameter values")
        data.update({k: v for k, v in patch.items() if k != "knobs"})
        if not isinstance(data["chain"], list):
            raise ValueError("Use an array of plugin stages")
        for key, params in knobs.items():
            i = int(key)
            if not 0 <= i < len(data["chain"]) or not isinstance(params, dict):
                raise ValueError("Check knob stage index and supply a parameter object")
            stage = Stage.model_validate(data["chain"][i])
            data["chain"][i] = {**stage.model_dump(), "params": stage.params | params}
        return Stem.model_validate(data)


class Batch(Model):
    preflight: bool = False
    jobs: dict[Key, Task] = Field(default_factory=dict, max_length=128)
    revision: str | None = Field(None, pattern="^" + RUN + "$")
    first: int | None = Field(None, ge=1, le=1024)
    bars: int | None = Field(None, ge=1, le=1024)
    tracks: dict[Key, Stem] = Field(default_factory=dict, max_length=256)
    mixes: dict[Key, dict[Key, dict]] = Field(default_factory=dict, max_length=128)
    points: list[Point] = Field(default_factory=list, max_length=128)
    seconds: float = Field(4, ge=0.5, le=180)
    offset: float = Field(0, ge=0, le=86400)
    bpm: float = Field(140, ge=40, le=300)
    fresh: bool = False
    blind: bool = True
    recall: str | None = Field(None, pattern="^" + RUN + "$")
    slots: list[Letter] | None = Field(None, min_length=1, max_length=128)
    listen: Literal["mix", "points", "solo"] = "mix"
    inline: bool = True
    match: bool = True

    @property
    def frames(self):
        return round(self.seconds * RATE)

    @model_validator(mode="after")
    def validate_request(self):
        if self.first is not None or self.bars is not None:
            if not self.revision or self.first is None or self.bars is None:
                raise ValueError("Use first and bars together with an arrangement revision")
            if {"offset", "seconds"} & self.model_fields_set:
                raise ValueError("Choose either song bars or print-relative seconds and offset")
        if any(":" in name for name in self.jobs):
            raise ValueError("Use job names without colons")
        if self.recall:
            if self.jobs or self.tracks or self.mixes or self.revision:
                raise ValueError("Recall uses already printed audio only")
        elif self.slots:
            raise ValueError("slots selects letters in a recalled batch")
        elif not (self.jobs or self.tracks or self.revision):
            raise ValueError("Give tracks, a revision, module jobs, or a recall ID")
        if self.listen != "mix" and not self.points and not self.recall:
            raise ValueError("Give points for excerpts or solo listening")
        if self.listen == "solo" and any(not p.tracks for p in self.points):
            raise ValueError("Solo points require track names")
        if (
            not self.recall
            and not self.tracks
            and not self.revision
            and (self.points or self.mixes)
        ):
            raise ValueError("Select at least one track for audio comparison")
        return self


def song_window(plan):
    """Translate absolute bar numbers into the revision's local sample clock."""
    if not plan.revision:
        return plan
    manifest = json.loads((run_dir(plan.revision) / "manifest.json").read_text())
    if manifest.get("mode") == "score":
        raise ValueError("Score-only revision has no stems. Render a window first.")
    bpm = manifest["bpm"]
    changes = {} if "bpm" in plan.model_fields_set else {"bpm": bpm}
    if plan.first is not None:
        num, den = manifest.get("meter", [4, 4])
        bar = num * 4 / den * 60 / bpm
        start = round((plan.first - 1) * bar * RATE)
        end = round((plan.first - 1 + plan.bars) * bar * RATE)
        offset = start - manifest.get("start_frame", 0)
        seconds = (end - start) / RATE
        frames = manifest.get("frames", round(sum(manifest["sections"].values()) * bar * RATE))
        if offset < 0 or offset + end - start > frames:
            raise ValueError("Requested bars outside this print. Render them with arrange first.")
        if not 0.5 <= seconds <= 180:
            raise ValueError("Choose a bar range lasting 0.5..180 seconds")
        changes.update(offset=offset / RATE, seconds=seconds)
    return plan.model_copy(update=changes)


def stage_plan(plan):
    tracks = dict(plan.tracks)
    if plan.revision:
        folder = run_dir(plan.revision)
        manifest = json.loads((folder / "manifest.json").read_text())
        if manifest.get("mode") == "score":
            raise ValueError("Score-only revision has no stems. Render a window first.")
        for name, entry in manifest["tracks"].items():
            tracks.setdefault(name, Stem(source=str(folder / entry["stem"])))
    if not tracks:
        return {}
    patches = plan.mixes or {"Original": {}}
    budget = float(settings().get("batch_track_seconds", 1200))
    if not math.isfinite(budget) or not 0 < budget <= 7200:
        raise ValueError("Set batch_track_seconds within 0..7200")
    unique = set()
    keys = {name: t.print_key() for name, t in tracks.items()}
    variants = {}
    for label, changes in patches.items():
        if unknown := changes.keys() - tracks.keys():
            raise ValueError(f"Unknown track in mix {label}: {sorted(unknown)}")
        mix = {n: t.change(changes[n]) if n in changes else t for n, t in tracks.items()}
        for name, t in mix.items():
            if not t.mute:
                unique.add(t.print_key() if name in changes else keys[name])
            if t.source.startswith("$"):
                job, sep, idx = t.source[1:].partition(":")
                if job not in plan.jobs or (sep and (not idx.isdecimal() or int(idx) < 1)):
                    raise ValueError(f"Unknown module job or output: {t.source}")
            if t.source == "midi":
                note_events(t.notes, plan.bpm, plan.seconds)
        variants[label] = mix
        cost = (len(unique) + len(patches)) * plan.seconds
        if cost > budget:
            raise ValueError(
                f"{cost:g} print-seconds requested, budget {budget:g}. Shorten the window or adjust batch_track_seconds (up to 7200)."
            )
    validate_points(plan.points, tracks, plan.seconds)
    return variants


def validate_points(points, names, seconds):
    for point in points:
        if (
            point.end > seconds
            or set(point.tracks) - set(names)
            or len(set(point.tracks)) != len(point.tracks)
        ):
            raise ValueError(
                f"Check time range (0..{seconds:g}s) and track names for {point.cue!r}"
            )


async def fanout(jobs):
    """Validate all jobs before launching. Only runnable jobs consume concurrency slots."""
    config = settings()
    prepared = {}
    counts = {key: len(job.calls) for key, job in jobs.items()}
    last_owner = {}
    graph = TopologicalSorter()
    for key, job in jobs.items():
        args = modules.prepare(job.module, job.calls, chars=job.chars)
        name, cfg, calls, _ = args
        resource = modules.resource(name, cfg)
        needs = handoff.dependencies(calls, counts)
        previous = last_owner.get(resource)
        waiting = needs | ({previous} if previous else set())
        graph.add(key, *sorted(waiting))
        prepared[key] = (args, needs, waiting)
        last_owner[resource] = key
    try:
        order = list(graph.static_order())
    except CycleError as error:
        raise ValueError(
            f"Cyclic job dependencies or conflicting resource order: {error.args[1]}"
        ) from error
    slots = asyncio.Semaphore(max(1, min(32, int(config.get("provider_slots", 3)))))
    pending = {}

    async def run(key, args, needs, waiting):
        prior = {}
        for dependency in sorted(waiting):
            result = await pending[dependency]
            if isinstance(result, dict) or any(row["error"] for row in result):
                return {"error": f"Skipped after failed job {dependency}"}
            if dependency in needs:
                prior[dependency] = result
        async with slots:
            try:
                return await modules.execute(
                    *args, chars=jobs[key].chars, **({"prior": prior} if prior else {})
                )
            except Exception as exc:
                return {"error": f"{type(exc).__name__}: {str(exc)[:350]}"}

    async with asyncio.TaskGroup() as group:
        for key in order:
            pending[key] = group.create_task(run(key, *prepared[key]))
    return {key: pending[key].result() for key in jobs}


def resolve_source(stem, results):
    if not stem.source.startswith("$"):
        return stem
    job, _, idx = stem.source[1:].partition(":")
    files = [path for r in results[job] for path in r["sources"]]
    if not idx and len(files) != 1:
        raise ValueError(f"Job {job} returned {len(files)} WAVs. Choose $job:1 etc.")
    n = int(idx or 1)
    if not 1 <= n <= len(files):
        raise ValueError(f"Unknown WAV {stem.source}")
    return stem.model_copy(update={"source": files[n - 1]})


def letter(n):
    return (chr(64 + n // 26) if n >= 26 else "") + chr(65 + n % 26)


def mixdown(plan, variants, results, root):
    """Render each unique prefix once. Mix stems without normalizing them independently."""
    stems = []
    indices = {}
    for mix in variants.values():
        for stem in mix.values():
            key = stem.print_key()
            if not stem.mute and key not in indices:
                indices[key] = len(stems)
                stems.append(resolve_source(stem, results))
    if not stems:
        raise ValueError("All tracks are muted")
    states, errors, stats = process(stems, plan, host.engine(), plan.fresh)
    if errors:
        raise ValueError(f"Mix requires all unmuted stems: {list(errors.values())[:3]}")
    order = list(variants)
    if plan.blind:
        secrets.SystemRandom().shuffle(order)
    details = {}
    paths = {}
    for i, label in enumerate(order):
        code = letter(i)
        mix = np.zeros((2, plan.frames), dtype=np.float32)
        pointers = {}
        readback = {}
        for name, stem in variants[label].items():
            if stem.mute:
                continue
            n = indices[stem.print_key()]
            _, x, values = states[n]
            if not np.isfinite(x).all():
                raise ValueError("Invalid audio samples")
            if not np.any(x) and stem.chain:
                raise ValueError(
                    f"Silent plugin output on {name}. Check the instrument and active window."
                )
            if n not in paths:
                paths[n] = f"print-{n + 1}.wav"
                sf.write(root / paths[n], x.T, RATE, subtype="FLOAT")
            gains = 10 ** (stem.db / 20) * np.array(
                [min(1, 1 - stem.pan), min(1, 1 + stem.pan)], dtype=np.float32
            )
            mix += x * gains[:, None]
            pointers[name] = dict(file=paths[n], gains=gains.tolist())
            if values:
                readback[name] = values
        _, metrics, _ = audio.describe(mix)
        sf.write(root / f"{code}.wav", mix.T, RATE, subtype="FLOAT")
        details[code] = dict(
            name=label,
            metrics=metrics,
            readback=readback,
            stems=pointers,
            changes=plan.mixes.get(label, {}),
        )
    stats.update(
        printed_stems=len(stems), mixes=len(details), tracks=len(next(iter(variants.values())))
    )
    return dict(
        slots=details,
        indices={letter(i): i for i in range(len(order))},
        stats=stats,
        points=[p.model_dump() for p in plan.points],
        seconds=plan.seconds,
        offset=plan.offset,
        tracks=list(next(iter(variants.values()))),
        sources={n: s.model_dump(exclude_defaults=True) for n, s in plan.tracks.items()},
        jobs={
            name: dict(module=task.module, tools=[c["tool"] for c in task.calls])
            for name, task in plan.jobs.items()
        },
        revision=plan.revision,
        first=plan.first,
        bars=plan.bars,
        bpm=plan.bpm,
    )


def excerpt(folder, pointers, point):
    start, end = round(point.start * RATE), round(point.end * RATE)
    y = np.zeros((2, end - start), dtype=np.float32)
    for name in point.tracks:
        if name in pointers:
            item = pointers[name]
            with sf.SoundFile(folder / item["file"]) as f:
                f.seek(start)
                y += (
                    f.read(end - start, dtype="float32").T
                    * np.asarray(item["gains"], dtype=np.float32)[:, None]
                )
    return y


def audition(folder, data, plan, key):
    """Address stored prints by letter. No plugin calls on recall."""
    slots = plan.slots or list(data["slots"])
    if set(slots) - data["slots"].keys():
        raise ValueError("Unknown mix letter")
    seconds = data["seconds"]
    points = plan.points or [Point.model_validate(p) for p in data["points"]]
    if plan.listen != "mix" and not points:
        raise ValueError("Supply observation points")
    if plan.listen == "solo" and any(not p.tracks for p in points):
        raise ValueError("Solo needs track names")
    validate_points(points, data["tracks"], seconds)
    total = len(slots) * (seconds if plan.listen == "mix" else sum(p.end - p.start for p in points))
    limit = float(settings().get("inline_seconds", 36))
    if not 0.5 <= limit <= 180:
        raise ValueError("Set inline_seconds within 0.5..180")
    result = dict(
        run=key,
        seconds=seconds,
        offset=data["offset"],
        letters=slots,
        points=[p.model_dump() for p in points],
        stats=data["stats"] if not plan.recall else {"plugin_calls": 0, "recalled": True},
    )
    if data.get("first"):
        result["song_bars"] = [data["first"], data["first"] + data["bars"] - 1]
    if not plan.blind:
        result["slots"] = {s: data["slots"][s] for s in slots}
    result["folder"] = str(run_dir(key))
    count = len(slots) * (1 if plan.listen == "mix" else len(points))
    if total + 0.25 * (count - 1) > limit:
        result["audio_seconds"] = round(total + 0.25 * (count - 1), 2)
        result["hint"] = (
            f"Full mixes are saved. Recall letters or points below {limit}s, or adjust inline_seconds."
        )
        return result, None
    items = []
    for code in slots:
        if plan.listen != "solo":
            y = sf.read(folder / f"{code}.wav", dtype="float32")[0].T
            if plan.match:
                y = audio.match(y)[0]
        if plan.listen == "mix":
            items.append((code, y))
        else:
            for i, p in enumerate(points):
                if plan.listen == "solo":
                    x = excerpt(folder, data["slots"][code]["stems"], p)
                    if plan.match and np.max(np.abs(x)) > 1e-5:
                        x = audio.match(np.pad(x, ((0, 0), (0, max(0, RATE // 2 - x.shape[1])))))[
                            0
                        ][:, : x.shape[1]]
                else:
                    x = y[:, round(p.start * RATE) : round(p.end * RATE)]
                items.append((f"{code}/{i + 1}", x))
    times, master, preview = audio.reel(items)
    file = f"listen-{secrets.token_hex(5)}.wav" if plan.recall else "listen.wav"
    (folder / file).write_bytes(master)
    result.update(timeline=times, wav=str(run_dir(key) / file))
    return result, preview if plan.inline else None


def print_mixes(plan, variants, results):
    if plan.recall:
        root = run_dir(plan.recall)
        data = json.loads((root / "run.json").read_text())
        if "tracks" not in data:
            raise ValueError("Recall requires a batch mix ID")
        return audition(root, data, plan, plan.recall)
    key = secrets.token_hex(8)
    with TemporaryDirectory(dir=workspace()) as tmp:
        folder = Path(tmp)
        data = mixdown(plan, variants, results, folder)
        (folder / "run.json").write_text(json.dumps(data, indent=2, allow_nan=False))
        summary, wav = audition(folder, data, plan, key)
        folder.rename(run_dir(key))
    return summary, wav


async def run(plan: Batch):
    t = time.monotonic()
    plan = song_window(plan)
    variants = {} if plan.recall else stage_plan(plan)
    if plan.preflight:
        from .controls import preflight

        if not variants:
            raise ValueError("Preflight requires tracks or a printed revision")
        report = await anyio.to_thread.run_sync(preflight, variants)
        report["skipped_jobs"] = list(plan.jobs)
        return report, None
    results = await fanout(plan.jobs)
    failed = any(
        isinstance(rows, dict) or any(r["error"] for r in rows) for rows in results.values()
    )
    if failed or (not variants and not plan.recall):
        return dict(jobs=results, failed=failed, elapsed=round(time.monotonic() - t, 3)), None
    summary, wav = await anyio.to_thread.run_sync(print_mixes, plan, variants, results)
    summary["elapsed"] = round(time.monotonic() - t, 3)
    if results:
        summary["completed_jobs"] = list(results)
        if selected := {key: rows for key, rows in results.items() if plan.jobs[key].report}:
            summary["reports"] = selected
    return summary, wav
