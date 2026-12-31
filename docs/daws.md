# Connect a DAW to VSTudio MCPs

A thin adapter maps a musical request to an installed MCP server. You can keep your
current DAW tools and add VSTudio's arrangement, listening and exchange features. Start
with a disposable project and read tools. Choose [file exchange](arrange.md) if you
prefer to leave the DAW disconnected.

1. Find a provider via `uv run vstudio catalog daw`. Open its [upstream instructions](catalog.md).
2. Install and verify the provider yourself before trusting it. `uv run vstudio config cubase`
   prints a starting configuration. Copy the required entry to
   `~/.config/vstudio-mcps/config.toml` and review the explicit allowlist.
3. `uv run vstudio probe cubase` checks whether the MCP server advertises your selected
   operations. A connected MCP server may still have no project connection.
4. Call `module` with `{"name":"cubase","calls":[{"tool":"@song"}]}` to read the open
   project. Aliases translate tool names. The provider's own argument names still apply.
   Query one schema with `{"name":"cubase","describe":"@notes"}`.

| Setup | Native integration | Independent file route |
|---|---|---|
| [Ableton Live](ableton.md) | Remote Script, optional Live Extension or Ear | .als MIDI excerpt, MIDI and stems |
| [FL Studio](fl-studio.md) | MIDI bridge and staged piano roll | .flp pattern reader, MIDI and stems |
| [Cubase](cubase.md) | Cubase 16 project plugin and local MCP | MIDI and stems |
| Logic, GarageBand | macOS bridges with host permissions | MIDI and stems |
| REAPER, Bitwig, Pro Tools, Studio One, Fender Studio Pro | [Separate provider profiles](catalog.md) for transport, tracks or plugins | MIDI and stems, DAWproject where supported |
| Other workstations and trackers | Search `catalog`, or configure your own MCP | Use an interchange format supported by the destination |

## Stay in one DAW

Set `active_daw` above the TOML tables when more than one DAW bridge is configured.
Ask VSTudio for `module(name="daw", describe="@song")` if the chosen entry has a song alias.
Independent plugin MCPs stay available through their own IDs. To import a single selection,
use the matching typed reader ID below. The [support matrix](support.md) records the
difference between command templates and local tests.

## Optional import from several sources

Pass this to `arrange` after configuring the individual readers. You can also request
just one entry. Give the common BPM explicitly. Each clip's time origin must match the
intended start. The bridge preserves event spacing in beats and maps velocities to MIDI.

```json
{"pull":[
  {"module":"ableton","name":"Bass","args":{"track_index":1,"clip_index":0}},
  {"module":"fl","name":"Top","args":{}},
  {"module":"cubase","name":"Keys","args":{"track":"Piano","from":1,"to":5}}
],"changes":{"bpm":140,"tracks":{"Bass":{"voice":"bass"},"Top":{"voice":"pluck"}}}}
```

The direct note adapters have contract tests with representative data. A simultaneous
three-DAW session has **not** been tested. They create a new local arrangement. They
do not modify the original projects. Live writes would need per-provider selection,
conflict handling, readback and undo support. Adapters with no verified typed reader
still expose configured tools through `module`.
