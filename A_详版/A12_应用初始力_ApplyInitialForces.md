# A12 · 应用初始力 Apply Initial Forces

> 路径 `/Niagara/Modules/Solvers/ApplyInitialForces` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / Event · Add 分组 力
> 一句话：在粒子出生的那一帧，先把已累加的力解一次，让第一帧就有响应。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：`Solve Forces And Velocity` 通常在 Update 段才跑，所以粒子出生的第一帧「力还没生效」，会显得晚一拍。这个模块在 Spawn 段提前解一次，让第一帧就带上重力/风力。

> **什么时候用**：粒子一出生就该被重力/风影响时。快速爆炸、火花、雨滴这类「第一帧就能看出方向」的效果。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：在生成阶段应用已累加的力，让粒子第一帧就有速度响应。
> **英文原文**：Applies accumulated forces during spawn so particles respond on the first frame.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Apply Force to Velocity

<details>
<summary>展开：Apply Force to Velocity</summary>

| 项 | 值 |
|---|---|
| 默认 | **勾选**（Bool） |

改了会怎样：勾上 = 把力模块累加的 Physics Force 换算成速度写进粒子；取消 = 不做。默认勾选，一般不用动。

</details>

### 3.2 Apply Rotational Force to Rotational Velocity

<details>
<summary>展开：Apply Rotational Force to Rotational Velocity</summary>

| 项 | 值 |
|---|---|
| 默认 | **勾选**（Bool） |

同上，作用于**旋转**速度。做碎片翻滚、带角速度的粒子时才相关。

</details>

### 3.3 Apply Force to Position

<details>
<summary>展开：Apply Force to Position</summary>

| 项 | 值 |
|---|---|
| 默认 | **0** |

改了会怎样：1 = 直接把力当位移用（跳过速度积分），做「瞬移式」位移；常规效果保持 0。

</details>

### 3.4 Positional Force Warmup Time

<details>
<summary>展开：Positional Force Warmup Time</summary>

| 项 | 值 |
|---|---|
| 默认 | **1.0** |

改了会怎样：只在 `Apply Force to Position` 打开时生效，表示位移预热的时间跨度。不开就不用管。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火花出生即下坠 | 默认即可（Velocity 项保持勾选） |
| 出生即被强风吹 | 默认 + 确认 Spawn 段后面没有别的速度覆盖 |
| 不做任何预热 | 把 Apply Force to Velocity 设 0 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认是勾选**：别以为没勾，新加模块就已在把力转成速度。
- **它只解一次**：持续受力还是靠 Update 段的 `Solve Forces And Velocity`。
- **顺序要在力模块之后**：Spawn 段里先加重力/风，再放这个模块，否则解的是空力。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 第一帧需要响应吗？不需要就别加。
2. 这个模块是不是放在力模块后面？
3. Update 段还有 `Solve Forces And Velocity` 吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Apply Initial Forces    （无 tab、无折叠分组）
├─ Apply Force to Velocity                  勾选
├─ Apply Rotational Force to Rotational Velocity  勾选
├─ Apply Force to Position                  0
└─ Positional Force Warmup Time             1.0

【文档结构】
A12 · 应用初始力 Apply Initial Forces
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Apply Force to Velocity
   │  ├─ 3.2 Apply Rotational Force to Rotational Velocity
   │  ├─ 3.3 Apply Force to Position
   │  └─ 3.4 Positional Force Warmup Time
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Apply Force to Velocity | 力转速度 | Bool | 勾选框 | 勾选 | — |
| Module.Apply Rotational Force to Rotational Velocity | 旋转力转角速度 | Bool | 勾选框 | 勾选 | — |
| Module.Apply Force to Position | 力转位移 | Bool | 勾选框 | 不勾 | — |
| Module.Positional Force Warmup Time | 位移预热时间 | Float | — | 1.0 | ▢ |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A13 求解力与速度](A13_求解力与速度_SolveForcesAndVelocity.md) —— 正文「Solve Forces And Velocity」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A12** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A11 AccelerationForce](A11_加速度_AccelerationForce.md) ｜ 下一篇 [A13 SolveForcesAndVelocity](A13_求解力与速度_SolveForcesAndVelocity.md)
