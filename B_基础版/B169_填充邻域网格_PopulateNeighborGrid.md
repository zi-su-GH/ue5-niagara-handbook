# B169 · 填充邻域网格 Populate Neighbor Grid

> 路径 `/Niagara/Modules/Collision/PopulateNeighborGrid` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 邻域网格
> 一句话：把粒子打包进邻域网格：位置映射到 3D 网格的 0-1 空间，记录所在体素的粒子 ID。需开启模拟阶段并建立 Emitter 级邻域网格变量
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

> **中文译文**：把粒子打包进邻域网格：位置映射到 3D 网格的 0-1 空间，记录所在体素的粒子 ID。需开启模拟阶段并建立 Emitter 级邻域网格变量。

> **英文原文**：This module will pack the particles into a Neighbor Grid using the simulation to unit transform.

Simply put, particles positions will be transformed into a 3D grid's 0-1 space. If a particle falls into one of those grid's voxels, it's id will be stored. Other modules can then query the grid to effeciently find all of the nearest particle neighbors.

简单说，粒子位置会被变换到 3D 网格的 0-1 空间。如果某粒子落入网格的某个体素，它的 ID 就会被存储起来。其他模块随后可以查询该网格，高效地找出所有最近的相邻粒子。

Use:（使用步骤）

Enable simulation stages.

启用模拟阶段。

Create an Emitter level Neighborgrid variable.

创建一个 Emitter 级 Neighbor Grid 变量。

Create a new particle iteration simulation stage.

新建一个粒子迭代模拟阶段。

Add this module to the new stack and reference the previously created Neighbor Grid variable.

把该模块加到新栈中，并引用之前创建的邻域网格变量。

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
| Add 菜单分组 | Neighbor Grid |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Collision/PopulateNeighborGrid` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B169** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B168 InitializeNeighborGrid](B168_初始化邻域网格_InitializeNeighborGrid.md) ｜ 下一篇 [B170 AlignSpriteToMeshOrientation](B170_对齐Sprite到网格朝向_AlignSpriteToMeshOrientation.md)
