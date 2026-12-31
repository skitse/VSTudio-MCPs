---
name: vstudio-future-bass
description: Create breathing future bass chord swells, a half-time backbeat and a contrasting upper motif around an existing lead.
---

# Future Bass

Keep the top note of each chord singable on its own. Place the low note
on a separate lane so the chord can swell after a kick without dragging
the entire bass with it. Offset wide chord attacks or use an explicit note-keyed
duck. If the chord masks the vocal, try dropping its middle pitch on one
attack before turning the whole part down.

**Listening question.** Does each chord have a clear top note, and can the kick come through at the front of the swell?

The [editable pattern](assets/pattern.json) is one original F minor study at 150 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **chords**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"future-bass","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and chords for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"future-bass","roles":["bass","chords"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
