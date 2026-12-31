---
name: vstudio-breakcore
description: Slice a fast break into unstable drum phrases while keeping a recognizable pulse and a contrasting melodic anchor.
---

# Breakcore

Use the snare as a landmark. Follow one unbroken bar with a displaced
reply and a compressed pickup. The fill role offsets its fastest notes
against the main drum lane, so try it instead of the hats for a bar.
Repeated tiny gaps often read more clearly than another subdivision.
Leave space before a tempo illusion resolves.

**Listening question.** Does the last flurry lead into the next kick, or consume its attack?

The [editable pattern](assets/pattern.json) is one original F minor study at 182 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **fill**, **ride**, **bass**, **pad**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"breakcore","roles":["kick","snare","hats"]}]}
```

To borrow just the fill and ride for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"breakcore","roles":["fill","ride"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
