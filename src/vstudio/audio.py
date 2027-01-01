"""Short musical probes, aligned stereo excerpts, and level-matched reels."""

import io
import math

import numpy as np
import soundfile as sf

from .config import RATE, audio_path


def phrase():
    return [
        [n, i * 0.5, d, v]
        for i, (n, d, v) in enumerate(
            [
                (65, 0.32, 106),
                (72, 0.27, 84),
                (75, 0.44, 92),
                (68, 0.24, 78),
                (72, 0.58, 110),
                (77, 0.30, 80),
                (75, 0.42, 90),
                (63, 0.24, 75),
            ]
        )
    ]


def demo(frames, bpm, part="demo"):
    """Original four-on-the-floor loop. The same seed and clock drive each stem."""
    from scipy.signal import butter, sosfilt

    t = np.arange(frames) / RATE
    b = t * bpm / 60
    beat = (b % 1) * 60 / bpm
    half = (b % 0.5) * 60 / bpm
    noise = np.random.default_rng(138).normal(size=frames)
    kick = (
        0.64 * np.sin(2 * np.pi * (48 * beat + 3 * (1 - np.exp(-beat * 54)))) * np.exp(-beat * 13)
    )
    hat = np.diff(noise, prepend=0) * np.exp(-half * 63) * np.where(b % 1 >= 0.5, 0.085, 0.018)
    clap = sosfilt(butter(2, 1000, fs=RATE, btype="highpass", output="sos"), noise)
    clap *= np.exp(-beat * 27) * 0.115 * (b % 2 >= 1)
    drums = kick + hat + clap
    f = 440 * 2 ** ((np.take([29, 29, 32, 27], b.astype(int) % 4) - 69) / 12)
    phase = np.cumsum(2 * np.pi * f / RATE)
    bass = (
        0.38
        * np.tanh(1.3 * np.sin(phase) + 0.42 * np.sin(2 * phase))
        * (1 - np.exp(-beat * 17))
        * np.exp(-beat * 1.9)
    )
    lead = np.zeros((2, frames))
    for cycle in range(math.ceil(b[-1] / 4)):
        for note, start, length, vel in phrase():
            u = t - (4 * cycle + start) * 60 / bpm
            on = (u >= 0) & (u < 0.5)
            x = u[on]
            a = 2 * np.pi * 440 * 2 ** ((note - 69) / 12) * x
            env = (1 - np.exp(-x * 460)) * np.exp(
                -x * 8 - 48 * np.maximum(x - length * 60 / bpm, 0)
            )
            for j, detune in enumerate([0.997, 1.003]):
                lead[j, on] += (
                    vel
                    / 560
                    * env
                    * (
                        np.sin(a * detune + 1.7 * np.exp(-x * 20) * np.sin(2 * a))
                        + 0.38 * np.sin(3 * a)
                    )
                )
    delay = round(45 / bpm * RATE)
    lead[:, delay:] += 0.21 * lead[::-1, :-delay].copy()
    bed = np.stack([drums + bass] * 2)
    out = {"lead": lead, "drums": np.stack([drums] * 2), "bed": bed, "demo": bed + lead}[part]
    return np.asarray(out * 0.8, dtype=np.float32)


