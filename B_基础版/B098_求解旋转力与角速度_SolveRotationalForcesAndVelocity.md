# B098 · 求解旋转力与角速度 Solve Rotational Forces And Velocity

> 路径 `/Niagara/Modules/Solvers/SolveRotationalForcesAndVelocity` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：把旋转速度与旋转力转换为新的 Mesh 朝向；基于物理、开销高，需旋转求解器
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

> **中文译文**：把旋转速度与旋转力转换为新的 Mesh 朝向；基于物理、开销高，需旋转求解器。

> **英文原文**：Converts the Rotational Velocity and Force vectors (From MeshRotationForce module)  into a new mesh orientation.

NOTE: This is a physically based rotation force which takes mass/drag/inertia into account. This  is significantly more expensive than the direct set Orientation model (Initial Mesh Orientation and Update Mesh Orientation). It allows for particles of differing mass to respond differently to rotational forces.

注意：这是一种基于物理的旋转力，会考虑质量/阻力/惯量。它的开销明显高于直接设置的朝向模型（Initial Mesh Orientation 和 Update Mesh Orientation）。它能让质量不同的粒子对旋转力产生不同响应。

If the forces have been converted to a new Orientation (Write to Intrinsic Properties is checked in the advanced tab which means the force was applied to Particles.MeshOrientation), then zero out Transient.PhysicsRotationalForce and Transient.PhysicsRotationalDrag.

如果这些力已经被转换成新的朝向（高级选项卡中勾选了 Write to Intrinsic Properties，表示力已应用到 Particles.MeshOrientation），就把 Transient.PhysicsRotationalForce 和 Transient.PhysicsRotationalDrag 清零。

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
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Solvers/SolveRotationalForcesAndVelocity` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B098** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B097 PointForce](B097_点力_PointForce.md) ｜ 下一篇 [B099 SpringForce](B099_弹簧力_SpringForce.md)
