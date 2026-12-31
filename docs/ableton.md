# Ableton Live MCP for arrangement and plugin experiments

For [AbletonMCP](https://github.com/ahujasid/ableton-mcp) use its matching Remote Script
and select it as a control surface. Our local test used MCP 1.5.0. Tool discovery worked,
but the Live control port was offline. The offline reader separately extracted eight
notes from a real Live example clip.

```toml
[modules.ableton]
command = "/absolute/path/to/ableton-mcp"
env = {DISABLE_TELEMETRY = "1"}
allow = ["get_session_info","get_track_info","get_clip_notes","get_device_parameters","get_remote_script_info"]
```

Ask for a track and only the drive parameters in **one** MCP call. The filter runs
locally before the parameter list reaches the model. Indices are zero-based.

```json
{"name":"ableton","calls":[{"tool":"@version"},{"tool":"@tracks","args":{"track_index":1}},
{"tool":"@params","args":{"track_index":1,"device_index":0},"filter":"drive"}]}
```

`arrange` can [read a Session clip](daws.md) using the stock `get_clip_notes` schema.
A clip flagged as inconsistent with the UI is rejected. For a saved set, use
`{"project":"/absolute/path/to/song.als","number":1}` with configured project roots.

To follow the current Detail clip and selected MIDI notes, inspect automation or read
sidechain routing, see [the optional PR stack and VSTudio selection extension](upstream.md).
Its staged surface is separate from your installed Remote Script. A
[map of 83 upstream proposals](ableton-prs.md) records what each proposal concerns.

Use [Live Ear](https://github.com/buntec/live-mcp) for independent measurement or
[Live Extension](https://github.com/ulm0/ableton-live-mcp) for an alternative local HTTP provider.
Check versions and port availability before enabling them. The original upstream stays
independent. Batch reads, filtering and note conversion belong in this project. Only
a missing in-host primitive warrants maintaining a separate Remote Script patch.
