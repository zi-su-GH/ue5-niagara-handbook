# B224 · 锥内添加速度 Add Velocity In Cone

> 路径 `/Niagara/Modules/Spawn/Velocity/AddVelocityInCone` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** · Add 分组 速度
> 一句话：在锥角范围内给粒子添加随机方向的速度
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。
> **另有 `Add Velocity` 模块（A06）内置 In Cone 模式**；本模块是独立资产，字段更少更直接。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

属于「Velocity（速度）」分组。在锥角范围内给粒子添加随机方向的速度，做喷口散开效果。官方说明见下，具体行为以编辑器内实测为准。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：在锥角范围内给粒子添加随机方向的速度。

> **英文原文**：Adds velocity to particles within a cone.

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

1. 这个模块解决的是我当前的问题，还是「看起来该用」？也可以看 `Add Velocity`（A06）的 In Cone 模式。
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
| Add 菜单分组 | Velocity |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 |
| 资源路径 | `/Niagara/Modules/Spawn/Velocity/AddVelocityInCone` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B224** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A06 AddVelocity](../A_详版/A06_添加速度_AddVelocity.md) ｜ 下一篇 [A07 OffsetPosition](../A_详版/A07_偏移位置_OffsetPosition.md)
