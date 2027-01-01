# Session awareness in VSTudio MCPs

[中文](#工程感知) · [Ableton setup](upstream.md) · [Local configuration](../examples/ableton-plus.toml)

Use the existing `discover` tool. Reads happen on request. The assistant can ask
what changed without sending a full session, a screenshot or a list of notes to the model.

## DAW focus

Select `ableton-plus` and allow the reads you need. `get_view` supplies selection,
`get_transport` supplies playback and loop positions in beats. These are sequential
observations and the playhead can move between them. The [optional staged
extension](upstream.md) adds a session identifier, document view, selected note
summary, selected parameter and track solo/mute where available. Use the current
extension for deltas. Older bridges and transport-only setups return snapshots.

1. Call `discover` with `{"awareness":true}`.
2. Keep the snapshot. Pass the returned cursor in the next call, for example
   `{"awareness":true,"since":"b3222e241daa3f3f"}`.
3. Replace each field in `changed`, remove fields in `no_longer_observed` and
   save the new cursor. On `reset`, replace the entire snapshot.

Only the latest 64 compact observations are held in process memory. An expired cursor,
a server restart or a different bridge session triggers a fresh snapshot. A selection
fingerprint catches note edits even when the count stays constant. It cannot distinguish
editing notes from selecting different notes. Neither the fingerprint nor shortened
names are write targets. Read target IDs again before editing.

A simulated session using the pinned Live Remote Script returned 210 tokens for
the initial observation, 65 after a solo and cutoff change, and 23 for an unchanged
read. These are individual JSON payloads measured with o200k_base, excluding tool
definitions and protocol overhead. IDs and names affect the count. Running Live
has not been verified.

## Arrangement revisions

Pass `{"awareness":true,"revision":"<revision ID>"}` to compare a saved VSTudio
arrangement with its parent without contacting a DAW. A root revision gives a baseline.
The report lists project fields, changed tracks, groups and returns, six rows per
page. Use `start` to page. Preview bars describe the saved render, not the playhead.

## 工程感知

- 在 `discover` 传入 `{"awareness":true}` 获取当前快照，再用 `since` 传回上次的游标。收到 `reset` 时用新快照覆盖旧记录。
- 首个宿主适配器为可选的 `ableton-plus`。允许 `get_view` 可读选中对象，允许 `get_transport` 可读播放位置和循环区间。增量对比需要新版[只读扩展](upstream.md)。目前用上游脚本和模拟工程验证，尚未在运行中的 Live 验收。
- 传入 `revision` 可离线比较 VSTudio 保存的父子版本，按轨道、组和返回轨列出变化字段。每页六行，用 `start` 翻页。
- 两次读取之间改了又改回的内容可能看不到。快照只记录观察到的变化，无法判断操作者、用户视线或创作意图。当前没有后台监听。
