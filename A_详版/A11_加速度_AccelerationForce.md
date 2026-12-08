# A11 · 加速度 Acceleration Force

> 路径 `/Niagara/Modules/Update/Forces/AccelerationForce` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / **⑥ 粒子更新** / ⑥ 粒子更新(模拟阶段) · Add 分组 力
> 一句话：给一个恒定加速度，方向自己定。比重力更自由——上升气流、侧风、下坠都能用。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：和 `09 Gravity` 是同一个东西，只是名字中性、默认值是 0。重力就是「Z = -980 的加速度」。

> **什么时候用**：不想用「重力」这个词的时候。上升气流、横向推力、缓慢漂移都用它；做真实下坠还是用 Gravity 更直观。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：给粒子施加一个恒定加速度。
> **英文原文**：Applies a constant acceleration to particles.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

#### 3.1.1 Acceleration（加速度向量）

<details>
<summary>展开：Acceleration（加速度向量）</summary>

| 项 | 值 |
|---|---|
| 默认 | **(0, 0, 0)** |

改了会怎样：

- **(0, 0, 200)**：上升气流，粒子缓缓上飘。
- **(300, 0, 0)**：恒定侧风，往 +X 推。
- **(0, 0, -980)**：等于地球重力。

> **默认是 0，加了没反应就是这个原因。** 单位 cm/s²。

</details>

#### 3.1.2 Coordinate Space（坐标空间，高级项）

<details>
<summary>展开：Coordinate Space（坐标空间，高级项）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Simulation** | 模拟空间 |
| **World**（✔ 默认） | 世界固定方向 |
| **Local** | 跟着发射器转 |

</details>

</details>

### 3.2 和 Gravity 怎么选

<details>
<summary>展开：和 Gravity 怎么选</summary>

| 场景 | 用哪个 |
|---|---|
| 真实下坠 | Gravity（默认 -980，少填一个数） |
| 上升气流 / 侧风 | Acceleration（名字更贴切，默认 0 不会误加） |
| 同一发射器里两种力叠加 | 都用，会相加 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 缓慢上浮（烟） | (0, 0, 80)，配 Drag 1.0 |
| 强上升（热浪） | (0, 0, 500) |
| 恒定横风 | (200, 0, 0)，配 Curl Noise |
| 轻微下沉 | (0, 0, -100) |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认 0**：不填就等于没加。
- **它是加速度**，不是速度；要初速用 `06 Add Velocity`。
- **多个加速度模块会叠加**，不是覆盖。
- **和 Drag 一起用**会收敛到终端速度，不会无限加速。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 向量填了吗？量级对不对（cm/s²）？
2. 需要世界固定还是跟发射器转？
3. 是不是该用 Gravity 更省事？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Acceleration Force      （无 tab、无折叠分组）
├─ Acceleration        (0, 0, 0)
└─ Coordinate Space    World   （高级项）

【文档结构】
A11 · 加速度 Acceleration Force
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 字段逐个说
   │  └─ 3.2 和 Gravity 怎么选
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
| Module.Acceleration | 加速度 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0,0,0) | — |
| Module.Coordinate Space | 坐标空间 | Enum（高级） | `Simulation` / `World` / `Local` | World | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A06 添加速度](A06_添加速度_AddVelocity.md) —— 正文「Add Velocity」，见 §4 调参参考
- [A08 重力](A08_重力_GravityForce.md) —— 正文「Gravity」，见 §1 用途
- [A09 阻力](A09_阻力_DragForce.md) —— 正文「Drag」，见 §4 调参参考
- [A10 旋度噪声力](A10_旋度噪声力_CurlNoiseForce.md) —— 正文「Curl Noise」，见 §4 调参参考

</details>

<!-- footer-index -->

---

> **编号 A11** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A10 CurlNoiseForce](A10_旋度噪声力_CurlNoiseForce.md) ｜ 下一篇 [A12 ApplyInitialForces](A12_应用初始力_ApplyInitialForces.md)
