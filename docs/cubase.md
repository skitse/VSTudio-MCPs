# Cubase MCP and MIDI note import

Install [MCP for Cubase](https://github.com/johannhartmann/cubase-mcp) for Cubase 16.
Open a test project, enable the project plugin and select observe permissions.
Use the loopback endpoint from the [client guide](https://github.com/johannhartmann/cubase-mcp/blob/main/docs/clients.md).

```toml
[modules.cubase]
url = "http://127.0.0.1:7720/mcp"
allow = ["project_overview","find_tracks","get_notes","get_inserts","get_plugin_params"]
```

Run `uv run vstudio probe cubase`, then ask `module` for
`{"name":"cubase","calls":[{"tool":"@song"},{"tool":"@notes","args":{"track":"Piano","from":1,"to":5}}]}`.
The [get_notes contract](https://github.com/johannhartmann/cubase-mcp/blob/main/docs/tools.md#get_notes)
groups notes by part. The adapter uses relative starts and lengths in beats, accepts numeric
and structured pitches and drops muted notes. Use [arrange.pull](daws.md) for conversion.

For MCU, see [Yoka](https://github.com/yokadeeds-dev/yoka-cubase-mcp). Surface control
does not imply note-level project access. This project does not decode proprietary CPR files.
If the plugin is unavailable, export a MIDI excerpt instead. Live Cubase verification is welcome.
