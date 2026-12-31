---
name: vstudio-amapiano
description: Try an amapiano-inspired log-drum reply against piano stabs and a soft shaker pocket.
---

# Amapiano

Let the piano finish a short chord before a low, pitched percussion
answer. Use the log lane as a scratch placement guide. Replace it with
a tuned drum sound if available. Audition its lowest hit with the kick,
and let the shaker carry the empty beat between figures.

**Listening question.** Can the log-drum response stay melodic while leaving a clean hole for the kick?

The [editable pattern](assets/pattern.json) is one original F minor study at 112 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **lead**, **log**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"amapiano","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"amapiano","roles":["chords","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
