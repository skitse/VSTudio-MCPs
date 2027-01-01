# Connecting plugin helpers and DAWs

VSTudio MCPs is a local **MCP client and server**. A listening assistant sees six tools.
Only the selected module starts when needed. A batch of up to 128 operations shares a session. Keep stateful calls together.
The wrapper reports errors and stops at the first failed MCP operation. There is no rollback.

Copy selected sections from [providers.toml](../examples/providers.toml) into
`~/.config/vstudio-mcps/config.toml`. Replace placeholders, then run
`uv run vstudio probe muser`. The output separates reported tool count, enabled names
and missing names. Use `module(name="muser", describe="audition")` to read one schema.
Results are capped by `chars` (default 2400). Set an explicit local executable path,
fixed arguments and a list of allowed tools. Use `url = "http://127.0.0.1:PORT/mcp"`
instead of command for MCP Streamable HTTP. PlugShell and PlugProbe use separate adapters.

See [instrument selectors and file handoffs](connections.md). To combine profiles in one
TOML template run `vstudio config arturia-dx7-v pazo-vital fl-serum fl-fabfilter`.
The output groups the entries by backend and leaves each allowlist empty.

Check several profile aliases with one command, after reviewing the local configurations.
Only configured MCP backends named on the command line start. Each is queried once,
even when several profiles share it. The check sends `tools/list` and invokes no provider
operations. Provider startup itself can have side effects. Run only trusted programs.

```sh
uv run vstudio probe --matrix arturia-dx7-v arturia-mini-v4 pazo-vital surge fl-fabfilter
```

`ready` means the backend reported the tool and your local configuration allows its name.
`disabled` indicates a reported name without permission. `missing` means the backend did
not list the name. A closed DAW or an absent plugin can still prevent a ready tool from
working. `unconfigured` needs a local connection. PlugShell and PlugProbe use their own
protocols and report `no_mcp_discovery`. A single `vstudio probe ID` retains the original
native tool-list output.

## One DAW with many modules

Set top-level `active_daw = "ableton"` or another configured provider. If exactly one
configured ID belongs to the DAW catalog family it is inferred. Address it with
`module(name="daw",calls=[{"tool":"@song"}])`. Choose a provider that exposes that
alias. Use `[aliases]` for friendly mappings such as `lead = "serum"`. Configuring a
module does not start it. A running server keeps up to three warm MCP sessions by default.
Set `idle_seconds = 0` in a module to close it after every batch, or change the 90-second
default. Cache lifetime is a performance optimization, not storage. Use [batch](batch.md)
for parallel jobs and multitrack listening.

Describe one schema fragment with `describe="tool_name#/properties"` or a JSON Pointer
into `$defs`. Tool-list discovery refreshes on explicit request. Use the provider's native
tool name even if no alias exists. An alias never grants permission to run a tool.

## Give the listener real audio

Call `module` with [this muser request](../examples/muser.json) to hear two instruments
and an exact hidden repeat. The host substitutes a new output directory for the exact
string `$out`, or a WAV filename for `$wav`. Every operation gets a different folder.
Return a normal MCP WAV audio block or write files there. Use short mono/stereo WAVs.
An arbitrary path mentioned in provider text is never fetched automatically.

Without `compare`, each result includes `sources`, usable in the next `play` call.
With `compare`, all operations must produce WAVs. VSTudio returns one anonymous reel.
Set seconds to fit the shortest output. A module that returns only measurements can be
queried independently and has no audio to compare. For stateful batches with setup calls,
omit compare, then use the render step's sources.

## Integration notes

