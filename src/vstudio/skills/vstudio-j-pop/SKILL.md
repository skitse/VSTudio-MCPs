---
name: vstudio-j-pop
description: Build a rising J-Pop pre-chorus or a bright vocal hook with an independently moving bass and a guitar response.
---

# J-Pop

Give the bass small approaches into the next root while the melody reaches
up. Compare a close piano voicing against a brighter strum. Save a gap
for the guitar answer after the highest vocal note. A drum fill can
signal a new section without forcing a key change.

**Listening question.** Does the leap into the second bar feel supported by the moving bass rather than crowded?

The [editable pattern](assets/pattern.json) is one original C major study at 164 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **chords**, **bass**, **lead**, **guitar**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"j-pop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"j-pop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
