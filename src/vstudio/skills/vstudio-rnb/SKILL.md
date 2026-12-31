---
name: vstudio-rnb
description: Create a contemporary R&B pocket using soft extensions, delayed rim accents and a restrained response to a vocal line.
---

# Contemporary R&B

Let a common upper voice tie two extended chords together. Contrast a
late rim with an on-grid kick. The muted pickup before the snare should
feel like breath rather than another backbeat. Try omitting the upper
answer wherever it competes with the words.

**Listening question.** Do the bass and electric keys leave the vocalist a clear entrance on beat two?

The [editable pattern](assets/pattern.json) is one original C major study at 84 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **reply**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"rnb","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"rnb","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
