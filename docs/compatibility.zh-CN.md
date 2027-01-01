# VSTudio MCPs 实测插件清单：哪些 VST3 和 AU 能用 AI 调音？

[English](compatibility.md) · [中文使用说明](../README.zh-CN.md) · [机器可读记录](../src/vstudio/plugin_reports.json) · [提交插件测试](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)

每行对应一个插件和格式。套装中的单个模块通过测试，不能据此判断整套插件。
先安装对应插件或[配置独立路径](open-plugins.md)，再在项目目录下给表里的命令加上 `uv run` 运行。

测试环境为 Apple Silicon Mac、Python 3.12、Pedalboard 0.9.26，44.1 kHz 立体声。
测试日期为 2026-12-31 和 2027-01-01 UTC。插件版本、授权状态、沙盒环境和格式都会影响结果。

<!-- checks:start -->
| 插件及版本 | 格式 | 测试结果 | 实测内容 | 复现 |
|---|---|---|---|---|
| [Bombo](../src/vstudio/cards/bombo.json) 1.0.1 | VST3 | 实测出声 | 关闭噪声，比较底鼓尾音音高 | `vstudio play bombo` |
| [Dexed](../src/vstudio/cards/dexed.json) 1.1.1 | VST3 | 实测出声 | FM 合成，滤波截止值 | `vstudio play dexed` |
| [GATE-12](../src/vstudio/cards/gate-12.json) 1.3.3 | VST3 | 实测出声 | 节奏门混合量 | `vstudio play gate-12` |
| [Gen VST](../src/vstudio/cards/gen-vst.json) 0.3.4 | VST3 | 实测出声 | 相同 MIDI 对比 FM 和 SQ | `vstudio play gen-vst` |
| [Native Instruments Guitar Rig 6](../src/vstudio/cards/guitar-rig-6.json) 6.2.4+3 | VST3 | 实测出声 | 机架输入门限 −52 / −34 / −21 dB，未加载音箱预设。 | `vstudio play guitar-rig-6` |
| [REEV-R](../src/vstudio/cards/reev-r.json) 1.4.0 | VST3 | 实测出声 | 鼓组混响 44% 和 100%，重复渲染有差异 | `vstudio play reev-r` |
| [Surge XT Effects](../src/vstudio/cards/surge-xt-effects.json) 1.4.2 | VST3 | 实测出声 | 延迟反馈归零，混合量 47% 和 100% | `vstudio play surge-xt-effects` |
| [TIME-12](../src/vstudio/cards/time-12.json) 1.2.3 | VST3 | 实测出声 | 音频触发、自由速率，比较鼓组时间效果混合量 | `vstudio play time-12` |
| [Xfer Records OTT](../src/vstudio/cards/ott-au.json) 1.3.7 | AU | 实测出声 | Depth 15 / 60%。受限环境扫描失败，常规宿主重测通过。 | `vstudio play ott-au` |
| [Xfer Records OTT](../src/vstudio/cards/ott.json) 1.3.1 | VST3 | 实测出声 | Depth 12 / 40 / 85%。同参数重复渲染有小幅波形差异。 | `vstudio play ott` |
| [Xfer Records Serum 2](../src/vstudio/cards/serum-2.json) 2.0.16 | VST3 | 实测出声 | 振荡器 A 的 Unison 1 / 4 / 7。选 Serum 2 乐器成员，首次加载可能较慢。 | `vstudio play serum-2` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit-au.json) 1.1.0 | AU | 实测出声 | MIDI 触发，脉冲占空比 12.5 / 25 / 50%。 | `vstudio play magical-8bit-au` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit.json) 1.1.0 | VST3 | 实测出声 | MIDI 起音 0 / 18 / 65 毫秒。 | `vstudio play magical-8bit` |
| [ZL Compressor](../src/vstudio/cards/zl-compressor.json) 0.6.1 | VST3 | 实测出声 | 固定 6 比 1，比较鼓组压缩门限 | `vstudio play zl-compressor` |
| [ZL Equalizer 2](../src/vstudio/cards/zl-equalizer-2.json) 1.4.2 | VST3 | 实测出声 | 第一段打开，比较 600 Hz 增益 | `vstudio play zl-equalizer-2` |
| [ZL Splitter](../src/vstudio/cards/zl-splitter.json) 0.4.0 | VST3 | 实测出声 | 高低频拆分，比较三个分频点的立体声返回 | `vstudio play zl-splitter` |
| [iZotope Neutron 4](../src/vstudio/cards/neutron-4-strip.json) 4.5.0 | VST3 | 实测出声 | 通道条整套插件，EQ 第 2 段增益 −7 / +1.5 / +6 dB。 | `vstudio play neutron-4-strip` |
| [iZotope Neutron 4 Compressor](../src/vstudio/cards/neutron-4-compressor-modern.json) 4.5.0 | VST3 | 实测出声 | Modern 模式，Attack 1 / 15 / 55 ms，阈值 −24 dB，关闭自动补偿。 | `vstudio play neutron-4-compressor-modern` |
| [iZotope Neutron 4 Equalizer](../src/vstudio/cards/neutron-4-equalizer.json) 4.5.0 | VST3 | 实测出声 | 第 2 频段约 500 Hz，增益 −8 / −3 / +4 dB。 | `vstudio play neutron-4-equalizer` |
| [iZotope Neutron 4 Exciter](../src/vstudio/cards/neutron-4-exciter.json) 4.5.0 | VST3 | 实测出声 | 底鼓和低音循环，第 1 频段 Drive 2 / 6 / 11。 | `vstudio play neutron-4-exciter` |
| [iZotope Neutron 4 Gate](../src/vstudio/cards/neutron-4-gate.json) 4.5.0 | VST3 | 实测出声 | 鼓组开门阈值 −38 / −24 / −16 dB。 | `vstudio play neutron-4-gate` |
| [iZotope Neutron 4 Sculptor](../src/vstudio/cards/neutron-4-sculptor.json) 4.5.0 | VST3 | 实测出声 | 目标 Synth Lead，处理量 12 / 46 / 84。 | `vstudio play neutron-4-sculptor` |
| [iZotope Neutron 4 Transient Shaper](../src/vstudio/cards/neutron-4-transient-shaper.json) 4.5.0 | VST3 | 实测出声 | Attack −9 / −4 / +4，输出固定衰减 6 dB。 | `vstudio play neutron-4-transient-shaper` |
| [iZotope RX 10 De-click](../src/vstudio/cards/rx-10-de-click.json) 10.3.0 | VST3 | 实测出声 | 合成脉冲，灵敏度 1 / 5 / 9。 | `vstudio play rx-10-de-click` |
| [iZotope RX 10 De-clip](../src/vstudio/cards/rx-10-de-clip.json) 10.3.0 | VST3 | 实测出声 | 合成削波信号，阈值 −10 / −15 / −21 dB。 | `vstudio play rx-10-de-clip` |
| [iZotope RX 10 De-crackle](../src/vstudio/cards/rx-10-de-crackle.json) 10.3.0 | VST3 | 实测出声 | 短促爆裂声，强度 1.5 / 5 / 9。 | `vstudio play rx-10-de-crackle` |
| [iZotope RX 10 De-ess](../src/vstudio/cards/rx-10-de-ess.json) 10.3.0 | VST3 | 实测出声 | 合成高频噪声，分频点 3.8 kHz，阈值 −8 / −21 / −40 dB。 | `vstudio play rx-10-de-ess` |
| [iZotope RX 10 De-plosive](../src/vstudio/cards/rx-10-de-plosive.json) 10.3.0 | VST3 | 实测出声 | 合成瞬态，灵敏度 8，强度 1 / 5 / 9。 | `vstudio play rx-10-de-plosive` |
| [iZotope RX 10 Spectral De-noise](../src/vstudio/cards/rx-10-spectral-de-noise.json) 10.3.0 | VST3 | 实测出声 | 自适应学习，联动降噪量 3 / 11 / 19 dB。 | `vstudio play rx-10-spectral-de-noise` |
| [iZotope RX 10 Voice De-noise](../src/vstudio/cards/rx-10-voice-de-noise.json) 10.3.0 | VST3 | 实测出声 | 自适应模式，带噪音调，降噪量 3 / 10 / 18 dB。 | `vstudio play rx-10-voice-de-noise` |
| [iZotope VocalSynth 2](../src/vstudio/cards/vocalsynth-2.json) 2.6.1 | VST3 | 实测出声 | 开启声码器，合成器输入，干湿比 12 / 45 / 85%。 | `vstudio play vocalsynth-2` |
| [js80p](../src/vstudio/cards/js80p.json) 4.1.1 | VST3 | 实测出声 | 三个内置音色的起音与延音 | `vstudio play js80p` |
| Fire 2.1.1 | VST3 | 超时 | 参数探测 40 秒超时，渲染进程 25 秒超时 | — |
| Native Instruments Guitar Rig 6 6.2.4+3 | AU | 进程退出 | FX 成员在机架门限测试时导致工作进程退出。 | — |
| Nicky Romero Kickstart 1.0.9 | AU | 加载失败 | 本机未能加载该 AU。 | — |
| Nicky Romero Kickstart 2 2.0 | AU | 进程退出 | 读取参数时工作进程退出。 | — |
| Nicky Romero Kickstart 2 2.0 | VST3 | 静音 | 可读取 Mix 参数，最近三组处理结果均为静音。 | — |
| RipplerX 1.5.20 | VST3 | 差异未确认 | 弦与马林巴模型差异未超过重复渲染差异 | — |
| SpectrumWorx 3.0.0 | VST3 | 差异未确认 | 默认机架改变 FFT 大小未测出差异 | — |
| Surge XT 1.4.2 | VST3 | 差异未确认 | 仅插件包，声像与八度变化未稳定超过重复渲染差异 | — |
| Xfer Records Serum 1 1.334 | AU | 差异未确认 | 振荡器 A 随机相位置零，八度 −1 / 0 / +1。重复波动大于设置间差异。 | — |
| Xfer Records Serum 2 2.0.16 | AU | 差异未确认 | 乐器成员，齐奏和八度两轮扫参都有较大重复波动。 | — |
| Xfer Records Serum 2 FX 2.0.16 | AU | 差异未确认 | 默认机架，首个效果参数槽未确认有效。未加载自定义预设。 | — |
| Xfer Records Serum 2 FX 2.0.16 | VST3 | 差异未确认 | 默认机架，首个效果参数槽未确认有效。未加载自定义预设。 | — |
| Xfer Records SerumFX 1.334 | AU | 差异未确认 | FX 滤波器截止频率 240 / 950 / 4200 Hz，未获得稳定差异。 | — |
| iZotope Nectar 4 Delay 4.0.1 | VST3 | 超时 | 24 秒内未返回参数。 | — |
| iZotope Nectar 4 Reverb 4.0.1 | VST3 | 超时 | 24 秒内未返回参数。 | — |
| iZotope Nectar 4 Saturation 4.0.1 | VST3 | 超时 | 参数检查等待 18 秒后超时。 | — |
| iZotope Neutron 4 Compressor 4.5.0 | VST3 | 差异未确认 | 默认 Punch 模式下三档 Attack 的输出一致。另见 Modern 模式测试。 | — |
| iZotope Ozone 11 Equalizer 11.0.0 | VST3 | 超时 | 加载和参数探测超时。 | — |
| iZotope Ozone 11 Maximizer 11.0.0 | VST3 | 超时 | 参数检查等待 18 秒后超时。 | — |
| iZotope RX 10 Breath Control 10.3.0 | VST3 | 差异未确认 | 短促噪声，灵敏度 20 / 60 / 97，差异低于判定标准。 | — |
| iZotope RX 10 De-hum 10.3.0 | VST3 | 差异未确认 | Q 固定为 48，50 Hz 与 60 Hz 模式输出一致。 | — |
| iZotope RX 10 De-reverb 10.3.0 | VST3 | 差异未确认 | 合成信号，衰减 2 / 9 / 17 dB，差异低于判定标准。 | — |
| iZotope RX 10 Guitar De-noise 10.3.0 | VST3 | 差异未确认 | 合成脉冲，拨片降噪 1 / 5 / 9 未观察到差异。 | — |
| iZotope RX 10 Mouth De-click 10.3.0 | VST3 | 差异未确认 | 合成点击声，灵敏度 1 / 5 / 9，差异低于判定标准。 | — |
| reFX NEXUS 4 4.5.13 | VST3 | 差异未确认 | 开启主滤波器，截止值 30 / 66 / 108 的音频一致。 | — |
<!-- checks:end -->

