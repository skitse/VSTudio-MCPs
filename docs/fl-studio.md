# FL Studio MCP and offline FLP patterns

To inspect an FL Studio song without launching FL, set [project roots](arrange.md)
and call `arrange` with `{"project":"/absolute/path/to/song.flp","number":1}`.
The reader scans FL events and uses [PyFLP](https://github.com/demberto/PyFLP)'s
24-byte note layout. `number` is a pattern ID. Omit it for the first populated pattern.
A local FLP test found six populated patterns. The first yielded 105 notes across three
channels. A pattern is not the playlist. FL plugin and mixer states do not transfer.

For a running session, install [DylanCop/fl-studio-mcp](https://github.com/DylanCop/fl-studio-mcp)
and the supplied MIDI bridge. Configure:

```toml
[modules.fl]
command = "/absolute/path/to/fl-studio-mcp"
args = ["serve"]
allow = ["fl_status","fl_playlist_tracks","fl_mixer_overview","fl_plugins_overview","fl_read_piano_roll"]
```

Check `@song` first. Run **FLMCP Export Notes** in the Piano Roll before `@notes`.
The script exports the selection, or all notes when nothing is selected. The adapter
uses beats, integer pitch and the exported 0–1 velocity. Check the [upstream tool reference](https://github.com/DylanCop/fl-studio-mcp/blob/main/docs/TOOLS.md).

[dawhubapp/flstudio-mcp](https://github.com/dawhubapp/flstudio-mcp) is another integration.
Its offline operations use an additional flpdiff bridge. Both live_execute and offline_execute
can mutate data. Keep them disabled until you intend to use that functionality.
