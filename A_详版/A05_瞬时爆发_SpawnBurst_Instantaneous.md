# A05 · 瞬时爆发 Spawn Burst Instantaneous

> 路径 `/Niagara/Modules/Emitter/SpawnBurst_Instantaneous` · 可用阶段 **④ 发射器更新（Emitter Update）** / **① 系统生成** · Add 分组 生成
> 一句话：在指定时刻一次性喷出 N 个粒子。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：到点喷一发，喷完就停。和 `Spawn Rate` 的区别是它**不是连续生成**，而是一次性给一个数量。

> **什么时候用**：爆炸、开火、命中、雨滴打到地面、技能起手——任何「一瞬间出一批」的场合。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：瞬时生成一发粒子。
> **英文原文**：Spawns a burst of particles instantaneously.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Spawn Time（喷发时刻）

<details>
<summary>展开：Spawn Time（喷发时刻）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0.0 秒** |
| 单位 | 秒，相对**发射器当前循环的起点** |

改了会怎样：0 = 一出生就喷；0.5 = 半秒后喷；配合 `Emitter State` 的 `Loop Duration`，每一圈都会在同一个相对时刻再喷一次。

> 想要「一圈里喷三次」，就加三个 Spawn Burst，Spawn Time 分别填 0 / 0.5 / 1.0。

</details>

### 3.2 Spawn Count（这一发喷几个）

<details>
<summary>展开：Spawn Count（这一发喷几个）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0** |
| 类型 | 整数 |

改了会怎样：直接决定这一发产生多少粒子。**默认 0 = 什么都不喷**，新建模块后必须填。

> 这是最常踩的坑：加了模块没反应，就是因为 Count 还是 0。

</details>

### 3.3 Use Spawn Probability（启用生成概率）

<details>
<summary>展开：Use Spawn Probability（启用生成概率）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☐ 不勾（✔ 默认） | 每个粒子都生成，数量 = Spawn Count |
| ☑ 勾选 | 按概率逐颗判定，实际数量 ≈ Spawn Count × 概率 |

> 面板上它是 `Spawn Probability` 行前面的小勾选框（`bInlineEditConditionToggle`），不勾时右边数值是灰的。

</details>

### 3.4 Spawn Probability（生成概率）

<details>
<summary>展开：Spawn Probability（生成概率）</summary>

| 项 | 值 |
|---|---|
| 默认 | **1.0** |
| 范围 | 0–1 |

改了会怎样：0.5 = 一半的粒子会被跳过。做「稀疏一点的碎片」「不均匀的爆点」用它，比改 Count 更自然，因为每次数量会浮动。

</details>

### 3.5 Loop Count Limit（限制前几圈才喷）

<details>
<summary>展开：Loop Count Limit（限制前几圈才喷）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☐ 不勾（✔ 默认） | 每一圈循环都喷 |
| ☑ 勾选 | 只在前 N 圈喷，超过就停 |

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Loop Count Limit** | 循环次数限制 | 只让爆发在前几圈生效的上限圈数 | **1** | — | ▢ | 填 2 = 第 1、2 圈各喷一次，第 3 圈起不再喷 |

> 引擎原文的例子：Emitter 循环 5 次，但只想前两圈有爆发，把 Limit 设 2，之后自动停。做「开场两波，之后只剩持续粒子」用它，比加条件判断省事。

</details>

### 3.6 Spawn Group（生成组，高级项）

<details>
<summary>展开：Spawn Group（生成组，高级项）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0** |

改了会怎样：把这一发归到某个 Spawn Group，配合其他模块的 Group Mask 做「只让某组生成」。单个发射器不用管。

</details>

### 3.7 Age（当前循环年龄，高级项）

<details>
<summary>展开：Age（当前循环年龄，高级项）</summary>

| 项 | 值 |
|---|---|
| 默认 | 绑定 `Emitter.LoopedAge` |

这是**只读的数据输入**，模块内部拿它和 `Spawn Time` 比较来决定「到点没有」。正常不用改；把它换成别的值可以做出「不按循环年龄、按自定义时间喷」的花样。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 开场爆一下 | Spawn Time 0，Spawn Count 200 |
| 每秒喷一次 | 三个模块：Time 0 / 1 / 2，Count 各 50（或用 Spawn Rate） |
| 稀疏碎片 | 勾 Use Spawn Probability，Probability 0.4 |
| 延迟起爆 | Spawn Time 0.8，配合 Loop Duration 1.0 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Spawn Count 默认 0**：加了没反应，先看这里。
- **Spawn Time 是相对循环起点**，不是绝对时间；Emitter State 改 Loop Duration 后，喷发节奏会跟着变。
- **多个 Burst 同一时刻**：会叠加，数量是相加，不是取最大。
- **Probability 不是数量**：它逐颗判定，实际数量有随机浮动，做精确数量控制别开它。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Spawn Count 填了吗？
2. Spawn Time 相对的是哪一段循环？和 Emitter State 的 Duration 对得上吗？
3. 要精确数量还是自然稀疏？决定开不开 Probability。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Spawn Burst Instantaneous     （没有 tab，也没有折叠分组，就一列字段）
├─ Spawn Count           0
├─ Spawn Time            0.0
├─ Use Spawn Probability ☐  →  Spawn Probability 1.0
├─ Use Loop Count Limit  ☐  →  Loop Count Limit 1
├─ Spawn Group           0
└─ Age                   ← 发射器 LoopedAge

【文档结构】
A05 · 瞬时爆发 Spawn Burst Instantaneous
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Spawn Time（喷发时刻）
   │  ├─ 3.2 Spawn Count（这一发喷几个）
   │  ├─ 3.3 Use Spawn Probability（启用生成概率）
   │  ├─ 3.4 Spawn Probability（生成概率）
   │  ├─ 3.5 Loop Count Limit（限制前几圈才喷）
   │  ├─ 3.6 Spawn Group（生成组，高级项）
   │  └─ 3.7 Age（当前循环年龄，高级项）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 这个模块**没有 `ParameterHierarchyRoot.Sections`**，所以面板上不会出现 tab 和 `▶`——这也是判断「有没有分组」的依据。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 模块图（最新 Source_1）共 19 个变量，面板可调 7 项，其余是 `Emitter.*`、`Engine.*`、`Transient.*` 内部接线。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Spawn Time | 喷发时刻 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0.0 | — |
| Module.Spawn Count | 喷发数量 | Int | 常数 / 动态输入 | 0 | — |
| Use Spawn Probability | 启用生成概率 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Spawn Probability | 生成概率 | Float | 0–1 | 1.0 | ▢ |
| Use Loop Count Limit | 启用循环次数限制 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Loop Count Limit | 循环次数限制 | Int | 1 起 | 1 | ▢ |
| Module.Spawn Group | 生成组 | Int（高级） | — | 0 | 高级 |
| Module.Age | 当前循环年龄 | Float（高级，数据输入） | 默认绑 `Emitter.LoopedAge` | 循环年龄 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A02 发射器状态](A02_发射器状态_EmitterState.md) —— 正文「Emitter State」，见 §3 字段逐个说
- [A19 生成速率](A19_生成速率_SpawnRate.md) —— 正文「Spawn Rate」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A05** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A04 ShapeLocation](A04_形状位置_ShapeLocation.md) ｜ 下一篇 [A06 AddVelocity](A06_添加速度_AddVelocity.md)
