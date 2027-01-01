"""Trusted installed plugins only. Native code stays in supervised subprocesses."""

import atexit
import multiprocessing as mp
import os
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from threading import Lock

import numpy as np

from . import controls
from .config import RATE, settings

BUILTINS = {
    "@delay": {"delay_seconds": (0.01, 2.0), "feedback": (0, 0.9), "mix": (0, 1)},
    "@drive": {"drive_db": (0, 36)},
    "@room": {"room_size": (0, 1), "wet_level": (0, 1), "dry_level": (0, 1), "damping": (0, 1)},
    "@filter": {"cutoff_frequency_hz": (25, 20000)},
}


def builtin(req):
    import pedalboard as pb

    name = req["path"]
    bounds = BUILTINS[name]
    cls = {
        "@delay": pb.Delay,
        "@drive": pb.Distortion,
        "@room": pb.Reverb,
        "@filter": pb.LowpassFilter,
    }[name]
    if "controls" in req:
        return controls.describe(cls(), req, bounds)
    if "rehearse" in req:
        return controls.rehearse(cls(), req, bounds)
    if "search" in req:
        return bounds
    if req["input"] is None:
        raise ValueError("Built-in effects require audio")
    if any(
        k not in bounds or not isinstance(v, float) or not bounds[k][0] <= v <= bounds[k][1]
        for k, v in req["params"].items()
    ):
        raise ValueError(f"Use {name} ranges {bounds}")
    return cls(**req["params"])(req["input"], RATE), req["params"]


def plugins():
    import pedalboard as pb

    paths = set(pb.VST3Plugin.installed_plugins)
    if hasattr(pb, "AudioUnitPlugin"):
        paths.update(pb.AudioUnitPlugin.installed_plugins)
    # Only local TOML can opt a specific standalone bundle into discovery.
    # Never load a path taken from an MCP request, project or downloaded card.
    extra = settings().get("vst3_paths", [])
    if not isinstance(extra, list):
        raise ValueError("vst3_paths must be an array of absolute VST3 bundle paths")
    for entry in extra:
        if not isinstance(entry, str):
            raise ValueError("Expected a VST3 bundle path")
        path = Path(entry).expanduser()
        if not path.is_absolute() or path.suffix.lower() != ".vst3":
            raise ValueError("Use absolute paths to individual .vst3 plugins")
        target = path.resolve()
        if target.suffix.lower() != ".vst3":
            raise ValueError("Expected a .vst3 bundle target")
        if target.is_file() or target.is_dir():
            paths.add(str(target))
    return sorted(paths, key=str.casefold)


def resolve(name):
    if name in BUILTINS:
        return name
    matches = [p for p in plugins() if Path(p).name.casefold() == name.casefold()]
    if not matches and "." not in name:
        matches = [p for p in plugins() if Path(p).name.casefold() == name.casefold() + ".vst3"]
    if len(matches) != 1:
        raise ValueError(f"Expected one installed plugin named {name!r}, got {len(matches)}")
    return matches[0]


class Rack:
    def __init__(self):
        self.instances = OrderedDict()

    def plugin(self, path, member):
        import pedalboard as pb

        key = path, member
        if key not in self.instances:
            if len(self.instances) >= 3:
                self.instances.popitem(last=False)
            p = pb.load_plugin(path, **({"plugin_name": member} if member else {}))
            self.instances[key] = (p, p.raw_state)
        self.instances.move_to_end(key)
        p, initial = self.instances[key]
        type(p).raw_state.__set__(p, initial)
        p.reset()
        return p

    def run(self, req):
        path, member = req["path"], req.get("member")
        if path in BUILTINS:
            return builtin(req)
        p = self.plugin(path, member)
        if "controls" in req:
            return controls.describe(p, req)
        if "rehearse" in req:
            return controls.rehearse(p, req)
        if "search" in req:
            entries = []
            for k, v in p.parameters.items():
                if req["search"].casefold() in k.casefold():
                    entries.append((k, v))
            i = req["start"]
            return dict(
                name=p.name,
                instrument=p.is_instrument,
                total=len(entries),
                columns=["key", "current", "range", "unit"],
                rows=[
                    [k, str(getattr(p, k))[:70], str(v.range)[:75], v.label]
                    for k, v in entries[i : i + 16]
                ],
            )
        for k, v in req["params"].items():
            if k not in p.parameters:
                raise ValueError(f"{p.name}: unknown parameter {k!r}. Inspect available names.")
            setattr(p, k, v)
        x = req["input"]
        if (x is None) != p.is_instrument:
            raise ValueError(
                "Use source='midi' and put the instrument first, or give effects audio"
            )
        if p.is_instrument:
            y = p(
                req["events"],
                duration=req["frames"] / RATE,
                sample_rate=RATE,
                num_channels=2,
                reset=False,
            )
        else:
            y = p(x, RATE, reset=True)  # flush plugin latency at the end of a finite clip
        if y.shape[0] != 2 or abs(y.shape[1] - req["frames"]) > 1 or not np.isfinite(y).all():
            raise ValueError("Unexpected plugin output")
        values = {k: str(getattr(p, k))[:70] for k in req["params"]}
        delta = req["frames"] - y.shape[1]
        if delta == 1:
            y = np.pad(y, ((0, 0), (0, 1)))
        return y[:, : req["frames"]], values


