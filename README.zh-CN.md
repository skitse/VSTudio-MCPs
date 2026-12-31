# **VSTudio MCP**s · 和 AI 一起玩插件

[English](README.md) · [试听 13 秒的原创示例](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/echo.mp3) · [分享你的插件玩法](https://github.com/skitse/VSTudio-MCPs/issues/new?template=plugin.yml)

继续用你熟悉的 DAW，让 AI 通过一个入口调用不同作者的 VST 助手和 MCP。可以同时调整多条轨道，先听完整混音，再回听同一段里的底鼓、Bass 和混响尾音。插件和工具按需连接。

[听 8 小节原创草稿](https://raw.githubusercontent.com/skitse/VSTudio-MCPs/main/docs/sketch.mp3) · [完整计划](docs/ROADMAP.zh-CN.md) · [VST 插件清单](docs/compatibility.zh-CN.md) · [76 个集成配置](docs/catalog.md) · [跨 DAW 工作流](docs/daws.md)

![黄色方框标出本次试听的前四小节](docs/timeline.png)

试着跟 AI 说：「副歌多来 8 小节，把第 9 小节的 Bass 改掉。鼓和主旋律保留，给我听第 9 到 12 小节。」一次编曲调用会返回段落、音符与波形图，以及对应的立体声片段。可以接着修改同一首歌，也可以带着多轨 MIDI、DAWproject 音符工程和分轨 WAV 回到 DAW。

[接入 Ableton Live](docs/ableton.md) · [接入 FL Studio](docs/fl-studio.md) · [接入 Cubase](docs/cubase.md)。目录里的配置按需启用。完成过本机工具发现的外部服务有 5 个，其他模块需要在对应环境中验证。

## 一次改几条轨，听同一段里的几个细节

运行 `uv run vstudio batch examples/batch-mix.json`。三个版本共用一段旋律。先听回声与节奏的关系，
再单独回听指定的分轨和时间窗口。回听直接读取已经生成的音频，不必重新运行插件。

[多轨批处理](docs/batch.md) · [模型上下文与速度实测](docs/harness.md)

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

可以直接说：

- 「给这段旋律试几种回声，放在伴奏里听。我先挑，不要提前说参数。」
- 「用 OTT 给鼓做三种压缩，再加原版。听听底鼓和踩镲之间的空隙。」
- 「把刚才的 B 留下来，加短混响和长混响，再比较一次。」
- 「检查一下同样的设置再跑一次，声音会不会变。」

建议使用 GPT-6.3 Astra 或更高版本，并确认客户端能向模型传递音频和图片。客户端如果没有传递音频，可以直接播放本地文件，再把选中的字母告诉 AI。
工具会把音频预览交给客户端，使用个人素材时可以设 `inline:false`，只返回本地路径。

## 给你常用的插件做个小助手

欢迎中文 Issue 和 PR。只会调音色也能参与。告诉我们插件版本、用的旋钮、适合什么声音，以及听哪里最容易听出变化。
会写 JSON 的话，照着 [OTT 示例](src/vstudio/cards/ott.json) 写一份，再运行 `uv run vstudio check`。
更复杂的预设编辑器、插件专用知识库和编曲助手可以通过[独立 MCP 模块](docs/modules.md)连接。

[贡献步骤](CONTRIBUTING.md) · [实测记录](docs/compatibility.zh-CN.md) · [试听参数](docs/listening.md) · [GPL-3.0](LICENSE)