## 测了什么

**实测出声**的配方，每档参数各重新渲染两轮。所有版本都有有效音频。
等响后，不同设置之间最小的波形差异大于相同设置重复渲染时的最大差异。
效果器还会附原声。这个检查能发现部分“参数改了，声音没变”的问题。听感仍由你判断。

各行的结果只适用于对应测试。Kickstart 2 早前曾经出声，
[最近这份配方](../examples/unverified/kickstart-2.json)只剩原声。Neutron 4 Compressor
在默认 Punch 模式下改变 Attack 没有测出差异。显式切换到 Modern 后，三档 Attack 的波形可重复区分。
另外几款 AU 出现加载失败或工作进程退出，Ozone 和 Nectar 遇到的是探测超时。

RX 使用可复现的两秒测试信号 `repair`，包含工频嗡声、点击、爆裂声、削波和高频噪声。
这项检查只判断参数能否改变输出。真实人声和乐器的修复质量需要用相应素材听评。

**待验证**表示贡献者已提交配方，还没有对应的实测记录。没有卡片的插件也可以用
`play` 自定义效果链。原生宿主支持 VST3 和 macOS AU，不包含 VST2。
[外部 MCP 模块目录](catalog.md)里的 Vital、Surge XT 等是可选助手，另行安装和验证。

## 怎么查

- `discover(tested=true, query="OTT")` 搜项目的测试记录，不加载任何插件。
- `discover(query="OTT")` 搜本机安装的插件。
- `uv run vstudio play ott` 试听，`uv run vstudio verify ott` 用内置鼓组重做两轮。
- [贡献一个插件](../CONTRIBUTING.md)。给出版本、系统、参数和听感即可，不要上传付费音色包。