def worker(pipe):
    os.dup2(2, 1)
    rack = Rack()
    while True:
        try:
            req = pipe.recv()
        except EOFError:
            return
        try:
            pipe.send((True, rack.run(req)))
        except Exception as e:
            pipe.send((False, str(e)[:600]))


class Host:
    def __init__(self, timeout, target=worker):
        self.timeout = timeout
        self.target = target
        self.process = None

    def stop(self):
        if self.process:
            self.pipe.close()
            self.process.join(0.2)
            if self.process.is_alive():
                self.process.kill()
                self.process.join(2)
            self.process = None

    def call(self, req):
        if self.process is None or not self.process.is_alive():
            self.stop()
            ctx = mp.get_context("spawn")
            self.pipe, child = ctx.Pipe()
            self.process = ctx.Process(target=self.target, args=(child,), daemon=True)
            self.process.start()
            child.close()
        try:
            self.pipe.send(req)
            if not self.pipe.poll(self.timeout):
                self.stop()
                raise TimeoutError("Plugin timed out. Check activation or try a different plugin")
            ok, result = self.pipe.recv()
            if not ok:
                raise ValueError(result)
            return result
        except (EOFError, ConnectionError) as e:
            self.stop()
            raise RuntimeError("Plugin host exited. The next take starts a clean worker") from e


class Engine:
    """Batch unique signal prefixes by depth. Keep only 64 MiB of rendered prefixes."""

    def __init__(self, hosts):
        self.hosts = hosts
        self.cache = OrderedDict()
        self.lock = Lock()

    def close(self):
        for host in self.hosts:
            host.stop()

    def probe(self, name, member, **request):
        with self.lock:
            return self.hosts[0].call(dict(path=resolve(name), member=member, **request))

    def inspect(self, name, member, search, start):
        with self.lock:
            return self.hosts[0].call(
                dict(path=resolve(name), member=member, search=search, start=start)
            )

    def render(self, jobs, fresh=False, store=True):
        with self.lock:
            results = {}
            errors = {}
            for key in jobs:
                if not fresh and key in self.cache:
                    results[key] = self.cache[key]
                    self.cache.move_to_end(key)
            hits = len(results)
            keys = [k for k in jobs if k not in results]
            n = min(len(keys), len(self.hosts))

            def lane(i):
                for k in keys[i::n]:
                    try:
                        results[k] = self.hosts[i].call(jobs[k])
                    except Exception as e:
                        errors[k] = str(e)

            if n:
                with ThreadPoolExecutor(max_workers=n) as threads:
                    list(threads.map(lane, range(n)))
            for k in keys:
                if store and k in results:
                    self.cache[k] = results[k]
            while sum(a.nbytes for a, _ in self.cache.values()) > 64 * 1024**2:
                self.cache.popitem(last=False)
            return results, errors, hits


@lru_cache(maxsize=1)
def engine():
    cfg = settings()
    count = int(cfg.get("workers", 2))
    timeout = float(cfg.get("timeout", 45))
    if not 1 <= count <= 4 or not 1 <= timeout <= 180:
        raise ValueError("Use workers 1..4 and timeout 1..180")
    obj = Engine([Host(timeout) for _ in range(count)])
    atexit.register(obj.close)
    return obj