| Provider | Local verification on Apple Silicon |
|---|---|
| [muser](https://github.com/muser-audio/muser) v0.10.2 | Instrument audition, output import, comparison |
| [headless-plugin-host](https://github.com/cyrillsemenov/headless-plugin-host) v0.2.0 | Rendered OTT through hph_render, 48 kHz WAV |
| [Serum MCP fork](https://github.com/skitse/serum-mcp) | Tool discovery and factory preset search |
| [Ableton MCP](https://github.com/ahujasid/ableton-mcp) | Server reported tools. Live's Remote Script was offline |
| [Ableton PR 212 stack](upstream.md) | 119 tools, all 21 selected read tools listed. Detail clip tests used simulated Live objects |
| [Vital MCP plus PRs 2 and 3](upstream.md) | Eight tools, three selected. Detected a changed LFO in two generated presets. No Vital audio test |
| Local DAW Tools | Tool discovery. This private helper is optional and has no catalog ID |

A [second round of 20 providers](research/provider-probes.json) covered FL Studio file
writing, RPP reading, MusicXML, Guitar Pro, Strudel, independent synth and DSP helpers,
and isolated schema discovery with several DAW servers. Their exact commit IDs, observed
tool counts, successful and failed calls and WAV counts are recorded separately.
[Check the result for an individual module](support.md). These probes used isolated
processes with networking disabled. Strudel and Guitar Pro emitted startup text that
the MCP client logged as invalid protocol lines before it successfully handled requests.
The SoundFont Renderer profile needs a separate native FluidSynth library and sound bank.
It was not included in the successful discovery count.

### Native Instruments

[Kontakt developer tools](https://github.com/NativeInstruments/claude/blob/main/plugins/kontakt-developer/commands/setup-mcp.md)
default to a local MCP endpoint on port 3006. The `kontakt-dev` profile offers
`@instrument` and `@tool` for script diagnostics. These operations do not load sound libraries.

[Maschine+](https://github.com/NativeInstruments/claude/blob/main/plugins/maschine-plus/skills/maschine-plus-mcp/SKILL.md)
runs its own server. `vstudio config maschine-plus` prints the one device exception to
the loopback HTTP rule. Only the exact `http://maschine-plus.local:3019/mcp` address with
`device = "maschine-plus"` in local TOML is supported. It uses unencrypted HTTP on the
local network. Enable it only for a trusted device on a trusted network. The template
grants no tools. The profile includes project, group, pattern, MIDI, modulation and
plugin parameter names. No hardware connection was tested.

Additional launch templates cover [Sidechain](https://github.com/blackwell-systems/mcp-vst-sidechain),
[Simply Nexus](https://github.com/simply-audio/nexus), [Carla](https://github.com/agrathwohl/carla-mcp-server),
[vst3-mcp](https://github.com/joshuapointer/vst3-mcp), [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP),
[PlugShell](https://github.com/enkerewpo/plugshell) and [PlugProbe](https://github.com/lucianodato/plugprobe).
These are protocol examples. Their actual binaries were not tested here. We welcome
verified configurations. No external provider is bundled or downloaded on first use.

## A single connection can serve multiple VST modules

The [BetterFL extensions](https://github.com/BetterInc/mcp-bridge-serum2) illustrate
the design. Generate `vstudio config fl-serum` and `vstudio config fl-fabfilter`. Both refer
to **one** `[modules.betterfl]` table. Configure its local command once, then choose the
permitted operations on that shared table. This is a setup example. Check the installed
extensions and current tool names in your own FL Studio environment.

```toml
active_daw = "betterfl"

[modules.betterfl]
command = "/path/to/your/local/bridge"
allow = ["fl_extensions","fl_serum_params","fl_fabfilter_params"]
```

Use `module(name="daw",calls=[{"tool":"@extensions"}])` to check the bridge's extensions.
Use `module(name="fl-serum",describe="@params")` for Serum or
`module(name="fl-fabfilter",describe="@params")` for the FabFilter schema.
VSTudio resolves the aliases against the specific profile, checks the backend allowlist and
orders both requests on the same DAW. Omnisphere 2, Playbox, Newtone and Toxic Biohazard
have separate profiles as well. Grant their tools individually if present.

For an independent [Vital MCP](https://github.com/mard4/vital-mcp), use a different
provider. Import only the WAVs it returns or places under the per-call output folder.
The [support matrix](support.md) separates source references and actual runtime results.

## Trust boundary

The catalog is data. A module runs as your user and may read files, write output, access
the network or change your project. The tool-name allowlist does not constrain every
argument. Trust only tools and clients you have reviewed. Enable the smallest set needed.
Keep credentials out of repository files, review host permissions and use project copies.
Third-party provider paths and audio results can be visible to the MCP client and its model.
