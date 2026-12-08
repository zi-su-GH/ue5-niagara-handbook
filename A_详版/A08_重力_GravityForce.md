# A08 · 重力 Gravity Force

> 路径 `/Niagara/Modules/Update/Forces/GravityForce` · 可用阶段 **⑥ 粒子更新（Particle Update）**（也允许 ⑤ 粒子生成 / ⑥ 粒子更新(模拟阶段)） · Add 分组 力
> 一句话：给粒子加一个恒定加速度，默认就是地球重力。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每帧给速度加一个固定向量。它不是「让粒子往下掉」这么简单——给正 Z 就是反重力，给 X 就是横风。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：给粒子施加一个恒定加速度（重力）。
> **英文原文**：Applies a constant acceleration to particles.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Gravity（重力向量）

<details>
<summary>展开：Gravity（重力向量）</summary>

| 项 | 值 |
|---|---|
| 默认 | **(0, 0, -980)** |
| 单位 | cm/s²（UE 默认重力 -980 ≈ 9.8 m/s²） |

改了会怎样：

- **Z 调小（-100）**：慢速飘落，像水下或月球。
- **Z 调大（-3000）**：快速下坠，像重物。
- **Z 取正（+500）**：反重力，粒子往上飘。
- **给 X/Y（如 (300, 0, -980)）**：斜向重力，等于自带侧风。

> 这是**加速度**，不是速度。想「一开始就有初速」用 `06 Add Velocity`，别指望重力给。

</details>

### 3.2 Coordinate Space（坐标空间，高级项）

<details>
<summary>展开：Coordinate Space（坐标空间，高级项）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Simulation** | 用模拟空间 |
| **World**（✔ 默认） | 世界固定，发射器怎么转都朝世界下方掉 |
| **Local** | 跟着发射器转；发射器倾斜时「下」也跟着倾斜 |

> 做「贴在旋转物体上的粒子」时改成 Local，让重力相对物体向下。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 正常下落 | (0, 0, -980) |
| 慢速飘落（烟/灰） | (0, 0, -50) ~ (0, 0, -150)，配合 Drag |
| 重物急坠 | (0, 0, -3000) |
| 上升气流 | (0, 0, +200) |
| 斜风 | (300, 0, -980) |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **单位是 cm/s²**：填 -9.8 几乎等于没重力。
- **重力和 Drag 一起用时**，下落会到终端速度；只改重力可能看不出区别，先看 Drag。
- **World 空间下旋转发射器**，重力方向不变；要跟着转改 Local。
- **多个重力模块会叠加**，不是覆盖。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 数值量级对不对？（-980 才是地球重力）
2. 需要反重力还是侧向力？直接改向量，不用换模块。
3. 发射器会旋转吗？要不要用 Local。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Gravity Force            （无 tab、无折叠分组，只有两行）
├─ Gravity          (0, 0, -980)
└─ Coordinate Space  World   （高级项）

【文档结构】
A08 · 重力 Gravity Force
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Gravity（重力向量）
   │  └─ 3.2 Coordinate Space（坐标空间，高级项）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 这个模块没有 `ParameterHierarchyRoot.Sections`，所以没有 tab，也没有折叠段。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 模块图只有 2 个面板变量，其余是内部接线。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Gravity | 重力向量 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0, 0, -980) | — |
| Coordinate Space | 坐标空间 | Enum（高级） | `Simulation` / `World` / `Local` | World | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A06 添加速度](A06_添加速度_AddVelocity.md) —— 正文「Add Velocity」，见 §3 字段逐个说
- [A09 阻力](A09_阻力_DragForce.md) —— 正文「Drag」，见 §4 调参参考

</details>

<!-- footer-index -->

---

> **编号 A08** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A07 OffsetPosition](A07_偏移位置_OffsetPosition.md) ｜ 下一篇 [A09 DragForce](A09_阻力_DragForce.md)
