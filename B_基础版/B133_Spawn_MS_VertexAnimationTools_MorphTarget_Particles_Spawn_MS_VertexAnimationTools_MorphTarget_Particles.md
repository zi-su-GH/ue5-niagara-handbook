# B133 · Spawn_MS_VertexAnimationTools_MorphTarget_Particles_Spawn_MS_VertexAnimationTools_MorphTarget Particles

> 路径 `/Niagara/Modules/Spawn/Location/Spawn_MS_VertexAnimationTools_MorphTarget_Particles` · 可用阶段 **③ 发射器生成（Emitter Spawn） · ④ 发射器更新** · Add 分组 3dsMax 脚本
> 一句话：为 3dsMax 顶点动画脚本捕获的每个形变目标顶点生成一个粒子，可用更新模块还原形变目标位置。处理网格时要勾选 Capture Absolute Positions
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

> **中文译文**：为 3dsMax 顶点动画脚本捕获的每个形变目标顶点生成一个粒子，可用更新模块还原形变目标位置。处理网格时要勾选 Capture Absolute Positions。

> **英文原文**：This function spawns a particle for each vertex captured by Epic's Vertex Animation Script's Morph Target option.

The newly spawned particles can be recreate the morph target's position via:

新生成的粒子可以通过以下方式重建 Morph Target 的位置：

Update_MS_VertexAnimationTools_MorphTargets.

（即配合 `Update_MS_VertexAnimationTools_MorphTargets` 这个更新模块来重建位置。）

Note: When processing meshes, for use with Niagara, be sure to check the script's "Capture Absolute Positions"checkbox.

注意：处理供 Niagara 使用的 Mesh 时，务必勾选脚本中的 Capture Absolute Positions（捕获绝对位置）复选框。

For more information about creating morph targets with the 3DSMax script go here:

关于用 3DSMax 脚本创建 Morph Target 的更多信息，请访问：

https://docs.unrealengine.com/en-us/Engine/Animation/Tools/VertexAnimationTool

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
| Add 菜单分组 | MAXScripts |
| 可用阶段（引擎位掩码） | ③ 发射器生成 · ④ 发射器更新 |
| 资源路径 | `/Niagara/Modules/Spawn/Location/Spawn_MS_VertexAnimationTools_MorphTarget_Particles` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B133** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B132 WedgeLocation](B132_楔形位置_WedgeLocation.md) ｜ 下一篇 [B134 RegionMask](B134_区域遮罩_RegionMask.md)
