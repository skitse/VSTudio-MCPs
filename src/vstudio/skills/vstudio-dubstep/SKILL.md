---
name: vstudio-dubstep
description: Build a half-time dubstep call and response, leaving separate space for sub, mid-bass and the backbeat.
---

# Dubstep

Keep the sub line restrained while the middle register answers with
different lengths. Leave a cut around the snare. Test muting the response
to see whether the main phrase still works. A wider mid layer can add
motion, but audition the combined low end in mono before committing
to your own plugin patch.

**Listening question.** Does the response sound distinct from the call even when the two layers play at similar levels?

The [editable pattern](assets/pattern.json) is one original F minor study at 140 BPM.
Its roles are **kick**, **snare**, **hats**, **sub**, **call**, **response**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"dubstep","roles":["kick","snare","hats"]}]}
```

To borrow just the sub and call for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"dubstep","roles":["sub","call"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
