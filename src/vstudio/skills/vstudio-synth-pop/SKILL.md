---
name: vstudio-synth-pop
description: Build a synth-pop groove with alternating octaves, a glassy arpeggio and sustained melodic keys.
---

# Synth-Pop

Try a short octave pulse before adding wide pads. The bass can establish
the chord changes by itself. Keep the arpeggio lighter on the strong beat
and let one of its notes carry into the next chord. Compare a bright
lead with a softer patch while holding the octave rhythm constant.

**Listening question.** Can the held melody sit above the eighth-note bass without a second lead layer?

The [editable pattern](assets/pattern.json) is one original A minor study at 114 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **arp**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"synth-pop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"synth-pop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
