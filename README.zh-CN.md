# **VSTudio MCP**s · 和 AI 一起玩插件

[English](README.md) · [试听 13 秒的原创示例](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/echo.mp3) · [分享你的插件玩法](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)

继续用你熟悉的 DAW，让 AI 通过一个入口调用不同作者的 VST 助手和 MCP。可以同时调整多条轨道，先听完整混音，再回听同一段里的底鼓、Bass 和混响尾音。插件和工具按需连接。

[中文支持表](docs/support.zh-CN.md) · [36 个曲风试听](docs/styles.md) · [完整计划](docs/ROADMAP.zh-CN.md) · [模块目录](docs/catalog.md) · [同类项目调研](docs/research/zh-CN.md)

**[听一首完整的《Relay Bloom》](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/relay-bloom.mp3)**。这首原创示例长约 3 分 21 秒，144 小节，28 条音轨和两条立体声效果返回。可以直接拿走 [MIDI](docs/relay-bloom.mid)、[DAWproject](docs/relay-bloom.dawproject) 或[完整编曲方案](examples/relay-bloom.json)。

![第 25 到 28 小节的音符和混音波形](docs/relay-bloom.png)

试着跟 AI 说：「副歌多来 8 小节，把第 9 小节的 Bass 改掉。鼓和主旋律保留，给我听第 9 到 12 小节。」一次编曲调用会返回段落、音符与波形图，以及对应的立体声片段。可以接着修改同一首歌，也可以带着多轨 MIDI、DAWproject 音符工程和分轨 WAV 回到 DAW。

## 哪些 DAW 和插件有现成的接法？

| 想查什么 | 去哪里看 |
|---|---|
| 我常用的插件能出声吗 | [实测版本和限制](docs/compatibility.zh-CN.md)。7 个 VST3 和 1 个 AU 的指定设置跑出了可区分的声音，另 5 项遇到问题 |
| 我要继续用原来的 DAW | [Ableton Live](docs/ableton.md)、[FL Studio](docs/fl-studio.md)、[Cubase](docs/cubase.md)、[其他工作站](docs/daws.md) |
| 还有哪些插件助手 | [173 个可选配置](docs/support.zh-CN.md)对应 167 个后端标识。其中 152 个有[工具映射](docs/catalog.md)，21 个只提供发现模板 |
| 到底调用过哪些服务 | [本机检查](docs/modules.md)覆盖 7 个外部 MCP 进程，包含两个 Ableton 版本和一个私有助手。分别记录能列工具、能读数据和收到了音频的情况 |
| 我能补哪个模块 | 查 [614 个候选标识](docs/research/leads.tsv)、[479 条工具名依据](docs/research/tool-sources.tsv)和 [83 个未合并的 Ableton PR](docs/ableton-prs.md) |

下载仓库后直接在浏览器打开 [docs/index.html](docs/index.html)，就能搜索、筛选、复制配置命令和离线试听 38 个音频文件。GitHub 网页里可直接看[中文支持表](docs/support.zh-CN.md)。

用 `uv run vstudio support serum` 就能同时看到 Serum 2 的发声实测和几条独立接入路径。配置需自行启用，安装在电脑上的 VST3 也可以直接走通用宿主。

## 从不同曲风各借一部分

「拿 UK Garage 的鼓，第二段换 Drum and Bass 的低音，过门切成 Hyperflip。只改音符，保留我的音色。」
从[曲风库](docs/styles.md)里单独挑声部、选段落、挪到已有轨道。也可以写自己的曲风 Skill。

```sh
uv run vstudio styles --query UKG
uv run vstudio arrange --plan examples/relay-bloom.json
```

这条命令只渲染第 25 到 28 小节，同时导出全曲乐谱。[听三版混音](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/relay-mixes.mp3) · [编曲方法](docs/layers.md) · [听 8 小节短示例](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/sketch.mp3)

## 一次改几条轨，听同一段里的几个细节

运行 `uv run vstudio batch examples/batch-mix.json`。三个版本共用一段旋律。先听回声与节奏的关系，
再单独回听指定的分轨和时间窗口。回听直接读取已经生成的音频，不必重新运行插件。

