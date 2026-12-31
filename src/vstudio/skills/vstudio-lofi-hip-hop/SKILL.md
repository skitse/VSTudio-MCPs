---
name: vstudio-lofi-hip-hop
description: Write a relaxed lo-fi hip-hop or chillhop phrase with soft electric keys, understated drums and human timing.
---

# Lo-fi Hip-Hop

Set the chord hand a few milliseconds behind the kick. Vary individual
chord velocities so the extension does not always speak first. Try a soft
bass pickup before the bar turns around. Listen for the pocket before
adding tape noise or a low-pass effect.

**Listening question.** Does the delayed chord support the snare or sound like a timing mistake?

The [editable pattern](assets/pattern.json) is one original C major study at 79 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"lofi-hip-hop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"lofi-hip-hop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
