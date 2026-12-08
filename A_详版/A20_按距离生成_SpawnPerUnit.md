# A20 · 按距离生成 Spawn Per Unit

> 路径 `/Niagara/Modules/Emitter/SpawnPerUnit` · 可用阶段 **③ 发射器生成（Emitter Spawn）** / **④ 发射器更新** · Add 分组 生成
> 一句话：按发射器走过的距离生成粒子，走多远生多少。拖尾专用。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每移动 1 个距离单位（默认 cm）生成 N 个粒子。走 100cm、Spawn Per Unit = 2 → 生成约 200 个。

> **什么时候用**：刀光拖尾、车轮扬尘、移动轨迹。发射器静止时**完全不生成**——这是和 `20 Spawn Rate` 最大的区别。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按发射器移动距离生成粒子。
> **英文原文**：Spawns particles based on the distance the emitter has traveled.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 依据 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`Use Max Movement Threshold` / `Use Movement Tolerance` 是行首勾选框，勾上后对应阈值字段才生效。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Spawn Per Unit** | 每单位生成数 | 每移动一个单位距离生成多少粒子 | **1** | — | — | 调大同样距离生成更多；1 = 走 100cm 生成 100 个，0.1 = 走 1000cm 才 100 个 |
| **Use Max Movement Threshold** | 启用最大移动阈值 | 是否限制单次判定的最大移动距离（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后超过阈值的位移按阈值算，防止瞬移刷爆；并出现 `Max Movement Threshold`（默认 **5000**） |
| **Use Movement Tolerance** | 启用移动容差 | 是否忽略过小的位移（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后小于 `Movement Tolerance`（默认 **0.1**）的位移不算距离，防抖动刷粒子 |
| **Use Spawn Probability** | 启用生成概率 | 是否按概率逐颗决定生成（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后实际生成量按概率打折；`Spawn Probability` 默认 **1.0** |
| **Spawn Group**（高级） | 生成组 | 这一批粒子归属的生成组编号 | **0** | — | 高级 | 换编号归入不同组，配合 Group Mask 控制只让某组生成 |

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 刀光拖尾 | Spawn Per Unit 2–5，配短 Life 0.2–0.5 |
| 车轮扬尘 | Spawn Per Unit 0.5–1，勾 Movement Tolerance 防抖 |
| 高速时不刷爆 | 勾 Max Movement Threshold，填 100–500 |
| 自然不规则 | 勾 Use Spawn Probability，0.7–0.9 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **发射器不动 = 不生成**：想持续喷要用 Spawn Rate。
- **默认 1/cm 很快**：移动 100cm 就是 100 颗，长拖尾要调小。
- **Movement Tolerance 不勾时**，微小抖动也会算距离，产生一堆重复粒子。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 发射器真的在移动吗？
2. Spawn Per Unit 的量级对吗？（每厘米）
3. 抖动要不要过滤？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Spawn Per Unit          （无 tab、无折叠分组）
├─ Spawn Per Unit              1
├─ Use Max Movement Threshold  ☐ → Max Movement Threshold 5000
├─ Use Movement Tolerance      ☐ → Movement Tolerance 0.1
├─ Use Spawn Probability       ☐ → Spawn Probability 1.0
└─ 高级：Spawn Group 0 / DeltaTime / Velocity Vector

【文档结构】
A20 · 按距离生成 Spawn Per Unit
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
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

> 依据 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)：三个 `Use*` 勾选框勾上后，对应的阈值 / 概率字段才生效。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Spawn Per Unit | 每单位生成数 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1 | — |
| Module.Use Max Movement Threshold | 启用最大位移阈值 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Max Movement Threshold | 最大位移阈值 | Float | — | 5000 | ▢ |
| Module.Use Movement Tolerance | 启用位移容差 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Movement Tolerance | 位移容差 | Float | — | 0.1 | ▢ |
| Use Spawn Probability | 启用生成概率 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Spawn Probability | 生成概率 | Float | 0–1 | 1.0 | ▢ |
| Module.Spawn Group | 生成组 | Int（高级） | — | 0 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A19 生成速率](A19_生成速率_SpawnRate.md) —— 正文「Spawn Rate」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A20** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A19 SpawnRate](A19_生成速率_SpawnRate.md) ｜ 下一篇 [A21 SpawnByTrigger](A21_按触发生成_SpawnByTrigger.md)
