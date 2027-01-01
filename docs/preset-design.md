# Sound design with preset branches

Use a dedicated synth MCP for its native patch model. VSTudio coordinates schema
lookup, independent copies, file handoff, readback and audio. A preset branch
can change a wavetable, an LFO shape and its destination together. No extra
top-level MCP tools are needed.

## Ask for the relevant fields

The [two-provider example](../examples/preset-tools.json) requests the second
Serum oscillator warp stage, modulation matrix and LFO fields alongside Vital
wavetable and modulation inputs. Use `describe` as a separate entry in `calls`.
A fragment after `#` is a JSON Pointer into the tool's input schema. For example,
`{"describe":"edit_preset#/$defs/ModRouteSpec/properties/aux_source"}` asks
about secondary modulation sources. The provider must be configured and the
tool allowed. Describe entries use the catalog without invoking the editor.
They count towards one-based call numbers. Each job resolves its schema requests
before executing calls. Large objects return keys or a preview within the existing
character budget. Send a more specific pointer for details.

## Keep the source and change one aspect at a time

- Put trusted preset directories in top-level `preset_roots = ["~/PresetLab"]` in
  your local config. Use `fork_preset` to name the top-level file argument for
  an editor, such as `preset_path` for Serum or `preset` for Vital. The editor
  receives a fresh copy under the call's output directory. It may rename that copy.
- Use `$file:1` twice to branch from the same first result. Use `$from:job:1`
  across jobs. VSTudio passes files staged under a call's output directory,
  ignoring filenames in the provider's text. Supported preset extensions are
  `.vital`, `.SerumPreset`, `.vstpreset` and `.fxp`. Each provider still needs
  to understand the format. External samples and tables stay where they are.
- This copies the specified file only. Check other provider settings and paths.
  Editors may create backups or auxiliary files. Normal calls without
  `fork_preset` retain their upstream behavior, including in-place writes.
  Use a separate testing directory for each provider.
- `select_lines` keeps successful output lines containing any listed substring,
  ignoring case, before the response is shortened. The result counts omitted
  lines. Remove the filter for full context, especially for warnings. Tool errors
  bypass the filter.

## Reproduce the checks

Start with `uv run vstudio config serum vital`. Review the generated configuration,
set executable paths and add only the necessary tool names to each allowlist.
Keep the examples offline from your DAW. The editors operate on files.

| Plan | Required provider tools | What was tested |
|---|---|---|
| [Vital](../examples/vital-branches.json) | create_preset, edit_preset, compare_presets, get_preset_parameters | Generate a three-frame wavetable. One branch uses a custom LFO to scan frames. The other uses a 12-frame pulse morph, a macro and velocity. Both retain the original envelope routing. |
| [Serum 2](../examples/serum-branches.json) | edit_preset, describe_preset, audition | Create a base, a retriggered LFO contour and a sync → low-pass warp with velocity. Render the three presets against the same bass phrase. |
| [Field lookup](../examples/preset-tools.json) | Serum edit_preset, Vital create_preset, edit_preset, list_parameters | Inspect five fragments and read Vital's oscillator frame range. |

For Vital, point the provider's `VITAL_DATA_DIR` at a test directory. The tested
[Vital MCP](https://github.com/mard4/vital-mcp) includes the [local PR stack](upstream.md)
and accepts the absolute `$out` directory as its creation subfolder.
For Serum, use the [audition-enabled fork](https://github.com/skitse/serum-mcp),
an activated Serum 2 VST3 and a copy of its init fixture at
`~/PresetLab/init_preset.SerumPreset`. Set `SERUM_PRESETS_PATH` and
`SERUM_AUDITION_DIR` to test locations.

```sh
uv run vstudio batch examples/preset-tools.json
uv run vstudio batch examples/vital-branches.json
uv run vstudio batch examples/serum-branches.json
```

In a combined two-job run on Apple Silicon, Serum returned three distinct renders
with no cache hits. Vital was checked by file comparison, without audio.
Using o200k_base on the two Serum inspection result values, filtering reduced
939 tokens to 326. For the three Vital authoring result values it reduced
1,231 to 301. Counts exclude paths outside result values, tool schemas, audio
and other calls. These examples measure workflow behavior, not musical quality.
