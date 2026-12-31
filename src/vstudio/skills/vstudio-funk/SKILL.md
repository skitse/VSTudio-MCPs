---
name: vstudio-funk
description: Write a syncopated funk rhythm section with muted guitar cuts, a mobile bass and short horn punctuation.
---

# Funk

Interlock the guitar’s short upstrokes with the bass rests. Give each
instrument a different sixteenth-note accent instead of stacking all
attacks. Test the riff without hats. The main pocket should still read.
Keep the horn answer short enough to get out before the pickup.

**Listening question.** Can the groove be understood from just the bass and muted guitar?

The [editable pattern](assets/pattern.json) is one original C minor study at 110 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **chords**, **bass**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"funk","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"funk","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
