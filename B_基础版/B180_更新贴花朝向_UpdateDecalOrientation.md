# B180 · 更新贴花朝向 Update Decal Orientation

> 路径 `/Niagara/Modules/Update/Decal/UpdateDecalOrientation` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 朝向
> 一句话：随时间旋转 MeshOrientation。朝向模块为直接设定；旋转力/速度模块基于物理且需要额外求解器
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

> **中文译文**：随时间旋转 MeshOrientation。朝向模块为直接设定；旋转力/速度模块基于物理且需要额外求解器。

> **英文原文**：Rotate the Mesh Orientation parameter over time.

NOTE: The Orientation modules use a "direct set" orientation paradigm whereby the input values directly set the orientation of the mesh.

注意：Orientation 模块采用“直接设置”的朝向范式，即用输入值直接设定 Mesh 的朝向。

This differs from the Rotational Force/Velocity modules which establish a more physically based approach to rotations which account for Mass/Rotational Inertia/Rotational Drag. The rotational force paradigm requires an additional solver which makes them much more costly, but more responsive to real world stimulus.

这与 Rotational Force/Velocity 模块不同，后者采用更基于物理的旋转方式，会考虑质量/转动惯量/旋转阻力。旋转力范式需要额外的求解器，因此开销大得多，但对真实世界的刺激响应更灵敏。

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
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Decal/UpdateDecalOrientation` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B180** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B179 SpriteRotationRate](B179_SpriteRotationRate_SpriteRotationRate.md) ｜ 下一篇 [B181 AddRotationalVelocity](B181_添加角速度_AddRotationalVelocity.md)
