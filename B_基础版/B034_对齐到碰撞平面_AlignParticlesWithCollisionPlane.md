# B034 · 对齐到碰撞平面 Align Particles With Collision Plane

> 路径 `/Niagara/Modules/Collision/AlignParticlesWithCollisionPlane` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 碰撞
> 一句话：随时间把 Sprite 对齐到一个平面，默认使用碰撞模块返回的平面。需把 Sprite 的 Alignment 设为 Custom Alignment、Facing 设为 Custom Facing Vector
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

> **中文译文**：随时间把 Sprite 对齐到一个平面，默认使用碰撞模块返回的平面。需把 Sprite 的 Alignment 设为 Custom Alignment、Facing 设为 Custom Facing Vector。

> **英文原文**：This module aligns a sprite to a plane over time. By default, the plane is defined by the collision module's returned collision plane.

Note:（注意）

"Alignment" in sprite renderers has to be set to to "Custom Alignment", and "Facing Mode" has to be set to "Custom Facing Vector"  for this feature to work properly.

要让此功能正常工作，Sprite 渲染器中的 Alignment（对齐）必须设为 Custom Alignment（自定义对齐），Facing Mode（朝向模式）必须设为 Custom Facing Vector（自定义朝向矢量）。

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
| Add 菜单分组 | Collision |
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Collision/AlignParticlesWithCollisionPlane` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B034** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B033 RecreateCameraProjection](B033_重建相机投影_RecreateCameraProjection.md) ｜ 下一篇 [B035 AnalyticalCollisionQuery](B035_解析碰撞查询_AnalyticalCollisionQuery.md)
