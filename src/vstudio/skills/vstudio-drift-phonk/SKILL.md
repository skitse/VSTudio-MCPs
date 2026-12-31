---
name: vstudio-drift-phonk
description: Sketch a drift phonk loop using a pitched cowbell hook and a gritty bass response.
---

# Drift Phonk

Separate the bell attack from its pitched body. Transpose the answer
by an octave and vary its last note while keeping the kick pattern.
Assess the bass and hats with distortion level matched. A clearer
rhythmic contour often helps more than another clipped layer.

**Listening question.** Can you follow the cowbell contour while the distorted bass is loud?

The [editable pattern](assets/pattern.json) is one original F minor study at 156 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **lead**, **rim**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"drift-phonk","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"drift-phonk","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
