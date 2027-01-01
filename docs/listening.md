# VST3 listening with an audio-capable AI

Start with one musical question. Do the hats crowd the kick? Can you still follow the
melody after the delay? Which bass survives the backing at a lower volume? Write down
what you hear before seeing the parameters. Let the musician choose.

## Call play

Supply one JSON object as the tool arguments. No installation-specific paths needed.

```json
{"profile":"echo","bed":"bed","bed_db":-9,"repeat":true}
```

The first result is a timeline of [letter, start second, end second] and a local WAV.
The second is a 24 kHz stereo audio block. If your client drops it, play the 44.1 kHz
master locally. For short clips listen once straight through, then focus on attacks and tails.

- Sources include `demo`, `drums`, `bed`, `lead`, `midi`, `repair` (synthetic faults), a previous `run_id:letter`, or an allowed local
  WAV, FLAC, AIFF, MP3 or OGG. Add `audio_roots = ["~/Music/My Excerpts"]` at the top of
  `~/.config/vstudio-mcps/config.toml`. Only grant folders you want exposed. Use an absolute
  path, and set `seconds` and `offset` to fit the excerpts. Offset applies to file inputs.
- Each take accepts its own source and ordered chain of up to six stages. `{}` is the dry
  control. `params` fixes a value and `sweep` tries every combination. Use the units in
  `discover`. Reserve the first position for a sound you want to keep. See [this full example](../examples/chain.json).
- Start an instrument chain with `source:"midi"`. Each note is [MIDI pitch, beat, length in beats,
  velocity]. BPM controls scheduled notes and the generated demo. A plugin's internal tempo,
  sidechain and transport can behave differently in the DAW.
- Supply a `reference` excerpt to hear it first. `bed` mixes a constant backing at `bed_db`
  relative to the solo, after matching. Compare against a backing without the auditioned part.

Example using a locally installed Serum 2:

```json
{
  "source":"midi","bpm":150,"seconds":2,
  "notes":[[65,0,0.4,102],[72,0.5,0.4,80],[75,1,0.9,94]],
  "takes":[{"chain":[{"plugin":"Serum2.vst3","member":"Serum 2","sweep":{"a_unison":[1,5,9]}}]}]
}
```

## Decide, or keep playing blind

Call `choose` with your actual run ID. Scores are optional. If supplied, give every letter
a score between 0 and 10, excluding the reference. The saved raw stem is the selected
render before matching and backing. The recipe and host readback are in the manifest.
Vendor-specific preset export is handled by dedicated helpers.

```json
{"run":"0123456789abcdef","winner":"B","note":"The second note still has a clean attack."}
```

To continue without revealing, send this to `play` directly:

```json
{"source":"0123456789abcdef:B","takes":[{},{"chain":[{"plugin":"@room","sweep":{"wet_level":[0.08,0.23]}}]}]}
```

## Why two kinds of repeats?

- `repeat:true` inserts a duplicate of a finished take when at least two remain. A large
  score gap suggests listening again. A single matching score cannot establish reliability.
- `audit:true` rerenders the shortlist through the host, bypassing cache. Check for
  variation in the plugin itself. Error in dB is 20 log10 of the waveform difference norm
  divided by the first render's norm, floored at −180 dB. Phase differences can produce
  large errors even when the sounds seem similar.

The server groups identical signal prefixes, caches 64 MiB of stage output, and defaults
to two local workers. Set `fresh:true` to bypass cached output. Up to 36 variants can be
tested. Exact duplicates after level matching collapse. Keep 1–8 takes with `limit`
(default 5). On overflow, preserve the first valid control, include a close reference
match if possible, then select for variety across spectral energy, envelope, crest and width.
These are listening suggestions, not quality scores. Each take lasts 0.5–10 seconds, with a
36-second reel budget including gaps. Solo targets are −20 LUFS before a shared sample-peak
trim. Silent or invalid takes are excluded. Check the failure count before deciding.
