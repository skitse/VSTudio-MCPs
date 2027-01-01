# **VSTudio MCP**s · 让 AI 在你熟悉的 DAW 里协作

**一个 MCP 入口，按需连接不同作者的 VST 插件助手和 DAW 工具。** VSTudio 是面向未来全模态模型的开源音乐制作框架。你继续用熟悉的工程和音色，框架负责编排工具调用、批量渲染和回听。

[English](README.md) · [插件和 DAW 支持表](docs/support.zh-CN.md) · [模块目录](docs/catalog.md) · [设计计划](docs/ROADMAP.zh-CN.md) · [贡献模块](CONTRIBUTING.md)

## 接了哪些常用插件和工具？

| 想用的插件或软件 | 配方或模块 ID | 实际验证到哪一步 |
|---|---|---|
| **Serum 2、OTT、Magical 8bit Plug 2** | `serum-2`、`ott`、`ott-au`、`magical-8bit`、`magical-8bit-au` | [本机发声实测](docs/compatibility.zh-CN.md)，Serum 助手另测了原厂预设搜索 |
| **Guitar Rig 6、VocalSynth 2、Neutron 4** | `guitar-rig-6`、`vocalsynth-2`、`neutron-4-strip`、`neutron-4-compressor-modern`、`neutron-4-sculptor` | 通过 VST3 双轮渲染，覆盖机架门限、声码器、均衡、压缩和音色塑形 |
| **RX 10** | De-click、De-clip、De-crackle、De-ess、De-plosive、Voice De-noise、Spectral De-noise | 7 个[音频修复配方](docs/compatibility.zh-CN.md)通过合成信号测试 |
| **Arturia** Mini V4、DX7 V、Acid V、Jun-6 V 等 20 款，另有 **Vital、Surge XT** | `arturia-mini-v4`、`arturia-dx7-v`、`pazo-vital`、`pazo-surge` | [通过一个 Pazo 后端读回 951 条参数定义](docs/connections.md)，未加载这些乐器发声 |
| **FL Studio、MIDI Composer、libsonare、Audio Analyser** | `fl-mac` → `midi-composer` → `sonare` 和 `rx-stats` | [四个 MCP 联动实测](examples/module-chain.json)，从 MIDI 到 WAV、响度和波形分析。使用独立文件写入器，FL Studio 未连接 |
| **REAPER、Guitar Pro、MuseScore、MusicXML** | `reaper-files`、`guitar-pro`、`gp8`、`musescore`、`musicxml`、`xml-transpose` | 读过测试 RPP 和 MusicXML，也从 Guitar Pro 内存工程读回了音轨。宿主连接需另测 |
| **Ableton Live、Logic Pro、Bitwig、Max/MSP、Cubase、Nuendo** | `ableton-plus`、`logic-pro-files`、`bitwig-grid`、`maxmsp`、`cubase-complete`、`nuendo` | [逐项列出工具发现和实测情况](docs/support.zh-CN.md)，还需在对应 DAW 里验证 |
| **FL Studio 里的 FabFilter、Omnisphere 2、Playbox、Newtone、Toxic Biohazard** | `fl-fabfilter`、`fl-omnisphere`、`fl-playbox`、`fl-newtone`、`fl-toxic` | 已核对 [BetterFL 扩展映射](docs/modules.md)，未实测宿主 |
| **Kontakt、Maschine+、Yamaha SEQTRAK、Roland SE-02、BOSS SY-300** | `kontakt-dev`、`maschine-plus`、`seqtrak`、`se02`、`sy300` | 已核对上游接口，Kontakt 目前只接脚本诊断。硬件待实测 |

[全部 267 个配置](docs/support.zh-CN.md) · [跨模块调用实例](docs/connections.md) · [877 条工具映射](docs/catalog.md) · [上游出处](docs/research/tool-sources.tsv)

## 为什么要为未来的听觉模型做这套工具？

假设你在改一段 Drop，想让 AI 比较三版混音。底鼓有没有被 Bass 盖住？合成器打开滤波器后，人声还站得住吗？最后一个字的延迟尾音有没有撞到下一句？

这三个问题可以标在**同一段完整混音**上。我们预期，随着模型听觉能力提高，它一次能跟住更多声部之间的关系。现在已经能把这些版本和观察点准备好，随时调出某一拍、某几轨复听。模型究竟听准了多少、改完是否更好听，还要靠听评验证。最后留哪版，由制作人决定。

- **固定一款 DAW，按需连接插件。** 面向模型的入口保持在六个工具。需要某个合成器、效果器或曲风知识时，再读取对应模块。
- **一次提交多套联动调整。** 只渲染值得比较的组合。独立任务可以并行，同一 DAW 的操作按顺序执行。
- **先听整段，再按观察点回听。** 可以保留上下文，也可以只听指定的几条分轨。回听复用已经生成的音频。

