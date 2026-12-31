---
name: vstudio-k-pop
description: Design a K-Pop dance-break contrast or anti-drop with vocal-shaped responses, a stop and a contrasting bass texture.
---

# K-Pop

Divide the phrase into a group chant and a solo reply. Thin the bass
before the reply rather than running a riser under every entrance.
Try a dry unison hit, a short empty space, then a wider answer.
Check the edit in a full mix at the transition, not just in the loop.

**Listening question.** Does the unison stop leave enough space to hear the answer arrive?

The [editable pattern](assets/pattern.json) is one original F minor study at 118 BPM.
Its roles are **kick**, **snare**, **hats**, **chords**, **bass**, **lead**, **reply**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"k-pop","roles":["kick","snare","hats"]}]}
```

To borrow just the chords and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"k-pop","roles":["chords","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
