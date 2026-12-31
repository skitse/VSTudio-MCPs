# **VSTudio MCP**s

**One MCP for your DAW and your plugins.** Keep working in the DAW you know.
Connect VST3 instruments, effects, macOS Audio Units and independent music MCPs
through community modules. A listening AI can change several tracks together, compare
complete stereo mixes and zoom into a specific beat without rendering again.

[中文](README.zh-CN.md) · [Hear this sketch](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/sketch.mp3) · [Arrange a song](docs/arrange.md) · [VST compatibility](docs/compatibility.md) · [Module directory](docs/catalog.md) · [Contribute a plugin](CONTRIBUTING.md)

![Three-track arrangement with the audible first four bars highlighted](docs/timeline.png)

**Try it** with [uv](https://docs.astral.sh/uv/), no plugin or DAW required.

```sh
git clone https://github.com/skitse/VSTudio-MCPs.git
cd VSTudio-MCPs
uv sync --locked
uv run vstudio arrange
```

The output folder includes a mix, aligned stems, timeline, multi-track MIDI,
DAWproject notes and a revision ID. Try asking your assistant to extend the hook
by eight bars, replace just the bass at bar 9, then play that passage.

**Connect your studio** · [Ableton Live](docs/ableton.md) · [FL Studio](docs/fl-studio.md) · [Cubase](docs/cubase.md) · [Other DAWs](docs/daws.md) · [Helper MCPs](docs/modules.md)

The catalog has 76 integration profiles. Each gives upstream instructions, a local
connection template and, where documented, capability aliases. Five external MCP
servers were probed locally. The others are starting points for community testing.
A profile is not an installation or a live compatibility guarantee.

## One call, several mixes, many things to listen for

```sh
uv run vstudio batch examples/batch-mix.json
```

Hear the full mix first. Follow the kick, the bass entry and the echo tail in the
same recording. Recall a point or solo the relevant tracks. Only the proposed combinations
are rendered. [Try a joint mix](docs/batch.md) · [How we keep the tool catalog small](docs/harness.md)

## Which VST plugins can I use with MCP?

| Tested on Apple Silicon | What to try |
|---|---|
| Xfer Serum 2, YMCK Magical 8bit Plug 2 | Play one MIDI phrase with different unison or attack settings |
| Xfer OTT (VST3 and AU) | Compare compression depths on drums |
| iZotope Neutron 4 Equalizer, Exciter, Gate and Transient Shaper | Try individual EQ, drive, gate and transient settings |

[See exact versions, commands and limitations](docs/compatibility.md), including Kickstart 2,
Neutron 4 Compressor, Ozone 11 and Nectar 4. Search with `uv run vstudio plugins "serum"`.

## Which echo belongs on this melody?

[Listen to the blind demo](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/echo.mp3) · One original lead, two delay times, two wet levels and the original sound.
There is also one hidden repeat. Can you hear it? Pick a favorite before opening the answer.

| A | B | C | D | E | F |
|---|---|---|---|---|---|
| 0.00 s | 2.25 s | 4.50 s | 6.75 s | 9.00 s | 11.25 s |

<details>
<summary>Reveal the demo settings</summary>

A and C are the same take (107 ms, 32% wet). B uses 107 ms at 52%.
D uses 321 ms at 52%, E is the original lead, F uses 321 ms at 32%.
Labels are shuffled again on every new run. The demo uses the built-in synth loop and delay.
</details>

To try the blind experiment with a fresh shuffle:

```sh
uv run vstudio play echo
uv run vstudio play --plan examples/chain.json
```

Open the printed WAV path. Use `uv run vstudio choose RUN_ID B` to reveal the
settings and find the exact 32-bit float stem. Preview at a comfortable listening level.
The saved stem keeps its original gain.

## Connect an AI music assistant

Add the following stdio entry to your MCP client, replacing the path with the absolute
path from the checkout. Keep the server running to reuse plugin instances.

```json
{
  "mcpServers": {
    "vstudio-mcps": {
      "command": "/absolute/path/to/VSTudio-MCPs/.venv/bin/vstudio-mcps"
    }
  }
}
```

Try asking: **“Play the echo profile over the backing, hide a repeat and tell me
which delay leaves room for the next note. Let me choose before revealing.”**

For listening, we recommend GPT-6.3 Astra or a newer model with audio and image input.
Your client must deliver MCP audio blocks to the model for it to hear the reel.
If it only shows text, use the local WAV and give the assistant your favorite letter.
No model API key goes into this server.

| Tool | What you can do |
|---|---|
| `arrange` | Start a song, read MIDI/FLP/ALS excerpts, branch a revision, punch in notes and export tracks |
| `discover` | Find installed plugins, inspect knobs in native units, read a community recipe or find connected providers |
| `batch` | Run independent plugin MCP jobs, change multiple tracks together and listen at selected points |
| `play` | Supply MIDI notes or audio, sweep effects across chains, compare a reference, hide a repeat or check a fresh render |
| `choose` | Reveal settings, log listening notes, check repeat ratings and keep the selected stem |
| `module` | Run an allowlisted batch on another local provider and turn its WAVs into a single audition |

[Listening guide](docs/listening.md) · [MCP and CLI examples](examples) · [What has been tested](docs/compatibility.md)

## Bring a plugin you love

VSTudio is a place to play music together. If you know one trick on a synth,
compressor, distortion or effect that deserves to be heard, **teach us to hear it**.

- [Suggest a plugin or report a silent render](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml). No code required.
- [Send one plugin card](CONTRIBUTING.md). A recipe describes knobs, values and a listening question.
- [Connect your own helper](docs/modules.md). Keep your preset editor, sequencer or patch browser independent.

[Read the full roadmap (中文)](docs/ROADMAP.zh-CN.md) · [Share a DAW adapter](docs/daws.md)

The native host uses [Pedalboard](https://github.com/spotify/pedalboard).
[See the cards](src/vstudio/cards) for OTT, Serum 2, Magical 8bit Plug 2 and a free delay demo.
A compatible installed plugin can work without a card. VST2 and universal plugin compatibility
are outside the tested scope.

## Local files and trust

Only load trusted plugins and provider programs. Worker processes isolate crashes, not permissions.
Local sessions stay in `~/.local/share/vstudio-mcps` until you remove them. Inline previews
and paths go to your MCP client, which may send them to its model provider. Use `inline:false`
for local WAV playback. Providers have their own access and privacy behavior.

[GPL-3.0-only](LICENSE). This independent community project includes no third-party plugin
binaries or sound banks. VST is a trademark of Steinberg Media Technologies GmbH.
