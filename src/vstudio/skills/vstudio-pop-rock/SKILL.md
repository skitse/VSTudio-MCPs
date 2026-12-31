---
name: vstudio-pop-rock
description: Arrange a pop-rock rhythm section and contrasting guitar replies for a sung chorus.
---

# Pop Rock

Place the rhythm guitar slightly to one side and let the second guitar
answer across the stereo field. Give the bass a pickup that the kick
does not double. Move from closed hats into a crash on a section change.
Use actual guitar takes for the final performance when available.

**Listening question.** Does the band leave clear room in the middle for the singer?

The [editable pattern](assets/pattern.json) is one original G major study at 128 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **chords**, **bass**, **lead**, **crash**, **guitar**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"pop-rock","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"pop-rock","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
