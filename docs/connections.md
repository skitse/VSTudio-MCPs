# Connect synths, MIDI tools and audio analysers through one MCP

[Support matrix](support.md) · [中文支持表](support.zh-CN.md) · [Setup and permissions](modules.md) · [Observed provider versions](research/provider-probes.json)

Keep the musician’s DAW selected. Add an instrument, MIDI writer, DSP helper or analyser
only when it helps the current decision. The examples below use operations exposed
through the existing `module` and `batch` tools. They require separately installed, trusted
providers. VSTudio never installs or starts an unconfigured backend.

## Which synth does a parameter belong to?

The [Pazo adapter](https://github.com/valongo-audio/pazo/tree/968efc1f5623dff66f96df3029ec13934c45da35)
can describe the parameters its preset writer understands. One `[modules.pazo]` table
serves 20 Arturia instruments plus Vital and Surge XT. On 2027-01-01 UTC we asked for each
instrument individually and checked that each response identified the requested model.
The 951 entries count parameter definitions across instruments. They can include the
same control on different instruments. These reads do not require an open synth.

To select a few models, generate a template with one table per backend.

```sh
uv run vstudio config arturia-dx7-v arturia-mini-v4 pazo-vital surge
```

Review [the minimal read-only setup](../examples/sound-design.toml) and give each
command its real local path in `~/.config/vstudio-mcps/config.toml`. With those servers
installed, run the [five-target query](../examples/sound-design.json).

```sh
uv run vstudio probe pazo
uv run vstudio batch examples/sound-design.json
```

In a single `module` call, ask for two controls on the DX7 V.

```json
{
  "name": "arturia-dx7-v",
  "calls": [{"tool": "@params", "filter": "attack", "names_only": true}]
}
```

This returned `op1_attack` and `op2_attack`. Omit `names_only` to inspect definitions.
Filtering supports object keys and lists with `name`, `key`, `alias` or `xml_tag`. It returns
the match count and up to 24 matches. The instrument is supplied by the profile.
Conflicting selectors are rejected. Calls by native tool name retain their original schema.
`@instruments` and `@presets` on `pazo` call `list_catalog` with the relevant category.
To inspect a preset file use `@inspect` with the appropriate path. Creation or export
requires a separately allowed tool, a compatible installed instrument and vendor templates.

### Instruments checked through Pazo

The version column records the authoring target reported by [Pazo's version table](https://github.com/valongo-audio/pazo/blob/968efc1f5623dff66f96df3029ec13934c45da35/src/pazo/arturia_catalog.py#L18-L39).
It is independent of whether a plugin is installed on a particular Mac. Pigments appears
in the upstream catalog workflow. We have no parameter-authoring check for Pigments.

| Instrument | VSTudio profile | Control definitions | Upstream target |
|---|---|---:|---|
| Vital | `pazo-vital` | 96 | — |
| Surge XT | `pazo-surge` | 86 | — |
| Mini V4 | `arturia-mini-v4` | 29 | 4.0.4.6366 |
| Jun-6 V | `arturia-jun-6-v` | 27 | 1.6.6.6366 |
| Prophet-5 V | `arturia-prophet-5-v` | 33 | 1.3.5.6366 |
| Jup-8 V4 | `arturia-jup-8-v4` | 32 | 4.6.4.6366 |
| OP-Xa V | `arturia-op-xa-v` | 28 | 1.7.4.6366 |
| CS-80 V4 | `arturia-cs-80-v4` | 45 | 4.3.4.6366 |
| KORG MS-20 V | `arturia-korg-ms-20-v` | 28 | 1.3.4.6366 |
| Acid V | `arturia-acid-v` | 23 | 1.1.5.6367 |
| SEM V3 | `arturia-sem-v3` | 35 | 3.0.1.6366 |
| MiniFreak V | `arturia-minifreak-v` | 26 | 5.1.2.6282 |
| Solina V2 | `arturia-solina-v2` | 40 | 2.13.4.6366 |
| MiniBrute V | `arturia-minibrute-v` | 43 | 1.0.6.6366 |
| Memory V | `arturia-memory-v` | 52 | 1.0.0.8646 |
| Synthx V | `arturia-synthx-v` | 41 | 1.0.7.6366 |
| Jup-8000 V | `arturia-jup-8000-v` | 65 | 1.0.1.6366 |
| SQ80 V | `arturia-sq80-v` | 50 | 1.6.5.6366 |
| Prophet-VS V | `arturia-prophet-vs-v` | 43 | 1.3.4.6366 |
| CZ V | `arturia-cz-v` | 46 | 1.9.4.6366 |
| DX7 V | `arturia-dx7-v` | 44 | 1.13.4.6366 |
| Matrix-12 V2 | `arturia-matrix-12-v2` | 39 | 2.13.4.6366 |

## Move MIDI to a synth and two analysers in one request

The [four-provider check](../examples/module-chain.json) uses these backends.

1. [FL Studio MCP Mac](https://github.com/purahmanian/flstudio-mcp-mac) writes four
   notes into a MIDI file. This file writer works with the mock bridge and no FL session.
2. [MIDI Composer](https://github.com/voho/midi-composer-mcp) receives its own copy of the
   MIDI and prints a WAV. The tested synthesizer returns one channel.
3. [libsonare](https://github.com/libraz/libsonare-mcp) measures loudness and
   [Audio Analyser](https://github.com/elarmuzik1993/Audio-Analyser-MCP) inspects waveform
   statistics. Both can run as soon as the WAV is ready. A request for stereo width on
   this mono file correctly returned an error in a separate trial.
4. VSTudio combines that same WAV with a drum input and compares two complete mixes.
   The two reports describe the original printed instrument, before the final mix.

Use [these four TOML entries](../examples/module-chain.toml) with locally reviewed
executables. The example uses the CLI to keep the generated audio on disk. Over MCP,
supply the same file contents as the `plan` argument to `batch`.

```sh
uv run vstudio batch examples/module-chain.json
```

| Token in an argument | Value |
|---|---|
| `$out`, `$wav` | A fresh local directory or output WAV name for this call |
| `$file:1` | The only eligible file staged by call 1 within the current job |
| `$from:notes:1` | The only eligible file staged by call 1 of the job named `notes` |
| `$from:notes:1:2` | File 2 when the first call produced multiple files, in sorted relative-path order |
| `$synth:1` in a track's `source` | WAV 1 across the job named `synth`, as in the original [mix workflow](batch.md) |

Indices start at one. References are whole argument values and can occur in nested
objects and arrays. Across independent providers the file links determine the order,
even when the client sorts JSON keys. Use one ordered calls array for stateful steps on
the same resource. Cycles, including conflicting same-resource order, fail before any
provider starts. A job waiting for a file
does not occupy a provider slot. Same-resource operations remain ordered. A failed
producer blocks its dependent jobs. Unrelated jobs can finish. If any job failed, no
mix is printed and no completed operation is automatically retried or undone.

Only staged WAV, MIDI, MusicXML/MXL, FLAC, MP3, AIFF and OGG files are eligible.
The `files` list includes all supported formats when a non-WAV is present. Otherwise
use `sources`, which always selects WAVs. Each list exposes at most 36 files.
VSTudio ignores symlinks and file paths in provider text, makes a private copy for
each receiving call and keeps those copies inside the local run workspace.
Treat a handoff to a network-enabled provider as sharing that file with the provider.
Choose explicit trusted programs and permissions before running a plan.

Set `report:true` on a job to keep its compact result alongside a mix. A report may
reveal settings, so use it only for evidence that should be available before blind
selection. The default mixed result includes completed job names.

## Receive audio directly from a voice engine

[The Vocal Synth Engine example](../examples/vocal-synth.json) needs the separate
[server](https://github.com/mcp-tool-shop-org/vocal-synth-engine), its default preset
and the `render_score` operation. Set the server’s `PRESET_DIR` to the correct location.
The measured build returned a 48 kHz mono WAV in the JSON field `wav_base64`.
VSTudio writes it as a local input while keeping the small text fields. Standard MCP
audio blocks are also accepted. Inline WAVs must be mono or stereo at 8–192 kHz, at most
48 MiB decoded. Use an output file for longer material.

## 中文速查

- 查某款合成器的可调参数，用上面的 `@params`。在 20 款 Arturia 中核对了 769 条定义，
  另外还有 Vital 96 条、Surge XT 86 条。参数表来自预设工具，真实发声要另外验证。
- 看跨模块传递，打开[四个服务的配置](../examples/module-chain.toml)和[一次调用的计划](../examples/module-chain.json)。
  FL 的独立写入器把 MIDI 放到 `$out`。合成器接收 `$from:notes:1`，把音频写到 `$wav`。
  两个分析器各自接收副本。整套流程不需要运行 FL Studio。
- 用 `report:true` 只带回指定分析结果。生成的混音仍能[按观察点回听](batch.md)。
  需要盲听时，避免提前返回能揭晓版本的参数。
- 想贡献独立乐器助手，可以照 [Arturia 绑定表](../src/vstudio/module_args.json) 的写法，
  在已有后端上加一个带乐器名的配置，不需要为每台合成器重新启动服务。
