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
| Local DAW Tools | Tool discovery. This private helper is optional |

Additional launch templates cover [Sidechain](https://github.com/blackwell-systems/mcp-vst-sidechain),
[Simply Nexus](https://github.com/simply-audio/nexus), [Carla](https://github.com/agrathwohl/carla-mcp-server),
[vst3-mcp](https://github.com/joshuapointer/vst3-mcp), [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP),
[PlugShell](https://github.com/enkerewpo/plugshell) and [PlugProbe](https://github.com/lucianodato/plugprobe).
These are protocol examples. Their actual binaries were not tested here. We welcome
verified configurations. No external provider is bundled or downloaded on first use.

## Trust boundary

The catalog is data. A module runs as your user and may read files, write output, access
the network or change your project. The tool-name allowlist does not constrain every
argument. Trust only tools and clients you have reviewed. Enable the smallest set needed.
Keep credentials out of repository files, review host permissions and use project copies.
Third-party provider paths and audio results can be visible to the MCP client and its model.