[批处理设计](docs/batch.md) · [模型上下文与耗时实测](docs/harness.md) · [同类项目调研](docs/research/zh-CN.md)

## 开始使用

安装 [uv](https://docs.astral.sh/uv/) 和 Git 后，可以先查自己常用的插件和 DAW。查询不需要打开宿主。

```sh
git clone https://github.com/skitse/VSTudio-MCPs.git
cd VSTudio-MCPs
uv sync --locked
uv run vstudio support serum
uv run vstudio catalog daw
uv run vstudio config arturia-dx7-v pazo-vital surge
```

按[接入说明](docs/modules.md)配置可信服务后，运行 `uv run vstudio probe --matrix arturia-dx7-v pazo-vital surge`，就能区分已授权、待授权和上游未提供的操作。

运行 `uv run vstudio batch examples/batch-mix.json` 可以用内置效果检查路由。要处理自己的音乐，可以[导入工程片段或 MIDI](docs/arrange.md)、[使用已有分轨](docs/batch.md)，也可以接入 [Ableton Live](docs/ableton.md)、[FL Studio](docs/fl-studio.md)、[Cubase](docs/cubase.md) 或[其他 DAW](docs/daws.md)。

## 目录里哪些已经测过？

- **21 份原生插件配方**在一台 Apple Silicon Mac 上通过双轮渲染，覆盖 [19 个 VST3 和 2 个 AU](docs/compatibility.zh-CN.md)。另有 21 条检查记录了差异不足、静音、超时或加载失败等情况。
- **27 个外部服务配置**完成过本机工具发现，包含两个 Ableton 版本和一个私有助手。[本轮 20 个服务的核对记录](docs/research/provider-probes.json)分别记录了工具发现、实际调用和 WAV 输出。
- **267 个配置**对应 239 个后端标识，246 个配置有工具映射，21 个只提供发现模板。按需启用，也可以在通用宿主里直接加载兼容插件。

下载仓库后打开 [docs/index.html](docs/index.html) 可离线搜索。还可以查看 [36 个曲风 Skill](docs/styles.md)、[614 个候选标识](docs/research/leads.tsv)和 [83 个 Ableton 提案](docs/ableton-prs.md)。

## 128 轨压力测试测了什么？

[测试工程](docs/harness.md#can-a-single-mcp-call-compare-four-mixes-of-a-128-track-song)有 128 条合成测试轨，其中三轨使用真实 VST 处理。选取四小节做四版混音，每版标五个观察点。在一台 Mac 上跑三轮，首次比较耗时的中位数为 **3.15 秒**，回听 20 个观察点为 **0.12 秒**。

计时范围包括渲染、缓存复用和 MCP 传输。测试未包含模型推理，也没有给听觉判断或作品质量打分。运行 `uv run python scripts/benchmark.py` 可用内置效果复现流程。

## 和 AI 一起工作

把仓库里 `.venv/bin/vstudio-mcps` 的绝对路径设为 MCP 启动命令。[客户端配置](README.md#connect-an-ai-music-assistant)

做听觉实验时，建议从 GPT-6.3 Astra 或更新的全模态模型开始。先确认客户端能把音频和图片交给模型。只有文本时，可以自己听本地文件，再把选择告诉 AI。使用个人素材时可设 `inline:false`，把预览留在本地。

| 工具 | 作用 |
|---|---|
| `discover` | 查插件、参数、轨道和单个曲风 Skill |
| `module` | 调用已授权的 DAW 或插件助手 |
| `arrange` | 读取工程片段、建立新版本、局部改写和导出 |
| `batch` | 协调多组插件任务、输出多版混音、回听观察点 |
| `play` | 比较效果链、参考音频和隐藏重复样本 |
| `choose` | 记录听评、揭晓参数、保留选中的音频 |

## 给你常用的插件做个小助手

欢迎[提交插件实测](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)、[接入 DAW 或插件 MCP](https://github.com/skitse/VSTudio-MCPs/issues/new?template=module.yml)、[分享曲风和编曲手法](https://github.com/skitse/VSTudio-MCPs/issues/new?template=study.yml)。中文 Issue 和 PR 都可以。告诉我们插件版本、用的旋钮、适合什么声音，以及听哪里最容易听出变化。

[贡献步骤](CONTRIBUTING.md) · [提供曲风 Skill](CONTRIBUTING.md#add-a-genre-study) · [独立 MCP 模块](docs/modules.md) · [GPL-3.0](LICENSE)
