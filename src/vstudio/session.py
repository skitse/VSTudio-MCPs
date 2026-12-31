"""One listening decision per round. DSP failures stay out of the ballot."""

import hashlib
import json
import secrets
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import soundfile as sf

from . import audio, host
from .config import RATE, run_dir, workspace
from .plan import Session, note_events


def digest(data):
    return hashlib.sha256(data).hexdigest()


def process(takes, plan, engine, fresh):
    """Build a prefix DAG so e.g. 4 instruments × 6 effects cost 4+24 calls."""
    states = []
    inputs = {}
    errors = {}
    calls = hits = shared = 0
    paths = {}
    performances = {}
    for i, take in enumerate(takes):
        src = take.source
        try:
            if src == "midi":
                events = note_events(
                    getattr(take, "notes", None) or getattr(plan, "notes", None),
                    plan.bpm,
                    plan.seconds,
                )
                key = digest(json.dumps([events, plan.frames]).encode())
                performances[key] = events
                x = None
            else:
                offset = getattr(take, "offset", None)
                offset = offset if offset is not None else plan.offset
                if (src, offset) not in inputs:
                    x = audio.source(src, plan.frames, plan.bpm, offset)
                    inputs[(src, offset)] = (digest(x.tobytes()), x)
                key, x = inputs[(src, offset)]
            states.append([key, x, []])
        except Exception as exc:
            errors[i] = str(exc)
            states.append(None)
    for depth in range(max((len(t.chain) for t in takes), default=0)):
        jobs = {}
        routes = {}
        for i, t in enumerate(takes):
            if i in errors or len(t.chain) <= depth:
                continue
            stage = t.chain[depth]
            parent, x, _ = states[i]
            try:
                if stage.plugin not in paths:
                    paths[stage.plugin] = host.resolve(stage.plugin)
                plugin = paths[stage.plugin]
            except ValueError as exc:
                errors[i] = str(exc)
                continue
            key = digest(
                json.dumps([parent, plugin, stage.member, stage.params], sort_keys=True).encode()
            )
            routes[i] = key
            jobs[key] = dict(
                path=plugin,
                member=stage.member,
                params=stage.params,
                input=x,
                events=performances.get(parent, []),
                frames=plan.frames,
            )
        results, failed, cached = engine.render(jobs, fresh=fresh)
        calls += len(jobs) - cached
        hits += cached
        shared += len(routes) - len(jobs)
        output_keys = {k: digest(x.tobytes()) for k, (x, _) in results.items()}
        for i, k in routes.items():
            if k in failed:
                errors[i] = failed[k]
            else:
                y, values = results[k]
                states[i] = [output_keys[k], y, states[i][2] + [values]]
    return states, errors, dict(plugin_calls=calls, cache_hits=hits, prefix_reuses=shared)


