---
name: vstudio-trance
description: Design an uplifting trance progression with an offbeat bass and a bright arpeggio that belongs to the harmony.
---

# Trance

Build an arpeggio from the chord tones and save the high note for
the response. Let the low notes stop short of the kick. Compare an
open pad against brief chord swells. Keep a common melodic fragment
across changes in brightness to make the break feel connected.

**Listening question.** Can the bass and kick be followed individually underneath the upper arpeggio?

The [editable pattern](assets/pattern.json) is one original A minor study at 138 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **arp**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"trance","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"trance","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
