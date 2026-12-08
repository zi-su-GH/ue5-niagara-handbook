# B079 · 生成位置事件 Generate Location Event

> 路径 `/Niagara/Modules/Events/GenerateLocationEvent` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)** · Add 分组 事件
> 一句话：生成位置事件，携带位置、速度、加速度、粒子 ID、颜色、年龄、累计距离与随机数。通常放在 Solve 之后；展开高级属性可覆盖默认载荷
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

> **中文译文**：生成位置事件，携带位置、速度、加速度、粒子 ID、颜色、年龄、累计距离与随机数。通常放在 Solve 之后；展开高级属性可覆盖默认载荷。

> **英文原文**：Generate an event which contains the position of the particle generating the event. The event payload also contain the particle velocity and acceleration, a Particle ID which can be used to generate a Ribbon ID per particle, The Particle Color, The age of the sending particle, its total distance traveled, as well as a random number which can be generically useful.

Any of this data can be overridden by expanding the advanced properties on the module and overriding the default data.

展开模块的高级属性并覆盖默认数据，即可重写其中的任意数据。

This event Generator module is typically placed after the "Solve Forces and Velocity" module, in order for the event payload to contain the position and velocity of the particle at the very end of the frame. If placed before the solver, you are sending the event before the final positon and velocity of the particle are derived by the solver, and missing out on a frame accurate  accumulated distance traveled for that particle.

这个事件生成器模块通常放在 Solve Forces and Velocity（求解力与速度）之后，这样事件负载才能包含粒子在帧末的最终位置和速度。如果放在求解器之前，发送事件时求解器还没有算出粒子的最终位置和速度，并且会丢失该粒子按帧精确计算的累计移动距离。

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
| Add 菜单分组 | Events |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Events/GenerateLocationEvent` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B079** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B078 GenerateDeathEvent](B078_生成死亡事件_GenerateDeathEvent.md) ｜ 下一篇 [B080 ReceiveCollisionEvent](B080_接收碰撞事件_ReceiveCollisionEvent.md)
