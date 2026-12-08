# B158 · 应用遍历更新 Apply Traverse Skeletal Mesh Update

> 路径 `/Niagara/Modules/Mesh/ApplyTraverseSkeletalMeshUpdate` · 可用阶段 **⑥ 粒子更新(模拟阶段)** · Add 分组 网格
> 一句话：用 Traverse Skeletal Mesh 的结果设置固有变量。流程：Spawn 末尾初始化 → Update 末尾准备 → 独立模拟阶段遍历 → 第二个模拟阶段应用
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

> **中文译文**：用 Traverse Skeletal Mesh 的结果设置固有变量。流程：Spawn 末尾初始化 → Update 末尾准备 → 独立模拟阶段遍历 → 第二个模拟阶段应用。

> **英文原文**：Set intrinisic variables based off of values calculated by the Traverse Skeletal Mesh Module.

The necessary steps to complete the effect are:

完成该效果所需的步骤如下：

- Place Initialize Traverse Skeletal Mesh at the end of Particle Spawn.

- Prepare Traverse Skeletal Mesh at the end of Particle update.

- Traverse Skeletal Mesh in a simulation stage of it's own after particle update. Increase the simulation stage iteration count as needed.

- Apply Traverse Skeletal Mesh Update in a second simulation stage after the stage contiaining Traverse Skeletal Mesh.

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
| Add 菜单分组 | Mesh |
| 可用阶段（引擎位掩码） | ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Mesh/ApplyTraverseSkeletalMeshUpdate` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B158** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B157 TemporalLerp_Vector](B157_时间插值矢量_TemporalLerp_Vector.md) ｜ 下一篇 [B159 InitializeTraverseSkeletalMesh](B159_初始化骨骼网格遍历_InitializeTraverseSkeletalMesh.md)
