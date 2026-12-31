---
name: vstudio-big-room
description: Make a big-room drop with a simple monophonic hook, a strong low hit and audible negative space.
---

# Big Room

Compare the hook as a low whistle against a bright stack. Leave the
space after the first call empty before trying any answer. If the kick
already has a pitched tail, audition it against the bass in isolation.
Try the final half-beat with only the pickup.

**Listening question.** Is the rhythm of the hook obvious before you hear the second bar?

The [editable pattern](assets/pattern.json) is one original F minor study at 130 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **lead**, **impact**, **turn**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"big-room","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"big-room","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
