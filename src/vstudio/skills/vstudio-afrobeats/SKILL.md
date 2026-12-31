---
name: vstudio-afrobeats
description: Try an Afrobeats-inspired guitar conversation with interlocking rim, shaker and a light rolling bass.
---

# Afrobeats

Keep the shaker subdivision continuous but change which hit speaks.
The rim and the kick should answer rather than mirror one another.
Put a guitar pickup across the bar and leave room under it. Follow the
specific reference groove if supplied; this is one pocket among many.

**Listening question.** Does the guitar phrase answer the rim without hiding the low-end bounce?

The [editable pattern](assets/pattern.json) is one original G major study at 103 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **bell**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"afrobeats","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"afrobeats","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
