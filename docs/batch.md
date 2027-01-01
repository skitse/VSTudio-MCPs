# Batch plugin edits, hear the mix

Keep the DAW you like. Compare a few **coherent mixes** while listening for several
different things in each. No need to enumerate every combination of knobs.

Try `uv run vstudio batch examples/batch-mix.json` or send the contents of
[the example](../examples/batch-mix.json) as the `plan` argument to the MCP tool `batch`.
It uses the built-in audio and effects. The CLI writes files and prints a timeline.
MCP also returns an audio block if the listening selection fits the inline budget.

Use [preflight](controls.md) to try local parameter settings and see their readback before printing.

## Start with existing stems

```json
{
  "plan": {
    "revision": "0123456789abcdef",
    "seconds": 4,
    "offset": 4,
    "mixes": {
      "current": {},
      "brighter": {
        "Bass": {"db": -2},
        "Lead": {"chain":[{"plugin":"@drive","params":{"drive_db":4}}],"db":-3}
      },
      "tighter": {
        "Bass": {"db": -1},
        "Drums": {"chain":[{"plugin":"OTT.vst3","params":{"depth":23}}]}
      }
    },
    "points": [
      {"start":0.1,"end":1.1,"tracks":["Bass","Drums"],"cue":"Is the bass entry clear behind the kick?"},
      {"start":1.4,"end":2.6,"tracks":["Lead"],"cue":"Is the reply still audible?"},
      {"start":2.5,"end":4,"cue":"Does the tail run over the next beat?"}
    ]
  }
}
```

Use a real `arrange` revision or use `tracks` with named inputs. Revision stems already
contain the earlier effects and gains. New stages process these printed stems. Nothing is
written into your open DAW. Omit the OTT example if it is not installed.

For musically aligned comparisons, use `first` and `bars` instead of `seconds` and `offset`.
Bar positions are absolute within the song, even when the printed WAV starts midway through
the arrangement. Seconds are relative to the printed WAV. For a revision, the project BPM
applies unless you specify a BPM for additional MIDI. An out-of-range request is rejected
before any external job starts. See [Relay Bloom](layers.md) for a working example.
A printed return stays as it was when the arrangement was rendered. Recalculate its sends
by branching the arrangement.

A track accepts `source`, `chain`, `db`, `pan`, `mute`, optional `offset` and MIDI `notes`.
Source choices are the [play sources](listening.md) plus provider WAVs. Use an existing
song, your own allowed file paths or e.g. `{"rhythm":{"source":"drums"},"lead":{"source":"lead"}}`.
Mix overrides only change named tracks. Replace a chain or adjust just one stage with
`{"knobs":{"0":{"depth":25}}}`. Stage indices start at zero. Each scene is one complete
configuration. Use `play` for independent parameter grids.

The host shares equal signal prefixes across tracks, processes serial chains in order and
distributes independent stages across workers. Identical paths through the graph share a
print, even when gain and pan differ. A mix sums the printed audio in float32 with its
relative track levels intact. Only **after summing** are full mixes loudness matched for
listening. Use `match:false` for gain comparisons. The common listening peak trim does
not change stored stems or full mixes. Raw float levels can exceed full scale.

## Ask a second question without rerunning the synth

Points are time ranges in seconds relative to the excerpt. Their track names guide attention
without muting anything in the default full-mix reel. Read the timeline and add the point
offset to a letter's start time. A single stereo file is enough for several listening questions.

```json
{"plan":{"recall":"0123456789abcdef","slots":["A","C"],"listen":"points"}}
```

- `mix`: compare complete mixes in your chosen order.
- `points`: replay the specified windows in context. A/2 means the second point in mix A.
- `solo`: sum just the stems named at each point, retaining their relative balance. Give
  every point a track list. Override `points` when recalling to choose a different question.

The return includes the run ID, timing, render/cache counts, and local folder. Use
`choose(run=...,winner="B")` to reveal names and overrides or `play(source="RUN:B")`
to process the chosen mix. A run keeps immutable WAV prints and an explicit gain map in
`run.json`; recall generates a separate reel. Blind mode withholds the mapping in the
response. Leave the manifest closed until you vote.

## Pass files between jobs

[Run a four-provider example](connections.md#move-midi-to-a-synth-and-two-analysers-in-one-request).
Within `args`, use `$file:1` for the first call in the current job, or
`$from:notes:1` for the first call in a job named `notes`. Select a specific
file with a final index if there are several. The receiver gets a copy of staged media.
Use `report:true` on a job for compact analysis alongside the final mix.

## Several MCPs, one decision

```json
{
  "plan": {
    "jobs": {
      "notes": {"module":"daw","calls":[{"tool":"@song"}]},
      "sound": {"module":"muser","calls":[{"tool":"@render","args":{"instrument":"synth.poly","hold_seconds":2.0,"out_dir":"$out"}}]}
    }
  }
}
```

When rendering mixes, use e.g. `"tracks":{"Top":{"source":"$sound:1"},"Beat":{"source":"drums"}}`
plus `"seconds":1.5`. File indices start at 1 within the job. `$sound` also works for
a single output. Calls in one job stay ordered. Independent providers run concurrently.
Operations addressing the same provider or shared DAW are serialized. Configure
`resource = "my-project"` for other tools sharing that resource. The operation allowlist
is checked for all jobs before launch. Downstream failures stop that lane and suppress
the mix. Completed jobs are not rolled back. Never retry a DAW edit without checking state.

## Resources

Configure top-level settings in `~/.config/vstudio-mcps/config.toml` before any TOML tables.
Defaults are `provider_slots = 3`, `workers = 2`, `inline_seconds = 36`,
`batch_track_seconds = 1200`. The last estimates the cost of
(unique unmuted audio prints + mix files) × seconds. Identical paths with different volume
or pan reuse audio. CPU work for summing each mix still scales with track count. Exceeding the inline limit keeps full mix files on disk
and returns a hint to recall a subset, avoiding an oversized response. The server does
not decide which mix is best. Check [provider policy](modules.md) before granting access.
