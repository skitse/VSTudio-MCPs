# **VSTudio MCP**s · 和 AI 一起玩插件

[English](README.md) · [试听 13 秒的原创示例](https://raw.githubusercontent.com/skitse/vstudio-mcps/main/docs/echo.mp3) · [分享你的插件玩法](https://github.com/skitse/vstudio-mcps/issues/new?template=plugin.yml)

把同一句旋律交给几条不同的效果链，音量拉齐，随机排好，听完再猜哪段开了什么。
你可以自己听，也可以让支持音频输入的 AI 和你各选一版。

示例里一共有六段，分别从 0、2.25、4.50、6.75、9 和 11.25 秒开始。其中两段完全一样。
[英文首页有答案](README.md)。试着听听哪段的回声接得好，哪段盖住了下一颗音。

## 先玩一次

安装 [uv](https://docs.astral.sh/uv/) 和 Git，然后运行下面几行。第一段旋律和延迟效果都自带。

```sh
git clone https://github.com/skitse/vstudio-mcps.git
cd vstudio-mcps
uv sync --locked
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

设计时优先考虑了 GPT-6.3 Astra 这类能听音频的模型。客户端如果没有传递音频，可以直接播放本地文件，再把选中的字母告诉 AI。
工具会把音频预览交给客户端，使用个人素材时可以设 `inline:false`，只返回本地路径。

## 给你常用的插件做个小助手

欢迎中文 Issue 和 PR。只会调音色也能参与。告诉我们插件版本、用的旋钮、适合什么声音，以及听哪里最容易听出变化。
会写 JSON 的话，照着 [OTT 示例](src/vstudio/cards/ott.json) 写一份，再运行 `uv run vstudio check`。
更复杂的预设编辑器、插件专用知识库和编曲助手可以通过[独立 MCP 模块](docs/modules.md)连接。

[贡献步骤](CONTRIBUTING.md) · [实测记录](docs/compatibility.md) · [试听参数](docs/listening.md) · [GPL-3.0](LICENSE)
