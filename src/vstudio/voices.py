"""Small deterministic scratch instruments for arranging without extra software."""

from collections import OrderedDict
from fractions import Fraction
from typing import Literal

import numpy as np

from .config import RATE, audio_path

Voice = Literal[
    "keys",
    "bass",
    "kit",
    "pluck",
    "sub",
    "reese",
    "pad",
    "stack",
    "rise",
    "pulse",
    "glass",
    "piano",
    "electric",
    "marimba",
    "guitar",
    "brass",
    "organ",
    "strings",
    "cowbell",
]


def drum(key, x, rng):
    if key in (35, 36):
        pitch = 46 if key == 36 else 54
        body = np.sin(2 * np.pi * (pitch * x + 2.7 * (1 - np.exp(-57 * x))))
        click = rng.normal(size=len(x)) * 0.13 * np.exp(-820 * x)
        return np.tanh(1.5 * body) * np.exp(-14 * x) + click
    noise = rng.normal(size=len(x))
    high = np.diff(noise, prepend=0)
    if key == 38:
        tone = np.sin(2 * np.pi * (185 * x + 0.72 * (1 - np.exp(-68 * x))))
        return (0.48 * noise + 0.52 * tone) * np.exp(-19 * x)
    if key == 39:
        bursts = sum(np.exp(-180 * np.maximum(x - t, 0)) * (x >= t) for t in (0, 0.009, 0.019))
        return (0.26 * noise + 0.16 * high) * (bursts + 0.52 * np.exp(-22 * x))
    if key in (41, 43, 45, 47, 48, 50):
        hz = 104 * 2 ** ((key - 41) / 12)
        return 0.86 * np.sin(2 * np.pi * (hz * x + 0.45 * (1 - np.exp(-50 * x)))) * np.exp(-19 * x)
    if key in (49, 51, 57):
        return high * 0.135 * np.exp(-4 * x)
    if key in (37, 56, 75, 76):
        return (0.48 * np.sin(4900 * x) + 0.25 * np.sin(7500 * x) + 0.16 * high) * np.exp(-64 * x)
    return high * (0.15 if key == 46 else 0.18) * np.exp((-13 if key == 46 else -63) * x)


def tone(voice, key, x, hz, hold, rng):
    a = 2 * np.pi * hz * x
    if voice == "kit":
        return drum(key, x, rng)
    if voice == "piano":
        return (
            0.58 * np.sin(a) * np.exp(-1.65 * x)
            + 0.32 * np.sin(2.0006 * a) * np.exp(-2.35 * x)
            + 0.17 * np.sin(3.002 * a) * np.exp(-3.45 * x)
            + 0.10 * np.sin(4.006 * a) * np.exp(-6 * x)
            + 0.04 * np.sin(6.015 * a) * np.exp(-8 * x)
            + 0.03 * rng.normal(size=len(x)) * np.exp(-85 * x)
        )
    if voice == "electric":
        return (
            0.64 * np.sin(a + 1.2 * np.sin(2 * a) * np.exp(-16 * x)) + 0.17 * np.sin(2.004 * a)
        ) * np.exp(-1.25 * x)
    if voice == "guitar":
        return sum(
            (0.7 / k) * np.sin(a * k) * np.sin(k * 0.77) * np.exp(-(2.8 + 1.4 * k) * x)
            for k in range(1, 9)
            if k * hz < 19000
        )
    if voice == "marimba":
        return (
            0.83 * np.sin(a) * np.exp(-7 * x)
            + 0.3 * np.sin(4.03 * a) * np.exp(-26 * x)
            + 0.12 * np.sin(10.1 * a) * np.exp(-56 * x)
        )
    if voice == "brass":
        return (
            (1 - np.exp(-60 * x))
            * 0.5
            * np.tanh(
                2 * np.sin(a) + 0.8 * np.sin(2 * a) + 0.9 * np.sin(3 * a) + 0.22 * np.sin(4 * a)
            )
        )
    if voice == "strings":
        return (1 - np.exp(-7 * x)) * (
            0.33 * np.sin(0.996 * a)
            + 0.33 * np.sin(1.004 * a)
            + 0.12 * np.sin(a * 2)
            + 0.09 * np.sin(a * 3)
            + 0.05 * np.sin(5 * a)
        )
    if voice == "organ":
        return (
            0.48 * np.sin(a) + 0.21 * np.sin(2 * a) + 0.1 * np.sin(3 * a) + 0.1 * np.sin(5 * a)
        ) * (0.94 + 0.06 * np.sin(34 * x))
    if voice == "cowbell":
        return 0.44 * (np.tanh(5 * np.sin(a)) + np.tanh(4 * np.sin(a * 1.48))) * np.exp(-11 * x)
    if voice == "bass":
        return 0.85 * np.tanh(1.5 * np.sin(a) + 0.42 * np.sin(2 * a))
    if voice == "sub":
        return np.sin(a) * 0.93 + 0.07 * np.sin(2 * a)
    if voice == "reese":
        motion = 0.5 + 0.45 * np.sin(2 * np.pi * 3 * x)
        return 0.78 * np.tanh(
            1.3 * np.sin(a) + 0.46 * np.sin(2.01 * a) + motion * np.sin(3.97 * a + np.sin(a))
        )
    if voice == "pulse":
        return np.tanh(3 * np.sin(a) + 0.85 * np.sin(2 * np.pi * 4 * x)) * 0.63 * np.exp(-1.5 * x)
    if voice == "stack":
        return sum(
            0.14 * np.tanh(2.4 * np.sin(a * k) + 0.45 * np.sin(a * 2 * k))
            for k in (0.993, 0.997, 1.0, 1.004, 1.007)
        )
    if voice == "pad":
        return (1 - np.exp(-14 * x)) * (
            0.32 * np.sin(a) + 0.25 * np.sin(a * 1.005) + 0.13 * np.sin(2.996 * a)
        )
    if voice == "glass":
        return np.sin(a + 2.35 * np.exp(-10 * x) * np.sin(2.006 * a)) * 0.78 * np.exp(-3.8 * x)
    if voice == "pluck":
        return np.sin(a + 1.45 * np.sin(a * 2) * np.exp(-22 * x)) * np.exp(-6 * x)
    if voice == "rise":
        progress = np.minimum(x / max(hold, 0.001), 1.0)
        hiss = np.diff(rng.normal(size=len(x)), prepend=0)
        return (0.095 * hiss + 0.16 * np.sin(a * (0.5 + progress**2))) * progress**2
    if voice == "keys":
        return (0.68 * np.sin(a) + 0.21 * np.sin(a * 2) + 0.08 * np.sin(a * 3)) * np.exp(-1.4 * x)
    raise ValueError(f"Unknown voice {voice}")


