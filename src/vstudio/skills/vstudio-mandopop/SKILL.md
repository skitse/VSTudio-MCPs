---
name: vstudio-mandopop
description: Arrange a Mandarin pop ballad with restrained piano, a singable line and space for the cadence of lyrics.
---

# Mandopop

Let the actual lyric and its spoken emphasis decide which syllables can
hold a note. Try a pickup into a sustained vowel. Move the piano answer
to the space after the vocal. On a second chorus widen the strings while
leaving the phrase ending exposed. Test the lead an octave lower against
a real singer’s range before fixing the key.

**Listening question.** Can the line end naturally before the piano replies, without rushing the final word?

The [editable pattern](assets/pattern.json) is one original G major study at 78 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **piano**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"mandopop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"mandopop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
