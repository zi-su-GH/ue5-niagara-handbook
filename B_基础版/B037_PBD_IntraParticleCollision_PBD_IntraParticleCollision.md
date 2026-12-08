# B037 · PBD_IntraParticleCollision_PBD Intra Particle Collision

> 路径 `/Niagara/Modules/Collision/PBD_IntraParticleCollision` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 碰撞
> 一句话：基于完整邻域网格计算粒子间碰撞；最多检查 27 个邻格，需开启邻域网格，并要求粒子具备 CollisionRadius、Position、Unyielding、Mass 等属性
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

> **中文译文**：基于完整邻域网格计算粒子间碰撞；最多检查 27 个邻格，需开启邻域网格，并要求粒子具备 CollisionRadius、Position、Unyielding、Mass 等属性。

> **英文原文**：This position based dynamics module  finds and calculates interparticle collisions using a fully populated neighborgrid.

The algorithm checks up to 27 neighboring grid cells to find particle collisions. Larger grid cells will capture more potential collisions but it requires that the max number of neighbors per cell be higher.

该算法最多检查 27 个相邻网格单元来寻找粒子碰撞。网格单元越大，能捕获的潜在碰撞越多，但要求每个单元的最大邻居数也更高。

In addition to requiring neighbor grid this effect also requires that each particle contian several parameters:

除了需要邻域网格外，该效果还要求每个粒子包含若干参数：

Particles.CollisionRadius —— 粒子碰撞半径

Particles.Position —— 粒子位置

Particles.Unyielding —— 不可让步标记：为真时该粒子碰撞中不位移

Particles.Mass —— 粒子质量，决定碰撞时谁被推开更多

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
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Collision/PBD_IntraParticleCollision` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B037** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B036 DebugCollisionEvents](B036_调试碰撞事件_DebugCollisionEvents.md) ｜ 下一篇 [B038 Color](B038_颜色_Color.md)
