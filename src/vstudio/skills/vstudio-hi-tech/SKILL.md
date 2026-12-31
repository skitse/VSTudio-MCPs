---
name: vstudio-hi-tech
description: Arrange fast Hi-Tech electronic phrases with kick and bass interlock, staccato octave gestures and tiny stop-time transitions.
---

# Hi-Tech

Place the kick first. The bass occupies short gaps after it. This pattern
drops its last subdivision before the turn, which gives the downbeat a clean edge.
Build a second voice from bright, intermittent pulses. Test reducing the density
of only that voice before raising the tempo. Move a laser or snare fill into an
existing gap and let the kick stay the reference point.

**Listening question.** Is the low line still a sequence of separate notes? Check the tiny rest before the downbeat at half listening level.

The [editable pattern](assets/pattern.json) is one original F minor study at 174 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **bass**, **arp**, **laser**, **fill**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"hi-tech","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and arp for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"hi-tech","roles":["bass","arp"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
