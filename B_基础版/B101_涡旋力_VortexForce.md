# B101 · 涡旋力 Vortex Force

> 路径 `/Niagara/Modules/Update/Forces/VortexForce` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)** · Add 分组 力
> 一句话：绕涡旋轴注入速度（可选向涡心的拉力）到 Transient.PhysicsForce
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：让粒子绕一根轴转圈，做龙卷、能量漩涡、法阵。它只注入旋转力，不负责把粒子吸过来——要「边转边吸」得再叠 `Point Attraction Force`。

> **什么时候用**：属于「Forces」组，可用阶段 ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)。遇到与「Forces」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：绕涡旋轴注入速度（可选向涡心的拉力）到 Transient.PhysicsForce。

> **英文原文**：Inject a velocity around a vortex axis (with an optional additional pull towards the vortex origin) into the Transient.PhysicsForce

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

> 绕轴旋转：法阵 200–500、龙卷 1000–3000；边缘不动就调缓衰减。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 没跟 `Solve Forces And Velocity` → 完全不转。
- 轴向给了 (0,1,0)，漩涡会跑到竖直面上。
- 力太强粒子被甩成直线，看着像爆炸。
- 和 `Point Attraction` 叠成螺旋最好看，但两者强度要差一个量级。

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

> 面板可调项 **8** 个（已剔除内部变量）。

</details>

### 5.2 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Use Influence Falloff | 启用影响衰减 | Bool | 勾选 / 不勾选 | 是否按距离衰减影响 |

</details>

### 5.3 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Origin Pull Amount | 向心拉力 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 向涡心拉的力量，0 表示只转不吸 |
| Module.Vortex Axis | 涡旋轴 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 绕哪根轴转 |
| Module.Influence Falloff Exponent | 影响衰减指数 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 离涡心越远影响衰减越快 |
| Module.Invert Influence Falloff | 反转影响衰减 | Bool | 勾选 / 不勾选 | 开启后衰减方向反过来：越远越强 |
| Module.Influence Falloff Radius | 影响衰减半径 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 超过这个半径基本不再受影响 |
| Module.Vortex Origin | 涡旋中心 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 涡心的位置 |
| Module.Vortex Force Amount | 涡旋力大小 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 旋转力度 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B101** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B100 VectorNoiseForce](B100_矢量噪声力_VectorNoiseForce.md) ｜ 下一篇 [B102 WindForce](B102_风力_WindForce.md)
