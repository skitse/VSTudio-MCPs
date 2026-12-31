---
name: vstudio-melodic-techno
description: Develop melodic techno using gradual layer changes, offbeat low notes and a repeating arpeggio with a longer phase cycle.
---

# Melodic Techno

Keep a dependable four-beat anchor while a shorter motif crosses the
bar line. The 3-beat arp here returns to the same downbeat after three
bars of 4/4. Hear at least one turn of that cycle before deciding whether
it needs more notes. Automate the balance of a shadow layer for movement
and keep a recognizable pitch from the break into the return.

**Listening question.** Does the short arp sound like forward motion over the kick or does it obscure the downbeat?

The [editable pattern](assets/pattern.json) is one original F minor study at 126 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **arp**, **pad**, **ride**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"melodic-techno","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and arp for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"melodic-techno","roles":["bass","arp"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
