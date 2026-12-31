---
name: vstudio-dance-pop
description: Make a vocal-friendly dance-pop chorus with a steady kick, clipped piano stabs and a small repeated hook.
---

# Dance Pop

Place the short chord after the kick. Check whether the final offbeat
leaves space for the next lyric. Carry one repeated hook note across a
harmony change, then answer with a new rhythm. If a drop needs more
energy, try adding only the offbeat hat and a high reply first.

**Listening question.** Does the chorus sound bigger even with the lead at exactly the same level?

The [editable pattern](assets/pattern.json) is one original A minor study at 121 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **shake**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"dance-pop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"dance-pop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
