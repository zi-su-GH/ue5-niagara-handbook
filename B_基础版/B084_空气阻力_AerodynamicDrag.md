# B084 · 空气阻力 Aerodynamic Drag

> 路径 `/Niagara/Modules/Update/Forces/AerodynamicDrag` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：施加非物理的空气阻力，适合纸片、树叶等薄物体；MeshOrientation 会影响阻力、升力方向与旋转。需开启旋转求解器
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

> **中文译文**：施加非物理的空气阻力，适合纸片、树叶等薄物体；MeshOrientation 会影响阻力、升力方向与旋转。需开启旋转求解器。

> **英文原文**：Applies a non-physical aerodynamic drag that can be useful for thin objects like paper or leaves where the Particle.MeshOrientation affects the drag, lift-direction and rotation of the particle.

Accumulates into AdvectionVelocity, PhysicsDrag and Transient.PhysicsRotationalDrag which are applied in Solve Forces and Velocity and Solve Rotational Forces And Velocity, respectively.

累积到 AdvectionVelocity、PhysicsDrag 和 Transient.PhysicsRotationalDrag 中，它们分别由 Solve Forces and Velocity 和 Solve Rotational Forces And Velocity 应用。

This mode enables Rotational Solver inside the Solve Forces and Velocity module.

该模式会在 Solve Forces and Velocity 模块内部启用旋转求解器。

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
| 资源路径 | `/Niagara/Modules/Update/Forces/AerodynamicDrag` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B084** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B083 ExportParticleDataToBlueprint](B083_导出粒子数据到蓝图_ExportParticleDataToBlueprint.md) ｜ 下一篇 [B085 AvoidCone](B085_避开锥_AvoidCone.md)
