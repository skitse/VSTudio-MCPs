---
name: vstudio-trap
description: Produce a trap beat with 808 space, half-time snare, varying hat density and a spare melodic loop.
---

# Trap

Test the bass tail at a low monitoring level. Retrigger it deliberately
when the pitch changes and leave room for the snare. Place the short hat
roll before a gap, with a velocity slope rather than identical hits.
Use the open space to judge whether a vocal can sit in the middle.

**Listening question.** Can the 808 be followed after the kick without covering the next syllable?

The [editable pattern](assets/pattern.json) is one original F minor study at 144 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **open**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"trap","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"trap","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
