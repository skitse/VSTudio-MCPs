---
name: vstudio-psytrance
description: Program a rolling psytrance low end with a tightly gated three-note cell and shifting high percussion.
---

# Psytrance

The repeating bass cell begins one sixteenth after the kick. Shorten
its release until the next downbeat has space, then use velocity to
emphasize the middle of the cell. Let the percussion move independently.
Compare the kick and bass alone against the full phrase before making
a timing change. A new synth envelope can change the effective gap.

**Listening question.** Listen for a separate attack on each bass note, especially the first one after a kick.

The [editable pattern](assets/pattern.json) is one original F minor study at 145 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **perc**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"psytrance","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and perc for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"psytrance","roles":["bass","perc"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
