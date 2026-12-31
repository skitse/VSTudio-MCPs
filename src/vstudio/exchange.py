"""Read-only music interchange. Never load a vendor plugin from an imported project."""

import gzip
import struct
from collections import defaultdict
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

import mido
from defusedxml.ElementTree import fromstring

from .config import settings, workspace


def project_path(value):
    path = Path(value).expanduser().resolve()
    roots = [
        workspace(),
        *(Path(r).expanduser().resolve() for r in settings().get("project_roots", [])),
    ]
    if not any(path.is_relative_to(r) for r in roots) or path.stat().st_size > 32 * 1024**2:
        raise ValueError("Use a project under project_roots up to 32 MiB")
    return path


def fl_pattern(path, number=None):
    """Decode pattern note blocks only, using PyFLP's documented NotesEvent layout."""
    from pyflp.pattern import NotesEvent

    data = path.read_bytes()
    if data[:4] != b"FLhd" or data[14:18] != b"FLdt" or len(data) < 22:
        raise ValueError("Invalid FLP header")
    (ppq,) = struct.unpack_from("<H", data, 12)
    if not ppq or int.from_bytes(data[18:22], "little") != len(data) - 22:
        raise ValueError("Bad PPQ or FLdt size")
    i = 22
    pat = None
    bpm = None
    blocks = defaultdict(list)
    while i < len(data):
        event = data[i]
        i += 1
        if event < 192:
            size = 1 << (event // 64)
        else:
            size = 0
            for shift in range(0, 35, 7):
                if i >= len(data):
                    raise ValueError("Truncated FLP")
                b = data[i]
                i += 1
                size |= (b & 127) << shift
                if b < 128:
                    break
            else:
                raise ValueError("Invalid FLP length")
        if i + size > len(data):
            raise ValueError("Truncated FLP event")
        if event == 156:
            bpm = int.from_bytes(data[i : i + size], "little") / 1000
        elif event == 65:
            pat = int.from_bytes(data[i : i + size], "little")
        elif event == 224 and pat and size:
            if size % 24:
                raise ValueError("Only 24-byte FL note records supported")
            blocks[pat].append(memoryview(data)[i : i + size])
        i += size
    if not blocks or (number is not None and number not in blocks):
        raise ValueError(f"Choose a pattern from {list(blocks)[:48]}")
    number = next(iter(blocks)) if number is None else number
    tracks = defaultdict(list)
    if sum(map(len, blocks[number])) > 24 * 8192:
        raise ValueError("Pattern too large")
    for buf in blocks[number]:
        for n in NotesEvent.STRUCT.parse(bytes(buf)):
            if n.length and n.key < 128 and n.velocity:
                tracks[f"Channel {n.rack_channel}"].append(
                    [n.key, n.position / ppq, n.length / ppq, min(127, n.velocity)]
                )
    return (
        bpm,
        tracks,
        {
            "pattern": number,
            "pattern_ids": list(blocks)[:64],
            "scope": "Pattern notes only. No playlist, slide, channel transposition or plugin state.",
        },
    )


def als_clip(path, number=None):
    with gzip.open(path, "rb") as f:
        data = f.read(32 * 1024**2 + 1)
    if len(data) > 32 * 1024**2:
        raise ValueError("Expanded Live set exceeds 32 MiB")
    root = fromstring(data)
    tempo = root.find(".//Tempo/Manual")
    clips = root.findall(".//MidiClip")
    number = number or 1
    if not 1 <= number <= len(clips):
        raise ValueError(f"Clip index must be 1..{len(clips)}")
    notes = []
    for key in clips[number - 1].iter("KeyTrack"):
        midi = key.find("MidiKey")
        if midi is None:
            continue
        for event in key.iter("MidiNoteEvent"):
            if event.get("IsEnabled", "true") == "false":
                continue
            notes.append(
                [
                    int(midi.get("Value")),
                    float(event.get("Time")),
                    float(event.get("Duration")),
                    max(1, min(127, round(float(event.get("Velocity", "96"))))),
                ]
            )
    return (
        float(tempo.get("Value")) if tempo is not None else None,
        {"Live MIDI": notes},
        {
            "clip": number,
            "count": len(clips),
            "scope": "One MIDI clip in XML order. Raw clip times, no loop expansion, audio, devices or automation.",
        },
    )


def midi_tracks(path):
    midi = mido.MidiFile(path)
    if midi.type == 2 or midi.ticks_per_beat <= 0:
        raise ValueError("Use synchronous PPQ MIDI")
    tempi = set()
    meters = set()
    meter_at_zero = False
    length = 0
    tracks = defaultdict(list)
    for i, track in enumerate(midi.tracks):
        t = 0
        held = defaultdict(list)
        for msg in track:
            t += msg.time
            if msg.type == "set_tempo":
                tempi.add(msg.tempo)
            if msg.type == "time_signature":
                meters.add((msg.numerator, msg.denominator))
                meter_at_zero |= t == 0
            if msg.type not in ("note_on", "note_off"):
                continue
            key = (msg.channel, msg.note)
            if msg.type == "note_on" and msg.velocity:
                held[key].append((t, msg.velocity))
            elif held[key]:
                start, vel = held[key].pop(0)
                if t > start:
                    tracks[f"{i + 1} {track.name or 'MIDI'} ch{msg.channel + 1}"].append(
                        [
                            msg.note,
                            start / midi.ticks_per_beat,
                            (t - start) / midi.ticks_per_beat,
                            vel,
                        ]
                    )
        length = max(length, t)
    meter = next(iter(meters), (4, 4))
    if not meter_at_zero and meter != (4, 4):
        raise ValueError("Specify a fixed MIDI meter from beat 0")
    if len(meters) > 1 or not (1 <= meter[0] <= 16 and meter[1] in (2, 4, 8, 16)):
        raise ValueError("Use a single supported MIDI meter")
    if len(tempi) > 1:
        raise ValueError("Tempo maps are not yet supported")
    return (
        mido.tempo2bpm(next(iter(tempi), 500000)),
        tracks,
        {
            "meter": list(meter),
            "length_beats": length / midi.ticks_per_beat,
            "scope": "Notes, fixed meter and one tempo. No CC, program or pitch bend.",
        },
    )


def read_music(path, number=None):
    suffix = path.suffix.lower()
    if suffix == ".flp":
        return fl_pattern(path, number)
    if suffix == ".als":
        return als_clip(path, number)
    if suffix in (".mid", ".midi"):
        return midi_tracks(path)
    raise ValueError("Choose .mid, .midi, .flp or .als")


def write_score(folder, bpm, sections, tracks, meter=(4, 4)):
    """Type-1 MIDI and a DAWproject 1.0 notes arrangement with matching beats."""
    midi = mido.MidiFile(type=1, ticks_per_beat=960)
    header = midi.add_track("Conductor")
    header.append(mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)))
    header.append(mido.MetaMessage("time_signature", numerator=meter[0], denominator=meter[1]))
    previous = 0
    for label, start in sections:
        now = round(start * 960)
        header.append(
            mido.MetaMessage(
                "marker", text=label.encode("ascii", "replace").decode(), time=now - previous
            )
        )
        previous = now
    el = ET.SubElement
    project = ET.Element("Project", version="1.0")
    el(project, "Application", name="VSTudio MCPs", version="0.3")
    transport = el(project, "Transport")
    el(
        transport,
        "Tempo",
        id="tempo",
        name="Tempo",
        unit="bpm",
        value=str(bpm),
        min="20",
        max="666",
    )
    el(transport, "TimeSignature", id="sig", numerator=str(meter[0]), denominator=str(meter[1]))
    structure = el(project, "Structure")
    arr = el(project, "Arrangement", id="arr")
    lanes = el(arr, "Lanes", id="lanes", timeUnit="beats")
    channels = [*range(9), *range(10, 16)]
    melodic = 0
    for i, (name, notes, voice, beats) in enumerate(tracks):
        port = melodic // 15 if voice != "kit" else i // 16
        channel = 9 if voice == "kit" else channels[melodic % 15]
        if voice != "kit":
            melodic += 1
        track = midi.add_track(name.encode("ascii", "replace").decode())
        if port:
            track.append(mido.MetaMessage("midi_port", port=port))
        events = []
        tr = el(structure, "Track", id=f"t{i}", name=name, contentType="notes", loaded="true")
        el(tr, "Channel", id=f"c{i}", audioChannels="2", role="regular", destination="master")
        clips = el(el(lanes, "Lanes", track=f"t{i}", id=f"l{i}"), "Clips", id=f"clips{i}")
        group = el(
            el(clips, "Clip", time="0", duration=str(beats), playStart="0"), "Notes", id=f"n{i}"
        )
        for pitch, b, d, vel in notes:
            on = round(b * 960)
            events.extend([(on, 1, pitch, vel), (max(on + 1, round((b + d) * 960)), 0, pitch, 0)])
            el(
                group,
                "Note",
                time=str(b),
                duration=str(d),
                channel=str(channel),
                key=str(pitch),
                vel=str(vel / 127),
            )
        prev = 0
        for now, on, pitch, vel in sorted(events):
            track.append(
                mido.Message(
                    "note_on" if on else "note_off",
                    channel=channel,
                    note=pitch,
                    velocity=vel,
                    time=now - prev,
                )
            )
            prev = now
        track.append(mido.MetaMessage("end_of_track", time=max(0, round(beats * 960) - prev)))
    master = el(structure, "Track", id="masterTrack", name="Master", contentType="audio notes")
    el(master, "Channel", id="master", audioChannels="2", role="master")
    midi.save(folder / "score.mid")
    with ZipFile(folder / "score.dawproject", "w", ZIP_DEFLATED) as archive:
        archive.writestr(
            "project.xml", ET.tostring(project, encoding="utf-8", xml_declaration=True)
        )
        archive.writestr("metadata.xml", b"<MetaData><Title>VSTudio</Title></MetaData>")