def sampler(spec):
    """Cache resampled keys for this take only. Do not export the source asset."""
    import soundfile as sf
    from scipy.signal import resample_poly

    with sf.SoundFile(audio_path(spec.path)) as f:
        if f.channels > 2 or not 8000 <= f.samplerate <= 192000:
            raise ValueError("Use a mono or stereo sample at 8–192 kHz")
        f.seek(round(spec.offset * f.samplerate))
        data = f.read(round(spec.seconds * f.samplerate), always_2d=True, dtype="float32")
        rate = f.samplerate
    if not data.size or not np.isfinite(data).all():
        raise ValueError("Invalid sample region")
    cache = OrderedDict()

    def play(key):
        if key not in cache:
            ratio = Fraction(RATE / rate * 2 ** ((spec.root - key) / 12)).limit_denominator(1000)
            if not 1 / 16 <= ratio <= 16 or len(data) * ratio > RATE * 60:
                raise ValueError("Pitch shift exceeds the sampler's working range")
            cache[key] = resample_poly(data, ratio.numerator, ratio.denominator, axis=0).T
            if len(cache) > 8:
                cache.popitem(last=False)
        return cache[key]

    return play


def synth(track, events, frames, bpm):
    """Events may cross the left edge. Derive phase/noise from the absolute onset."""
    voice = track.voice
    y = np.zeros((2, frames), dtype=np.float32)
    get = sampler(track.sample) if voice == "sample" and events else None
    for key, at, d, velocity in events:
        start = round(at * 60 / bpm * RATE)
        skip = max(0, -start)
        start = max(0, start)
        if start >= frames:
            continue
        hold = d * 60 / bpm
        if voice == "sample":
            data = get(key)
            n = min(data.shape[1], round(hold * RATE) if track.sample.gated else data.shape[1])
            size = min(frames - start, n - skip)
            if size <= 0:
                continue
            fade = np.minimum(1, (n - np.arange(skip, skip + size)) / max(1, 0.002 * RATE))
            y[:, start : start + size] += data[:, skip : skip + size] * (velocity / 127) * fade
            continue
        if voice == "kit":
            hold = min(hold, 0.34) if key not in (49, 51, 57) else 0.88
        tail = 0.35 if voice == "pad" else 0.12
        size = min(frames - start, round((hold + tail) * RATE) - skip)
        if size <= 0:
            continue
        rng = np.random.default_rng(141 + key)
        x = np.arange(skip, skip + size) / RATE
        hz = 440 * 2 ** ((key - 69) / 12)
        sound = tone(voice, key, x, hz, hold, rng)
        env = (1 - np.exp(-900 * x)) * np.exp(-5.5 / tail * np.maximum(x - hold, 0))
        y[:, start : start + size] += sound * (velocity / 127) * env
    return y
