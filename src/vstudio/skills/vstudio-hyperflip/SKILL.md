---
name: vstudio-hyperflip
description: Compose chopped, syncopated hyperflip hooks with fragile high notes, abrupt space and short pitch jumps. Use for an edit or a contrasting hook.
---

# Hyperflip

Choose a small recurring contour before adding cuts. Leave one note
missing where an echo or the listener can supply it. The high reply can
jump an octave, but let it end early so the following bass hit owns the
downbeat. Try the flip part with the original hook muted and together.
Keep whichever version makes the rest feel deliberate. Replace the scratch
tones with your own cleared chops if the source already has a strong identity.

**Listening question.** Can you sing the hook after the edits? Does the cut before beat four feel intentional?

The [editable pattern](assets/pattern.json) is one original F minor study at 168 BPM.
Its roles are **kick**, **snare**, **hats**, **bass**, **lead**, **flip**, **chords**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"hyperflip","roles":["kick","snare","hats"]}]}
```

To borrow just the bass and lead for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"hyperflip","roles":["bass","lead"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
