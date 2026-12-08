# B070 · 时间轴 Timeline

> 路径 `/Niagara/Modules/Update/Utility/Timeline` · 可用阶段 **② 系统更新（System Update） · ④ 发射器更新 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 通用
> 一句话：创建 float 时间轴，可在 System/Emitter/Particle 各层使用，输出原始时间与 0-1 归一化时间，以及播放/倒放布尔值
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

> **中文译文**：创建 float 时间轴，可在 System/Emitter/Particle 各层使用，输出原始时间与 0-1 归一化时间，以及播放/倒放布尔值。

> **英文原文**：Creates a float timeline which can be used to drive other things in the stack. Works at all levels (System/Emitter/Particle) and outputs both a raw time (Between Timeline Beginning and Timeline End) and a normalized 0-1 time which can be used to drive curves or interpolations. Also outputs booleans for whether the timeline is playing or rewinding.

Optionally rewinds automatically when Play is unchecked, or has a manual rewind behavior if desired.

可以选择在取消勾选 Play 时自动回退，也可以按需使用手动回退。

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
| Add 菜单分组 | Default |
| 可用阶段（引擎位掩码） | ② 系统更新 · ④ 发射器更新 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Utility/Timeline` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B070** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B069 SetupRigidBodyDI](B069_刚体数据接口设置_SetupRigidBodyDI.md) ｜ 下一篇 [B071 ViewMask](../A_详版/A30_视野遮罩_ViewMask.md)
