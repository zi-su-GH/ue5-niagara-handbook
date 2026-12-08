# B042 · 保持两点距离_MaintainA Set Distance Between Points

> 路径 `/Niagara/Modules/Constraints/MaintainA_SetDistanceBetweenPoints` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 约束
> 一句话：输入粒子位置与目标位置，把点投影到两点连线上指定距离处；某些情况下需交换两者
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

> **中文译文**：输入粒子位置与目标位置，把点投影到两点连线上指定距离处；某些情况下需交换两者。

> **英文原文**：This module takes in two positions. One is the particles position and another is a target position. The module will project a point in space away from the initial position to a location on a vector between the two points at the set length described by the "Ideal Distance" input. For certain situations you may want to switch the target position and the particle position variables.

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
| Add 菜单分组 | Constraints |
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Constraints/MaintainA_SetDistanceBetweenPoints` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B042** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B041 ScaleColorByVelocity](B041_按速度矢量缩放颜色_ScaleColorByVelocity.md) ｜ 下一篇 [B043 PendulumConstraint](B043_摆锤约束_PendulumConstraint.md)
