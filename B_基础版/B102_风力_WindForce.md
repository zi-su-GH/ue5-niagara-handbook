# B102 · 风力 Wind Force

> 路径 `/Niagara/Modules/Update/Forces/WindForce` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：对粒子施加风速；阻力决定粒子多快跟上风速
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：给一个恒定风向，让烟、雾、雪整体偏移。它是加速度不是速度，所以必须配 `Drag` 才不会无限加速。

> **什么时候用**：属于「Forces」组，可用阶段 ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)。遇到与「Forces」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：对粒子施加风速；阻力决定粒子多快跟上风速。

> **英文原文**：Applies a wind speed to particles

Drag determines the speed at which a particle matches the wind speed.

阻力决定粒子接近风速的快慢。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 常用配法

<details>
<summary>展开：常用配法</summary>

> 侧风带烟：(100,0,0) + Drag 0.5~1；上升气流用 (0,0,200)。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 只给风不给 Drag，粒子会无限加速飞出画面。
- 它是加速度，与质量无关，大小碎片被吹得一样快。
- 恒定风很假，要阵风就绑时间曲线。

</details>

### 4.3 自检 3 问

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

### 5.1 补充说明

<details>
<summary>展开：补充说明</summary>

> 面板可调项 **3** 个（已剔除内部变量）。

</details>

### 5.2 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Air Resistance | 空气阻力 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 风力模块里的阻力系数，决定粒子多快跟上风速 |
| Module.Wind Speed Scale | 风速缩放 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 对风速整体缩放 |
| Module.Wind Speed | 风速 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 风的方向与大小 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B102** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B101 VortexForce](B101_涡旋力_VortexForce.md) ｜ 下一篇 [B103 NeighborQuery_SetResolution](B103_设置邻域网格分辨率_NeighborQuery_SetResolution.md)
