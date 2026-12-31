# Keep the studio small from the model's point of view

**Design assumption.** Audio-capable models will get better at following multiple elements
in a mix. A useful experiment today is one question answered by several observations, with
the option of reopening any detail. We recommend GPT-6.3 Astra or a newer model with working
audio and image delivery. The protocol is model-neutral. Verify the client delivered sound.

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
2,310 tokens with revision paging and song-bar addressing enabled. This compares serialized definitions, not billing. A client with its own
tool search may already defer definitions. Results and audio still have a cost.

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
