# VSTudio MCPs 支持哪些 VST 插件和 DAW？

[English](support.md) · [结构化数据](support.json) · [工具别名](catalog.md) · [上游出处](research/tool-sources.tsv) · [贡献方法](../CONTRIBUTING.md)

用 `uv run vstudio support serum` 查一个产品。第一张表是 Apple Silicon Mac 上的发声测试。后面的表记录独立服务和适配器，需要单独安装配置。

## 本机 VST3 和 Audio Unit 发声测试

「实测出声」表示两轮独立渲染中，不同设置的音频差异都超过了重复渲染的波动。[测试方法和适用范围](compatibility.zh-CN.md)。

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

[服务版本](modules.md) · [Ableton 和 Vital 未合并 PR 实验](upstream.md) · [DAW 接入](daws.md)

## 哪些 DAW、乐器、效果器和专用 MCP 有接入配置？

173 个配置使用 167 个后端标识。其中 152 个配置一共有 479 条工具映射，另有 21 个只有发现模板。一个后端可服务多个配置，一个仓库也可包含多个服务。工具映射只给出需在本机核对的名字，不赋予调用权限。

点产品名看上游，运行 `uv run vstudio config ID` 生成模板，核对程序路径和白名单后运行 `uv run vstudio probe ID`。可以按下面的分类跳转，也可以直接在页内搜索。

