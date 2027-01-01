# Keep the studio small from the model's point of view

**Design assumption.** Audio-capable models will get better at following multiple elements
in a mix. A useful experiment today is one question answered by several observations, with
the option of reopening any detail. We recommend GPT-6.3 Astra or a newer model with working
audio and image delivery. The protocol is model-neutral. Verify the client delivered sound.

## Six settings in one listening pass

Use [this plan](../examples/one-reel.json) as the arguments to `play`, or run
`uv run vstudio play --plan examples/one-reel.json`. Two filter cutoffs and three
drive levels give six versions of the same two-second lead. The host computes
each filter output once, then feeds it to three drive settings. The listener
gets one stereo file with six time labels and quarter-second gaps.

In one local stdio comparison, we also sent the six combinations as individual
`play` requests, replacing each sweep with fixed `params` and keeping the other
arguments identical. All six raw stereo prints matched sample for sample after
accounting for shuffled labels.

| Measured quantity | Separate requests | One sweep |
|---|---:|---:|
| MCP requests | 6 | 1 |
| Local effect executions | 12 | 8 |
| Argument tokens | 321 | 63 |
| Text result tokens | 684 | 166 |
| Audio delivered | 6 files, 12 s | 1 file, 13.25 s |

Counts use compact JSON for the arguments and parsed text results with
`o200k_base`. Paths, run IDs and timings affect the count. Audio, protocol
envelopes and conversation history are excluded. The extra 1.25 seconds are
the gaps between takes.

The model-side hypothesis needs a separate comparison. A client can already
issue several tool calls in one model turn. To test the cost of repeated
context, record actual model turns, cached and uncached input tokens, output
tokens and audio duration for the same task. Compare blind listening accuracy
and requests for extra excerpts alongside cost. A longer reel only helps if
the listener can still tell which change belongs to which take.

## What we changed

- **Keep:** the musician's active DAW, host tool allowlists, permitted input folders, no
  implicit replay of writes, bounded native workers, raw prints, and the ability to decline
  an audio judgment if the client only supplied text.
- **Remove:** a new MCP subprocess on every request. Resolve a provider lazily, hold
  a bounded number of sessions, and retire idle sessions. A fresh explicit probe and MCP
  tool-list changes refresh the cached schema. Keep a complete job together when state matters.
- **Rewrite:** the single-chain experiment remains useful, but it cannot model a coordinated
  change across several stems. A separate batch plan describes only the mixes and observation
  points that matter. It can also run several plugin MCPs without rendering anything.
- **Avoid:** assuming every song should move to another DAW, force-loading every genre guide,
  auditioning every combination, assigning agents by department, or requiring a specific
  sequence of discovery, rating and export calls.
- **Still to measure:** human preference, listening reliability across model versions,
  larger commercial sessions and each real DAW's undo semantics. Simulated note adapters
  and waveform measurements cannot answer those questions.

## Reproducing the small-host comparison

On an Apple Silicon Mac, use the same MCP client, provider versions and parameters. Time
four sequential requests per provider. Keep the first separate and compare the median of
the remaining three. Results here are one development run, in milliseconds. They are
tool-call wall time, excluding model inference. Startup and machine load can dominate.

| Provider and request | Open for each request | Reuse session | Also cache schema |
|---|---:|---:|---:|
| muser list_instruments, family synth | 218 | 10 | 4 |
| Serum MCP find_reference_presets, bass, limit 1 | 576 | 44 | 16 |
| hph_usage_guide | 21 | 16 | 3 |

For context size, count instructions plus compact JSON tool definitions (exclude nulls)
with o200k_base. In one local setup muser, hph, Serum MCP, DAW Tools and Ableton MCP exposed
140 tools in total (~100,727 tokens if eagerly included). The six VSTudio tools took about
2,446 tokens with revision paging, song bars, staged file handoffs and native control checks enabled (January 2027). This compares serialized definitions, not billing. A client with its own
tool search may already defer definitions. Results and audio still have a cost.

