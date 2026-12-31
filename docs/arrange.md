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
The voices `kit`, `bass`, `keys` and `pluck` are built in and accept effect chains.
Each stage uses the same plugin/member/params as [play](listening.md), with fixed parameters.
Try variants separately on the exported stems. You can use `play` on the local WAV
from a previous revision. Use `module` for additional plugin-specific features.

For local files put `project_roots = ["~/Music/Sketches"]` **above** any tables in
`~/.config/vstudio-mcps/config.toml`, then pass `project` as a full file path.
The original remains untouched. Imported parts use simple placeholder instruments.

| Input | Scope |
|---|---|
| MIDI type 0/1 | Single tempo, 4/4 notes grouped by track and MIDI channel. Channel 10 gets the kit. No controller or patch reconstruction |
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
At unchanged tempo and structure, identical tracks reuse the previous stems. Chains on
edited tracks rerender in full to keep tails and dynamics. Use a new sketch for a fresh
render if external samples or plugin state changed.

## Open the output in another DAW

- `score.mid`: type 1, 960 PPQ, section markers, separate tracks. Non-ASCII MIDI names use substitutions.
- `score.dawproject`: editable notes and tracks in the [open format](https://github.com/bitwig/dawproject).
  XML checked against [Project.xsd](https://github.com/bitwig/dawproject/blob/ee4dcdde75940f30e14e55401a26955a58b8322b/Project.xsd).
  It carries the score. No vendor plugin state is embedded. Import into each target DAW still needs testing.
- `stem-*.wav` and `mix.wav`: stereo float32 at 44.1 kHz, starting at zero. Import stems at
  unity gain with warping off. Keep playback volume down. Peaks above 1.0 are possible in
  float exports. Check `mix_peak`. The preview has its own peak trim.
- `song.json`, `manifest.json` and `timeline.png`: source, parent ID, file map and picture.

Current bounds: 16 tracks, 4/4, one tempo, 128 bars, 180 seconds and 720 total track-seconds.
Preview up to 16 bars / 36 seconds. Time maps, audio clip editing, buses and reversible
live writes are roadmap items. Files and paths are local to the configured workspace.
