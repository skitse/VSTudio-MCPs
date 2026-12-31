---
name: vstudio-hardstyle
description: Shape hardstyle kick and pitched-tail interplay, reverse bass and a broad melodic answer in a drop.
---

# Hardstyle

Treat the first transient and pitched low tail as independently tunable
sounds. Keep pitch movement out of the click. Listen for a flam if an existing
kick already contains a long tail. Shorten the new bass part first. The
clipped timbre here is a scratch voice. Try your own kick before deciding
how much additional distortion the hook needs.

**Listening question.** Can you follow the kick pitch through the chord change? Check for doubling at each transient.

The [editable pattern](assets/pattern.json) is one original F minor study at 154 BPM.
Its roles are **kick**, **snare**, **hats**, **tail**, **lead**, **upbeat**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"hardstyle","roles":["kick","snare","hats"]}]}
```

To borrow just the tail and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"hardstyle","roles":["tail","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
