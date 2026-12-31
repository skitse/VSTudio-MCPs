---
name: vstudio-boom-bap
description: Program a boom-bap loop with a loose snare, chopped chord stabs and a bass that answers the kick.
---

# Boom Bap

Shape the backbeat with a slight delay and leave the kick closer to
the grid. Try an early pickup that lands against a late piano stab.
Give each retrigger a different length. For a sample-based version,
keep the timing while replacing the keys with a cleared chord shot.

**Listening question.** Does the groove still feel intentional once the hats are muted?

The [editable pattern](assets/pattern.json) is one original C minor study at 92 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **chords**, **bass**, **brass**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"boom-bap","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"boom-bap","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
