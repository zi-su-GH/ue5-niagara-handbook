# A19 · 生成速率 Spawn Rate

> 路径 `/Niagara/Modules/Emitter/SpawnRate` · 可用阶段 **③ 发射器生成（Emitter Spawn）** / **④ 发射器更新** · Add 分组 生成
> 一句话：每秒持续生成 N 个粒子。持续型效果的主力。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每帧按 `Spawn Rate × DeltaTime` 生成粒子，不足 1 个的部分累积到下一帧。

> **什么时候用**：火焰、雨、烟、持续喷射。一次性爆发用 `05 Spawn Burst`。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按每秒数量持续生成粒子。
> **英文原文**：Spawns particles at a given rate per second.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Spawn Rate（生成速率）

<details>
<summary>展开：Spawn Rate（生成速率）</summary>

| 项 | 值 |
|---|---|
| 默认 | **1**（个/秒） |

改了会怎样：1 = 每秒 1 个；100 = 每秒 100 个。接动态输入就能做「先猛后缓」的节奏。

> **峰值粒子数 ≈ Spawn Rate × 平均 Lifetime**。Rate 100、Life 3 → 场景里约 300 颗。调性能先算这个。

</details>

### 3.2 Use Spawn Probability（启用生成概率）

<details>
<summary>展开：Use Spawn Probability（启用生成概率）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☐ 不勾（✔ 默认） | 严格按 Rate 生成 |
| ☑ 勾选 | 按概率逐颗判定，实际数量 ≈ Rate × Probability |

> 它是 `Spawn Probability` 行首的小勾选框（inline toggle），不勾时右边数值是灰的。

</details>

### 3.3 Spawn Probability（生成概率）

<details>
<summary>展开：Spawn Probability（生成概率）</summary>

| 项 | 值 |
|---|---|
| 默认 | **1.0** |

改了会怎样：0.5 = 大约一半被跳过。让生成更自然、不规则，比直接降 Rate 更好看。

</details>

### 3.4 Spawn Group（生成组，高级项）

<details>
<summary>展开：Spawn Group（生成组，高级项）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0** |

改了会怎样：把这一路生成归到某个组，配合其他模块的 Group Mask 做分组控制。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火焰 | Rate 100–300，配短 Life 0.5–1.5 |
| 雨雪 | Rate 500–2000，配长 Life 5–10 |
| 火花渐弱 | Rate 接曲线，从 500 降到 0 |
| 自然不规则 | 勾 Probability，填 0.7–0.9 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Rate 1 很慢**：默认是每秒 1 个，不是每帧 1 个。
- **它会累积小数**：Rate 0.5 不是「每两秒一个」那么准，是每帧累积到 1 才生成。
- **和 Spawn Burst 叠加**：总数是相加，不是取最大。
- **放在 Emitter Spawn 还是 Update**：Spawn 只在出生时算一次；持续生成必须放 Update。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 放在 Emitter Update 了吗？
2. Rate × Life 算出来的峰值粒子数能接受吗？
3. 需要自然不规则吗？决定开不开 Probability。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Spawn Rate              （无 tab、无折叠分组）
├─ Spawn Rate           1
├─ Use Spawn Probability ☐ → Spawn Probability 1.0
└─ 高级：Spawn Group 0

【文档结构】
A19 · 生成速率 Spawn Rate
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Spawn Rate（生成速率）
   │  ├─ 3.2 Use Spawn Probability（启用生成概率）
   │  ├─ 3.3 Spawn Probability（生成概率）
   │  └─ 3.4 Spawn Group（生成组，高级项）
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

> 依据 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`Use Spawn Probability` 是行首勾选框，勾上后 `Spawn Probability` 才生效。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.SpawnRate | 生成速率 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1 | — |
| Use Spawn Probability | 启用生成概率 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Spawn Probability | 生成概率 | Float | 0–1 | 1.0 | ▢ |
| Module.SpawnGroup | 生成组 | Int（高级） | — | 0 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A05 瞬时爆发](A05_瞬时爆发_SpawnBurst_Instantaneous.md) —— 正文「Spawn Burst」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A19** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A18 DynamicMaterialParameters](A18_动态材质参数_DynamicMaterialParameters.md) ｜ 下一篇 [A20 SpawnPerUnit](A20_按距离生成_SpawnPerUnit.md)
