---
name: vstudio-house
description: Shape a house groove around a quarter-note kick, a moving bass and a piano answer. Use for a dancefloor pulse that needs a hook.
---

# House

Let the open hat answer each kick. Anticipate one piano stab just before
the expected offbeat, then leave another position empty. Solo kick and
bass to check the release, and bring the clap back at the same level to
judge whether the groove still swings.

**Listening question.** Does the piano answer the bass or obscure the clap?

The [editable pattern](assets/pattern.json) is one original F minor study at 124 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **open**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"house","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"house","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
