# Free and open-source VST3 plugins for AI music production / 免费开源插件实测

Start with [Dexed](https://github.com/asb2m10/dexed), [JS80P](https://github.com/attilammagyar/js80p)
and [Gen VST](https://github.com/binbuf/gen-vst). The [six-take plan](../examples/open-synths.json)
plays the same MIDI against one backing track, changing two settings per instrument.
One local run returned six distinct takes with no failures in 1.861 s on Apple Silicon.
The six plugin calls ran through one worker. The duration excludes downloads and model time.

先选用下表对应的官方版本。三款合成器共用同一段 MIDI 和伴奏，每款试两个设置。只装了 Dexed 也可以单独跑滤波器对比。

```sh
uv run vstudio plugins open-source
uv run vstudio verify dexed
uv run vstudio play dexed
uv run vstudio play --plan examples/open-synths.json
```

## Releases and results / 发行包与测试结果

We selected downloadable macOS builds covering synthesis, drums, mixing and spectral effects.
Links point to the tested releases. License labels describe the source repositories.
No binaries or presets are redistributed. See [English test notes](compatibility.md)
for exact controls and [measurement records](../src/vstudio/plugin_reports.json) for repeat variation.

14 个上游项目提供 15 个 VST3。每个配方都经过两轮无缓存渲染和独立复测。
音量匹配后，设置之间的最小波形差异须高于同一设置的最大重复差异及 −70 dB。
表中只有通过的项目带播放命令。结果仅覆盖 Apple Silicon 上列出的参数组合，音色好坏由听者判断。

| Plugin / release | UTC | Source | 实测条件 | Run or limitation |
|---|---|---|---|---|
| [Dexed v1.1.1](https://github.com/asb2m10/dexed/releases/tag/v1.1.1) | 2026-11-27 | [GPL-3.0](https://github.com/asb2m10/dexed) | FM 合成，滤波截止值 | `vstudio play dexed` |
| [js80p v4.1.1](https://github.com/attilammagyar/js80p/releases/tag/v4.1.1) | 2026-07-05 | [GPL-3.0](https://github.com/attilammagyar/js80p) | 三个内置音色的起音与延音 | `vstudio play js80p` |
| [Gen VST v0.3.4](https://github.com/binbuf/gen-vst/releases/tag/v0.3.4) | 2026-05-30 | [GPL-3.0](https://github.com/binbuf/gen-vst) | 相同 MIDI 对比 FM 和 SQ | `vstudio play gen-vst` |
| [Bombo v1.0.1](https://github.com/hyperfocusdsp/bombo/releases/tag/v1.0.1) | 2026-05-27 | [GPL-3.0](https://github.com/hyperfocusdsp/bombo) | 关闭噪声，比较底鼓尾音音高 | `vstudio play bombo` |
| [ZL Equalizer 2 1.4.2](https://github.com/ZL-Audio/ZLEqualizer/releases/tag/1.4.2) | 2026-11-09 | [AGPL-3.0](https://github.com/ZL-Audio/ZLEqualizer) | 第一段打开，比较 600 Hz 增益 | `vstudio play zl-equalizer-2` |
| [ZL Compressor 0.6.1](https://github.com/ZL-Audio/ZLCompressor/releases/tag/0.6.1) | 2026-09-28 | [AGPL-3.0](https://github.com/ZL-Audio/ZLCompressor) | 固定 6 比 1，比较鼓组压缩门限 | `vstudio play zl-compressor` |
| [ZL Splitter 0.4.0](https://github.com/ZL-Audio/ZLSplitter/releases/tag/0.4.0) | 2026-11-07 | [AGPL-3.0](https://github.com/ZL-Audio/ZLSplitter) | 高低频拆分，比较三个分频点的立体声返回 | `vstudio play zl-splitter` |
| [GATE-12 v1.3.3](https://github.com/tiagolr/gate12/releases/tag/v1.3.3) | 2026-01-21 | [GPL-3.0](https://github.com/tiagolr/gate12) | 节奏门混合量 | `vstudio play gate-12` |
| [TIME-12 v1.2.3](https://github.com/tiagolr/time12/releases/tag/v1.2.3) | 2026-01-11 | [GPL-3.0](https://github.com/tiagolr/time12) | 音频触发、自由速率，比较鼓组时间效果混合量 | `vstudio play time-12` |
| [REEV-R v1.4.0](https://github.com/tiagolr/reevr/releases/tag/v1.4.0) | 2026-01-22 | [GPL-3.0](https://github.com/tiagolr/reevr) | 鼓组混响 44% 和 100%，重复渲染有差异 | `vstudio play reev-r` |
| [Surge XT Effects v1.4.2](https://github.com/surge-synthesizer/surge/releases/tag/v1.4.2) | 2026-12-28 | [GPL-3.0](https://github.com/surge-synthesizer/surge) | 延迟反馈归零，混合量 47% 和 100% | `vstudio play surge-xt-effects` |
| [Surge XT v1.4.2](https://github.com/surge-synthesizer/surge/releases/tag/v1.4.2) | 2026-12-28 | [GPL-3.0](https://github.com/surge-synthesizer/surge) | 仅插件包，声像与八度变化未稳定超过重复渲染差异 | inconclusive |
| [RipplerX v1.5.20](https://github.com/tiagolr/ripplerx/releases/tag/v1.5.20) | 2026-12-01 | [GPL-3.0](https://github.com/tiagolr/ripplerx) | 弦与马林巴模型差异未超过重复渲染差异 | inconclusive |
| [SpectrumWorx v3.0.0](https://github.com/surge-synthesizer/SpectrumWorx/releases/tag/v3.0.0) | 2026-12-21 | [GPL-3.0](https://github.com/surge-synthesizer/SpectrumWorx) | 默认机架改变 FFT 大小未测出差异 | inconclusive |
| [Fire v2.1.1](https://github.com/jerryuhoo/Fire/releases/tag/v2.1.1) | 2026-12-11 | [AGPL-3.0](https://github.com/jerryuhoo/Fire) | 参数探测 40 秒超时，渲染进程 25 秒超时 | timeout |

## Load a trusted standalone VST3 / 加载独立插件

Use the publisher's installation instructions when a plugin needs shared data or factory banks.
For a trusted standalone bundle outside the system scan, set this top-level key in
`~/.config/vstudio-mcps/config.toml` before any section headers. Use absolute paths.
VST3 plugins execute native code. Only add bundles whose publishers you trust.

独立插件可在本机配置文件最上方逐个指定。路径只由本机配置提供，模型按文件名调用。
缺失路径会跳过，同名插件有多个匹配时会报错。需要音色库或其他资源的插件请按上游说明安装。

```toml
vst3_paths = ["/absolute/path/to/Dexed.vst3"]
```

## Surge XT helpers / 现成的 Surge XT 工具

Use `vstudio catalog surge` to find [OSC and parameter lookup](https://github.com/RandyNorthrup/surge-xt-mcp),
[patch editing](https://github.com/valongo-audio/pazo), [headless rendering](https://github.com/redsquidleader/surge-xt-mcp)
and [manual search](https://github.com/rithulkamesh/surgext-mcp).
For the manual, follow the author's build and ingest instructions, run `vstudio config surge-docs`,
set the absolute path to the built server, allow only the tools you need and run `vstudio probe surge-docs`.
The four [tool names](https://github.com/rithulkamesh/surgext-mcp/blob/master/src/server.ts#L25-L65)
were listed by the [tested build](https://github.com/rithulkamesh/surgext-mcp/tree/4fdfd7caf7caa877aa403b0694e555adbdb65500).
We used its bundled 2026-05-20 index. The [two-call batch](../examples/surge-docs.json)
retrieved the Classic oscillator and Filter Cutoff sections.

```sh
uv run vstudio batch examples/surge-docs.json
```

Surge XT 的说明书查询、预设编辑、离线渲染和原生效果器可分别使用。
本轮原生测试中，效果器的延迟混合量通过，合成器声像和八度的变化未稳定超过重复误差。

[Contribute a plugin check / 贡献实测记录](../CONTRIBUTING.md) · [全部中文记录](compatibility.zh-CN.md)
