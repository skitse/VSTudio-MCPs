"""Typed parameter inspection and rehearsal in the offline plugin worker."""

import math

from pydantic import Field, TypeAdapter

from .plan import Model


class Query(Model):
    plugin: str = Field(min_length=1)
    member: str | None = None
    keys: list[str] | None = Field(None, min_length=1, max_length=16)
    query: str = ""
    start: int = Field(0, ge=0)
    option_start: int = Field(0, ge=0)


def inspect_many(items):
    from .host import engine

    queries = TypeAdapter(list[Query]).validate_python(items)
    if not queries:
        raise ValueError("Provide at least one plugin")
    result = []
    for q in queries:
        if q.keys and (q.start or q.query):
            raise ValueError("Use explicit keys or query/start")
        try:
            result.append(engine().probe(q.plugin, q.member, controls=q.model_dump()))
        except (ValueError, RuntimeError, TimeoutError) as exc:
            result.append(dict(plugin=q.plugin, member=q.member, error=str(exc)))
    return result


def scalar(value, kind):
    result = kind(value)
    if kind is float and not math.isfinite(result):
        raise ValueError("Non-finite parameter readback")
    return result


def describe(plugin, req, bounds=None):
    q = req["controls"]
    native = bounds is None
    fields = plugin.parameters if native else bounds
    names = [k for k in fields if q["query"].casefold() in k.casefold()]
    page = q["keys"] or names[q["start"] : q["start"] + 16]
    info = {}
    for key in page:
        if key not in fields:
            info[key] = {"error": "unknown parameter"}
            continue
        if native:
            param = fields[key]
            kind = param.type
            low, high, step = param.range
            unit = param.label or None
        else:
            kind = float
            low, high = fields[key]
            step = None
            unit = {"delay_seconds": "s", "drive_db": "dB", "cutoff_frequency_hz": "Hz"}.get(key)
        data = dict(
            type={float: "number", bool: "boolean", str: "choice"}[kind],
            current=scalar(getattr(plugin, key), kind),
            unit=unit,
        )
        if kind is float:
            data.update(min=low, max=high, step=step)
        if kind is str:
            choices = param.valid_values
            i = q["option_start"]
            data.update(options=choices[i : i + 16], option_count=len(choices), option_start=i)
        info[key] = data
    return dict(
        plugin=q["plugin"],
        member=q["member"],
        instrument=bool(native and plugin.is_instrument),
        total=len(names),
        controls=info,
    )


def rehearse(plugin, req, bounds=None):
    native = bounds is None
    if bool(native and plugin.is_instrument) != req["instrument"]:
        raise ValueError("MIDI requires an instrument first. Audio stages require effects.")
    errors = {}
    kinds = {}
    for key, value in req["params"].items():
        try:
            if native:
                param = plugin.parameters[key]
                kind = param.type
                low, high, _ = param.range
            else:
                low, high = bounds[key]
                kind = float
            if type(value) is not kind:
                raise ValueError(f"Expected {kind.__name__}")
            if kind is float and (
                (low is not None and value < low) or (high is not None and value > high)
            ):
                raise ValueError(f"Outside native range {low}..{high}")
            if kind is str and param.valid_values and value not in param.valid_values:
                raise ValueError("Unknown option. Inspect the parameter's choices.")
            setattr(plugin, key, value)
            kinds[key] = kind
        except KeyError:
            errors[key] = "Unknown parameter"
        except (ValueError, TypeError, AttributeError, RuntimeError) as exc:
            errors[key] = str(exc)[:200]
    # Other controls can change the effective value. Read after the complete stage.
    values = {k: scalar(getattr(plugin, k), t) for k, t in kinds.items()}
    changed = []
    for k, actual in values.items():
        wanted = req["params"][k]
        if kinds[k] is float:
            if math.isclose(wanted, actual, rel_tol=1e-6, abs_tol=1e-7):
                continue
        elif wanted == actual:
            continue
        changed.append(k)
    return dict(readback=values, errors=errors, different=changed)


def preflight(variants):
    from .host import engine

    unique = {}
    for label, tracks in variants.items():
        for name, track in tracks.items():
            if track.mute:
                continue
            for i, stage in enumerate(track.chain):
                instrument = track.source == "midi" and i == 0
                key = (stage.model_dump_json(), instrument)
                if key not in unique:
                    unique[key] = dict(
                        plugin=stage.plugin,
                        member=stage.member,
                        instrument=instrument,
                        params=stage.params,
                        first_use=[label, name, i],
                        uses=0,
                    )
                unique[key]["uses"] += 1
    issues = differences = 0
    for row in unique.values():
        try:
            check = engine().probe(
                row["plugin"],
                row["member"],
                rehearse=True,
                instrument=row["instrument"],
                params=row["params"],
            )
            row.update(check)
            issues += len(check["errors"])
            differences += len(check["different"])
        except (ValueError, RuntimeError, TimeoutError) as exc:
            row["error"] = str(exc)
            issues += 1
    return dict(
        preflight=True,
        ok=not issues and not differences,
        differences=differences,
        errors=issues,
        mixes=len(variants),
        stages=list(unique.values()),
        rendered=False,
    )
