# B221 · Update_MS_VertexAnimationTools_MorphTargets_Update_MS_VertexAnimationTools Morph Targets

> 路径 `/Niagara/Modules/Update/Position/Update_MS_VertexAnimationTools_MorphTargets` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 工具
> 一句话：读取形变目标纹理数据，按粒子索引输出位置与法线；材质里需关闭切线空间法线。可直接设粒子位置，此时不要再用其他求解器；用 Calculate Accurate Velocity 生成平滑速度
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

> **中文译文**：读取形变目标纹理数据，按粒子索引输出位置与法线；材质里需关闭切线空间法线。可直接设粒子位置，此时不要再用其他求解器；用 Calculate Accurate Velocity 生成平滑速度。

> **英文原文**：This module reads morph target texture data and outputs positions and normal vectors for a given pixel per particle index. Pipe the module's world space normal  output into the asset's material, with tangent space normals disabled within the material, to reproduce the mesh's surface.

For more information regarding the 3DSMax script used to generate morph target textures visit:

关于用于生成 Morph Target 贴图的 3DSMax 脚本，更多信息请访问：

https://docs.unrealengine.com/en-us/Engine/Animation/Tools/VertexAnimationTool

Tip: This module can set particle position directly. In that case one would not want to use another solver.

提示：该模块可以直接设置粒子位置。这种情况下就不需要再使用其他求解器。

Use the "Calculate Accurate Velocity" module to generate smooth velocity vectors which can be fed into your render modules velocity field.

使用 Calculate Accurate Velocity 模块生成平滑的速度矢量，再把它提供给渲染模块的速度场。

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
| Add 菜单分组 | Utility |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Position/Update_MS_VertexAnimationTools_MorphTargets` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B221** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B220 TimeBasedStateMachine](../A_详版/A29_基于时间的状态机_TimeBasedStateMachine.md) ｜ 下一篇 [B222 VectorNoiseValue](B222_噪声值_VectorNoiseValue.md)
