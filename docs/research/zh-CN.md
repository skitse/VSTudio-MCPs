# AI 编曲、VST 插件 MCP 和 DAW 助手调研

截至 2026 年 12 月 31 日 UTC，计划的 160 次查询完成了 156 次。Codeberg 有 4 次因
robots.txt 限制无法访问。剩下一次只返回文档。这个渠道的项目覆盖不足。

[查支持表](../support.zh-CN.md) · [查现成工具](leads.tsv) · [完整方法与上游链接](README.md) · [贡献模块](../../CONTRIBUTING.md)

## 2027 年 1 月 1 日的模块补充

保留原检索快照，更新了对应配置。对[另选的 102 个仓库](module-review.tsv)逐项核对后，从 71 个仓库增加了 72 个后端标识，其余 31 个各有筛选说明。Native Instruments 的一个仓库里就有 Kontakt 和 Maschine+ 两种接法。又借助已有的 Pazo 后端增加 22 个合成器入口，详见[联动实例和乐器参数](../connections.md)。

本轮在临时隔离环境里启动了 [20 个实际 MCP 服务](provider-probes.json)，合计列出 624 个工具，逐项确认了配置涉及的 115 组后端和工具名。只对其中部分工具执行了读写测试。表中区分了独立文件处理、模拟宿主、工具发现和实际音频渲染。

## 有哪些现成的轮子？

| 我想做什么 | 可以先看什么 | 在 VSTudio 里怎么查 |
|---|---|---|
| 同时控制多个插件实例 | [SnappySnap](https://electricsmudge.com/mcp-guide) 的实例和快照，[PluginBridge](https://github.com/MadeByAdi/pluginbridge/blob/main/Source/Plugin/McpServer.cpp) 的批量参数和音频分析 | `vstudio support snappysnap`、`vstudio config pluginbridge`。先看插件实际占用的端口 |
| 在 FL Studio 里操作常用插件 | [BetterFL 的 Serum 2 扩展](https://github.com/BetterInc/mcp-bridge-serum2)、[FabFilter 扩展](https://github.com/BetterInc/mcp-bridge-fabfilter2) 和 [PostFader](https://github.com/synopsys0/postfader-fl-studio-mcp) | 六个扩展共用 `betterfl` 连接。另可查 `postfader` 的混音和插件参数读取 |
| 对一段 MIDI 换乐器或做音色 | [muser](https://github.com/muser-audio/muser)、[Serum MCP](https://github.com/skitse/serum-mcp)、[Vital MCP](https://github.com/mard4/vital-mcp)、[Pazo](https://github.com/valongo-audio/pazo) | `vstudio support serum` 会分别列出预设助手和 VST3 发声实测 |
| 在 Windows 上处理离线文件 | [Rackwright](https://tavlas.xyz/rackwright)、[Presetwright](https://tavlas.xyz/)、[Groovewright](https://tavlas.xyz/groovewright) | 查 `rackwright`、`pw-serum-1`、`pw-serum-2`、`pw-vital` 等。厂商列为 Windows 付费工具 |
| 让 AI 听音频再改混音 | [Live MCP Ear](https://github.com/buntec/live-mcp/blob/main/docs/listening.md)、[Logician](https://github.com/BanneBanning/logician-mcp)、[Sonic Portal](https://github.com/nate-raubenheimer/sonic-portal/blob/main/docs/reference/mcp-tools.md) | 区分测量值、导出的 WAV 和模型收到的音频。Sonic Portal 在候选表里，未接入 |
| 编曲时保留乐器知识 | [Music Production Toolkit](https://github.com/erodriguez-studio/music-production-mcp)、[prod-skills](https://github.com/tomascabralh/prod-skills) | 可查 `band-drums` 等声部模块，或试听本仓库的[原创曲风示例](../styles.md) |
| 读选区、自动化或侧链 | [Ableton 的 83 个开放 PR](../ableton-prs.md)、[PR 212 和选区扩展](../upstream.md) | `ableton-plus` 与原版分开，覆盖工具发现，宿主内的实际操作还要在 Live 里验证 |

## 批处理还有什么值得做？

已有工具能批量改参数、按顺序执行命令或一次生成多种音色。
例如 [AudioPlugInMCP](https://github.com/Vybecode-LTD/AudioPlugInMCP/blob/main/build-mcpb/server/server.py#L797)
和 [Cubase MCP](https://github.com/XDSK-Phase/cubase-mcp/blob/main/docs/STDIO-CLIENT.md) 都有批处理相关能力。
我们想验证的是一次交给模型几版混音，它能否在同一段里分别判断低频、军鼓和空间尾音，
需要时才补听某个观察点。[听三版混音](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/relay-mixes.mp3)。

把四个插件各试五档，穷举是 625 个组合。模型也可以只提出三套联动修改，听三版，
每版关注三个位置。这样能安排九个判断，但没有听过的组合仍然未知。能否靠少量音频做出好判断，
可以通过盲听重复样本、听觉判断准确率和补听次数验证。[已有的设计取舍和成本实测](../harness.md)。

## 数字怎么算？

| 来源 | 查询 | 原始命中 | 来源内去重后 |
|---|---:|---:|---:|
| 18 组网络渠道，每组 5 种搜法 | 90 次尝试，86 次完成 | 1,006 | 772 个网址 |
| GitHub 公共仓库，按页读取 | 30 | 1,384 | 1,062 个仓库 ID |
| 官方 MCP Registry，跟随分页游标 | 40 | 299 | 296 个服务 ID |

[2,130 条来源记录](inventory.tsv)逐条分为直接相关 758、相邻方向 328、目录 285、
fork 29、无关 713、待确认 16、自己仓库 1。按已识别的仓库、包和产品别名归并直接相关记录，
得到 [614 个候选标识](leads.tsv)，其中 159 个与当前配置有对应关系。这个数量仍可能包含
同一产品的不同实现。候选和配置两份表各自收集，一个配置也可能连接多个插件。

网页部分每次最多取 14 条，按搜索相关性排序。初筛依据是公开元数据和检索摘要。
对 35 个 GitHub 信息不清的项目补查后解决了其中 29 个。另一轮逐项核对当时还没有配置的
35 个 GitHub 插件或宿主候选，为其中 29 个建立了模板。抽查看了 SSO 三个硬件端口、
AudioRouter 权限、AKDAgent 工作流、SV2 Extend 的动态能力，以及 Surge XT 的渲染工具名。
[检索词和返回数](queries.tsv) · [881 条映射及 21 个发现模板的出处](tool-sources.tsv)。

核实过名字不等于现场能用。公开的插件实测逐项记录了版本和失败情况。
要补一项，最有用的是提供宿主、插件版本、可重复的最小操作，以及你具体听到或读回了什么。
