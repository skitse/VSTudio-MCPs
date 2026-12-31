---
name: vstudio-progressive-house
description: Build a progressive house lift using long harmonic anchors and a hook that can survive both the breakdown and drop.
---

# Progressive House

Let the top note outline the refrain. Take the bass out for one phrase
to test how much momentum comes from the arpeggio alone. Try a wider
chord voice only on the second pass. The downbeat after the break should
restore the low register rather than add another unrelated melody.

**Listening question.** Does the arpeggio carry the lift without masking the first note of each chord?

The [editable pattern](assets/pattern.json) is one original A minor study at 128 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **arp**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"progressive-house","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"progressive-house","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
