---
name: vstudio-disco
description: Arrange a disco passage with octave bass, lifted offbeats and a high string answer.
---

# Disco

Let the octave leap land after the kick. A short guitar cut between
open hats can add motion without another crash. Stagger a sustained
string reply over the chord change and let the next bass pickup
answer it. Compare the verse without the strings to hear the lift.

**Listening question.** Does the moving bass make the offbeat feel lighter without losing the downbeat?

The [editable pattern](assets/pattern.json) is one original A minor study at 119 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **open**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"disco","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"disco","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
