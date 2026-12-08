# B094 · 网格旋转力 Mesh Rotation Force (V2)

> 路径 `/Niagara/Modules/Update/Orientation/V2/MeshRotationForce` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：同上，基于物理（考虑质量/阻力/惯量），需要额外的 Solve Rotational Forces and Velocity，开销明显高于直接设朝向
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

> **中文译文**：同上，基于物理（考虑质量/阻力/惯量），需要额外的 Solve Rotational Forces and Velocity，开销明显高于直接设朝向。

> **英文原文**：Adds a rotational force as described by the newtons applied on the yaw, pitch and roll axes, and accumulates that value to Transient.PhysicsRotationalForce.

NOTE: This is a physically based rotation force which takes mass/drag/inertia into account. This requires an additional Rotational Solver (Solve Rotational Forces and Velocity) and is significantly more expensive than the direct set Orientation model (Initial Mesh Orientation and Update Mesh Orientation). It allows for particles of differing mass to respond differently to rotational forces.

注意：这是一种基于物理的旋转力，会考虑质量/阻力/惯量。它需要额外的旋转求解器（Solve Rotational Forces and Velocity），开销明显高于直接设置的朝向模型（Initial Mesh Orientation 和 Update Mesh Orientation）。它能让质量不同的粒子对旋转力产生不同响应。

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
| Add 菜单分组 | Forces |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Orientation/V2/MeshRotationForce` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B094** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B093 MeshRotationForce](B093_网格旋转力_MeshRotationForce.md) ｜ 下一篇 [B095 PointAttractionForce](B095_点吸引力_PointAttractionForce.md)
