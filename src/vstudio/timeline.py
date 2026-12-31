"""A compact overview and the bars the listener actually hears."""

import io
from functools import lru_cache

import numpy as np
from PIL import Image, ImageDraw, ImageFont

PALETTE = ["#51dbbb", "#ffa65e", "#ae99ff", "#69c3ff", "#fa7f97", "#d4dc69", "#62d9f8", "#e7a3e1"]


@lru_cache(maxsize=32)
def font(size, wide=False):
    choices = ["DejaVuSans.ttf", "Arial.ttf"]
    if wide:
        choices = ["/System/Library/Fonts/STHeiti Light.ttc", "NotoSansCJK-Regular.ttc"] + choices
    for f in choices:
        try:
            return ImageFont.truetype(f, size)
        except OSError:
            continue
    return ImageFont.load_default(size)


def lanes(song, score, focus):
    grouped = {}
    if focus:
        for name in focus:
            chosen = [t for t in score if t[0] == name or song.tracks[t[0]].group == name]
            if not chosen:
                raise ValueError(f"Unknown focus track/group {name}")
            grouped[name] = chosen
    elif len(score) <= 14:
        return {name: [item] for item in score for name in [item[0]]}
    else:
        for item in score:
            track = song.tracks[item[0]]
            label = track.group or track.voice
            grouped.setdefault(label, []).append(item)
    if len(grouped) > 18:
        rest = [item for group in list(grouped.values())[17:] for item in group]
        grouped = dict(list(grouped.items())[:17])
        grouped["Other tracks…"] = rest
    return grouped


def draw_timeline(song, score, first, last, focus=None, mix=None):
    rows = lanes(song, score, focus)
    w, h = 1240, 210 + len(rows) * 62
    image = Image.new("RGB", (w, h), "#0f1421")
    draw = ImageDraw.Draw(image)

    def text(x, y, value, color="#dde7f4", size=15, limit=1024):
        face = font(size, not value.isascii())
        if draw.textlength(value, font=face) > limit:
            while value and draw.textlength(value + "…", font=face) > limit:
                value = value[:-1]
            value += "…"
        if value:
            draw.text((x, y), value, fill=color, font=face)

    left, right = 192, 1214
    width = right - left
    bars = sum(song.sections.values())
    beats = song.beats_per_bar
    begin = (first - 1) * beats
    stop = last * beats
    text(20, 17, "VSTudio", size=22, color="#6ce0c2")
    text(
        left,
        18,
        f"{song.bpm:g} BPM     {song.meter[0]}/{song.meter[1]}     {len(score)} TRACKS     {bars} BARS",
        size=17,
    )
    text(
        962,
        18,
        f"{'LISTEN' if mix is not None else 'SCORE'}   /   BARS {first} – {last}",
        size=17,
        color="#ffdb73",
    )

    def full(t):
        return left + round(t * width / (beats * bars))

    text(20, 68, "Arrangement", size=13, color="#8499b6")
    for i, (section, at) in enumerate(song.offsets()):
        a, b = full(at), full(at + beats * song.sections[section])
        draw.rectangle((a, 56, max(a, b - 2), 96), fill=["#25354c", "#263f52", "#292f49"][i % 3])
        if b - a > 26:
            text(a + 6, 68, section, size=14, limit=b - a - 10)
    draw.rectangle(
        (full(begin), 52, max(full(begin) + 2, full(stop)), 100), outline="#ffdb73", width=2
    )

    def pos(t):
        return max(left, min(right, left + round((t - begin) * width / (stop - begin))))

    for bar in range(first, last + 1):
        text(pos((bar - 1) * beats) + 5, 112, str(bar), size=13, color="#98acc9")
    for i, (label, tracks) in enumerate(rows.items()):
        y = 132 + i * 62
        color = PALETTE[i % len(PALETTE)]
        draw.rectangle((left, y, right, y + 56), fill="#192334")
        draw.rectangle((16, y + 5, 18, y + 49), fill=color)
        text(28, y + 8, label, size=15, limit=154)
        text(
            28,
            y + 30,
            tracks[0][2] if len(tracks) == 1 else f"{len(tracks)} tracks",
            color="#90a6c2",
            size=12,
        )
        for b in range(first - 1, last):
            p = pos(b * beats)
            draw.line((p, y, p, y + 56), fill="#394761")
            if last - first < 9:
                for j in range(1, song.meter[0]):
                    x = pos(b * beats + j * 4 / song.meter[1])
                    draw.line((x, y, x, y + 56), fill="#243149")
        visible = [
            note
            for _, notes, _, _ in tracks
            for note in notes
            if note[1] < stop and note[1] + note[2] > begin
        ]
        lo = min((n[0] for n in visible), default=0)
        span = max(8, max((n[0] for n in visible), default=0) - lo)
        for k, t, d, v in visible:
            yy = y + 47 - round((k - lo) * 41 / span)
            draw.rounded_rectangle(
                (pos(t), yy, max(pos(t) + 1, pos(t + d) - 1), yy + 4),
                radius=1,
                fill=color if v >= 65 else "#677991",
            )
    if mix is not None:
        text(20, h - 51, "Mix waveform", size=14, color="#ffdb73")
        mid = h - 38
        amp = abs(mix).max(axis=0)
        amp /= max(0.000001, float(amp.max()))
        draw.line((left, mid, right, mid), fill="#6d6448")
        for j, chunk in enumerate(np.array_split(amp, width // 2)):
            if len(chunk):
                dy = int(chunk.max() * 24)
                draw.line((left + 2 * j, mid - dy, left + 2 * j, mid + dy), fill="#ffdb73")
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    return buf.getvalue()