[多轨批处理](docs/batch.md) · [模型上下文与速度实测](docs/harness.md)

[128 轨压力测试](docs/harness.md#can-a-single-mcp-call-compare-four-mixes-of-a-128-track-song)用三款真实 VST 处理其中三轨，一次比较四版混音，各有五个观察点。在一台 Mac 上跑三轮，首次比较的中位耗时为 3.15 秒，回听 20 个观察点为 0.12 秒。可以用内置效果复现流程，运行 `uv run python scripts/benchmark.py` 即可。

## 哪些 VST 插件已经实测？

| 插件 | 可以怎么玩 |
|---|---|
| Xfer Serum 2、YMCK Magical 8bit Plug 2 | 同一段 MIDI 比较齐奏和起音 |
| Xfer OTT（VST3、AU） | 试听几档鼓组压缩深度 |
| iZotope Neutron 4 Equalizer、Exciter、Gate、Transient Shaper | 分别试均衡、激励、门限和瞬态处理 |

[完整版本、命令和限制](docs/compatibility.zh-CN.md)也列出了 Kickstart 2、Neutron 4 Compressor、
Ozone 11 和 Nectar 4 测试时遇到的问题。

## 猜猜哪两段相同

把同一句旋律交给几条不同的效果链，音量拉齐，随机排好，听完再猜哪段开了什么。
你可以自己听，也可以让支持音频输入的 AI 和你各选一版。

示例里一共有六段，分别从 0、2.25、4.50、6.75、9 和 11.25 秒开始。其中两段完全一样。
[英文首页有答案](README.md)。试着听听哪段的回声接得好，哪段盖住了下一颗音。

## 先玩一次

安装 [uv](https://docs.astral.sh/uv/) 和 Git，然后运行下面几行。第一段旋律和延迟效果都自带。

```sh
git clone https://github.com/skitse/VSTudio-MCPs.git
cd VSTudio-MCPs
uv sync --locked
uv run vstudio arrange
uv run vstudio play echo
```

打开输出的 WAV，记下喜欢的字母。用 `uv run vstudio choose 运行编号 B` 揭晓参数，换成你选的字母即可。
喜欢某一段就把它当下一次的素材。保留的独立音轨按原增益保存，第一次回放请开小音量。

## 和 AI 一起玩

把仓库里 `.venv/bin/vstudio-mcps` 的绝对路径设为 MCP 启动命令。[配置示例](README.md#connect-an-ai-music-assistant)

试试下面几句。

- 「给这段旋律试几种回声，放在伴奏里听。我先挑，不要提前说参数。」
- 「用 OTT 给鼓做三种压缩，再加原版。听听底鼓和踩镲之间的空隙。」
- 「把刚才的 B 留下来，加短混响和长混响，再比较一次。」
- 「检查一下同样的设置再跑一次，声音会不会变。」

建议使用 GPT-6.3 Astra 或更高版本，并确认客户端能向模型传递音频和图片。客户端如果没有传递音频，可以直接播放本地文件，再把选中的字母告诉 AI。
工具会把音频预览交给客户端，使用个人素材时可以设 `inline:false`，只返回本地路径。

## 给你常用的插件做个小助手

欢迎[提交 DAW 或插件 MCP](https://github.com/skitse/VSTudio-MCPs/issues/new?template=module.yml)、[分享曲风和编曲玩法](https://github.com/skitse/VSTudio-MCPs/issues/new?template=study.yml)，中文 Issue 和 PR 都可以。只会调音色也能参与。告诉我们插件版本、用的旋钮、适合什么声音，以及听哪里最容易听出变化。
会写 JSON 的话，照着 [OTT 示例](src/vstudio/cards/ott.json) 写一份，再运行 `uv run vstudio check`。
更复杂的预设编辑器、插件专用知识库和编曲助手可以通过[独立 MCP 模块](docs/modules.md)连接。

[贡献步骤](CONTRIBUTING.md) · [提供曲风 Skill](CONTRIBUTING.md#add-a-genre-study) · [实测记录](docs/compatibility.zh-CN.md) · [试听参数](docs/listening.md) · [GPL-3.0](LICENSE)
