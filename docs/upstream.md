# Upstream features and unmerged work

The main workflow uses a small client and replaceable providers. Unmerged code is opt-in.
The default installation does not download a fork, modify a DAW or install a Remote Script.
The [open Ableton PR map](ableton-prs.md) is a snapshot from 2026-12-31 UTC. Review
the source again before adopting a different commit.

## Ableton Live · optional capability stack

The [glassdimly PR series ending in #212](https://github.com/ahujasid/ableton-mcp/pull/212)
is stacked. Fetching its head avoids combining 44 overlapping diffs. Our pinned checkout
was [ad0473766e60](https://github.com/glassdimly/ableton-mcp/tree/ad0473766e607a7586e8333ff55439972e29613c)
(43 commits relative to the reported base). It is an independent build, not the installed
1.5.0 server. Use the matching Remote Script. A matching version string alone does not
guarantee it advertises the new operations.

| Source | Integration or decision |
|---|---|
| [#169](https://github.com/ahujasid/ableton-mcp/pull/169), [#170](https://github.com/ahujasid/ableton-mcp/pull/170), [#171](https://github.com/ahujasid/ableton-mcp/pull/171) | Expose undo state, track meters and automation override reads through the provider. Do not assume undo belongs to the agent. |
| [#181](https://github.com/ahujasid/ableton-mcp/pull/181), [#182](https://github.com/ahujasid/ableton-mcp/pull/182) | Inspect sidechain routing and preset data. Some VST3 plugins expose only Default. No promise of loading arbitrary vendor presets. |
| [#189](https://github.com/ahujasid/ableton-mcp/pull/189), [#196](https://github.com/ahujasid/ableton-mcp/pull/196), [#197](https://github.com/ahujasid/ableton-mcp/pull/197), [#198](https://github.com/ahujasid/ableton-mcp/pull/198) | Clip properties, envelope samples, signal path and current view plus our read-only selection overlay. |
| [#203](https://github.com/ahujasid/ableton-mcp/pull/203), [#204](https://github.com/ahujasid/ableton-mcp/pull/204), [#207](https://github.com/ahujasid/ableton-mcp/pull/207), [#212](https://github.com/ahujasid/ableton-mcp/pull/212) | Grooves, transport settings, take lanes and empty drum pads are accessible on the matched backend. |
| [#55](https://github.com/ahujasid/ableton-mcp/pull/55), [#165](https://github.com/ahujasid/ableton-mcp/pull/165), [#167](https://github.com/ahujasid/ableton-mcp/pull/167) | Applied the ideas of grid summaries and explicit note intervals. Our grid retains onset offsets, IDs and the out-of-range count. No automatic note clear or insert. |
| [#97](https://github.com/ahujasid/ableton-mcp/pull/97), [#99](https://github.com/ahujasid/ableton-mcp/pull/99), [#110](https://github.com/ahujasid/ableton-mcp/pull/110), [#119](https://github.com/ahujasid/ableton-mcp/pull/119) | Used as design comparisons for batch calls, grouped reads and host safety. Avoid duplicating incompatible command sets. |
| [#143](https://github.com/ahujasid/ableton-mcp/pull/143), [#162](https://github.com/ahujasid/ableton-mcp/pull/162), [#213](https://github.com/ahujasid/ableton-mcp/pull/213) | Reviewed capture, listener and recovery approaches. Recording and external listener submission remain outside this integration. We do not automatically retry uncertain edits. |

### Reproduce the isolated setup

Use only a checkout you trust. This example checks out a separate provider, installs
dependencies into that provider's own virtual environment and stages files in the VSTudio
workspace. It does not change your Live settings.

```sh
git clone --no-checkout https://github.com/glassdimly/ableton-mcp.git ../live-plus
git -C ../live-plus checkout --detach ad0473766e607a7586e8333ff55439972e29613c
uv sync --directory ../live-plus --locked
uv run vstudio stage-ableton ../live-plus
```

The staging command verifies the two critical files against fixed SHA-256 digests (use
LF checkout), preserves the upstream MIT license and refuses to overwrite its staging folder.
Review the copy of `VStudioMCP` before using it. In a disposable Live set, use that copy
as a separate control surface in place of the stock surface. Do not run two scripts on
the same socket. The upstream script still serves its own commands, including edits. Keep
it loopback-only. The [example TOML](../examples/ableton-plus.toml) grants **reads only**
to this MCP client. To roll back, select your original surface and provider again.

Run `vstudio probe daw`, then check `@status` on the real bridge before relying on new
capabilities. `@focus` returns the selected track/device and Detail clip, plus selected
note IDs on compatible hosts. The overlay calls the Live object model's
[selection API](https://docs.cycling74.com/apiref/lom/clip/) and
[Detail View](https://docs.cycling74.com/apiref/lom/song_view/). An empty selection
or an unsupported host never silently becomes a whole-clip import.

```json
{"name":"daw","calls":[{"tool":"@focus","grid":{"beats":4,"steps":4}}]}
```

To work locally on a chord selection, use the following `arrange` arguments. The first
selected onset becomes beat 0. The original beat and selected positions remain available
through the focus call.

```json
{"pull":[{"module":"ableton-plus","name":"Chord","selection":true}],"changes":{"bpm":132}}
```

For an explicit clip, keep its native addressing and use e.g.
`{"name":"daw","calls":[{"tool":"@clip","args":{"track_index":0,"location":"session","clip_index":0}},{"tool":"@envelope","args":{"track_index":0,"location":"session","clip_index":0,"mixer":"volume","points":17}}]}`.
This provider wraps integration arguments in its native params object automatically.

**Evidence:** 97 tests in 19 upstream offline test files passed. The MCP server reported 119
tools, including 76 integration commands. All 21 in the read-only example resolved. We tested
the staged class with simulated Live objects, including a two-note selection and a shifted
time origin. Live was not connected and no active installation was replaced.

## Vital · optional preset comparison build

We applied the changes of [mard4 #2](https://github.com/mard4/vital-mcp/pull/2)
and [gdstmsc #3](https://github.com/mard4/vital-mcp/pull/3) in an isolated checkout.
The first improves reference file diagnostics and supports double precision WAV.
The second catches changes in LFO curves, wavetable frames and duplicate routes.
The upstream GPL provider stays independent of the VSTudio environment.

```sh
git clone https://github.com/mard4/vital-mcp.git ../vital-lab
git -C ../vital-lab checkout --detach 3fdb358d44a2414f5624137b30cb5d37e7ddda8f
git -C ../vital-lab fetch origin refs/pull/2/head refs/pull/3/head
git -C ../vital-lab cherry-pick --no-commit 39b4076843cb09a56f14291f72c7a4871320e5c9 de5726475ce4c44f04ea6043e82db1559aff5d1f
uv sync --directory ../vital-lab --locked
```

Select its `vital-mcp` executable in `[modules.vital]`, allow `compare_presets` and
use `@compare` with `preset_a` and `preset_b`. A VSTudio client communicating with the
separate MCP 2.3.0 process detected the edited LFO in two generated fixtures.
67 upstream tests passed, two skipped (installed plugin and real preset library).
No real Vital render was verified.

## Native hosting issues

We reviewed Pedalboard's [playhead tracking](https://github.com/spotify/pedalboard/pull/474),
[AU sidechain buffer handling](https://github.com/spotify/pedalboard/pull/521),
[named-plugin scanning](https://github.com/spotify/pedalboard/pull/522) and
[Windows effect processing](https://github.com/spotify/pedalboard/pull/476).
These native changes were not compiled into our host. MIDI scheduling is distinct from
host tempo synchronization. A DAW, OS and plugin build specific test is needed for each.