[VST3、Audio Unit、CLAP 宿主及封装器 (20)](#family-host) · [合成器、乐器和预设 (38)](#family-synth) · [效果器、EQ 和吉他音色 (6)](#family-fx) · [DAW、编辑器和工程桥接 (60)](#family-daw) · [音频分析和分轨 (9)](#family-analysis) · [人声、修音和歌声合成器 (17)](#family-vocal) · [MIDI、硬件和声部 (17)](#family-midi) · [采样管理 (1)](#family-samples) · [插件开发、搜索和音频路由 (4)](#family-tools) · [DJ 曲库 (1)](#family-dj)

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
[Bespoke Synth patch and plugin inspection](https://github.com/adamribaudo/bespoke-mcp) | `bespoke` | 有工具映射 | `@status`, `@inspect`, `@devices`, `@plugins`, `@params`
[CanWeSynth instrument files](https://github.com/Zacxxx/canwesynth) | `canwesynth` | 有工具映射 | `@instruments`, `@inspect`, `@check`
[Cardinal modular via OSC](https://github.com/akx/cardinal-mcp) | `cardinal-osc` | 有工具映射 | `@catalog`, `@devices`, `@inputs`, `@outputs`
[Cardinal VCV Rack](https://github.com/minimaltek/cardinal-mcp-server) | `cardinal` | 有工具映射 | `@inspect`
[ErraSynth](https://github.com/Erraticer/errasynth) | `erra` | 有工具映射 | `@instruments`
[Image-Line Toxic Biohazard in FL Studio](https://github.com/BetterInc/mcp-bridge-toxic-biohazard) | `fl-toxic` → `betterfl` | 有工具映射 | `@presets`, `@inspect`
[KoniSynth VST3 and CLAP](https://github.com/k0n1m4k1/KoniSynth) | `konisynth` | 有工具映射 | `@instances`, `@params`, `@presets`, `@status`
[MAP Audio PAM](https://map.audio/developers) | `pam` | 仅发现模板 | —
[MCP Synth Controller for JUCE and OSC](https://github.com/TYLERSFOSTER/MCPSynthController) | `juce-osc` | 仅发现模板 | —
[McpSynth VST3 and CLAP](https://github.com/MomoPewpew/McpSynth) | `mcpsynth` | 有工具映射 | `@presets`, `@validate`, `@render`, `@match`
[MidiMCP • Serum 2 and FL Studio](https://github.com/vladvrx/MidiMCP) | `midimcp` | 有工具映射 | `@inspect`, `@notes`, `@compare`
[Native Instruments Playbox in FL Studio](https://github.com/BetterInc/mcp-bridge-playbox) | `fl-playbox` → `betterfl` | 有工具映射 | `@search`, `@chords`, `@inspect`
[Noryn synth and drum kits](https://github.com/stevenmcsorley/noryn) | `noryn` | 有工具映射 | `@drums`, `@studio`
[Pazo • Arturia instruments, Vital, Surge XT, Trado, Reza, Casal](https://github.com/valongo-audio/pazo) | `pazo` | 有工具映射 | `@catalog`, `@instruments`, `@presets`, `@params`, `@inspect`, `@compare`
[Planetary air VST3 • Windows companion](https://air.planetary.music/manual) | `air` | 有工具映射 | `@instances`
[Presetwright Serum 1 (paid, Windows)](https://tavlas.xyz/serum-1) | `pw-serum-1` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Serum 2 (paid, Windows)](https://tavlas.xyz/) | `pw-serum-2` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@tables`, `@render`
[Presetwright Vital (paid, Windows)](https://tavlas.xyz/vital) | `pw-vital` | 有工具映射 | `@status`, `@params`, `@inspect`, `@search`, `@compare`, `@render`
[Serum 2](https://github.com/skitse/serum-mcp) | `serum` | 已读取数据 | `@render`, `@search`, `@inspect`
[Serum 2 editor](https://github.com/Celian-mrc/serum-mcp) | `serum-core` | 有工具映射 | `@search`, `@inspect`
[SilverWave live coding and patterns](https://github.com/jxoesneon/silverwave) | `silverwave` | 有工具映射 | `@check`, `@inspect`
[Smelter VST3 and CLAP](https://github.com/smeltersynth/smelter) | `smelter` | 仅发现模板 | —
[Soundbed ambient synthesis](https://github.com/shimco/soundbed) | `soundbed` | 有工具映射 | `@presets`, `@inspect`, `@render`
[Space Dust Synthesizer](https://github.com/jwang47/Space_Dust_Synthesizer_MCP) | `space-dust` | 有工具映射 | `@params`, `@presets`, `@inspect`, `@current`
[Spectrasonics Omnisphere 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-omnisphere) | `fl-omnisphere` → `betterfl` | 有工具映射 | `@search`, `@params`, `@inspect`
[Surge XT](https://github.com/RandyNorthrup/surge-xt-mcp) | `surge` | 有工具映射 | `@inspect`, `@presets`, `@params`, `@effects`
[Surge XT headless render and VST presets](https://github.com/redsquidleader/surge-xt-mcp) | `surge-print` | 有工具映射 | `@params`, `@inspect`, `@info`, `@cc`, `@render`, `@chord`
[SynthLab modular patches](https://github.com/j0KZ/synthlab-mcp-server) | `synthlab` | 有工具映射 | `@inspect`, `@catalog`
[u-he Diva, Repro, Bazille and Zebra preset libraries](https://github.com/Fannon/u-he-preset-randomizer) | `uhe` | 有工具映射 | `@instruments`, `@presets`, `@search`, `@inspect`
[Valis virtual analog editor](https://github.com/danja/valis) | `valis` | 仅发现模板 | —
[VCV Rack 2 live](https://github.com/kevleyski/vcv-rack-plugin-mcp-server) | `vcv-live` | 仅发现模板 | —
[VCV Rack 2 patch cards](https://github.com/sandraschi/vcv-rack-mcp) | `vcv` | 有工具映射 | `@inspect`, `@catalog`
[VCV Rack MCP live models and patches](https://github.com/ColonelKernel/vcv-rack-mcp) | `vcv-models` | 有工具映射 | `@instances`, `@status`, `@catalog`, `@inspect`
[Vital](https://github.com/mard4/vital-mcp) | `vital` | 已读取数据 | `@render`, `@presets`, `@inspect`, `@params`, `@compare`
[Vital source build and patch search](https://github.com/romanbelaire/vital-synth-harness) | `vital-harness` | 有工具映射 | `@inspect`, `@params`, `@render`, `@search`
[Xfer Serum 2 in FL Studio](https://github.com/BetterInc/mcp-bridge-serum2) | `fl-serum` → `betterfl` | 有工具映射 | `@params`, `@presets`, `@inspect`, `@recipes`
[Zederia wavetable synth](https://github.com/LesToqz/zederia) | `zederia` | 仅发现模板 | —

<a id="family-fx"></a>

### 效果器、EQ 和吉他音色

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Chroma Audio catalog](https://github.com/haidood/chroma-audio-mcp) | `chroma` | 有工具映射 | `@search`, `@inspect`
[CLEARING EQ for Logic Pro AU](https://github.com/robcawley/clearing) | `clearing` | 有工具映射 | `@tracks`, `@roles`, `@suggestions`
[FabFilter Pro-Q 3/4, Pro-C 2, Pro-L 2, Pro-R, Pro-MB, Pro-DS, Pro-G, Saturn 2, Timeless 3, Volcano 3, Twin in FL Studio](https://github.com/BetterInc/mcp-bridge-fabfilter2) | `fl-fabfilter` → `betterfl` | 有工具映射 | `@plugins`, `@params`, `@presets`, `@inspect`
[MAP Audio MFX](https://map.audio/developers) | `mfx` | 仅发现模板 | —
[Pedaleira guitar tones](https://github.com/TheIcarusWings/pedaleira) | `pedaleira` | 有工具映射 | `@catalog`, `@render`
[SuperDuper DSP](https://github.com/fortunto2/superduper-dsp) | `superduper` | 有工具映射 | `@tracks`, `@spectrum`, `@params`

<a id="family-daw"></a>

### DAW、编辑器和工程桥接

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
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
[AURA headless DAW](https://github.com/knobo/aura-daw) | `aura` | 有工具映射 | `@song`, `@meters`, `@status`
[Avid Pro Tools](https://github.com/BlueElevatorProductions/protools-mcp) | `pro-tools` | 有工具映射 | `@song`, `@tracks`, `@markers`, `@clips`
[BandLab cloud](https://github.com/BerkantACUN/bandlab-mcp) | `bandlab` | 有工具映射 | `@mixer`
[BetterFL MCP Bridge + plugin extensions](https://github.com/BetterInc/mcp-bridge-serum2) | `betterfl` | 有工具映射 | `@extensions`
[Bitwig Studio 6](https://github.com/LogicCuteGuy/bitwig-mcp) | `bitwig` | 有工具映射 | `@song`, `@catalog`
[Bitwig Studio 6 agent bridge](https://github.com/zkyron-de/agent-bridge-for-bitwig) | `bitwig-agent` | 有工具映射 | `@status`, `@notes`, `@search`
[Cakewalk Next](https://github.com/x7-u/cakewalk-next-mcp) | `cakewalk` | 有工具映射 | `@projects`, `@song`, `@ports`
[Cubase 16 Project Plug-in](https://github.com/johannhartmann/cubase-mcp) | `cubase` | 样例转换 | `@song`, `@tracks`, `@notes`, `@params`, `@chords`, `@devices`, `@plugins`
[Cubase and Live MIDI Remote](https://github.com/yokadeeds-dev/yoka-cubase-mcp) | `cubase-mcu` | 有工具映射 | `@song`, `@tracks`, `@plugins`
[Cubase Pro 15](https://github.com/XDSK-Phase/cubase-mcp) | `cubase-15` | 有工具映射 | `@song`, `@arrangement`, `@search`
[Dada Vibe Connector (commercial native companion)](https://github.com/dadavibe/dada-vibe-connector) | `dada-vibe` | 仅发现模板 | —
[DaVinci Resolve timeline](https://github.com/au-yong/davinci-resolve-mcp) | `resolve` | 有工具映射 | `@status`, `@projects`, `@tracks`, `@timeline`
[Fender Studio Pro](https://github.com/dev-universe/fender-studio-pro-mcp) | `fender` | 有工具映射 | `@song`, `@tracks`, `@catalog`
[FL Studio controller and audio](https://github.com/Rtur2003/FL-MCP) | `fl-mcp` | 有工具映射 | `@status`, `@catalog`, `@audio`
[FL Studio FLP offline + live](https://github.com/dawhubapp/flstudio-mcp) | `fl-files` | 有工具映射 | `@offline`, `@live`
[FL Studio live](https://github.com/DylanCop/fl-studio-mcp) | `fl` | 样例转换 | `@song`, `@tracks`, `@mixer`, `@plugins`, `@params`, `@notes`, `@channels`, `@patterns`
[FL Studio mix diagnostics](https://github.com/rosasynthesiz/flstudio-mcp) | `fl-mix` | 有工具映射 | `@tempo`, `@song`, `@mixer`
[FL Studio PostFader • configure its MIDI endpoint](https://github.com/synopsys0/postfader-fl-studio-mcp) | `postfader` | 有工具映射 | `@status`, `@song`, `@tracks`, `@plugins`, `@params`, `@notes`
[Gabriel Worm Ableton MCP Server for Windows](https://github.com/ntworm/ableton-mcp-server) | `live-worm` | 有工具映射 | `@song`, `@tracks`, `@devices`, `@params`, `@notes`
[GarageBand macOS](https://github.com/garageband-mcp/garageband-mcp) | `garageband` | 有工具映射 | `@projects`, `@inspect`
[LiveBridge for Ableton Live](https://github.com/valentijnh/livebridge-ableton-mcp) | `livebridge` | 有工具映射 | `@status`, `@catalog`, `@params`, `@presets`
[LMMS](https://github.com/ZipseLu/lmms-mcp) | `lmms` | 有工具映射 | `@song`, `@tracks`, `@notes`, `@plugins`, `@presets`
[Logic Pro](https://github.com/koltyj/logic-pro-mcp) | `logic-pro` | 有工具映射 | `@tracks`
[Logic Pro Conductor](https://github.com/ion-cascade/conductor) | `logic` | 有工具映射 | `@presets`
[Logic Pro project and plug-in inspector](https://github.com/MongLong0214/logic-pro-mcp) | `logic-bridge` | 有工具映射 | `@plugins`
[Logician for Logic Pro • health check creates MIDI ports](https://github.com/BanneBanning/logician-mcp) | `logician` | 仅发现模板 | —
[MAGDA ComposerBench](https://github.com/newmattock/ComposerBench) | `magda` | 有工具映射 | `@status`, `@capabilities`, `@inspect`, `@plugins`, `@presets`
[Music Production Toolkit • Studio Pro 8](https://github.com/erodriguez-studio/music-production-mcp) | `band-studio` | 有工具映射 | `@notes`
[PreSonus Studio One](https://github.com/NeanderthalMan/studio-one-mcp) | `studio-one` | 有工具映射 | `@status`, `@projects`, `@song`
[REAPER](https://github.com/shiehn/total-reaper-mcp) | `reaper` | 有工具映射 | `@song`, `@notes`, `@plugins`, `@devices`
[REAPER FX](https://github.com/T-Rzeznik/reaper-mcp) | `reaper-fx` | 有工具映射 | `@status`, `@plugins`
[REAPER mixing](https://github.com/mthines/reaper-mcp) | `reaper-mix` | 有工具映射 | `@catalog`
[REAPER offline projects and live mixing](https://github.com/SarutobiSasuke8/reaper-mcp) | `reaper-ab` | 有工具映射 | `@catalog`, `@inspect`, `@measure`
[REAPER plugin inventory](https://github.com/xDarkzx/Reaper-MCP) | `reaper-plugins` | 有工具映射 | `@song`, `@plugins`, `@instruments`
[REAPER Scythe guitar tone and FX](https://github.com/Sezergumus/scythe-mcp) | `scythe` | 有工具映射 | `@status`, `@song`, `@devices`, `@params`, `@measure`
[Renoise OSC](https://github.com/zakhap/renoise-mcp) | `renoise` | 有工具映射 | `@write`, `@tempo`
[Simply Droplets](https://github.com/simply-audio/droplets) | `droplets` | 有工具映射 | `@song`, `@transport`, `@instruments`
[Studio Pro 8 and Studio One snapshot bridge](https://github.com/luvdoping/studio-pro-mcp) | `studio-pro` | 有工具映射 | `@song`, `@compare`
[SyncFL for FL Studio](https://github.com/ALX-CODE/SyncFL-MCP) | `syncfl` | 有工具映射 | `@status`, `@song`, `@tempo`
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
[HTDemucs stems](https://github.com/sandraschi/stems-mcp) | `stems` | 有工具映射 | `@separate`
[Live Ears for Max for Live](https://github.com/o0509daiki-jpg/live-ears) | `live-ears` | 有工具映射 | `@catalog`
[MixBridge VST3 in Bitwig and Ableton](https://github.com/rkkmkkfx/MixBridge) | `mixbridge` | 仅发现模板 | —
[Phantom mixing](https://github.com/fadelabs/phantom) | `phantom` | 有工具映射 | `@spectrum`, `@loudness`, `@stereo`, `@masking`
[Plugin Analyzer VST3 AU AAX](https://github.com/Hikari-Tsai/plugin-analyzer) | `analyzer-cli` | 有工具映射 | `@measure`
[Plugin Dyno](https://github.com/asterix-sh/plugindyno) | `plugindyno` | 有工具映射 | `@plugins`, `@inspect`, `@report`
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
[VocalSynth with DiffSinger and RVC](https://github.com/edukmx/vocal-synth) | `vocalsynth` | 有工具映射 | `@status`, `@voices`

<a id="family-midi"></a>

### MIDI、硬件和声部

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[AI Jam Sessions • piano and guitar](https://github.com/mcp-tool-shop-org/ai-jam-sessions) | `jam` | 有工具映射 | `@measure`, `@songs`, `@presets`, `@inspect`
[Bassist • EZbass and bass instrument ranges](https://github.com/erodriguez-studio/music-production-mcp) | `band-bass` | 有工具映射 | `@map`
[Digitakt Digitone](https://github.com/jamiew/digitakt-digitone-mcp) | `elektron` | 有工具映射 | `@patterns`, `@params`, `@samples`
[Drummer • EZdrummer 3 or GM](https://github.com/erodriguez-studio/music-production-mcp) | `band-drums` | 有工具映射 | `@map`
[FM-1 Workbench hardware editor](https://github.com/thegiantsnail/fm1-workbench-public) | `fm1-lab` | 有工具映射 | `@status`, `@inspect`, `@preset`
[GhostWrite drum sequencer](https://github.com/DimosAndronoudis/GhostWrite) | `ghostwrite` | 有工具映射 | `@song`, `@styles`, `@grid`
[Groovewright for Serum and Vital (paid, Windows)](https://tavlas.xyz/groovewright) | `groovewright` | 有工具映射 | `@status`, `@notes`, `@song`, `@search`
[Guitarist • tunings and tab](https://github.com/erodriguez-studio/music-production-mcp) | `band-guitar` | 有工具映射 | `@map`
[Keyboardist • EZkeys and piano parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-keys` | 有工具映射 | `@map`, `@perform`
[M-VAVE FM-1](https://github.com/elyal2/synthfm1-mcp) | `fm1` | 有工具映射 | `@ports`
[MCP Muse](https://github.com/alextrzyna/mcp-muse) | `muse` | 有工具映射 | `@patterns`, `@presets`
[MIDI control](https://github.com/TheAndrewStaker/mcp-midi-control) | `midi-control` | 有工具映射 | `@ports`, `@inspect`
[music21 harmony](https://github.com/SimonsonM/music21-mcp) | `music21` | 有工具映射 | `@key`, `@chords`, `@inspect`, `@render`
[Smooth Synth Operator • Hawk-800 hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-hawk-800` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • Kiwi-3P hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwi-3p` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Smooth Synth Operator • KiwiSix hardware](https://github.com/Helge666/smooth-synth-operator) | `sso-kiwisix` | 有工具映射 | `@inspect`, `@presets`, `@sound`
[Vocalist • harmony and vocal melody parts](https://github.com/erodriguez-studio/music-production-mcp) | `band-vocals` | 有工具映射 | `@map`

<a id="family-samples"></a>

### 采样管理

产品和上游 | 配置 ID | 验证层级 | 映射的能力
---|---|---|---
[Digr sample library](https://github.com/sentinel-protocol-lab/digr) | `digr` | 有工具映射 | `@search`, `@tempo`, `@libraries`, `@inspect`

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
[rekordbox 7 DJ Setbox](https://github.com/tgf-between-your-legs/dj-setbox) | `rekordbox` | 有工具映射 | `@tracks`, `@inspect`, `@playlists`, `@grid`

缺了你用的工具？查[同类项目和候选清单](research/README.md)，或[补一份可复现的测试](../CONTRIBUTING.md)。
