---
name: vstudio-deep-house
description: Build a deep house pocket with restrained low notes, offbeat hats and suspended electric keys.
---

# Deep House

Keep the bass phrase compact enough to survive a longer kick.
A chord that arrives late and hangs over the next downbeat can suggest
swing without moving the kick itself. Try omitting alternate top notes.
Test whether the chord tails still define the harmony at quiet volume.

**Listening question.** Is the last chord tail audible without clouding the next bass entrance?

The [editable pattern](assets/pattern.json) is one original C minor study at 121 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **brush**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"deep-house","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"deep-house","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
