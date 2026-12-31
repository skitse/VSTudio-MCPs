# VSTudio MCPs 实测插件清单：哪些 VST3 和 AU 能用 AI 调音？

[English](compatibility.md) · [中文使用说明](../README.zh-CN.md) · [机器可读记录](../src/vstudio/plugin_reports.json) · [提交插件测试](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)

每行对应一个插件和格式。套装中的单个模块通过测试，不能据此判断整套插件。
先安装对应插件，再在项目目录下给表里的命令加上 `uv run` 运行。

测试环境为 Apple Silicon Mac、Python 3.12、Pedalboard 0.9.26，44.1 kHz 立体声。
测试日期为 2026-12-31 UTC。插件版本、授权状态、沙盒环境和格式都会影响结果。

<!-- checks:start -->
| 插件及版本 | 格式 | 测试结果 | 实测内容 | 复现 |
|---|---|---|---|---|
| [Xfer Records OTT](../src/vstudio/cards/ott-au.json) 1.3.7 | AU | 实测出声 | Depth 15 / 60%。受限环境扫描失败，常规宿主重测通过。 | `vstudio play ott-au` |
| [Xfer Records OTT](../src/vstudio/cards/ott.json) 1.3.1 | VST3 | 实测出声 | Depth 12 / 40 / 85%。同参数重复渲染有小幅波形差异。 | `vstudio play ott` |
| [Xfer Records Serum 2](../src/vstudio/cards/serum-2.json) 2.0.16 | VST3 | 实测出声 | 振荡器 A 的 Unison 1 / 4 / 7。选 Serum 2 乐器成员，首次加载可能较慢。 | `vstudio play serum-2` |
| [YMCK Magical 8bit Plug 2](../src/vstudio/cards/magical-8bit.json) 1.1.0 | VST3 | 实测出声 | MIDI 起音 0 / 18 / 65 毫秒。 | `vstudio play magical-8bit` |
| [iZotope Neutron 4 Equalizer](../src/vstudio/cards/neutron-4-equalizer.json) 4.5.0 | VST3 | 实测出声 | 第 2 频段约 500 Hz，增益 −8 / −3 / +4 dB。 | `vstudio play neutron-4-equalizer` |
| [iZotope Neutron 4 Exciter](../src/vstudio/cards/neutron-4-exciter.json) 4.5.0 | VST3 | 实测出声 | 底鼓和低音循环，第 1 频段 Drive 2 / 6 / 11。 | `vstudio play neutron-4-exciter` |
| [iZotope Neutron 4 Gate](../src/vstudio/cards/neutron-4-gate.json) 4.5.0 | VST3 | 实测出声 | 鼓组开门阈值 −38 / −24 / −16 dB。 | `vstudio play neutron-4-gate` |
| [iZotope Neutron 4 Transient Shaper](../src/vstudio/cards/neutron-4-transient-shaper.json) 4.5.0 | VST3 | 实测出声 | Attack −9 / −4 / +4，输出固定衰减 6 dB。 | `vstudio play neutron-4-transient-shaper` |
| Nicky Romero Kickstart 2 2.0 | VST3 | 静音 | 可读取 Mix 参数，最近三组处理结果均为静音。 | — |
| iZotope Nectar 4 Delay 4.0.1 | VST3 | 超时 | 24 秒内未返回参数。 | — |
| iZotope Nectar 4 Reverb 4.0.1 | VST3 | 超时 | 24 秒内未返回参数。 | — |
| iZotope Neutron 4 Compressor 4.5.0 | VST3 | 差异未确认 | 读回的攻击时间改变了，三档设置产生相同音频。 | — |
| iZotope Ozone 11 Equalizer 11.0.0 | VST3 | 超时 | 加载和参数探测超时。 | — |
<!-- checks:end -->

## 测了什么

**实测出声**的配方，每档参数各重新渲染两轮。所有版本都有有效音频。
等响后，不同设置之间最小的波形差异大于相同设置重复渲染时的最大差异。
效果器还会附原声。这个检查能发现部分“参数改了，声音没变”的问题。听感仍由你判断。

**差异未确认、静音、超时**记录的是这一次测试。Kickstart 2 早前曾经出声，
[最近这份配方](../examples/unverified/kickstart-2.json)却只剩原声。Neutron 4 Compressor
能读回不同攻击时间，但录音相同。Ozone 和 Nectar 遇到的是参数探测超时。

**待验证**表示贡献者已提交配方，还没有对应的实测记录。没有卡片的插件也可以用
`play` 自定义效果链。原生宿主支持 VST3 和 macOS AU，不包含 VST2。
[外部 MCP 模块目录](catalog.md)里的 Vital、Surge XT 等是可选助手，另行安装和验证。

## 怎么查

- `discover(tested=true, query="OTT")` 搜项目的测试记录，不加载任何插件。
- `discover(query="OTT")` 搜本机安装的插件。
- `uv run vstudio play ott` 试听，`uv run vstudio verify ott` 用内置鼓组重做两轮。
- [贡献一个插件](../CONTRIBUTING.md)。给出版本、系统、参数和听感即可，不要上传付费音色包。
