# B095 · 点吸引力 Point Attraction Force

> 路径 `/Niagara/Modules/Update/Forces/PointAttractionForce` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：累加朝吸引点的拉力到 Transient.PhysicsForce
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把粒子往一个点拉，做吸附、汇聚、被法球吞掉。它只给拉力，不给阻尼——不配 `Drag` 粒子会在吸引点两侧来回穿。

> **什么时候用**：属于「Forces」组，可用阶段 ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)。遇到与「Forces」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：累加朝吸引点的拉力到 Transient.PhysicsForce。

> **英文原文**：Accumulates a pull towards AttractorPosition into Transient.PhysicsForce

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 常用配法

<details>
<summary>展开：常用配法</summary>

> 吸附/汇聚：弱吸引 + Drag 0.5 避免冲刺；要「吸进去消失」配 `Kill Particles`。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 吸过点在两侧来回穿 → 缺阻尼。
- 半径填 0 是「不限距离」，不是「不吸」。
- 吸得太快像瞬移，降一个数量级再说。

</details>

### 4.3 自检 3 问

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

### 5.1 补充说明

<details>
<summary>展开：补充说明</summary>

> 面板可调项 **7** 个（已剔除内部变量）。

</details>

### 5.2 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.AttractorPosition | 吸引点位置 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 吸向哪个坐标 |
| Module.Use Falloff | 启用衰减 | Bool | 勾选 / 不勾选 | 力是否随距离衰减 |
| Module.Kill Radius | 杀死半径 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 球形杀死范围的半径 |
| Module.Kill Within Radius | 半径内杀死 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 开启 = 半径内删除；关闭 = 半径内保留 |
| Module.Falloff Exponent | 衰减指数 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 离中心越远力衰减越快，越大越集中 |
| Module.Attraction Radius | 吸引半径 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 多远处开始吸；0 表示不限距离 |
| Module.AttractionStrength | 吸引强度 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 拉力大小，越大吸得越快 |

</details>

### 5.3 元数据

<details>
<summary>展开：元数据</summary>

| 项 | 值 |
|---|---|
| Add 菜单分组 | Forces |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Forces/PointAttractionForce` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B095** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B094 MeshRotationForce](B094_网格旋转力_MeshRotationForce%28V2%29.md) ｜ 下一篇 [B096 PointAttractionForce](B096_点吸引力_PointAttractionForce%28V2%29.md)
