---
name: vstudio-jersey-club
description: Sketch a Jersey club bounce with a triplet kick pickup, sliced stabs and a short low call.
---

# Jersey Club

Use the three closely spaced kick hits as the gesture people remember.
Leave enough time for the kick decay. Move the answering chop to the
opposite side of the clap. A short mute before the second burst creates a
stronger re-entry without a tempo change.

**Listening question.** Do the three kick pickups sound separate at the end of each bar?

The [editable pattern](assets/pattern.json) is one original F minor study at 138 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **lead**, **cut**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"jersey-club","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"jersey-club","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
