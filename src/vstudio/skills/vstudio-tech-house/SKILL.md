---
name: vstudio-tech-house
description: Make a lean tech-house beat with a short bass cell and late rim percussion.
---

# Tech House

Keep the low line recognizable across both bars, then alter the last
two notes of the second pass. Place the rim answer around the open hat,
not directly on it. Test deleting one kick-adjacent note to hear whether
the low end becomes more assertive.

**Listening question.** Can you pick out the changed last bass note when all percussion is playing?

The [editable pattern](assets/pattern.json) is one original F minor study at 128 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **bass**, **lead**, **rim**, **open**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"tech-house","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"tech-house","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
