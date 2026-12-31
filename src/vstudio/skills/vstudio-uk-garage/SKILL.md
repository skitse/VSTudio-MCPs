---
name: vstudio-uk-garage
description: Build a two-step UK garage passage with staggered kicks, shuffled hats and short chord replies. Useful when a loop feels too square.
---

# UK Garage

Leave a hole where the second four-on-the-floor kick would fall. Let the
sub answer it. Move the lighter hat pickups a little later than the clap,
and compare that against a straight take over the same bass. This example
already has hand-placed hats. Extra swing is useful on straight imported notes.
If the groove feels busy, remove a chord before reducing the swing.

**Listening question.** Can you still tap the backbeat when the kick disappears? Listen for the last hat leading into the next bar.

The [editable pattern](assets/pattern.json) is one original F minor study at 134 BPM.
Its roles are **kick**, **snare**, **hats**, **ghost**, **rim**, **bass**, **chords**, **lead**. Keep the musician's tempo and
key when borrowing a role. Use `transpose` in semitones for pitched material, or take
only the rhythm. A style is a starting point. Revise the notes freely.

With VSTudio MCPs, pass this to `arrange` for the drum idea:

```json
{"layers":[{"style":"uk-garage","roles":["kick","snare","hats"]}]}
```

To borrow just the rim and bass for one section, substitute the actual revision ID
and section name in this example. Omitting sections applies the layer across the song.

```json
{"revision":"0123456789abcdef","layers":[{"style":"uk-garage","roles":["rim","bass"],"sections":["Hook"],"prefix":"New "}]}
```

Map roles with `targets` to retain existing instrument settings. Choose
`replace:true` to replace a named part or `merge:true` to combine equal-length
patterns. A punch replaces all onsets in its bar range, so include the ones
you want to keep. For other hosts the asset uses [MIDI key, beat from zero,
length in beats, velocity].
