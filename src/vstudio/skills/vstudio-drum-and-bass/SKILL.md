---
name: vstudio-drum-and-bass
description: Write a drum and bass break, syncopated Reese bass and higher pulse replies, or rework a rigid break into a rolling groove.
---

# Drum and Bass

Keep the main snare intelligible while the softer taps imply a faster pulse.
Compare the second kick against the expected straight beat. Move the bass
attack into the gap it leaves. The bass role carries a Reese sound and the answer is a higher pulse.
If you add a sub, keep the mid layer in a separate register. In the second bar, shorten one answer instead of
doubling the whole motif. Test the low pair alone, then hear the full mix.

**Listening question.** Does the second kick stay legible under the bass answer? Can the ghost hits stay quieter than the main snare?

The [editable pattern](assets/pattern.json) is one original F minor study at 172 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **ride**, **bass**, **answer**, **chords**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"drum-and-bass","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and answer for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"drum-and-bass","roles":["bass","answer"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
