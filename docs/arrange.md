# Arrange a song with a listening model

`arrange` creates a local revision. It returns the track summary, a PNG of the notes
and waveform envelopes, and a stereo WAV of the bars outlined in yellow. Pass
`inline:false` to keep both media files local. The CLI writes the same project files.

```sh
uv run vstudio arrange
uv run vstudio arrange --plan examples/original.json
```

One good first prompt: “Play the eight-bar sketch. Does the bass entrance crowd the
kick at bar 3? Listen to bars 3–4, then give the bass another quarter beat of space
on the first note. Keep the other tracks. Let me hear it before doing more.”

## Start or import

Call `arrange({})` for the demo. To make your own song, pass both sections and tracks.
Section values count bars. A part loops every `beats` inside its section. Notes are
[pitch, beat from zero, duration in beats, MIDI velocity]. No part means silence.
Use the same insertion order for section names as the desired playback order.

```json
{"changes":{"bpm":128,"sections":{"Intro":2,"Hook":4},"tracks":{
  "Kick":{"voice":"kit","parts":{"Hook":{"beats":1,"notes":[[36,0,0.25,108]]}}},
  "Bass":{"voice":"bass","parts":{"Hook":{"beats":2,"notes":[[36,0.5,0.4,92],[43,1.5,0.4,85]]}}},
  "Top":{"voice":"pluck","parts":{"Intro":{"beats":4,"notes":[[60,0,1,90],[67,2,1,90]]}}}
}}}
```

Use `voice:"plugin"` and a chain starting with an installed instrument for MIDI synthesis.
Use the built-in `kit`, `bass`, `keys`, `pluck`, `sub`, `reese`, `pad`, `stack`, `rise`, `pulse`,
`glass`, `piano`, `electric`, `marimba`, `guitar`, `brass`, `organ`, `strings` or `cowbell` as sketch
instruments. They accept effect chains. With `voice:"sample"`, give
`"sample":{"path":"/trusted/drum.wav","root":60,"offset":0,"seconds":2,"gated":false}`
and configure `audio_roots`. This plays one mono or stereo sample by resampling around
its root note. Pitch and length change together. Gated mode cuts playback to note length.
Each stage uses the same plugin/member/params as [play](listening.md), with fixed parameters.
Try variants separately on the exported stems. You can use `play` on the local WAV
from a previous revision. Use `module` for additional plugin-specific features.

For local files put `project_roots = ["~/Music/Sketches"]` **above** any tables in
`~/.config/vstudio-mcps/config.toml`, then pass `project` as a full file path.
The original remains untouched. Imported parts use simple placeholder instruments.

| Input | Scope |
|---|---|
| MIDI type 0/1 | Single tempo, one fixed meter, notes grouped by track and MIDI channel. Channel 10 gets the kit. No controller or patch reconstruction |
| FL Studio .flp | One pattern by native ID (`number`), grouped by rack channel. The default is the first with notes. No playlist, automation, slides or plugin reconstruction |
| Ableton Live .als | One MIDI clip by 1-based order in the set XML. Enabled note events only. No loop expansion or audio tracks |
| Live bridges | [Read notes from Live, FL or Cubase](daws.md). Requires separate installation and permission |

## Revise a specific bar

Use the returned ID. Objects merge recursively, arrays replace, null removes a field.
Version history is local. The original stays available for A/B checks.

```json
{"revision":"0123456789abcdef","changes":{"sections":{"Hook":12},"tracks":{"Bass":{"db":-11}}},
 "punches":[{"track":"Bass","first":9,"bars":1,"notes":[[29,0.5,0.4,100],[36,2.5,0.5,89]]}],
 "first":9,"bars":2}
```

Each punch replaces **onsets** in 1-based bars and expands the affected section's loop into
explicit notes. An earlier held note can ring into that range. Changes to section lengths
happen first. A track with a punched section now repeats at the expanded pattern length.
When tempo, meter, structure and mix controls match and the old print covers the
requested range, identical tracks reuse their previous stems. Changed tracks print in the new
render region. Local sample tracks always reread the file. Returns are recomputed. Use a new sketch for a fresh
render if external samples or plugin state changed.

