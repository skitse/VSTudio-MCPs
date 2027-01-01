# VST, plugin MCP and DAW tools: what we found, and what we tested

[中文调研摘要](zh-CN.md) · Snapshot from 2026-12-31 UTC. The question was **how can a musician keep using one DAW
and let a listening AI operate several different plugin tools?** We looked at direct
competitors, complementary modules, native assistants and frameworks. This is a map
of public evidence, not an exhaustive claim about the internet.

**Start with [the support matrix](../support.md), [中文支持表](../support.zh-CN.md), [tested plugin recipes](../compatibility.md), [the adapter table](../catalog.md)
or [our listening experiment](../batch.md).** The discovery data below includes old,
experimental, commercial and archived projects. Presence is not an endorsement.

## Support levels

| What you need | What we checked | Evidence |
|---|---|---|
| A sound you can try now | 30 VST3 recipes and two AU recipes passed two offline renders per setting on one Mac. 25 other checks recorded limits or failures | [Plugin versions and controls](../compatibility.md) |
| A particular backend | 28 external server configurations probed including [Surge XT manual search](../open-plugins.md). See [20 pinned providers](provider-probes.json) from an earlier pass | [Per-provider results](../modules.md) |
| An integration profile | 268 profile IDs, 240 distinct provider keys. 247 profiles include named mappings. 21 provide discovery or launch hints only | [Templates and aliases](../catalog.md) |
| A DAW connection | Live, FL and Cubase note conversions tested with representative fixtures. We read real ALS and FLP files locally. No claim of a simultaneous live host test | [DAW setup](../daws.md) |
| An approach to build on | 614 external candidate identifiers after grouping obvious duplicates and aliases. 159 match at least one profile by source identifier or documented alias | [Research leads](leads.tsv) |
| Unmerged work | 83 Ableton proposals inventoried. The pinned PR stack and selected adjacent tests were examined separately | [Upstream work](../upstream.md) |

One profile can name multiple plugins, one backend can serve several profiles and a plugin can
have different builds. The research and integration lists were assembled independently.
They are not a funnel and the counts should not be added.

## Search accounting

| Pass | Queries | Returned records | Records after within-source deduplication |
|---|---:|---:|---:|
| Web, 18 channel groups × 5 formulations | 90 attempted, 86 completed | 1,006 | 772 URL strings |
| Public GitHub repository search | 30, all pages of each result set | 1,384 | 1,062 repository IDs |
| Official MCP Registry, latest version filter | 40, followed all result cursors | 299 | 296 server IDs |

**156 of 160 queries completed.** Four Codeberg requests were blocked by robots.txt.
The one Codeberg-domain result set was documentation, not a search of its full project index.
Four completed web searches were empty. The last three narrow GitHub searches and the last
three registry searches returned zero rows. This is a stopping rule, not proof of absence.

- [Search ledger](queries.tsv) lists each query and its observed count. GitHub queries used
  the public qualifier. Web searches were relevance-ranked, up to 14 results per query.
  The channel groups include GitHub, GitLab, Codeberg, Gitee, the official MCP registry,
  Glama, Smithery, PulseMCP, MCP.so, Docker, npm, PyPI, crates.io, curated lists, vendor pages,
  audio forums, Chinese communities and arXiv.
- [Screening ledger](inventory.tsv) has 2,130 source records with IDs and query provenance.
  URL queries and fragments are omitted from the public display. GitHub and registry IDs
  are stable source keys. Metadata and snippets established the first pass, with targeted
  checks of READMEs, provider docs, source and local behavior. We did not run every project
  or read every page in full. Some original pages were unavailable.
- Independent reviews classified the records. A follow-up looked into 35 GitHub entries
  with unclear descriptions, resolving 29. Final categories: 758 directly related external
  records, 328 adjacent, 285 directories or indexes, 29 forks, 713 unrelated, 16 uncertain,
  one self-reference. A category describes the scope of a record, not execution success.
- [Candidate table](leads.tsv) groups the direct records by repository, registry ID or
  a recognizable product name. Known registry aliases, package variants, mirrors and
  localized pages were consolidated where identifiable. Separate tools from one publisher
  may have separate keys. Ambiguous branding can still produce duplicate products.
  Stars, where present, are snapshot data. License metadata may be absent or ambiguous.
- Coverage checks compared every ID to its source. Samples included a MIDI theory false
  positive, an AbletonOSC/ClyphX project, FL Studio Agent packages, a multi-DAW launcher,
  duplicated PyPI versions, a Beat/FX article, integration profiles and music studies.
  Multiple URLs for the same package or paper are preserved in the source ledger only.

## Module follow-up on 2027-01-01 UTC

The original search snapshot is preserved. Its profile pointers were refreshed. A later
[102-repository review](module-review.tsv) used a mixture of previously screened results,
targeted searches and official integration documentation. 71 of these repositories supplied 72 backend IDs. The other 31 have individual screening notes. One
repository can serve multiple targets, including the separate Kontakt and Maschine+ protocols
from Native Instruments. On top of those 72 profiles we added 22 synth-specific routes
on an existing Pazo server. See [binding examples](../connections.md).

