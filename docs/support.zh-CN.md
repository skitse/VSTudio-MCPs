# VSTudio MCPs 支持哪些 VST 插件和 DAW？

[English](support.md) · [结构化数据](support.json) · [工具别名](catalog.md) · [上游出处](research/tool-sources.tsv) · [贡献方法](../CONTRIBUTING.md)

用 `uv run vstudio support serum` 查一个产品。第一张表是 Apple Silicon Mac 上的发声测试。后面的表记录独立服务和适配器，需要单独安装配置。

## 本机 VST3 和 Audio Unit 发声测试

「实测出声」表示两轮独立渲染中，不同设置的音频差异都超过了重复渲染的波动。[测试方法和适用范围](compatibility.zh-CN.md)。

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

## 外部服务实际跑到了哪一步？

MCP 能列工具时，DAW 仍可能处于关闭状态。本机另行读过 ALS 和 FLP 文件，见[离线工程读取](arrange.md)。

配置 | 检查层级 | 观察到的结果
---|---|---
[`ableton`](https://github.com/ahujasid/ableton-mcp) | 已列工具 | MCP 1.5.0 已列工具，Live 离线。用样例验证了 clip 音符转换
[`ableton-plus`](https://github.com/glassdimly/ableton-mcp) | 已列工具 | PR 212 版本列出白名单里的 21 个读取工具。选区逻辑通过模拟 Live 对象验证
[`fl`](https://github.com/DylanCop/fl-studio-mcp) | 样例转换 | 用样例验证钢琴卷帘音符转换，未连接运行中的 FL Studio
[`cubase`](https://github.com/johannhartmann/cubase-mcp) | 样例转换 | 用样例验证片段及静音音符转换，未连接运行中的 Cubase
[`muser`](https://github.com/muser-audio/muser) | 已收到 WAV | 用 muser 0.10.2 试听合成器并读回 WAV
[`hph`](https://github.com/cyrillsemenov/headless-plugin-host) | 已收到 WAV | 用 Headless Plugin Host 0.2.0 把 OTT 的输出渲染为 48 kHz WAV
[`serum`](https://github.com/skitse/serum-mcp) | 已读取数据 | 在 Serum MCP 分支中搜到原厂预设。另有独立的 VST3 渲染实测
[`vital`](https://github.com/mard4/vital-mcp) | 已读取数据 | 在叠加 PR 2、3 的版本上读出两个测试预设的 LFO 差异。未测 Vital 发声
[`surge`](https://github.com/RandyNorthrup/surge-xt-mcp) | 已读取数据 | 离线 cutoff 查询返回六个参数。隔离环境禁用实时 OSC 效果查询。
[`uhe`](https://github.com/Fannon/u-he-preset-randomizer) | 已列工具 | u-he 服务完成工具发现，隔离环境里未检出音色库。
[`pazo`](https://github.com/valongo-audio/pazo) | 已读取数据 | 读回 Arturia 两类目录，并核对 20 款 Arturia、Vital、Surge XT 的参数定义。未测试这些插件发声。
[`logic-pro-files`](https://github.com/rosasynthesiz/logic-pro-mcp) | 已列工具 | 检查模式下列出 Logic Pro 工具，禁用宿主操作。
[`bitwig-grid`](https://github.com/BANANASJIM/bitwig-agent) | 已列工具 | 只读版 Bitwig Agent 返回帮助主题，未连 Bitwig 工程。
[`fl-mac`](https://github.com/purahmanian/flstudio-mcp-mac) | 已读取数据 | 独立写入器生成 MIDI，已回读音符。FL 宿主桥使用模拟模式。
[`maxmsp`](https://github.com/pawelknorps/maxmsp-mcp) | 已列工具 | 已列 Max 工具，离线环境禁用了 OSC 初始化，未修改补丁。
[`rpr-daemon`](https://github.com/wretcher207/reaper-daemon) | 已列工具 | 读到 REAPER Daemon 工具表，未连接运行中的 Lua 桥。
[`reaper-files`](https://github.com/dschuler36/reaper-mcp-server) | 已读取数据 | 读回测试 RPP 里的轨道名及 128 BPM，无需启动 REAPER。
[`sonare`](https://github.com/libraz/libsonare-mcp) | 已读取数据 | 测量 440 Hz 测试音和 MIDI Composer 输出的响度。
[`lmms-arrange`](https://github.com/SarutobiSasuke8/lmms-mcp) | 已读取数据 | 读到鼓组和编曲配置目录，未启动 LMMS 渲染。
[`midi-composer`](https://github.com/voho/midi-composer-mcp) | 已收到 WAV | 返回 F 小三和弦，写 MIDI 并渲染 WAV，也渲染了其他模块生成的 MIDI。
[`strudel`](https://github.com/takeachangs/strudel-mcp) | 已读取数据 | 返回 F 小调音阶。该版本会向标准输出打印启动提示。
[`vse`](https://github.com/mcp-tool-shop-org/vocal-synth-engine) | 已收到 WAV | 用默认预设合成单音，从 JSON 解出 48 kHz 单声道 WAV。
[`audio-dsp`](https://github.com/mshark1/audio-mcp) | 已读取数据 | 读取自制 WAV 的采样率和时长。
[`rx-stats`](https://github.com/elarmuzik1993/Audio-Analyser-MCP) | 已读取数据 | 读取测试 WAV 波形统计和立体声信息。单声道宽度请求按预期被拒绝。
[`fluidsynth`](https://github.com/userchang/fluidsynth-mcp) | 已读取数据 | 通用 MIDI 查询返回八个钢琴音色编号。未测 SoundFont 实际渲染。
[`musicxml`](https://github.com/Proxy-alt/musicxml-mcp) | 已读取数据 | 查到键盘乐器及音域，无需打开制谱软件。
[`xml-transpose`](https://github.com/CyrilGhanem/musicxml-transposer-mcp) | 已读取数据 | 从本地生成的 MusicXML 文件读回标题和声部数量。
[`guitar-pro`](https://github.com/wegitor/guitar-pro-mcp) | 已读取数据 | 在内存中新建 Guitar Pro 工程并读回标题和音轨。
[`pazo-vital`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Vital 的 96 个参数定义。未加载该乐器。
[`pazo-surge`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Surge XT 的 86 个参数定义。未加载该乐器。
[`arturia-mini-v4`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Mini V4 的 29 个参数定义。未加载该乐器。
[`arturia-jun-6-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Jun-6 V 的 27 个参数定义。未加载该乐器。
[`arturia-prophet-5-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Prophet-5 V 的 33 个参数定义。未加载该乐器。
[`arturia-jup-8-v4`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Jup-8 V4 的 32 个参数定义。未加载该乐器。
[`arturia-op-xa-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 OP-Xa V 的 28 个参数定义。未加载该乐器。
[`arturia-cs-80-v4`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 CS-80 V4 的 45 个参数定义。未加载该乐器。
[`arturia-korg-ms-20-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 KORG MS-20 V 的 28 个参数定义。未加载该乐器。
[`arturia-acid-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Acid V 的 23 个参数定义。未加载该乐器。
[`arturia-sem-v3`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 SEM V3 的 35 个参数定义。未加载该乐器。
[`arturia-minifreak-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 MiniFreak V 的 26 个参数定义。未加载该乐器。
[`arturia-solina-v2`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Solina V2 的 40 个参数定义。未加载该乐器。
[`arturia-minibrute-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 MiniBrute V 的 43 个参数定义。未加载该乐器。
[`arturia-memory-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Memory V 的 52 个参数定义。未加载该乐器。
[`arturia-synthx-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Synthx V 的 41 个参数定义。未加载该乐器。
[`arturia-jup-8000-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Jup-8000 V 的 65 个参数定义。未加载该乐器。
[`arturia-sq80-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 SQ80 V 的 50 个参数定义。未加载该乐器。
[`arturia-prophet-vs-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Prophet-VS V 的 43 个参数定义。未加载该乐器。
[`arturia-cz-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 CZ V 的 46 个参数定义。未加载该乐器。
[`arturia-dx7-v`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 DX7 V 的 44 个参数定义。未加载该乐器。
[`arturia-matrix-12-v2`](https://github.com/valongo-audio/pazo) | 已读取数据 | Pazo 返回 Matrix-12 V2 的 39 个参数定义。未加载该乐器。
[`surge-docs`](https://github.com/rithulkamesh/surgext-mcp) | 已读取数据 | 列出 4 个工具，查到 Classic 振荡器和滤波截止频率的手册段落。

[服务版本](modules.md) · [Ableton 和 Vital 未合并 PR 实验](upstream.md) · [DAW 接入](daws.md)

## 哪些 DAW、乐器、效果器和专用 MCP 有接入配置？

268 个配置使用 240 个后端标识。其中 247 个配置一共有 881 条工具映射，另有 21 个只有发现模板。一个后端可服务多个配置，一个仓库也可包含多个服务。工具映射只给出需在本机核对的名字，不赋予调用权限。

点产品名看上游，运行 `uv run vstudio config ID` 生成模板，核对程序路径和白名单后运行 `uv run vstudio probe ID`。可以按下面的分类跳转，也可以直接在页内搜索。

[VST3、Audio Unit、CLAP 宿主及封装器 (20)](#family-host) · [合成器、乐器和预设 (70)](#family-synth) · [效果器、EQ 和吉他音色 (7)](#family-fx) · [DAW、编辑器和工程桥接 (86)](#family-daw) · [音频分析和分轨 (15)](#family-analysis) · [人声、修音和歌声合成器 (18)](#family-vocal) · [MIDI、硬件和声部 (39)](#family-midi) · [采样管理 (5)](#family-samples) · [插件开发、搜索和音频路由 (4)](#family-tools) · [DJ 曲库 (4)](#family-dj)

<a id="family-host"></a>

### VST3、Audio Unit、CLAP 宿主及封装器

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[AgentAudio VST3](https://github.com/joshuapointer/vst3-mcp) | `vst3` | 仅发现模板 | —
[Artists in DSP Amorph Instrument, FX and MIDI](https://github.com/Artists-in-DSP/amorph-for-agents) | `amorph` | 有工具映射 | `@status`, `@measure`
[AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP) | `audioplugin` | 有工具映射 | `@render`, `@plugins`, `@compare`
[Carla](https://github.com/agrathwohl/carla-mcp-server) | `carla` | 有工具映射 | `@plugins`, `@inspect`
[DAW Agent MCP plugin shell for Logic Pro](https://github.com/Jest-Test-Team/DAW-Plugin-MCP) | `daw-agent` | 仅发现模板 | —
[Headless Plugin Host](https://github.com/cyrillsemenov/headless-plugin-host) | `hph` | 已收到 WAV | `@render`, `@inspect`, `@plugins`, `@sweep`
[Kabelsalat live audio and MIDI wiring](https://github.com/ssalentin/kabelsalat) | `kabelsalat` | 有工具映射 | `@listen`
[midiflow pro • MIDI to VST3 and AU on Mac](https://www.midiflow.pro/) | `midiflow` | 仅发现模板 | —
[muser](https://github.com/muser-audio/muser) | `muser` | 已收到 WAV | `@render`, `@instruments`, `@effects`, `@params`, `@inspect`
[PluginBridge wrapper (check instance port)](https://github.com/MadeByAdi/pluginbridge) | `pluginbridge` | 有工具映射 | `@plugins`, `@instances`, `@search`, `@params`, `@measure`
[PlugProbe](https://github.com/lucianodato/plugprobe) | `plugprobe` | 有工具映射 | `@inspect`, `@render`
[PlugShell](https://github.com/enkerewpo/plugshell) | `plugshell` | 有工具映射 | `@inspect`, `@params`, `@render`
[PowerWave macOS vocal chain and mixer](https://github.com/kitze/powerwave) | `powerwave` | 仅发现模板 | —
[Rackwright offline VST3 effects (paid, Windows)](https://tavlas.xyz/rackwright) | `rackwright` | 有工具映射 | `@status`, `@plugins`, `@params`, `@measure`, `@compare`, `@render`
[Sidechain VST3 AU](https://github.com/blackwell-systems/mcp-vst-sidechain) | `sidechain` | 有工具映射 | `@measure`, `@tune`
[Simply Nexus VST3 CLAP](https://github.com/simply-audio/nexus) | `nexus` | 有工具映射 | `@render`, `@plugins`, `@params`
[SnappySnap snapshots and hosted plugin control](https://electricsmudge.com/mcp-guide) | `snappysnap` | 有工具映射 | `@inspect`, `@snapshots`
[Soniq Max for Live VST wrapper](https://github.com/enkerewpo/soniq) | `soniq` | 有工具映射 | `@inspect`, `@params`
[VST View native plugin editors](https://github.com/TLBtianhu/vst-view) | `vst-view` | 有工具映射 | `@plugins`, `@effects`, `@render`
[VST3 parameter snapshots](https://github.com/zapadiot/vstXpresets-mcp) | `vst-presets` | 有工具映射 | `@params`

<a id="family-synth"></a>

### 合成器、乐器和预设

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Acid Circuit standalone app only (requires MCP 2026-07-28)](https://github.com/Shuichi346/Techno-music-plugins) | `acid-circuit` | 仅发现模板 | —
[Arturia Acid V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-acid-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia CS-80 V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-cs-80-v4` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia CZ V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-cz-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia DX7 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-dx7-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jun-6 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jun-6-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jup-8 V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jup-8-v4` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Jup-8000 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-jup-8000-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia KORG MS-20 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-korg-ms-20-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Matrix-12 V2 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-matrix-12-v2` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Memory V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-memory-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Mini V4 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-mini-v4` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia MiniBrute V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-minibrute-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia MiniFreak V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-minifreak-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia OP-Xa V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-op-xa-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Prophet-5 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-prophet-5-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Prophet-VS V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-prophet-vs-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia SEM V3 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-sem-v3` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Solina V2 • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-solina-v2` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia SQ80 V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-sq80-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Arturia Synthx V • preset controls and file operations](https://github.com/valongo-audio/pazo) | `arturia-synthx-v` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@export`
[Bespoke Synth patch and plugin inspection](https://github.com/adamribaudo/bespoke-mcp) | `bespoke` | 有工具映射 | `@status`, `@inspect`, `@devices`, `@plugins`, `@params`
[CanWeSynth instrument files](https://github.com/Zacxxx/canwesynth) | `canwesynth` | 有工具映射 | `@instruments`, `@inspect`, `@check`
[Cardinal modular via OSC](https://github.com/akx/cardinal-mcp) | `cardinal-osc` | 有工具映射 | `@catalog`, `@devices`, `@inputs`, `@outputs`
[Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | `cardinal` | 有工具映射 | `@inspect`
[ErraSynth](https://github.com/Erraticer/errasynth) | `erra` | 有工具映射 | `@instruments`
[FluidSynth MCP • General MIDI and SF2 presets](https://github.com/userchang/fluidsynth-mcp) | `fluidsynth` | 已读取数据 | `@instruments`, `@banks`, `@presets`, `@midi`, `@render`
[Image-Line Toxic Biohazard in FL Studio](https://github.com/BetterInc/mcp-bridge-toxic-biohazard) | `fl-toxic` → `betterfl` | 有工具映射 | `@presets`, `@inspect`
[KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | `konisynth` | 有工具映射 | `@instances`, `@params`, `@presets`, `@status`
[MAP Audio PAM](https://map.audio/developers) | `pam` | 仅发现模板 | —
[Max/MSP and Max for Live • patchers and DSP](https://github.com/pawelknorps/maxmsp-mcp) | `maxmsp` | 已列工具 | `@catalog`, `@patchers`, `@status`, `@dsp`, `@inspect`, `@connections`
[Max/MSP/Jitter • project objects and documentation](https://github.com/tiianhk/MaxMSP-MCP-Server) | `max-jitter` | 有工具映射 | `@objects`, `@inspect`, `@devices`, `@selection`
[MCP Synth Controller for JUCE and OSC](https://github.com/TYLERSFOSTER/MCPSynthController) | `juce-osc` | 仅发现模板 | —
[McpSynth VST3 and CLAP](https://github.com/MomoPewpew/McpSynth) | `mcpsynth` | 有工具映射 | `@presets`, `@validate`, `@render`, `@match`
[MidiMCP • Serum 2 and FL Studio](https://github.com/vladvrx/MidiMCP) | `midimcp` | 有工具映射 | `@inspect`, `@notes`, `@compare`
[Native Instruments Kontakt • KSP and Komplete Script diagnostics](https://github.com/NativeInstruments/claude) | `kontakt-dev` | 有工具映射 | `@instrument`, `@tool`
[Native Instruments Playbox in FL Studio](https://github.com/BetterInc/mcp-bridge-playbox) | `fl-playbox` → `betterfl` | 有工具映射 | `@search`, `@chords`, `@inspect`
[Noryn synth and drum kits](https://github.com/stevenmcsorley/noryn) | `noryn` | 有工具映射 | `@drums`, `@studio`
[Pazo • Arturia catalog (including Pigments), Vital, Surge XT, Trado, Reza and Casal](https://github.com/valongo-audio/pazo) | `pazo` | 已读取数据 | `@catalog`, `@instruments`, `@presets`, `@params`, `@inspect`, `@compare`, `@midi`
[Planetary air VST3 • Windows companion](https://air.planetary.music/manual) | `air` | 有工具映射 | `@instances`
[Presetwright Serum 1 (paid, Windows)](https://tavlas.xyz/serum-1) | `pw-serum-1` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Serum 2 (paid, Windows)](https://tavlas.xyz/) | `pw-serum-2` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Vital (paid, Windows)](https://tavlas.xyz/vital) | `pw-vital` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@compare`, `@render`
[Serum 2](https://github.com/skitse/serum-mcp) | `serum` | 已读取数据 | `@render`, `@search`, `@inspect`
[Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | `serum-core` | 有工具映射 | `@search`, `@inspect`
[Shadow SoundFont Renderer • requires FluidSynth and a GeneralUser bank](https://github.com/shadowroommusic/soundfont-renderer) | `sf-render` | 有工具映射 | `@instruments`, `@notes`, `@render`
[SilverWave live coding and patterns](https://github.com/jxoesneon/silverwave) | `silverwave` | 有工具映射 | `@check`, `@inspect`
[Smelter VST3 and CLAP](https://github.com/smeltersynth/smelter) | `smelter` | 仅发现模板 | —
[Sonic Pi via OSC](https://github.com/abhishekjairath/sonic-pi-mcp) | `sonic-pi` | 有工具映射 | `@note`
[Soundbed ambient synthesis](https://github.com/shimco/soundbed) | `soundbed` | 有工具映射 | `@presets`, `@inspect`, `@render`
[Space Dust Synthesizer](https://github.com/jwang47/Space_Dust_Synthesizer_MCP) | `space-dust` | 有工具映射 | `@params`, `@presets`, `@inspect`, `@current`
[Spectrasonics Omnisphere 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-omnisphere) | `fl-omnisphere` → `betterfl` | 有工具映射 | `@search`, `@params`, `@inspect`
[Strudel • patterns, chords, scales and voicings](https://github.com/takeachangs/strudel-mcp) | `strudel` | 已读取数据 | `@pattern`, `@explain`, `@scales`, `@scale`, `@chord`, `@sounds`
[SuperCollider • Claude Collider live session](https://github.com/jeremyruppel/claude-collider) | `sc-collider` | 有工具映射 | `@status`, `@effects`, `@midi`
[Surge XT headless render and VST presets](https://github.com/redsquidleader/surge-xt-mcp) | `surge-print` | 有工具映射 | `@params`, `@inspect`, `@info`, `@cc`, `@render`, `@chord`
[Surge XT • manual search and parameter documentation](https://github.com/rithulkamesh/surgext-mcp) | `surge-docs` | 已读取数据 | `@search`, `@section`, `@sections`, `@params`
[Surge XT • OSC, effects and offline parameter catalog](https://github.com/RandyNorthrup/surge-xt-mcp) | `surge` | 已读取数据 | `@inspect`, `@presets`, `@params`, `@effects`, `@catalog`, `@render`
[Surge XT • Pazo patch files](https://github.com/valongo-audio/pazo) | `pazo-surge` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@presets`, `@tables`
[SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | `synthlab` | 有工具映射 | `@inspect`, `@catalog`
[TidalCycles and Strudel • live pattern state and sample banks](https://github.com/Benedict/tidal-cycles-mcp-server) | `tidal` | 有工具映射 | `@status`, `@samples`, `@state`, `@history`, `@strudel`
[u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | `uhe` | 已列工具 | `@instruments`, `@presets`, `@search`, `@inspect`
[Valis virtual analog editor](https://github.com/danja/valis) | `valis` | 仅发现模板 | —
[VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | `vcv-live` | 仅发现模板 | —
[VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | `vcv` | 有工具映射 | `@inspect`, `@catalog`
[VCV Rack MCP live models and patches](https://github.com/ColonelKernel/vcv-rack-mcp) | `vcv-models` | 有工具映射 | `@instances`, `@status`, `@catalog`, `@inspect`
[Vital](https://github.com/mard4/vital-mcp) | `vital` | 已读取数据 | `@render`, `@presets`, `@inspect`, `@params`, `@compare`
[Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | `vital-harness` | 有工具映射 | `@inspect`, `@params`, `@render`, `@search`
[Vital • Pazo preset files](https://github.com/valongo-audio/pazo) | `pazo-vital` → `pazo` | 已读取数据 | `@params`, `@inspect`, `@create`, `@presets`
[Xfer Serum 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-serum2) | `fl-serum` → `betterfl` | 有工具映射 | `@params`, `@presets`, `@inspect`, `@recipes`
[Zederia wavetable synth](https://github.com/LesToqz/zederia) | `zederia` | 仅发现模板 | —

<a id="family-fx"></a>

### 效果器、EQ 和吉他音色

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | `chroma` | 有工具映射 | `@search`, `@inspect`
[CLEARING EQ for Logic Pro AU](https://github.com/robcawley/clearing) | `clearing` | 有工具映射 | `@tracks`, `@roles`, `@suggestions`
[FabFilter Micro, One, Pro-C 2, Pro-DS, Pro-G, Pro-L 2, Pro-MB, Pro-Q 3/4, Pro-R / Pro-R 2, Saturn 2, Simplon, Timeless 3, Twin 2/3 and Volcano 3 in FL Studio](https://github.com/BetterInc/mcp-bridge-fabfilter2) | `fl-fabfilter` → `betterfl` | 有工具映射 | `@plugins`, `@params`, `@presets`, `@inspect`, `@set`
[MAP Audio MFX](https://map.audio/developers) | `mfx` | 仅发现模板 | —
[Pedaleira guitar tones](https://github.com/TheIcarusWings/pedaleira) | `pedaleira` | 有工具映射 | `@catalog`, `@render`
[Soundcraft • offline audio processing and file conversion](https://github.com/jhonsu01/soundcraft-mcp-server) | `soundcraft` | 有工具映射 | `@status`, `@info`, `@catalog`, `@process`, `@convert`
[SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | `superduper` | 有工具映射 | `@tracks`, `@spectrum`, `@params`

<a id="family-daw"></a>

### DAW、编辑器和工程桥接

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Ableton Agent • Live set snapshots](https://github.com/ju5tinz/ableton-mcp-server) | `ableton-agent` | 有工具映射 | `@song`
[Ableton Live](https://github.com/ahujasid/ableton-mcp) | `ableton` | 已列工具 | `@song`, `@tracks`, `@notes`, `@params`, `@arrangement`, `@version`
[Ableton Live + Vital](https://github.com/ok2ju/ableton-mcp) | `live-vital` | 有工具映射 | `@song`, `@notes`, `@params`, `@samples`
[Ableton Live Cavi](https://github.com/cavi-ai/ableton-mcp) | `cavi` | 有工具映射 | `@song`, `@overview`
[Ableton Live Ear](https://github.com/buntec/live-mcp) | `live-ear` | 有工具映射 | `@song`, `@notes`, `@params`, `@measure`
[Ableton Live Extended](https://github.com/staminna/ableton-mcp-extended) | `live-extended` | 有工具映射 | `@tracks`, `@mixer`, `@version`
[Ableton Live Extension](https://github.com/ulm0/ableton-live-mcp) | `live-extension` | 有工具映射 | `@tracks`, `@render`
[Ableton Live Max for Live Producer Pal](https://github.com/adamjmurray/producer-pal) | `producer-pal` | 仅发现模板 | —
[Ableton Live notation and A/B](https://github.com/wstierhout/ableton-live-mcp) | `live-notation` | 有工具映射 | `@notes`, `@compare`, `@measure`
[Ableton Live project and workflow checks](https://github.com/jterratsdev/ableton-live-mcp) | `live-jt` | 有工具映射 | `@status`, `@song`, `@risk`, `@plans`
[Ableton Live selection and envelopes (PR 212)](https://github.com/glassdimly/ableton-mcp) | `ableton-plus` | 已列工具 | `@song`, `@status`, `@tracks`, `@focus`, `@clip`, `@notes`, `@params`, `@envelope`, `@warp`, `@sidechain`, `@devices`, `@automation`, `@mixer`, `@meters`, `@path`, `@undo_state`, `@grooves`, `@takes`, `@rack`, `@settings`, `@scenes`
[Ableton Mind](https://github.com/Pantani/ableton-mind) | `live-mind` | 有工具映射 | `@song`, `@compare`
[Ableton Studio](https://github.com/cedrati/ableton-studio-mcp) | `live-studio` | 有工具映射 | `@song`, `@snapshot`, `@tracks`
[Ardour](https://github.com/raibid-entertainment/ardour-mcp) | `ardour` | 仅发现模板 | —
[Audacity 4](https://github.com/xDarkzx/Audacity4-MCP) | `audacity` | 有工具映射 | `@presets`
[Audacity • analysis and mastering workflows](https://github.com/xDarkzx/Audacity-MCP) | `audacity-workflow` | 有工具映射 | `@measure`, `@status`, `@master`
[AURA headless DAW](https://github.com/knobo/aura-daw) | `aura` | 有工具映射 | `@song`, `@meters`, `@status`
[Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | `pro-tools` | 有工具映射 | `@song`, `@tracks`, `@markers`, `@clips`
[BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | `bandlab` | 有工具映射 | `@mixer`
[Batuta for Ableton Live • transport, macros and metering](https://github.com/paulpwo/batuta-mcp) | `batuta` | 有工具映射 | `@status`, `@song`, `@transport`, `@macros`
[BetterFL MCP Bridge + plugin extensions](https://github.com/BetterInc/mcp-bridge-serum2) | `betterfl` | 有工具映射 | `@extensions`
[Bitwig Agent • The Grid and arrangement (read only)](https://github.com/BANANASJIM/bitwig-agent) | `bitwig-grid` | 已列工具 | `@status`, `@tracks`, `@grid`
[Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | `bitwig` | 有工具映射 | `@song`, `@catalog`
[Bitwig Studio 6 agent bridge](https://github.com/zkyron-de/agent-bridge-for-bitwig) | `bitwig-agent` | 有工具映射 | `@status`, `@notes`, `@search`
[Bitwig Studio • batch device automation and clip notes](https://github.com/maxdahl/bitwig-mcp) | `bitwig-batch` | 有工具映射 | `@song`, `@tracks`, `@devices`, `@params`, `@notes`, `@set`
[Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | `cakewalk` | 有工具映射 | `@projects`, `@song`, `@ports`
[Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | `cubase` | 样例转换 | `@song`, `@tracks`, `@notes`, `@params`, `@chords`, `@devices`, `@plugins`
[Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | `cubase-mcu` | 有工具映射 | `@song`, `@tracks`, `@plugins`
[Cubase Complete MCP • Cubase 15 on Windows](https://github.com/muhwagwa0112/cubase-complete-mcp) | `cubase-complete` | 有工具映射 | `@status`, `@search`, `@plugin`, `@project`, `@mixer`
[Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | `cubase-15` | 有工具映射 | `@song`, `@arrangement`, `@search`
[Dada Vibe Connector (commercial native companion)](https://github.com/dadavibe/dada-vibe-connector) | `dada-vibe` | 仅发现模板 | —
[DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | `resolve` | 有工具映射 | `@status`, `@projects`, `@tracks`, `@timeline`
[FaderRelay for Logic Pro • transport and tempo](https://github.com/thehamsti/faderrelay) | `faderrelay` | 有工具映射 | `@transport`, `@tempo`
[Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | `fender` | 有工具映射 | `@song`, `@tracks`, `@catalog`
[FL Native Bridge • version-specific capabilities](https://github.com/Tayhirro/fl-native-bridge) | `fl-native` | 有工具映射 | `@status`
[FL Studio Community • mixer snapshots and instrument score rendering on Windows](https://github.com/justConf1ict/fl-studio-mcp-community) | `fl-community` | 有工具映射 | `@status`, `@song`, `@mixer`, `@meters`, `@compare`, `@instruments`, `@render`
[FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | `fl-mcp` | 有工具映射 | `@status`, `@catalog`, `@audio`
[FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | `fl-files` | 有工具映射 | `@offline`, `@live`
[FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | `fl` | 样例转换 | `@song`, `@tracks`, `@mixer`, `@plugins`, `@params`, `@notes`, `@channels`, `@patterns`
[FL Studio macOS • standalone MIDI writer and CoreMIDI bridge](https://github.com/purahmanian/flstudio-mcp-mac) | `fl-mac` | 已读取数据 | `@status`, `@tracks`, `@channels`, `@midi`
[FL Studio mix diagnostics](https://github.com/rosasynthesiz/flstudio-mcp) | `fl-mix` | 有工具映射 | `@tempo`, `@song`, `@mixer`
[FL Studio PostFader • configure its MIDI endpoint](https://github.com/synopsys0/postfader-fl-studio-mcp) | `postfader` | 有工具映射 | `@status`, `@song`, `@tracks`, `@plugins`, `@params`, `@notes`
[FL Studio • Karl Andres MIDI and mixer bridge](https://github.com/karl-andres/fl-studio-mcp) | `fl-andres` | 有工具映射 | `@status`, `@transport`, `@mixer`, `@params`
[FL Studio • Zierax plugin parameters and patterns](https://github.com/Zierax/fl-studio-mcp) | `fl-zierax` | 有工具映射 | `@status`, `@mixer`, `@plugins`, `@params`, `@tempo`
[Gabriel Worm Ableton MCP Server for Windows](https://github.com/ntworm/ableton-mcp-server) | `live-worm` | 有工具映射 | `@song`, `@tracks`, `@devices`, `@params`, `@notes`
[GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | `garageband` | 有工具映射 | `@projects`, `@inspect`
[LiveBridge for Ableton Live](https://github.com/valentijnh/livebridge-ableton-mcp) | `livebridge` | 有工具映射 | `@status`, `@catalog`, `@params`, `@presets`
[LivePilot • Ableton Live racks and audio capture](https://github.com/dreamrec/LivePilot) | `livepilot` | 有工具映射 | `@rack`, `@measure`, `@capture`
[LiveWire for Ableton Live • Max for Live measurement](https://github.com/pnomolos/live-wire) | `live-wire` | 有工具映射 | `@measure`
[LMMS](https://github.com/ZipseLu/lmms-mcp) | `lmms` | 有工具映射 | `@song`, `@tracks`, `@notes`, `@plugins`, `@presets`
[LMMS • offline arrangements, kits and stem export](https://github.com/SarutobiSasuke8/lmms-mcp) | `lmms-arrange` | 已读取数据 | `@catalog`, `@kits`, `@presets`, `@instruments`, `@effects`, `@render`, `@stems`
[Logic Pro](https://github.com/koltyj/logic-pro-mcp) | `logic-pro` | 有工具映射 | `@tracks`
[Logic Pro Conductor](https://github.com/ion-cascade/conductor) | `logic` | 有工具映射 | `@presets`
[Logic Pro project and plug-in inspector](https://github.com/MongLong0214/logic-pro-mcp) | `logic-bridge` | 有工具映射 | `@plugins`
[Logic Pro • project, plug-ins, meter and offline inspector](https://github.com/rosasynthesiz/logic-pro-mcp) | `logic-pro-files` | 已列工具 | `@song`, `@tracks`, `@plugins`, `@notes`, `@meter`, `@files`, `@transport`
[Logician for Logic Pro • health check creates MIDI ports](https://github.com/BanneBanning/logician-mcp) | `logician` | 仅发现模板 | —
[MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | `magda` | 有工具映射 | `@status`, `@capabilities`, `@inspect`, `@plugins`, `@presets`
[Medit local editor • projects, snapshots and grouped edits](https://github.com/8cheh/dsh-medit) | `medit` | 有工具映射 | `@song`, `@compare`, `@batch`
[Music Production Toolkit • Studio Pro 8](https://github.com/erodriguez-studio/music-production-mcp) | `band-studio` | 有工具映射 | `@notes`
[Orpheus for REAPER • chords and timeline snapshots](https://github.com/mal0ware/Orpheus) | `orpheus` | 有工具映射 | `@status`, `@arrangement`, `@chords`
[PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | `studio-one` | 有工具映射 | `@status`, `@projects`, `@song`
[PX Audio • Bitwig Studio or Ableton Live clip batches](https://github.com/ptaczek/daw-mcp) | `daw-px` | 有工具映射 | `@hosts`, `@song`, `@tracks`, `@notes`, `@clips`, `@inspect`
[REAPER](https://github.com/shiehn/total-reaper-mcp) | `reaper` | 有工具映射 | `@song`, `@notes`, `@plugins`, `@devices`
[REAPER Daemon • FX discovery and mix analysis](https://github.com/wretcher207/reaper-daemon) | `rpr-daemon` | 已列工具 | `@song`, `@plugins`, `@params`, `@routing`, `@measure`, `@compare`
[REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | `reaper-fx` | 有工具映射 | `@status`, `@plugins`
[REAPER mixing](https://github.com/mthines/reaper-mcp) | `reaper-mix` | 有工具映射 | `@catalog`
[REAPER offline projects and live mixing](https://github.com/SarutobiSasuke8/reaper-mcp) | `reaper-ab` | 有工具映射 | `@catalog`, `@inspect`, `@measure`
[REAPER offline RPP reader and audio analysis](https://github.com/dschuler36/reaper-mcp-server) | `reaper-files` | 已读取数据 | `@projects`, `@song`, `@plugins`, `@measure`
[REAPER plugin inventory](https://github.com/xDarkzx/Reaper-MCP) | `reaper-plugins` | 有工具映射 | `@song`, `@plugins`, `@instruments`
[REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | `scythe` | 有工具映射 | `@status`, `@song`, `@devices`, `@params`, `@measure`
[Renoise OSC](https://github.com/zakhap/renoise-mcp) | `renoise` | 有工具映射 | `@write`, `@tempo`
[Resonant • Windows project and voice tools](https://github.com/calesthio/Resonant) | `resonant` | 有工具映射 | `@status`, `@projects`, `@voices`
[Simply Droplets](https://github.com/simply-audio/droplets) | `droplets` | 有工具映射 | `@song`, `@transport`, `@instruments`
[Steinberg Nuendo 13 • MIDI Remote and mixer](https://github.com/remygui/nuendo-mcp) | `nuendo` | 有工具映射 | `@song`, `@mixer`, `@sends`, `@devices`, `@plugins`, `@params`, `@automation`
[Studio One and Fender Studio Pro command bridge](https://github.com/pajdarova/FenderStudioProMCP) | `studio-mcu` | 有工具映射 | `@catalog`
[Studio Pro 8 and Studio One snapshot bridge](https://github.com/luvdoping/studio-pro-mcp) | `studio-pro` | 有工具映射 | `@song`, `@compare`
[SyncFL for FL Studio](https://github.com/ALX-CODE/SyncFL-MCP) | `syncfl` | 有工具映射 | `@status`, `@song`, `@tempo`
[Synkopa • local project inspection](https://github.com/miskibin/synkopa) | `synkopa` | 有工具映射 | `@song`
[Talkback for Ableton Live • device library and spectral snapshots](https://github.com/jmedure/talkback-mcp) | `live-talkback` | 有工具映射 | `@status`, `@song`, `@tracks`, `@plugins`, `@spectrum`, `@measure`
[Tracktion Waveform 13](https://github.com/jarmstrong158/waveform-MCP) | `waveform` | 有工具映射 | `@inspect`, `@clips`
[Trackwright FLP inspector (paid, Windows)](https://tavlas.xyz/trackwright) | `fl-tw` | 有工具映射 | `@status`, `@song`, `@mixer`, `@arrangement`, `@notes`
[Trackwright MIDI Remote for Cubase 15+](https://github.com/impalah/trackwright) | `cubase-tw` | 有工具映射 | `@status`, `@song`, `@tracks`, `@focus`, `@plugins`, `@params`
[TSOV](https://github.com/luolianst/tsov) | `tsov` | 有工具映射 | `@song`
[TwelveTake REAPER • groups and stem rendering](https://github.com/TwelveTake-Studios/reaper-mcp) | `reaper-twelve` | 有工具映射 | `@song`, `@tracks`, `@params`, `@presets`, `@meter`, `@render`
[Ultimate Ableton MCP • Serum 2 and racks](https://github.com/nafianjaaay/ultimate-ableton-mcp) | `live-rack` | 有工具映射 | `@search`, `@inspect`
[UniDAW Linux VST3 and LV2](https://github.com/unihad/unidaw) | `unidaw` | 有工具映射 | `@catalog`

<a id="family-analysis"></a>

### 音频分析和分轨

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Ableton audio monitor](https://github.com/hongye489/ableton-audio-monitor-mcp) | `live-monitor` | 有工具映射 | `@status`
[AI Audio Analyzer VST3](https://github.com/DebuNeko233/AI-Audio-Analyzer.vst3) | `analyzer` | 有工具映射 | `@status`, `@tracks`, `@references`, `@compare`
[Audial • cloud audio, stems and MIDI (account required)](https://github.com/AudialAI/audial-mcp) | `audial` | 有工具映射 | `@status`, `@tags`, `@midi`, `@jobs`, `@results`
[Audio Analyser • RX-style statistics on exported files](https://github.com/elarmuzik1993/Audio-Analyser-MCP) | `rx-stats` | 已读取数据 | `@statistics`, `@spectrum`, `@stereo`, `@compare`, `@export`
[Audio MCP • loudness, stereo, spectrograms and batch DSP](https://github.com/mshark1/audio-mcp) | `audio-dsp` | 已读取数据 | `@info`, `@measure`, `@timeline`, `@compare`, `@pitch`, `@process`
[HTDemucs stems](https://github.com/sandraschi/stems-mcp) | `stems` | 有工具映射 | `@separate`
[libsonare and libcantus • loudness, repair, mastering and MIDI](https://github.com/libraz/libsonare-mcp) | `sonare` | 已读取数据 | `@status`, `@catalog`, `@measure`, `@loudness`, `@master`, `@render`, `@notes`, `@chords`
[Live Ears for Max for Live](https://github.com/o0509daiki-jpg/live-ears) | `live-ears` | 有工具映射 | `@catalog`
[MixBridge VST3 in Bitwig and Ableton](https://github.com/rkkmkkfx/MixBridge) | `mixbridge` | 仅发现模板 | —
[OpenMixing • DJ library and track comparison](https://github.com/CouraLabs/OpenMixing) | `openmixing` | 有工具映射 | `@tracks`, `@search`, `@measure`, `@compare`, `@cues`
[Phantom mixing](https://github.com/fadelabs/phantom) | `phantom` | 有工具映射 | `@spectrum`, `@loudness`, `@stereo`, `@masking`
[Plugin Analyzer VST3 AU AAX](https://github.com/Hikari-Tsai/plugin-analyzer) | `analyzer-cli` | 有工具映射 | `@measure`
[Plugin Dyno](https://github.com/asterix-sh/plugindyno) | `plugindyno` | 有工具映射 | `@plugins`, `@inspect`, `@report`
[Rust Audio Analyzer • rhythm, harmony and timbre](https://github.com/JuzzyDee/audio-analyzer-rs) | `audio-analyzer-rs` | 有工具映射 | `@info`, `@spectrum`, `@chords`, `@rhythm`, `@measure`
[Single-instrument audio to MIDI](https://github.com/erodriguez-studio/music-production-mcp) | `band-analyze` | 有工具映射 | `@measure`

<a id="family-vocal"></a>

### 人声、修音和歌声合成器

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[AKDAgent for Synthesizer V](https://github.com/littleclock2/AKDAgent-Plugin) | `sv-akd` | 有工具映射 | `@status`, `@skill`, `@reference`
[Berry vocal plugin companion](https://github.com/ottiwroteit/berry-plugin) | `berry` | 有工具映射 | `@song`, `@library`
[Better Vocaloid Workflow Assistant • score tools](https://github.com/Transilent/Better-Vocaloid-Workflow-Assistant) | `vwa` | 有工具映射 | `@status`, `@projects`, `@song`
[Image-Line Newtone in FL Studio](https://github.com/BetterInc/mcp-bridge-newtone) | `fl-newtone` → `betterfl` | 有工具映射 | `@notes`, `@inspect`, `@render`
[LHai Synthesizer V live Lua bridge](https://github.com/ppzbr/lh-synthv-mcp) | `sv-lhai` | 有工具映射 | `@status`, `@version`, `@song`
[Meierduo Tune (Windows VST3 capture or Cubase ARA)](https://github.com/meierduo1/Meierduo-Tune) | `meierduo` | 有工具映射 | `@instances`, `@clips`, `@notes`, `@pitch`, `@status`
[Piapro Studio V4X VSQX (archived experiment)](https://github.com/Parumezatizu/piapro-v4x-mcp) | `piapro` | 有工具映射 | `@instruments`, `@presets`, `@voices`, `@render`
[SVCopilot • local Lua execution, review scripts first](https://github.com/Criogaid/SVCopilot) | `sv-copilot` | 仅发现模板 | —
[SVIXAGENT for Synthesizer V and Instrument X](https://github.com/Akunda123/SVIXAGENT) | `svix` | 有工具映射 | `@score`
[Synthesizer V 1 bridge](https://github.com/alichicken/sv1-agent-bridge) | `synth-v1` | 仅发现模板 | —
[Synthesizer V 2 Pro tuning assistant](https://github.com/blockshy/synthv-assistant) | `sv-assistant` | 有工具映射 | `@status`, `@song`, `@focus`, `@params`
[Synthesizer V Sharp • SVP files](https://github.com/HertaTeam/Synthesizer-V-Sharp-MCP) | `sv-sharp` | 有工具映射 | `@voices`, `@song`, `@status`
[Synthesizer V Studio 2](https://github.com/shotarokawade/SV-MCP) | `synth-v` | 有工具映射 | `@status`, `@song`, `@tracks`, `@notes`, `@phonemes`
[Synthesizer V Studio 2 Lua bridge](https://github.com/MetaMikuAI/SynthV-MCP) | `synthv-pipe` | 有工具映射 | `@status`, `@song`, `@tracks`, `@notes`
[Synthesizer V Studio 2 Pro macOS Lua server](https://github.com/miyabisun/synthv-server) | `sv-mac` | 有工具映射 | `@status`, `@song`, `@tracks`, `@notes`, `@params`
[Synthesizer V Studio Agent Bridge](https://github.com/SynthVCopilot/synthv-agent-bridge) | `synthv-copilot` | 仅发现模板 | —
[Vocal Synth Engine • phoneme score renderer](https://github.com/mcp-tool-shop-org/vocal-synth-engine) | `vse` | 已收到 WAV | `@presets`, `@inspect`, `@check`, `@render`
[VocalSynth with DiffSinger and RVC](https://github.com/edukmx/vocal-synth) | `vocalsynth` | 有工具映射 | `@status`, `@voices`

<a id="family-midi"></a>

### MIDI、硬件和声部

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | `jam` | 有工具映射 | `@measure`, `@songs`, `@presets`, `@inspect`
[Audio2Score • Basic Pitch to MIDI and MusicXML](https://github.com/David7ce/audio2score-mcp) | `audio2score` | 有工具映射 | `@transcribe`, `@score`, `@notes`
[Bassist • EZbass and bass instrument ranges](https://github.com/erodriguez-studio/music-production-mcp) | `band-bass` | 有工具映射 | `@map`
[BOSS SY-300 guitar synthesizer • device and patch comparison](https://github.com/cafeTechne/sy300-mcp) | `sy300` | 有工具映射 | `@status`, `@presets`, `@inspect`, `@compare`
[Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | `elektron` | 有工具映射 | `@patterns`, `@params`, `@samples`
[Drummer • EZdrummer 3 or GM](https://github.com/erodriguez-studio/music-production-mcp) | `band-drums` | 有工具映射 | `@map`
[FM-1 Workbench hardware editor](https://github.com/thegiantsnail/fm1-workbench-public) | `fm1-lab` | 有工具映射 | `@status`, `@inspect`, `@preset`
[GhostWrite drum sequencer](https://github.com/DimosAndronoudis/GhostWrite) | `ghostwrite` | 有工具映射 | `@song`, `@styles`, `@grid`
[GP Bridge • Guitar Pro or MusicXML to Kontakt and VST MIDI](https://github.com/WTdusk/GP-Bridge) | `gp-bridge` | 有工具映射 | `@inspect`, `@presets`, `@convert`, `@split`
[Groovewright for Serum and Vital (paid, Windows)](https://tavlas.xyz/groovewright) | `groovewright` | 有工具映射 | `@status`, `@notes`, `@song`, `@search`
[Guitar Pro 8 • desktop bridge, cursor, effects and audio](https://github.com/cfanzx/guitarpro8-mcp) | `gp8` | 有工具映射 | `@status`, `@song`, `@focus`, `@bars`, `@sounds`, `@render`
[Guitar Pro files • PyGuitarPro and MIDI export](https://github.com/wegitor/guitar-pro-mcp) | `guitar-pro` | 已读取数据 | `@song`, `@tracks`, `@notes`, `@midi`
[Guitarist • tunings and tab](https://github.com/erodriguez-studio/music-production-mcp) | `band-guitar` | 有工具映射 | `@map`
[Keyboardist • EZkeys and piano parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-keys` | 有工具映射 | `@map`, `@perform`
[M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | `fm1` | 有工具映射 | `@ports`
[MCP Muse](https://github.com/alextrzyna/mcp-muse) | `muse` | 有工具映射 | `@patterns`, `@presets`
[MCP Score • score generation and rendering](https://github.com/tskovlund/mcp-score) | `mcp-score` | 有工具映射 | `@score`, `@render`
[MCP42 • chords, diatonic harmony and voice leading (local build)](https://github.com/jackjakarta/mcp42) | `mcp42` | 有工具映射 | `@chord`, `@scale`, `@key`, `@progression`, `@voices`
[MIDI Composer • harmony, drum programming and WAV rendering](https://github.com/voho/midi-composer-mcp) | `midi-composer` | 已收到 WAV | `@scales`, `@chord`, `@progression`, `@arrange`, `@midi`, `@chords`, `@drums`, `@render`
[MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | `midi-control` | 有工具映射 | `@ports`, `@inspect`
[MIDI MCP Server • chords and MIDI creation](https://github.com/tubone24/midi-mcp-server) | `midi-build` | 有工具映射 | `@midi`, `@chord`
[MIDI MCP • hardware outputs and playback](https://github.com/thias42/midi-mcp) | `midi-ports` | 有工具映射 | `@ports`, `@notes`, `@chords`, `@play`
[MuseScore Studio • open score and voice contents](https://github.com/ghchen99/mcp-musescore) | `musescore` | 有工具映射 | `@instances`, `@score`, `@info`, `@voice`
[MuseScore • notation and bar editing with Bun](https://github.com/nukeop/musescore-mcp) | `musescore-bun` | 有工具映射 | `@score`, `@bars`
[music21 harmony](https://github.com/SimonsonM/music21-mcp) | `music21` | 有工具映射 | `@key`, `@chords`, `@inspect`, `@render`
[MusicXML MCP • score editing, preview and export](https://github.com/Proxy-alt/musicxml-mcp) | `musicxml` | 已读取数据 | `@instruments`, `@scores`, `@inspect`, `@check`, `@render`, `@export`
[MusicXML Transposer • wind instruments and vocal clefs](https://github.com/CyrilGhanem/musicxml-transposer-mcp) | `xml-transpose` | 已读取数据 | `@inspect`, `@transpose`, `@instruments`
[Native Instruments Maschine+ • on-device MCP over local network](https://github.com/NativeInstruments/claude) | `maschine-plus` | 有工具映射 | `@status`, `@song`, `@transport`, `@groups`, `@sounds`, `@patterns`, `@notes`, `@scenes`, `@sections`, `@devices`, `@instruments`, `@params`, `@automation`, `@set`
[Open Sound Control • OSC endpoints and message history](https://github.com/noodledostuff/osc-mcp-server) | `osc` | 有工具映射 | `@status`, `@messages`
[Roland SE-02 • hardware synth patch readback](https://github.com/cafeTechne/se02-mcp) | `se02` | 有工具映射 | `@inspect`, `@listen`
[Scoreproof • notation conversion and MIDI preservation checks](https://github.com/asampat3090/scoreproof) | `scoreproof` | 有工具映射 | `@formats`, `@inspect`, `@check`, `@compare`, `@convert`
[Smooth Synth Operator • Hawk-800 hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-hawk-800` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • Kiwi-3P hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwi-3p` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • KiwiSix hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwisix` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Sonicake Pocket Master • guitar effects over MIDI](https://github.com/voronkovd/pocket-master-mcp) | `pocket-master` | 有工具映射 | `@ports`, `@status`, `@models`, `@presets`
[Teenage Engineering EP-133 K.O. II • pads and pattern export](https://github.com/benjaminr/mcp-koii) | `ko-ii` | 有工具映射 | `@kit`, `@ports`, `@samples`, `@midi`, `@notation`
[Thiri • voicing and harmonic analysis (API key)](https://github.com/BluesPrince/thiri-mcp) | `thiri` | 有工具映射 | `@chord`, `@resolve`, `@voices`
[Vocalist • harmony and vocal melody parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-vocals` | 有工具映射 | `@map`
[Yamaha SEQTRAK • device parameters and ports](https://github.com/epicsagas/seqtrak-agent) | `seqtrak` | 有工具映射 | `@ports`, `@inspect`

<a id="family-samples"></a>

### 采样管理

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Digr sample library](https://github.com/sentinel-protocol-lab/digr) | `digr` | 有工具映射 | `@search`, `@tempo`, `@libraries`, `@inspect`
[Freesound • creator libraries and pack browsing (API key)](https://github.com/timjrobinson/FreesoundMCPServer) | `freesound-library` | 有工具映射 | `@search`, `@similar`, `@analysis`, `@users`, `@pack`
[Freesound • pack search, similarity and credit generation (API key)](https://github.com/MuShan-bit/freesound-mcp) | `freesound` | 有工具映射 | `@search`, `@similar`, `@info`, `@pack`, `@analysis`, `@credits`
[SFX MCP • sound-effect search](https://github.com/sandraschi/sfx-mcp) | `sfx` | 有工具映射 | `@search`
[ToneLoom • SF2, SFZ, audio, MIDI and Ableton file tools](https://github.com/cafeTechne/toneloom) | `toneloom` | 有工具映射 | `@library`, `@duplicates`, `@audio`, `@midi`, `@sf2`, `@sfz`

<a id="family-tools"></a>

### 插件开发、搜索和音频路由

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Audio plugin development and validation](https://github.com/sgm-audio/apc-mcp) | `apc` | 仅发现模板 | —
[Audio Plugin Soko-kun VST3, CLAP, LV2 and AU search](https://github.com/AllegroMoltoV/audio-plugin-soko-kun) | `soko` | 有工具映射 | `@search`, `@inspect`
[AudioRouter for Windows • local client permissions](https://github.com/MrDesjardins/audiorouter) | `audiorouter` | 有工具映射 | `@sessions`, `@devices`
[Soon Link Pro routing for Windows](https://github.com/akamstsu/Soon-Link-Pro) | `soon-link` | 有工具映射 | `@routing`

<a id="family-dj"></a>

### DJ 曲库

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Ableton DJ MCP • Live sets, clips and DJ workflow](https://github.com/gpulga/ableton-dj-mcp) | `live-dj` | 有工具映射 | `@song`, `@tracks`, `@clip`, `@scene`
[MCP DJ • rekordbox key matching and set planning](https://github.com/varad-tc/mcp-dj) | `dj-set` | 有工具映射 | `@search`, `@next`, `@compatible`, `@plan`
[rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | `rekordbox` | 有工具映射 | `@tracks`, `@inspect`, `@playlists`, `@grid`
[rekordbox • playlist, history and session analysis](https://github.com/psiyer7/rekordbox-mcp) | `rekordbox-sessions` | 有工具映射 | `@search`, `@stats`, `@playlists`, `@history`

缺了你用的工具？查[同类项目和候选清单](research/README.md)，或[补一份可复现的测试](../CONTRIBUTING.md)。
