# B023 · 常驻音频 Play Persistent Audio

> 路径 `/Niagara/Modules/Audio/PlayPersistentAudio` · 可用阶段 **③ 发射器生成（Emitter Spawn） · ① 系统生成 · ② 系统更新 · ④ 发射器更新 · ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 音效
> 一句话：生成常驻音效并返回句柄供跨帧控制；每个 Emitter 只能使用一个
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> 自动生成条目，用途待补。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：生成常驻音效并返回句柄供跨帧控制；每个 Emitter 只能使用一个。

> **英文原文**：Spawns an audio effect at a location and returns a handle to control the effect over multiple frames. The sounds stops when the "Play Audio" condition is false or when the emitter is reset.

This module can only be used once per emitter, if two persistent sounds should be played at the same time, a custom scratch pad module must be used.

每个发射器只能使用一次该模块；如果要同时播放两个常驻声音，必须使用自定义的 Scratch Pad 模块。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

> 自动生成条目，调参待补。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个模块解决的是我当前的问题，还是「看起来该用」？
2. 它放对阶段了吗？（放错阶段引擎会拒绝，见 0A 全阶段总览）
3. 加完前后截帧对比，效果真的变了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 元数据

<details>
<summary>展开：元数据</summary>

| 项 | 值 |
|---|---|
| Add 菜单分组 | Audio |
| 可用阶段（引擎位掩码） | ③ 发射器生成 · ① 系统生成 · ② 系统更新 · ④ 发射器更新 · ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Audio/PlayPersistentAudio` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B023** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B022 PlayLoopingAudio](B022_循环音频_PlayLoopingAudio.md) ｜ 下一篇 [B024 SetInitialAudioParameter](B024_设置初始音频参数_SetInitialAudioParameter.md)