def repair(frames):
    """Repeatable two-second fault signal for restoration processors. No recorded voice."""
    count = 2 * RATE
    t = np.arange(count) / RATE
    rng = np.random.default_rng(812)
    phase = 2 * np.pi * (167 * t + 0.9 * np.sin(2 * np.pi * 3 * t))
    wave = sum(np.sin(i * phase) / i for i in range(1, 12))
    envelope = (1 - np.exp(-80 * (t % 0.5))) * np.exp(-5 * (t % 0.5))
    tone = 0.27 * wave * envelope
    hiss = rng.normal(0, 1, count)
    x = tone + 0.058 * np.sin(2 * np.pi * 60 * t) + 0.012 * hiss
    # Individual clicks, a short patch of crackle, clipped peaks and a sibilant burst.
    for at in (0.13, 0.29, 0.46):
        pos = round(at * RATE)
        x[pos : pos + 3] += [0.56, -0.42, 0.23]
    x[rng.integers(RATE // 2, RATE, 480)] += rng.uniform(-0.25, 0.25, 480)
    x[RATE : RATE * 3 // 2] = np.clip(3 * x[RATE : RATE * 3 // 2], -0.36, 0.36)
    x += 0.07 * np.diff(hiss, prepend=0) * np.exp(-(((t - 1.75) / 0.07) ** 2))
    x *= np.minimum(1, np.minimum(t, 2 - t) * 100)
    return np.tile(x.astype(np.float32), (2, math.ceil(frames / count)))[:, :frames].copy()


def source(name, frames, bpm, offset=0):
    from scipy.signal import resample_poly

    if name == "repair":
        return repair(frames)
    if name in ("demo", "drums", "lead", "bed"):
        return demo(frames, bpm, name)
    with sf.SoundFile(audio_path(name)) as f:
        rate = f.samplerate
        if not 8000 <= rate <= 192000 or f.channels not in (1, 2):
            raise ValueError("Use mono or stereo at 8–192 kHz")
        f.seek(round(offset * rate))
        data = f.read(math.ceil(frames * rate / RATE), dtype="float32", always_2d=True)
    if len(data) * RATE < frames * rate - rate:
        raise ValueError("Source too short. Reduce seconds or offset.")
    data = resample_poly(data, RATE, rate, axis=0)[:frames]
    if len(data) < frames:
        data = np.pad(data, ((0, frames - len(data)), (0, 0)))
    if not np.isfinite(data).all():
        raise ValueError("Non-finite input")
    return np.ascontiguousarray(np.broadcast_to(data, (frames, 2)).T)


def match(x):
    import pyloudnorm

    if not np.isfinite(x).all():
        raise ValueError("Non-finite output")
    level = float(pyloudnorm.Meter(RATE).integrated_loudness(x.T))
    if not math.isfinite(level) or level < -65:
        raise ValueError("Silent or below -65 LUFS")
    return x * float(10 ** ((-20 - level) / 20)), level


def describe(x):
    y, lufs = match(x)
    spec = (
        np.abs(np.fft.rfft(y[:, : y.shape[1] // 2048 * 2048].reshape(-1, 2048) * np.hanning(2048)))
        ** 2
    )
    power = spec.sum(axis=0)
    freq = np.fft.rfftfreq(2048, 1 / RATE)
    bands = np.bincount(
        np.digitize(freq, [80, 250, 600, 1500, 4000, 9000]), weights=power, minlength=7
    )
    curve = np.array([np.mean(block**2) for block in np.array_split(y, 12, axis=1)])
    side = float(np.mean((y[0] - y[1]) ** 2) / (4 * np.mean(y**2)))
    crest = float(20 * np.log10(np.max(abs(y)) / np.sqrt(np.mean(y**2))))
    metrics = dict(
        lufs=round(lufs, 2),
        peak_dbfs=round(float(20 * np.log10(np.max(abs(x)))), 2),
        centroid_hz=round(float(power @ freq / max(power.sum(), 1e-15))),
        side=round(side, 3),
        crest_db=round(crest, 2),
    )
    return (
        y,
        metrics,
        np.r_[
            np.sqrt(bands / max(bands.sum(), 1e-15)), np.sqrt(curve / curve.sum()), side, crest / 20
        ],
    )


def select(features, count, reference=None):
    """Preserve control, optionally choose the closest reference match, then maximize diversity."""
    if len(features) <= count:
        return list(range(len(features)))
    chosen = [0]
    features = np.stack(features)
    if reference is not None and count > 1:
        chosen.append(1 + int(np.linalg.norm(features[1:] - reference, axis=1).argmin()))
    while len(chosen) < count:
        distances = np.min([np.linalg.norm(features - features[j], axis=1) for j in chosen], axis=0)
        distances[chosen] = -1
        chosen.append(int(distances.argmax()))
    return chosen


def encode(x, rate):
    buf = io.BytesIO()
    sf.write(buf, x.T, rate, format="WAV", subtype="PCM_16")
    return buf.getvalue()


def reel(items):
    from scipy.signal import resample_poly

    parts = []
    timeline = []
    offset = 0
    for label, x in items:
        y = x.copy()
        y[:, :220] *= np.linspace(0, 1, 220)
        y[:, -441:] *= np.linspace(1, 0, 441)
        if parts:
            gap = np.zeros((2, RATE // 4), dtype=np.float32)
            parts.append(gap)
            offset += gap.shape[1]
        parts.append(y)
        timeline.append([label, round(offset / RATE, 4), round((offset + y.shape[1]) / RATE, 4)])
        offset += y.shape[1]
    master = np.concatenate(parts, axis=1)
    preview = resample_poly(master, 80, 147, axis=1)
    gain = 0.88 / max(0.88, float(abs(master).max()), float(abs(preview).max()))
    return timeline, encode(master * gain, RATE), encode(preview * gain, 24000)