def render(plan: Session, engine=None, provenance=None):
    start = time.monotonic()
    engine = engine or host.engine()
    takes = list(plan.expand())
    bed = (
        audio.match(audio.source(plan.bed, plan.frames, plan.bpm, plan.offset))[0]
        * 10 ** (plan.bed_db / 20)
        if plan.bed
        else None
    )
    ref = (
        audio.describe(audio.source(plan.reference, plan.frames, plan.bpm, plan.offset))
        if plan.reference
        else None
    )
    states, errors, stats = process(takes, plan, engine, plan.fresh)

    def describe(i):
        if i in errors:
            return None
        try:
            return audio.describe(states[i][1])
        except ValueError as e:
            errors[i] = str(e)
            return None

    with ThreadPoolExecutor(max_workers=4) as executor:
        descriptions = list(executor.map(describe, range(len(takes))))
    unique = {}
    for i, d in enumerate(descriptions):
        if d is not None:
            unique.setdefault(digest(d[0].tobytes()), i)
    if not unique:
        raise ValueError(f"No playable takes: {list(errors.values())[:3]}")
    ids = list(unique.values())
    indices = audio.select([descriptions[i][2] for i in ids], plan.limit, ref[2] if ref else None)
    kept = [ids[i] for i in indices]
    stability = {}
    if plan.audit:
        replay, failed, counts = process([takes[i] for i in kept], plan, engine, True)
        stats["audit_calls"] = counts["plugin_calls"]
        for j, i in enumerate(kept):
            if j in failed:
                stability[i] = {"error": failed[j]}
                continue
            x = states[i][1]
            y = replay[j][1]
            ratio = np.linalg.norm(y - x) / max(float(np.linalg.norm(x)), 1e-12)
            stability[i] = {
                "identical": bool(np.array_equal(x, y)),
                "relative_error_db": round(float(20 * np.log10(max(float(ratio), 1e-9))), 2),
            }
    if plan.repeat and len(kept) > 1:
        kept.append(secrets.choice(kept))
    if plan.blind:
        secrets.SystemRandom().shuffle(kept)
    slots = {chr(65 + n): i for n, i in enumerate(kept)}
    items = [("ref", ref[0])] if ref else []
    for letter, i in slots.items():
        y = descriptions[i][0]
        items.append((letter, y if bed is None else y + bed))
    times, wav, preview = audio.reel(items)
    run = secrets.token_hex(8)
    root = run_dir(run)
    decisions = {
        letter: dict(
            take=takes[i].model_dump(exclude_defaults=True),
            readback=states[i][2],
            metrics=descriptions[i][1],
            audit=stability.get(i),
        )
        for letter, i in slots.items()
    }
    if provenance:
        for letter, index in slots.items():
            decisions[letter]["origin"] = provenance[index]
    manifest = dict(
        run=run,
        timeline=times,
        plan=plan.model_dump(exclude_none=True),
        slots=decisions,
        indices=slots,
        failed=errors,
        stats=stats,
    )
    with TemporaryDirectory(dir=workspace()) as tmp:
        d = Path(tmp)
        for letter, i in slots.items():
            # Preserve the actual unnormalised performance independently of the listening reel.
            sf.write(d / f"{letter}.wav", states[i][1].T, RATE, subtype="FLOAT")
        (d / "listen.wav").write_bytes(wav)
        (d / "run.json").write_text(json.dumps(manifest, indent=2, allow_nan=False))
        d.rename(root)
    summary = dict(
        run=run,
        wav=str(root / "listen.wav"),
        timeline=times,
        requested=len(takes),
        distinct=len(unique),
        failed=len(errors),
        elapsed=round(time.monotonic() - start, 3),
        **stats,
    )
    if errors:
        summary["warning"] = "Some variants failed. choose(run) reveals the errors."
    if not plan.blind:
        summary.update(slots=decisions, failures=errors)
    return summary, preview if plan.inline else None


def decide(run, winner=None, ratings=None, note=""):
    folder = run_dir(run)
    record = json.loads((folder / "run.json").read_text())
    slots = record["slots"]
    if ratings is not None and (
        ratings.keys() != slots.keys() or any(not 0 <= v <= 10 for v in ratings.values())
    ):
        raise ValueError("Rate every letter 0..10, excluding ref")
    result = dict(slots=slots, failures=record.get("failed", {}), manifest=str(folder / "run.json"))
    if winner is not None:
        if winner not in slots:
            raise ValueError("Unknown letter")
        result.update(source=f"{run}:{winner}", raw_wav=str(folder / f"{winner}.wav"))
        if "tracks" in record:
            # A large project should not return every parameter on every track.
            result["slots"] = {
                code: {"name": row["name"], "metrics": row["metrics"]}
                for code, row in slots.items()
            }
            result["selection"] = slots[winner]["changes"]
    if ratings or winner or note:
        path = folder / f"decision-{secrets.token_hex(5)}.json"
        path.write_text(
            json.dumps(dict(winner=winner, ratings=ratings, note=note), ensure_ascii=False)
        )
    for a, i in record["indices"].items():
        for b, j in record["indices"].items():
            if i == j and a < b:
                result["duplicate"] = [a, b]
                if ratings:
                    result["score_gap"] = abs(ratings[a] - ratings[b])
    return result