## Open the output in another DAW

- `score.mid`: type 1, 960 PPQ, section markers, separate tracks. Non-ASCII MIDI names use substitutions.
- `score.dawproject`: editable notes and tracks in the [open format](https://github.com/bitwig/dawproject).
  XML checked against [Project.xsd](https://github.com/bitwig/dawproject/blob/ee4dcdde75940f30e14e55401a26955a58b8322b/Project.xsd).
  It carries the score. No vendor plugin state is embedded. Import into each target DAW still needs testing.
- `stem-*.wav` and `mix.wav`: stereo float32 at 44.1 kHz, all aligned to the print start.
  Import at the manifest’s `start_frame` with unity gain with warping off. Keep playback volume down. Peaks above 1.0 are possible in
  float exports. Check `mix_peak`. The preview has its own peak trim.
- `song.json`, `manifest.json` and `timeline.png`: source, parent ID, file map and picture.

## Work on long, layered electronic songs

Choose one fixed meter, e.g. `"meter":[7,8]`. Note times, lengths and gain curves count
quarter notes. In 7/8 each bar contains 3.5 such beats. Importing a time-signature or
tempo map requires simplifying it first. Use up to 256 note tracks, 32 stereo returns,
256 sections, 1,024 total bars and 300,000 expanded notes within the per-track and
polyphony limits. The [layering guide](layers.md) shows a 144-bar original song.

| Mode | What gets printed |
|---|---|
| `auto` | Whole song for up to 180 seconds and 720 track-seconds by default. Larger sessions switch to the requested bars |
| `window` | Audio for `first` through `first + bars - 1`, measured from bar 1. Retains the entire score and arrangement |
| `full` | Full-length mix and stems. The inline preview still covers only the chosen bars |
| `score` | Full MIDI and DAWproject plus a timeline image. No WAV or plugin rendering |

For an exact full-song tail, render the full song. Windowed tracks warm up with up to one
prior bar. A plugin can start in a different state. Return effects start at the window
boundary. An earlier held synth note can be retriggered at the pre-roll boundary. Print
a wider region around the target when needed. A track's floating-point WAV already
includes the common 0.5 trim. Return stems include send gain and return processing.
Summing the outputs at unity reconstructs the saved mix.

Use `focus:["Drums","Reese"]` to show particular groups or tracks on the timeline.
`focus` changes the view, keeping all audible parts in context. For more than 16 tracks,
read additional rows via `discover(revision="…", query="Low", start=0)` or open
`manifest.json`. To compare versions by bar number see [batch](batch.md).

### Group levels, automation, ducking and returns

A group shares level, pan, mute and gain/duck controls across the assigned tracks.
For example, add this `changes` object to the [short example above](#start-or-import).

```json
{
  "changes": {
    "tracks":{"Bass":{"group":"Low"}},
    "groups":{"Low":{"gain":[[0,-4],[8,0],[22,-1]],"duck":{"source":"Kick","pitch":36,"depth_db":6,"release":0.7}}},
    "returns":{"Echo":{"sends":{"Top":-10},"chain":[{"plugin":"@delay","params":{"delay_seconds":0.35,"mix":1.0}}]}}
  }
}
```

`gain` interpolates dB between increasing [absolute beat, dB] points, holding the first
and last values outside the interval. `duck` follows MIDI onsets on the source track.
`release` is in beats. This envelope does not measure an audio sidechain. Returns sum named,
post-fader sends with independent gains in dB. Use a fully wet chain when you want only the
effect on the return. No feedback between buses, arbitrary plugin parameter automation or
latency compensation is assumed.

Set `auto_track_seconds` or `export_track_seconds` in the top level of the TOML file.
The latter defaults to 12,000 seconds across tracks, returns and mix, up to 72,000.
A single audio print is limited to 600 seconds including pre-roll. Select a shorter
window or work score-only for longer material. For audio previews above 36 seconds use
`inline:false`. The complete files remain on your machine.
