# **VSTudio MCP**s

**Play with your plugins, your DAW and a listening AI.** VSTudio MCPs is a local
Model Context Protocol server for VST3 instruments, audio effects and macOS Audio Units.
Try several sounds in one call, hear a loudness-matched blind comparison, then build on
your favorite take. Anyone can share a plugin trick with one JSON file.

[中文](README.zh-CN.md) · [Listen to the 13-second demo](https://raw.githubusercontent.com/skitse/vstudio-mcps/main/docs/echo.mp3) · [Share a plugin](CONTRIBUTING.md) · [Connect other MCPs](docs/modules.md)

## Which echo belongs on this melody?

One original lead, two delay times, two wet levels and the original sound.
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

## Try it locally

With [uv](https://docs.astral.sh/uv/) and Git, you can play the first example
without a DAW, a model account or a commercial plugin.

```sh
git clone https://github.com/skitse/vstudio-mcps.git
cd vstudio-mcps
uv sync --locked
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
      "command": "/absolute/path/to/vstudio-mcps/.venv/bin/vstudio-mcps"
    }
  }
}
```

Try asking: **“Play the echo profile over the backing, hide a repeat and tell me
which delay leaves room for the next note. Let me choose before revealing.”**

The interface is designed around listening models such as GPT-6.3 Astra.
Your client must deliver MCP audio blocks to the model for it to hear the reel.
If it only shows text, use the local WAV and give the assistant your favorite letter.
No model API key goes into this server.

| Tool | What you can do |
|---|---|
| `discover` | Find installed plugins, inspect knobs in native units, read a community recipe or find connected providers |
| `play` | Supply MIDI notes or audio, sweep effects across chains, compare a reference, hide a repeat or check a fresh render |
| `choose` | Reveal settings, log listening notes, check repeat ratings and keep the selected stem |
| `module` | Run an allowlisted batch on another local provider and turn its WAVs into a single audition |

[Listening guide](docs/listening.md) · [MCP and CLI examples](examples) · [What has been tested](docs/compatibility.md)

## Bring a plugin you love

VSTudio is a place to play music together. If you know one trick on a synth,
compressor, distortion or effect that deserves to be heard, **teach us to hear it**.

- [Suggest a plugin or report a silent render](https://github.com/skitse/vstudio-mcps/issues/new?template=plugin.yml). No code required.
- [Send one plugin card](CONTRIBUTING.md). A recipe describes knobs, values and a listening question.
- [Connect your own helper](docs/modules.md). Keep your preset editor, sequencer or patch browser independent.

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
