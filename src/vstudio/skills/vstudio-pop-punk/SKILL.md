---
name: vstudio-pop-punk
description: Build a pop-punk rhythm guitar and bass sketch using muted eighths, an open chorus and a quick tom pickup.
---

# Pop Punk

Start with short, even guitar strokes. Turn the last two into longer
hits before the snare pickup. Let the bass approach the root from below
rather than constantly copying the guitar. Test the transition with a
single guitar before hard-panning alternate takes.

**Listening question.** Is the change from choked attacks to the open chord still obvious with the drums?

The [editable pattern](assets/pattern.json) is one original C major study at 176 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **bass**, **lead**, **guitar**, **tom**, **crash**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"pop-punk","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"pop-punk","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
