# A13 · 求解力与速度 Solve Forces and Velocity

> 路径 `/Niagara/Modules/Solvers/SolveForcesAndVelocity` · 可用阶段 **⑥ 粒子更新（Particle Update）** / ⑥ 粒子更新(模拟阶段) · Add 分组 力
> 一句话：把前面所有 Force 模块累加的力积分成速度和位置。**没有它，力全部不生效。**

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把 `Gravity` / `Drag` / `Curl Noise` / `Wind` 等力模块累加的结果，按质量积分成速度，再更新位置。

> **什么时候用**：只要用了任何力模块，Update 段就必须有它。放的位置决定「力在什么时候被结算」——通常在所有力模块之后。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：把累积的力求解为速度并更新粒子位置。
> **英文原文**：Solves accumulated forces into velocity and updates particle position.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Speed Limit（速度上限）

<details>
<summary>展开：Speed Limit（速度上限）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Speed Limit** | 速度上限 | 速度被夹到的最大值（cm/s） | **1000** | — | ▢ | 填大放宽上限；默认 1000 对高速子弹偏小，会莫名被限速 |

> 勾选框 `Clamp Velocity` 画在本行左侧，勾上本行数值才生效；不勾时速度不限。

</details>

### 3.2 Acceleration Limit（加速度上限）

<details>
<summary>展开：Acceleration Limit（加速度上限）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Acceleration Limit** | 加速度上限 | 加速度被截断的最大值 | **9999** | — | ▢ | 填小把加速度截住，做「被风吹但不要瞬间飞走」；9999 基本等于不限 |

> 勾选框 `Limit Acceleration` 画在本行左侧，勾上本行数值才生效；不勾时加速度不限。

</details>

### 3.3 Manually Enable Rotational Solver（手动启用旋转求解）

<details>
<summary>展开：Manually Enable Rotational Solver（手动启用旋转求解）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Manually Enable Rotational Solver** | 手动启用旋转求解 | 让旋转力/角速度也参与求解 | 不勾 | — | — | 勾上旋转力才被积分；不勾时 `Mesh Rotation Rate`、`Vortex Force` 这类带旋转的模块不起作用 |

> 面板上带 `[S]` 静态开关标记。用旋转相关模块时才开，开了有额外开销。

</details>

### 3.4 Write to Intrinsic Properties（高级）

<details>
<summary>展开：Write to Intrinsic Properties（高级）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Write to Intrinsic Properties** | 写入固有属性 | 把求解结果写回粒子固有属性 | 勾选 | — | 高级 | 默认勾选；取消后下游拿不到更新后的固有属性 |

</details>

### 3.5 Write to Presolve Properties（高级）

<details>
<summary>展开：Write to Presolve Properties（高级）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Write to Presolve Properties** | 写入求解前属性 | 把结果写回求解前的属性，给其它模块读取 | 不勾 | — | 高级 | 默认不勾；勾上后别的模块能读到求解前的中间值，常规不用动 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 标准重力下落 | 默认即可，力模块 + 本模块 |
| 有上限的加速 | 勾 Clamp Velocity，Speed Limit 500 |
| 防瞬间加速 | 勾 Limit Acceleration，Acceleration Limit 填 2000 |
| 碎片翻滚 | 勾 Manually Enable Rotational Solver，配 Mesh Rotation Rate |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **没它就全白搭**：所有 Force 模块只是往累加器写值，必须靠它变成速度。
- **位置必须在所有力模块之后**：前面的力模块先写，最后它结算。
- **Clamp Velocity 默认 1000**：做高速子弹要调大，不然莫名其妙被限速。
- **旋转求解要额外开**：不是默认就有。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 所有力模块后面有它吗？
2. 速度需不需要限？Clamp Velocity 勾了吗？
3. 用了旋转相关模块吗？Manually Enable Rotational Solver 开了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Solve Forces and Velocity   （无 tab、无折叠分组）
├─ Speed Limit             1000    （勾选框 Clamp Velocity 画在本行左侧）
├─ Acceleration Limit      9999    （勾选框 Limit Acceleration 画在本行左侧）
├─ Manually Enable Rotational Solver  [S]（静态开关）
├─ Write to Intrinsic Properties      （高级，默认勾选）
└─ Write to Presolve Properties       （高级）

【文档结构】
A13 · 求解力与速度 Solve Forces and Velocity
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Speed Limit（速度上限）
   │  ├─ 3.2 Acceleration Limit（加速度上限）
   │  ├─ 3.3 Manually Enable Rotational Solver（手动启用旋转求解）
   │  ├─ 3.4 Write to Intrinsic Properties（高级）
   │  └─ 3.5 Write to Presolve Properties（高级）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 其余十几行（`Module.Force` / `Module.Mass` / `Module.Velocity` 等）是高级数据接线，正常不用碰。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Speed Limit | 速度上限 | Float | — | 1000 | ▢ |
| Clamp Velocity | 启用速度钳制 | Bool（勾选框） | 勾选框 | 不勾 | 画在 Speed Limit 行左侧（机制四） |
| Module.Acceleration Limit | 加速度上限 | Float | — | 9999 | ▢ |
| Limit Acceleration | 启用加速度限制 | Bool（勾选框） | 勾选框 | 不勾 | 画在 Acceleration Limit 行左侧（机制四） |
| Module.Manually Enable Rotational Solver | 手动启用旋转求解 | Bool（静态开关 [S]） | 勾选框 | 不勾 | — |
| Module.Write to Intrinsic Properties | 写入固有属性 | Bool | 勾选框 | 勾选 | 高级 |
| Write to Presolve Properties | 写入求解前属性 | Bool | 勾选框 | 不勾 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A08 重力](A08_重力_GravityForce.md) —— 正文「Gravity」，见 §1 用途
- [A09 阻力](A09_阻力_DragForce.md) —— 正文「Drag」，见 §1 用途
- [A10 旋度噪声力](A10_旋度噪声力_CurlNoiseForce.md) —— 正文「Curl Noise」，见 §1 用途
- [B101 涡旋力](../B_基础版/B101_涡旋力_VortexForce.md) —— 正文「Vortex」，见 §3 字段逐个说
- [B102 风力](../B_基础版/B102_风力_WindForce.md) —— 正文「Wind」，见 §1 用途
- [B174 网格旋转速率](../B_基础版/B174_网格旋转速率_MeshRotationRate.md) —— 正文「Mesh Rotation Rate」，见 §3 字段逐个说

</details>

<!-- footer-index -->

---

> **编号 A13** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A12 ApplyInitialForces](A12_应用初始力_ApplyInitialForces.md) ｜ 下一篇 [A14 Collision](A14_碰撞_Collision.md)