## Can a single MCP call compare four mixes of a 128-track song?

The [reproducible benchmark](../scripts/benchmark.py) generates a 256-bar, 12,800-note
synthetic score. It prints four bars at 172 BPM (bars 105–108) and sends the resulting
revision to `batch` over stdio. No DAW or paid software is needed for the default run.

```sh
uv run python scripts/benchmark.py
```

Pass `--vst` only to test your own trusted [installed builds](compatibility.md) of
OTT, Neutron 4 Equalizer and Neutron 4 Exciter. Allow roughly 1 GB of temporary disk
space. The client creates an isolated workspace, leaves DAW bridges unconfigured and
removes the temporary experiment on exit.

The four scenes are the original, two joint settings for the three plugin tracks, and
the first setting again with different levels and pans on the other 125 tracks.
The original must equal the uncompressed arrangement window sample for sample. The
four mixes must differ. This took 128 base prints and six plugin outputs, against
512 track placements across four mixes. The repeated request reused all six plugin
results. Reopening the five observation points in each mix produced 20 excerpts.
Neither the full-context nor the selected-track recall reran a plugin.

### One local measurement

Three successive runs of the published script with `--vst`, each starting a fresh server,
on Apple Silicon, Python 3.12, 44.1 kHz, two host workers, 2026-12-31 UTC. These are
client-observed seconds per MCP call including media transfer and excluding model inference,
server initialization and checking the reply. The first batch runs after arranging.
The OS and vendor caches may persist across processes.

| Operation | Run 1 | Run 2 | Run 3 | Median |
|---|---:|---:|---:|---:|
| Arrange four bars and the complete score, local files | 1.062 | 0.835 | 0.814 | 0.835 |
| First four-mix request including 23.08 s audio | 2.811 | 3.148 | 3.968 | 3.148 |
| Repeat request including audio | 1.166 | 1.108 | 1.537 | 1.166 |
| Recall 20 windows in context | 0.118 | 0.115 | 0.132 | 0.118 |
| Recall 20 windows with selected stems | 0.150 | 0.151 | 0.197 | 0.151 |

Neutron emitted Objective-C duplicate-class warnings on this Mac. The three measured runs
completed. A different OS, host state or plugin build may behave differently. Only three
tracks received external VST processing. This exercise checks scheduling, identity, reuse
and audio delivery. It does not measure the listener's ability to hear 20 differences
or a session with 128 plugin instances. See [Relay Bloom](layers.md) for a musical comparison.

## Related work we learned from

Checked 2026-12-31. These are complementary projects, not prerequisites.

| Project | Useful idea and where it fits |
|---|---|
| [Dynamic Discovery MCP](https://github.com/brandonburrus/dynamic-discovery-mcp) and [Docker Dynamic MCP](https://docs.docker.com/ai/mcp-catalog-and-toolkit/dynamic-mcp/) | Expose a small discovery and invocation surface. A music session also needs ordered changes to stateful plugins. |
| [Kumi](https://github.com/user1303836/kumi) | An agent working alongside musicians in several DAWs. VSTudio supplies tools to a listener the musician already uses. |
| [Pazo](https://github.com/valongo-audio/pazo) | Native patch creation and DAW bridges. A provider profile maps catalog and parameter operations. |
| [ComposerBench](https://github.com/newmattock/ComposerBench) | Revisions, sections and evaluation in MAGDA. The directory can target its server separately. |
| [prod-skills](https://github.com/tomascabralh/prod-skills) | Separate musical craft from genre-specific data. Treat each style as material to combine. |
| [muser](https://github.com/muser-audio/muser) | Parameter audition and persistent plugin profiles. We tested importing its WAV output into a comparison. |
| [Sidechain](https://github.com/blackwell-systems/mcp-vst-sidechain) | Local, measurable sound-design searches complement human and model listening. |

Batch is an application-level tool over [MCP tools/call](https://modelcontextprotocol.io/specification/2025-11-25/server/tools).
Its job scheduling is independent of whether the model itself can emit several tool calls per turn.
