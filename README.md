# **VSTudio MCP**s

**Our bet is that future multimodal AI will be able to follow every track in a full
stereo mix in one listen.** In the same drop, a model could hear whether the bass masks
the kick, whether opening the synth filter pushes the vocal back, and whether the delay
tail spills into the next phrase.

That same ability could let a model **compare many sounds in a single audio file**.
Play one MIDI phrase on three synths, vary the filter, envelope and drive on each,
then line up the takes on one timeline. In one listening pass the model could compare
attacks, body and tails, then pick two candidates to hear in the full mix.

**We want fewer round trips to the model.** If every knob change and render triggers
another inference, repeatedly carrying project context and intermediate results forward
can cost more tokens than describing the whole experiment up front.

VSTudio MCPs brings independent VST helpers and DAW MCP servers together behind six
tools. Stay in your DAW, discover controls on demand, use `play` for parameter sweeps
and `batch` for coordinated changes across plugins and tracks. VSTudio runs independent
jobs in parallel, orders commands to the same DAW and keeps mixes aligned with their
stems. The model can replay just the beats or tracks it needs to hear again.

[Six settings in one listening pass](docs/harness.md#six-settings-in-one-listening-pass) · [Cross-provider examples](docs/connections.md)

We design the full arrangement and mixing workflow for **next-generation multimodal
models, starting with GPT-6.3 Astra**. How reliably a model can follow those cues is
a question for blind listening tests. Smaller models can still use individual VST
modules to find presets, adjust controls and prepare batches for you to audition.

[中文](README.zh-CN.md) · [Plugin and DAW support](docs/support.md) · [Batch workflow](docs/batch.md) · [Benchmarks](docs/harness.md) · [Contribute a module](CONTRIBUTING.md)

## Which modules can I use?

| I want to work with… | Module IDs or recipes | Evidence |
|---|---|---|
| **Dexed, JS80P, Gen VST, Bombo** | `dexed`, `js80p`, `gen-vst`, `bombo` | [Six takes across three synths](examples/open-synths.json), plus a kick pitch test |
| **ZL Equalizer 2, Compressor, Splitter, Surge XT Effects, GATE-12, TIME-12, REEV-R** | [Free and open-source VST3 releases](docs/open-plugins.md) | Seven effects passed repeated renders |
| **Serum 2**, **OTT**, **Magical 8bit Plug 2** | `serum-2`, `ott`, `ott-au`, `magical-8bit`, `magical-8bit-au` | [Native audio checks](docs/compatibility.md). The Serum helper also searched factory presets |
| **Guitar Rig 6**, **VocalSynth 2**, **Neutron 4** | `guitar-rig-6`, `vocalsynth-2`, `neutron-4-strip`, `neutron-4-compressor-modern`, `neutron-4-sculptor` | Distinct VST3 renders from installed builds |
| **RX 10** | De-click, De-clip, De-crackle, De-ess, De-plosive, Voice De-noise, Spectral De-noise | Seven [processing recipes](docs/compatibility.md) on a synthetic signal |
| **Arturia** Mini V4, DX7 V, Acid V, Jun-6 V and 16 more, **Vital**, **Surge XT** | `arturia-mini-v4`, `arturia-dx7-v`, `pazo-vital`, `pazo-surge` | [Read 951 control definitions](docs/connections.md) over one Pazo backend. Requires a separate test for instrument audio |
| **FL Studio**, **MIDI Composer**, **libsonare**, **Audio Analyser** | `fl-mac` → `midi-composer` → `sonare` + `rx-stats` | [Four real MCPs in one call](examples/module-chain.json). Used the standalone MIDI writer with FL Studio disconnected |
| **REAPER**, **Guitar Pro**, **MuseScore**, **MusicXML** | `reaper-files`, `guitar-pro`, `gp8`, `musescore`, `musicxml`, `xml-transpose` | Parsed a test RPP and MusicXML, inspected Guitar Pro data. Check individual host profiles |
| **Ableton Live**, **Logic Pro**, **Bitwig**, **Max/MSP**, **Cubase**, **Nuendo** | `ableton-plus`, `logic-pro-files`, `bitwig-grid`, `maxmsp`, `cubase-complete`, `nuendo` | [Separate checks for each bridge](docs/support.md). Live DAW operation depends on the host |
| **FabFilter**, **Omnisphere 2**, **Playbox**, **Newtone**, **Toxic Biohazard** in FL Studio | `fl-fabfilter`, `fl-omnisphere`, `fl-playbox`, `fl-newtone`, `fl-toxic` | [BetterFL extension mappings](docs/modules.md). No FL Studio instance tested |
| **Kontakt**, **Maschine+**, **SEQTRAK**, **Roland SE-02**, **BOSS SY-300** | `kontakt-dev`, `maschine-plus`, `seqtrak`, `se02`, `sy300` | Upstream mappings. Kontakt covers script diagnostics. Hardware access untested |

[All 268 profiles](docs/support.md) · [One-call workflows](docs/connections.md) · [881 tool mappings](docs/catalog.md) · [Upstream references](docs/research/tool-sources.tsv)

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
uv run vstudio config arturia-dx7-v pazo-vital surge
```

After [configuring trusted providers](docs/modules.md), use `uv run vstudio probe --matrix arturia-dx7-v pazo-vital surge`
to see which operations are listed, permitted or missing.

Try `uv run vstudio batch examples/batch-mix.json` for a local signal-routing check
with built-in effects. To work on your music, [import a project or MIDI](docs/arrange.md),
[use your own stems](docs/batch.md) or connect [Ableton Live](docs/ableton.md),
[FL Studio](docs/fl-studio.md), [Cubase](docs/cubase.md) or [another DAW](docs/daws.md).

[Inspect native controls and check a batch before rendering](docs/controls.md)

## How much of the catalog has been tested?

- **32 native recipes** passed two uncached renders per setting on one Apple Silicon Mac.
  [30 VST3 and two AU results](docs/compatibility.md) sit alongside 25 checks that need more
  work. For example, the Neutron 4 Compressor attack sweep worked in Modern mode only.
- **28 external server configurations** were probed including [Surge XT manual search](docs/open-plugins.md), two
  Ableton versions and a private helper. [A separate 20-provider record](docs/research/provider-probes.json)
  distinguishes listing tools, reading data and delivering audio.
- **268 profiles** use 240 backend IDs. 247 profiles map named operations and 21 only
  describe how to start or discover a provider. You choose what to install and allow.

Open [docs/index.html](docs/index.html) from a local checkout to search offline. Explore
[36 genre skills](docs/styles.md), [614 research candidates](docs/research/README.md) and
[83 Ableton proposals](docs/ableton-prs.md). The generic [Pedalboard](https://github.com/spotify/pedalboard)
host also accepts compatible installed plugins without a dedicated card.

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

For listening experiments, check that the client delivers the audio and image blocks to the model.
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
