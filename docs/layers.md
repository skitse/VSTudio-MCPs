# Combine genre skills in one arrangement

**Can an AI borrow a UK garage drum part and a drum and bass low end while keeping my synth?**
Yes. Pick the musical roles, their sections and their destination tracks. A layer writes notes.
An existing track keeps its voice, samples, plugin chain, gain and other sections. Listen in context
and revise freely.

[36 original studies](styles.md) · [Hear Relay Bloom](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/relay-bloom.mp3) · [MIDI](relay-bloom.mid) · [DAWproject](relay-bloom.dawproject) · [Editable example](../examples/relay-bloom.json)

![Four bars of the first breakbeat section in a 28-track song](relay-bloom.png)

## Start with a phrase

```sh
uv run vstudio styles --query UKG
uv run vstudio styles drum-and-bass
uv run vstudio arrange --plan examples/relay-bloom.json
```

The CLI lists every study. Over MCP, use `discover(style="*",query="bass",start=0)`
for 12 matches at a time and `discover(style="uk-garage")` for just one guide.
Neither an audio provider nor a language model is required to load the studies.

Send the following to `arrange` for a short sketch. Listen for the snare against the
higher answer. A key and tempo belong to a study. Check both before combining two.
Here both pitched phrases use F minor and the project runs at 154 BPM.

```json
{
  "changes": {"bpm":154,"sections":{"Skips":4,"Run":4}},
  "layers":[
    {"style":"uk-garage","roles":["kick","snare","hats","chords"],"sections":["Skips"]},
    {"style":"drum-and-bass","roles":["kick","snare","hats"],"sections":["Run"]},
    {"style":"drum-and-bass","roles":["bass","answer"],"targets":{"bass":"Reese"}}
  ]
}
```

- Omitting roles takes every role. Omitting sections applies the layer to all current sections.
  With no initial sections, the first layer creates an eight-bar section named `A`.
- A new lane inherits voice, group and mix defaults from its pattern. Use `prefix` to
  create parallel parts or `targets` to address existing instruments.
- Existing notes are protected by default. Use `replace:true` to replace the named parts.
  Use `merge:true` for equal-length phrases sharing a lane, such as hats and kick in one kit.
  Put different-length patterns on separate tracks. Both flags together are rejected.
- `transpose` shifts pitched notes by semitones and leaves kits alone. `velocity` is a
  multiplier. `rate:2` doubles pattern speed. `shift` moves onsets in quarter-note beats and wraps
  them within the pattern. `swing` shifts exact odd sixteenths before rate scaling.
- Calls apply section edits, layers in order, track and mix edits, then punches. The expanded
  song and applied layers are saved locally. Editing a skill later leaves saved notes intact.
  To read a large session, page `discover(revision="…", query="Drums", start=0)`.

## Listen to the same passage in three mixes

[Hear the 17-second comparison](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/relay-mixes.mp3) · [Comparison plan](../examples/relay-mixes.json)

The 144-bar study uses 172 BPM, 18 sections, 28 instrument tracks and two stereo returns.
It combines four source studies with original hooks, string voicings, fills, beat-based
gain curves, note-triggered ducking and punch edits. The built-in instruments are
deliberately simple. Replace one with your own synth or a licensed sample.

| Bar | Time | Listen for |
|---|---:|---|
| 9 | 0:11 | The two-step pattern underneath the stabs |
| 25 | 0:33 | The lead over broken drums and a Reese bass |
| 49 | 1:07 | The faster repeated bass and short arpeggio |
| 65 | 1:29 | Which parts continue when the drums drop out? |
| 89 | 2:02 | The breakbeat returns with the hook |
| 113 | 2:36 | The hook over a different kick pattern |

To compare bars 25–28, put the revision ID from `arrange` into the comparison plan.
Give the plan to `batch` or save a copy and run `uv run vstudio batch your-copy.json`.
A new experiment shuffles labels. The linked example was printed in order.

| Start | Mix | Changes |
|---:|---|---|
| 0.00 s | Printed | The original arrangement |
| 5.83 s | Rounder | More bass, filtered lead and less echo |
| 11.66 s | More space | Quieter bass and lead, stronger snare and returns |

Use `batch(plan={"recall":"RUN_ID","listen":"solo"})` to hear the bass against the kick,
the lead against the snare, then just the two returns. These are post-fader prints.
To change the signal feeding a return, edit the parent arrangement with `arrange`.

In a full local render, 5,774 notes survived MIDI readback. The maximum absolute sample
difference between the float32 mix and a float64 sum of its 30 WAV stems was below
0.000001. The MP3 has playback gain and a short fade. The MIDI and DAWproject carry notes,
not the rendered effects. Run `uv run python scripts/relay.py` with FFmpeg available and
about 3 GB free to regenerate all five assets and check the audio. Default arranging
prints only the selected passage of this large song. Use `mode:"full"` to print all bars.

## 写给做电子音乐的朋友

可以直接跟 AI 说「沿用我这首歌的 BPM 和音色。只借 UK Garage 的鼓，把第二段的
Bass 换成 Drum and Bass 的切分，副歌留住主旋律。给我听三版完整混音，
第一遍注意底鼓和低音的间隔，第二遍只听军鼓和主旋律，最后单听空间效果的尾音。」

先听上面的整曲，约第 33 秒进入第一段碎拍。短对比用的是同一段四小节，三次播放依次
为原版、偏圆润的主音、更多空间感。六个 MCP 工具保持不变，只有用到某个曲风时才读取它的
制作方法。可以单独贡献一组节奏、一条音色思路或一个带试听的完整曲风模块。

## Add your own study

Point the top-level TOML setting `style_dirs = ["~/Music/Skills"]` at a directory of
`vstudio-<id>` folders. Copy a study from [the library](../src/vstudio/skills). Each
folder supplies a small `SKILL.md` and a data-only `assets/pattern.json`. Personal studies
do not override bundled IDs. Tool output can include your guide text, so only enable
ones you trust. [Contribution and source notes](../CONTRIBUTING.md).