We started 20 independent provider builds in temporary, network-isolated environments.
They reported 624 tool definitions in aggregate. We confirmed the presence of 115
distinct backend/tool pairs used by the mappings for these 20 providers.
A [per-provider record](provider-probes.json) includes source revisions, observed tool
counts, mapped names and results of selected calls. Nothing here implies all 624 actions
were executed. Separate file-level and real-time capabilities matter.

## How to check a mapping

The [source ledger](tool-sources.tsv) has a reference for all 881 profile-to-tool mappings,
plus one entry per discovery-only profile. We located 845 names in public repository files
and 36 in vendor manuals. Each GitHub row includes a link and the observed file blob SHA.
Links following a branch can move as a repository changes. The ledger is evidence for names
in public materials. It does not establish that your edition exposes the tool, that a protocol
version matches, or that a real session responded. Use [provider checks](../modules.md)
and `vstudio probe ID` to separate those questions.

A follow-up reviewed the 35 GitHub plugin and host candidates without profiles at the time.
29 had enough information for a profile. For example, [one editor family](https://github.com/Helge666/smooth-synth-operator/blob/main/docs/ai-control.md)
uses separate loopback ports per hardware instrument. [Sonic Portal](https://github.com/nate-raubenheimer/sonic-portal/blob/main/docs/reference/mcp-tools.md)
remains a research lead. Its published measurement tools and planned edit tools have different
status. A further check separated [Trackwright for Cubase](https://pypi.org/project/trackwright/)
from [Trackwright for FL Studio files](https://tavlas.xyz/trackwright). We also merged the
Ableton MCP Server listing under its [author's repository](https://github.com/ntworm/ableton-mcp-server).
The candidate table now includes brief screening notes in Chinese or English.

## Related approaches worth comparing

| Area | Public project or documentation | What changes the design |
|---|---|---|
| Batch operations | [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP/blob/main/build-mcpb/server/server.py#L797), [Cubase batching](https://github.com/XDSK-Phase/cubase-mcp/blob/main/docs/STDIO-CLIENT.md) | Several settings in a render, or several edits in one host request, already exist. Ordered changes are different from simultaneous independent renders. |
| Multiple instances | [SnappySnap](https://electricsmudge.com/mcp-guide), [SuperDuper DSP](https://github.com/fortunto2/superduper-dsp), [MAP Audio](https://map.audio/developers) | Each has its own bridge or plugin scope. We separate the plugin identity from the process serving it. |
| Sound design | [McpSynth](https://github.com/MomoPewpew/McpSynth), [Pazo](https://github.com/valongo-audio/pazo), [Surge XT](https://github.com/RandyNorthrup/surge-xt-mcp) | Patch search, batch synthesis and parameter knowledge can stay with the specialist provider. |
| Existing DAW | [Producer Pal](https://producer-pal.org/guide/plugins), [REAPER MCP](https://github.com/mthines/reaper-mcp), [Bitwig MCP](https://github.com/LogicCuteGuy/bitwig-mcp), [FL Studio MCP](https://github.com/rosasynthesiz/flstudio-mcp) | These implementations overlap in plugin, mixing or arrangement capability. Installed versions and wrapper requirements matter. |
| File-first | [Midiflow](https://www.midiflow.pro/), [Rackwright](https://tavlas.xyz/rackwright), [Tavlas family](https://tavlas.xyz/mcp) | MIDI and audio renderers can host the musician's effects outside a live session. A file result alone says nothing about DAW writeback. |
| Hardware | [SyntHub](https://synthub.org/api/) and [its MIDI relay](https://synthub.org/connect/) | A controller catalog and pairing for individual parameters are different from tight musical scheduling. |
| Live mix feedback | [Live MCP Ear](https://github.com/buntec/live-mcp/blob/main/docs/listening.md), [CLEARING](https://github.com/robcawley/clearing), [Sonic Portal](https://github.com/nate-raubenheimer/sonic-portal) | Separate per-track signal access, objective features and the actual preview delivered to the listener. Some are still research projects. |
| Music workflows | [Kumi](https://github.com/user1303836/kumi), [ComposerBench](https://github.com/newmattock/ComposerBench), [prod-skills](https://github.com/tomascabralh/prod-skills), [MusicMCP](https://github.com/gmoddev/MusicMCP) | Several projects already combine musical knowledge, DAW control, revision or render loops. |
| Native assistants | [Waveform](https://www.tracktion.com/products/waveform-pro-ai), [FL Studio Gopher](https://www.image-line.com/fl-studio-learning/fl-studio-online-manual/html/gopher/gopher_control.htm) | Native automation is relevant to musicians even without an external MCP endpoint. |

**The hypothesis we can test:** a model that receives stereo audio and time-aligned context
can judge several things in one full mix, asking for individual stems only when necessary.
One [listening-loop design](https://github.com/elleural/ableton-mcp/blob/main/docs/listening-loop-prd.md)
explicitly planned around a client without audio input. [MixCards](https://arxiv.org/abs/2610.38276)
distinguishes source identity and temporal localization. [MixAgent](https://arxiv.org/abs/2610.29093)
studies editable mixing plans. Those sources motivate observation points. They do not establish
the performance of GPT-6.3 Astra, or why any particular developer did not build this workflow.

See [harness measurements](../harness.md) and [multi-track listening](../batch.md).
