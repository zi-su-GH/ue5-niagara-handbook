# B171 · 飞行朝向_Flight Orientation

> 路径 `/Niagara/Modules/Math/Flight_Orientation` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 朝向
> 一句话：用速度对齐、转弯倾斜的朝向替换当前 MeshOrientation，防止长时间倒挂；适合飞行或地面移动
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

> **中文译文**：用速度对齐、转弯倾斜的朝向替换当前 MeshOrientation，防止长时间倒挂；适合飞行或地面移动。

> **英文原文**：This module will replace the current MeshOrientation quaternion with one that is velocity aligned, banks on turns, and prevents the particle from remaining upside down for long periods of time. Additional functions smooth out the particles motion.

This can be used to simulate flight or ground traversal.

这可以用来模拟飞行或地面移动。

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
| Add 菜单分组 | Orientation |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Math/Flight_Orientation` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B171** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B170 AlignSpriteToMeshOrientation](B170_对齐Sprite到网格朝向_AlignSpriteToMeshOrientation.md) ｜ 下一篇 [B172 InitialMeshRotation](B172_初始网格旋转_InitialMeshRotation.md)
