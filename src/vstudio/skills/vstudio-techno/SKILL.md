---
name: vstudio-techno
description: Create a hypnotic techno loop through rotating accents, dark low-end movement and small contrasting timbres.
---

# Techno

Anchor the kick, then try a percussion cell that crosses the downbeat.
Use a single stab to mark a longer cycle. Test the body of the kick
against the low layer at equal listening loudness. If both ring in the
same place, shorten one before adding distortion.

**Listening question.** Can you hear a new percussion accent on the return without moving the main pulse?

The [editable pattern](assets/pattern.json) is one original F minor study at 136 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **lead**, **metal**, **open**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"techno","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"techno","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
