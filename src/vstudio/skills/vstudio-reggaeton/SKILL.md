---
name: vstudio-reggaeton
description: Write a reggaeton-inspired beat with a dembow pulse, clipped offbeat chords and a low melodic reply.
---

# Reggaeton

Balance the snare pickup against the following kick. Keep the two
halves recognizable and vary the final rim to lead into the hook.
Try a short, single-register pluck before layering a second chord
instrument. Keep the low reply out of the singer’s pickup.

**Listening question.** Is the recurring snare pickup identifiable even beneath the hook?

The [editable pattern](assets/pattern.json) is one original C minor study at 94 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **rim**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"reggaeton","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"reggaeton","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
