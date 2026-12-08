# B160 · 初始化网格复制Sprite_Initialize Mesh Reproduction Sprite

> 路径 `/Niagara/Modules/Spawn/MeshInterface/Initialize_MeshReproductionSprite` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** · Add 分组 网格
> 一句话：在骨骼网格上随机取点，并计算理想粒子大小、UV 缩放、Sprite 对齐等；材质里用 Niagara_MeshReproductionSpriteUVs 采样 UV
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

> **中文译文**：在骨骼网格上随机取点，并计算理想粒子大小、UV 缩放、Sprite 对齐等；材质里用 Niagara_MeshReproductionSpriteUVs 采样 UV。

> **英文原文**：This module first chooses a random location on a skeletal mesh. Then, using the chosen triangle, calculates an ideal particle size, uv scale, sprite alignment, etc.

To properly align a particle to a mesh surface one should set the sprite's render alignment setting to custom alignment, the facing mode should be custom facing, the custom facing vector mask should be set to 1,1,1.

要让粒子正确对齐到 Mesh 表面，应将 Sprite 的渲染对齐方式设为 custom alignment（自定义对齐），朝向模式设为 custom facing（自定义朝向），并将自定义朝向矢量掩码设为 1,1,1。

If the mesh is does not animate one can use the "Module.Overwrite Intrinsic Variables" boolean to set all of the particle systems intrinsic parameters (position, velocity etc.). If the mode is going to update, one should not check that checkbox and one should add the "update mesh repropduction sprite" module to the particle update stack instead.

如果 Mesh 没有动画，可以用 Module.Overwrite Intrinsic Variables 布尔值直接设置粒子系统的全部内在参数（位置、速度等）。如果模式是更新，就不要勾选该复选框，而应把 Update Mesh Reproduction Sprite 模块添加到⑥ 粒子更新栈中。

Lastly, within your material, use "Niagara_MeshReproductionSpriteUVs" to sample the mesh's uvs.

最后，在材质中使用 Niagara_MeshReproductionSpriteUVs 来采样 Mesh 的 UV。

Note: These modules assume that the skeletal meshes uvs are square and not compressed on one axis.

注意：这些模块假定 Skeletal Mesh 的 UV 是正方形的，没有在某一轴上被压缩。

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
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 |
| 资源路径 | `/Niagara/Modules/Spawn/MeshInterface/Initialize_MeshReproductionSprite` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B160** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B159 InitializeTraverseSkeletalMesh](B159_初始化骨骼网格遍历_InitializeTraverseSkeletalMesh.md) ｜ 下一篇 [B161 PrepareTraverseSkeletalMesh](B161_准备骨骼网格遍历_PrepareTraverseSkeletalMesh.md)
