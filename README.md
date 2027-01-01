# **VSTudio MCP**s

**One MCP for your DAW and your plugins.** VSTudio is an open music production harness for
multimodal AI. Stay in the DAW you use, connect independent VST3, Audio Unit and music MCP
tools through community modules, and compare coordinated changes across tracks.

[中文](README.zh-CN.md) · [Plugin and DAW support](docs/support.md) · [Batch workflow](docs/batch.md) · [Benchmarks](docs/harness.md) · [Contribute a module](CONTRIBUTING.md)

## What we’re building for

Imagine asking a model to compare three versions of a drop. Did the bass mask the kick?
Did the vocal lose its place when the synth opened up? Does the delay tail reach the next
phrase? All three questions concern the **same mix**.

Our design assumes future models will track more of these relationships in one listen.
VSTudio can already prepare the comparisons, keep the full mix and individual stems aligned,
and replay a particular beat. How reliably a model can hear a difference or make a musical
decision remains an open question. The producer chooses what to keep.

- **One DAW, many plugins.** Discover a particular instrument, effect or helper when needed.
  The model sees six top-level tools, even as the module catalog grows.
- **One request, several mixes.** Specify the combinations worth comparing. Independent
  plugin jobs can run in parallel. Commands for the same DAW stay ordered.
- **One mix, several observation points.** Mark the times and tracks that matter. Recall
  a window in context or solo the relevant stems without rerunning the plugins.

[How batch works](docs/batch.md) · [DAW connections](docs/daws.md) · [Provider setup](docs/modules.md) · [Roadmap in Chinese](docs/ROADMAP.zh-CN.md)

## Get started

With [uv](https://docs.astral.sh/uv/) and Git installed, look up a plugin and inspect
the connection options. These queries do not require a running DAW.

```sh
git clone https://github.com/skitse/VSTudio-MCPs.git
cd VSTudio-MCPs
uv sync --locked
uv run vstudio support serum
uv run vstudio catalog daw
```

Try `uv run vstudio batch examples/batch-mix.json` for a local signal-routing check
with built-in effects. To work on your music, [import a project or MIDI](docs/arrange.md),
[use your own stems](docs/batch.md) or connect [Ableton Live](docs/ableton.md),
[FL Studio](docs/fl-studio.md), [Cubase](docs/cubase.md) or [another DAW](docs/daws.md).

## Which integrations are available?

| What you need | Start here |
|---|---|
| A DAW, plugin host, synth or specialist helper | [173 optional profiles](docs/support.md) across 167 backend IDs. 152 have named mappings and 21 provide discovery templates |
| A command or source reference | [479 tool mappings](docs/catalog.md) and [their upstream references](docs/research/tool-sources.tsv) |
| Actual provider checks | [Seven external MCP processes probed](docs/modules.md), including two Ableton versions and one private helper. Tool listing, data reads and WAV renders are reported separately |
| Musical building blocks | [36 optional genre skills](docs/styles.md). Borrow a role for one section while keeping your own instrument settings |
| Projects to build on | [614 research candidates](docs/research/README.md) and [83 open Ableton PRs reviewed by topic](docs/ableton-prs.md) |

Open [docs/index.html](docs/index.html) in a local checkout to search the directory offline.
A community profile supplies a starting configuration. You choose which programs to install
and which operations to allow.

## Which VST plugins have been tested?

| Tested on Apple Silicon | Controls checked |
|---|---|
| Xfer Serum 2, YMCK Magical 8bit Plug 2 | Unison and attack |
| Xfer OTT (VST3 and AU) | Compression depth |
| iZotope Neutron 4 Equalizer, Exciter, Gate and Transient Shaper | EQ, drive, gate threshold and attack |

Seven VST3 builds and one AU build produced measurably different audio at the tested
settings. [Exact versions and five unresolved checks](docs/compatibility.md) include
Kickstart 2, Neutron 4 Compressor, Ozone 11 and Nectar 4. A compatible installed plugin
can work through [Pedalboard](https://github.com/spotify/pedalboard) without a dedicated card.

## What does the 128-track benchmark measure?

The [benchmark](docs/harness.md#can-a-single-mcp-call-compare-four-mixes-of-a-128-track-song)
uses a synthetic 128-track score. Three tracks received external VST processing.
In three runs on one Mac, the median time to deliver four mixes of a four-bar window
was **3.15 seconds**. Replaying 20 observation windows took **0.12 seconds**.
These timings cover rendering, reuse and MCP delivery. This benchmark excludes model
inference and does not score listening accuracy or musical quality.

```sh
uv run python scripts/benchmark.py
```

The default benchmark uses built-in effects. The linked guide describes the optional VST3 run.

## Connect an AI music assistant

Add this stdio entry to your MCP client with the absolute path to your checkout.
Keep the server running to reuse plugin instances.

```json
{
  "mcpServers": {
    "vstudio-mcps": {
      "command": "/absolute/path/to/VSTudio-MCPs/.venv/bin/vstudio-mcps"
    }
  }
}
```

For listening experiments, our suggested starting point is GPT-6.3 Astra or a newer
multimodal model. Check that the client delivers the audio and image blocks to the model.
With a text-only client, play the local WAV yourself and return your notes.
No model API key goes into this server.

| Tool | What it does |
|---|---|
| `discover` | Find installed plugins, inspect parameters in native units, page through tracks or load one skill |
| `module` | Run permitted operations on a selected DAW or plugin helper |
| `arrange` | Read MIDI, FLP or ALS excerpts, branch a revision, punch in notes and export tracks |
| `batch` | Coordinate provider jobs, print alternative mixes and recall observation points |
| `play` | Compare chains and references, hide a repeat or check a fresh render |
| `choose` | Reveal settings, log a listening decision and keep the selected print |

[Listening guide](docs/listening.md) · [Arrangement and file formats](docs/arrange.md) · [MCP and CLI examples](examples)

## Contribute a plugin or a workflow

- [Report a plugin result](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml). Include the version, format, controls and what changed. Silent renders help too.
- [Contribute a plugin card](CONTRIBUTING.md) or [connect an independent helper](docs/modules.md).
- [Request a DAW or plugin module](https://github.com/skitse/VSTudio-MCPs/issues/new?template=module.yml) or [share a genre skill](CONTRIBUTING.md#add-a-genre-study).

## Local files and trust

Load only trusted plugins and providers. Worker processes isolate crashes and run with your
user permissions. Local sessions stay in `~/.local/share/vstudio-mcps` until you remove them.
Inline previews and paths go to your MCP client, which may send them to its model provider.
Use `inline:false` for local WAV playback. External providers have their own access policies.

[GPL-3.0-only](LICENSE). This independent community project includes no third-party plugin
binaries or sound banks. VST is a trademark of Steinberg Media Technologies GmbH.
