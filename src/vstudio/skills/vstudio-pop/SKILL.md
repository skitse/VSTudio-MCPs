---
name: vstudio-pop
description: Shape a compact pop verse or chorus around a vocal hook. Use when a refrain needs a clear melodic identity and contrast.
---

# Pop

Try a pickup, a held syllable and an answer that falls rather than repeating
the exact pitch contour. Move the harmony on a held melody note to find a
lift that needs no extra percussion. Reserve one beat without a lead at the
end of the phrase. For a verse, try the bass and piano alone under the voice.

**Listening question.** Can the pickup still be heard on a phone speaker when the piano comes in?

The [editable pattern](assets/pattern.json) is one original C major study at 106 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"pop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"pop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
