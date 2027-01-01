# Inspect plugin controls and check a mix before rendering

[中文用法](#中文用法) · [Batch examples](batch.md) · [Plugin checks](compatibility.md)

Use native parameter names and units across built-in effects, installed VST3 plugins and
macOS Audio Units. The same six MCP tools remain available. These two optional steps work
in the offline worker and leave a running DAW alone. Only load plugins you trust.

## One control across plugins

Today, `discover` returns native controls and `module` resolves provider-specific
operations. An alias is local to its module. For example, `surge-docs` uses `@params`
to search a manual, while `pazo-surge` uses it to list preset parameter definitions.
Neither reads a device in a running DAW.

Our next step is an optional mapping in a plugin card. Each mapping would identify
the target, operation, native key, units, applicable versions and modes. The first
test will request 47% wet on [GATE-12](../src/vstudio/cards/gate-12.json) and
[Surge XT Effects](../src/vstudio/cards/surge-xt-effects.json). The [direct native baseline](../examples/wet-mix.json) already passed offline preflight
with GATE-12 1.3.3 and Surge XT Effects 1.4.2. Both values read back exactly,
`mix=0.47` and `output_mix=47`. Reproduce with `uv run vstudio batch --preflight examples/wet-mix.json`.
For each plugin, compare the translated
request against a direct native write using readback and repeated renders of the
same drum loop. Equal percentages can sound different across plugins.

If a mapping does not apply, report why and keep native controls available.
A live DAW adapter will also need to distinguish two instances on the same track
and verify readback and undo against the intended instance.

## Inspect several plugins

```sh
uv run vstudio controls examples/controls.json
uv run vstudio batch --preflight examples/batch-mix.json
```

Both commands use built-in effects. For installed instruments and effects, send this
to `discover` over MCP.

```json
{
  "controls": [
    {"plugin":"Magical8bitPlug2.vst3","keys":["osc_type","attack","advanced"]},
    {"plugin":"OTT.vst3","keys":["depth"]},
    {"plugin":"@filter","query":"cutoff"}
  ]
}
```

Each entry identifies a plugin, optional bundle `member` and the controls to inspect.
Give up to 16 explicit `keys` or use a substring `query` and zero-based `start` to page
through matches. A choice field returns up to 16 options starting at `option_start`.
Missing keys have an error in place of a value. A failed plugin load leaves the other
entries available. The CLI accepts just the array in [this file](../examples/controls.json).

The current value is the worker's reset value. Numbers include min, max, step and unit
when available. A null step or unit means the host did not supply it. Keep the native
value even for a percentage. For instance, 40% depth on OTT is `40` and a built-in
delay mix of 40% is `0.4`.

## Check a batch plan

Send this to `batch`. On one Apple Silicon Mac the worker read back Triangle,
0.02 and false for the instrument, plus depths 40 and 75 for OTT.

```json
{
  "plan": {
    "preflight": true,
    "tracks": {
      "Lead": {
        "source": "midi",
        "chain": [
          {"plugin":"Magical8bitPlug2.vst3","params":{"advanced":false,"osc_type":"Triangle","attack":0.02}},
          {"plugin":"OTT.vst3","params":{"depth":40}}
        ]
      }
    },
    "mixes": {"base":{},"strong":{"Lead":{"knobs":{"1":{"depth":75}}}}}
  }
}
```

The worker tries each distinct unmuted stage configuration in its input role once.
It checks instrument versus effect placement, parameter names, types, supplied
bounds and choice labels, then reads back the settings after applying the whole
stage. `first_use` identifies the first mix, track and zero-based chain index.
`uses` counts repeated placements. Compare `params` with `readback`. Controls with
different values appear under `different`, including ordinary plugin rounding.
Floating-point comparisons allow relative error 1e-6 or absolute error 1e-7.

The CLI exits with status 1 on a failed check or changed value. No setting is
automatically corrected. The report includes intended values and mix names, so keep it
separate from a blind listener. Remove `preflight` to render the original plan after
review. Preflight skips external jobs and does not test their permissions, source
files, live DAW state, sound quality or whether a control audibly affects the signal.
Use [two-pass verification](compatibility.md) for a bundled recipe.

## 中文用法

用 `discover(controls=[...])` 一次查几款插件的旋钮、数值范围、单位和枚举项。用
`batch` 的 `plan.preflight=true` 在本地工作进程试设参数，查看插件实际读回的值。
同一条乐器链试两个 OTT 深度，只需检查一组乐器设置和两组效果器设置。

`errors` 表示参数或插件出错，`different` 标出插件实际采用了其他值的旋钮。
插件自动取整也会记录。预检不渲染音频、不启动外部 MCP、不修改已打开的 DAW。
是否听得出区别，需要渲染后再判断。
