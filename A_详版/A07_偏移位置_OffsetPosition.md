# A07 · 偏移位置 Offset Position

> 路径 `/Niagara/Modules/Update/Position/OffsetPosition` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / **⑥ 粒子更新** / Event / ⑥ 粒子更新(模拟阶段) / Emitter 两段 · Add 分组 位置
> 一句话：给粒子位置加一个偏移量；还能做抖动（Jitter）。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：两种位移——给一个**固定偏移**（Offset Mode），或者给一个**随时间抖动的偏移**（Jitter Mode）。

> **什么时候用**：把粒子整体挪开（避开模型穿模）、做手抖/风抖/悬浮晃动。持续位移优先用 `Add Velocity` 或力模块，别每帧硬改位置。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：给粒子位置应用一个偏移，可选按时间抖动。
> **英文原文**：Offsets the particle position, optionally with jitter over time.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Offset Mode（固定偏移）

<details>
<summary>展开：Offset Mode（固定偏移）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **None**（✔ 默认） | 不加偏移，只走 Jitter |
| **Offset** | 把下面的 Position Offset 加到粒子上 |

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Position to Offset** | 被偏移的位置 | 要拿哪个位置当偏移的基准（面板默认绑 `Particles.Position`） | 绑 `Particles.Position` | — | — | 换成别的向量就从那个位置算偏移；一般不动 |
| **Position Offset** | 位置偏移 | 加给粒子位置的偏移向量 | **(0,0,0)** | — | — | 数值越大整体位移越远；Spawn 段一次性挪动，Update 段每帧叠加会越跑越远 |
| **Position Offset Coordinate Space** | 位置偏移坐标空间 | 偏移量按哪个坐标空间解释 | **Simulation** | — | — | 换选项改变偏移参照的轴：Simulation 按模拟空间，World 按世界轴，Local 按局部轴 |

> 偏移在 Spawn 段用 = 出生位置整体挪一段；在 Update 段用 = 每帧都加，等于持续位移（会越跑越远）。

</details>

### 3.2 Jitter Mode（抖动）

<details>
<summary>展开：Jitter Mode（抖动）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **None**（✔ 默认） | 不抖 |
| **Random** | 按 Jitter Amount 随机抖动 |

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Jitter Amount** | 抖动幅度 | 抖动偏移的最大幅度 | **5** | — | — | 5 = 轻微晃动，50 = 明显乱抖；调大晃得更厉害 |
| **Jitter Offset** | 抖动偏置 | 在抖动结果上再加的固定偏置 | **(0,0,0)** | — | 高级 | 给抖动整体加一个方向性偏移，数值越大偏得越多 |
| **Jitter Scale** | 抖动倍率 | 各轴抖动幅度的倍率 | **(1,1,1)** | — | 高级 | 把某轴设 0 该轴就不抖（如 Z=0 只在平面内抖）；调大该轴抖得更强 |
| **Jitter Delay** | 抖动延迟 | 粒子出生后多久才开始抖 | **0** | — | — | 调大则更晚开始抖 |
| **Jitter Interpolation** | 抖动插值 | 抖动目标值之间的过渡方式 | **None** | — | — | `None` 直接跳变，`Linear` 线性过渡，`Curve` 按曲线过渡 |
| **Interpolation Scale** | 插值速度 | 抖动目标之间过渡的快慢 | **1.0** | — | — | 调大过渡更快、抖动更急促；调小更平缓 |
| **Interpolation Curve** | 插值曲线 | 选 `Curve` 时使用的曲线 | — | — | — | 换曲线改变过渡节奏（仅 Curve 模式生效） |

</details>

### 3.3 Position Output（结果写到哪）

<details>
<summary>展开：Position Output（结果写到哪）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Apply**（✔ 默认） | 直接写回 `Particles.Position` |
| **Output** | 只输出结果，不改粒子位置（高级用法） |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 整体抬高 20cm | Offset Mode = Offset，Position Offset (0,0,20)，Spawn 段 |
| 轻微手抖 | Jitter Mode = Random，Amount 3–8 |
| 只在平面晃 | Jitter Scale (1,1,0) |
| 悬停漂浮 | Jitter Amount 15，Interpolation = Linear，Scale 0.5 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Update 段用 Offset Mode 会持续位移**：每帧加一次，粒子会飞出画面。
- **Jitter Amount 是半径量级**，不是频率；想更快晃要调 Interpolation Scale。
- **Coordinate Space 选错**：Local 下发射器一转，偏移方向跟着转。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 要一次性挪开还是持续抖？选对 Mode 了吗？
2. 放在 Spawn 还是 Update 段？Update 段会累积。
3. 偏移方向要不要跟着发射器转？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Offset Position          （4 个折叠分组：General / Jitter / Direct / Debug Draw）
├─ General      Position to Offset（绑粒子 Position）｜ Position Output（Apply / Output）｜ Offset Mode（None / Offset）
├─ Jitter       Jitter Mode（None / Random）｜ Jitter Amount 5 ｜ Jitter Offset ｜ Jitter Scale ｜ Jitter Delay ｜ Jitter Interpolation ｜ Interpolation Scale ｜ Interpolation Curve
├─ Direct       Position Offset (0,0,0) ｜ Position Offset Coordinate Space（Simulation / World / Local）
└─ Debug Draw   Gizmo Scale 20 ｜ Debug Draw ｜ Skip ｜ SkipID（高级）

【文档结构】
A07 · 偏移位置 Offset Position
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Offset Mode（固定偏移）
   │  ├─ 3.2 Jitter Mode（抖动）
   │  └─ 3.3 Position Output（结果写到哪）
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
| Offset Mode | 偏移模式 | Enum（2 项） | `None` / `Offset` | None | — |
| Module.Position to Offset | 被偏移的位置 | Vector 3f（动态输入） | 绑 `Particles.Position` | — | — |
| Module.Position Offset | 位置偏移 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0,0,0) | — |
| Module.Position Offset Coordinate Space | 偏移坐标空间 | Enum | `Simulation` / `World` / `Local` | Simulation | — |
| Position Output | 输出方式 | Enum（2 项） | `Apply` / `Output` | Apply | — |
| Jitter Mode | 抖动模式 | Enum（2 项） | `None` / `Random` | None | — |
| Module.Jitter Amount | 抖动幅度 | Float | — | 5 | — |
| Module.Jitter Offset | 抖动偏置 | Vector 3f（高级） | — | (0,0,0) | 高级 |
| Module.Jitter Scale | 抖动倍率 | Vector 3f（高级） | — | (1,1,1) | 高级 |
| Module.Jitter Delay | 抖动延迟 | Float | — | 0 | — |
| Jitter Interpolation | 抖动插值 | Enum（3 项） | `None` / `Linear` / `Curve` | None | — |
| Module.Interpolation Scale | 插值速度 | Float | — | 1.0 | — |
| Module.Gizmo Scale | 手柄大小 | Float | — | 20 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A06 添加速度](A06_添加速度_AddVelocity.md) —— 正文「Add Velocity」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A07** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B224 AddVelocityInCone](../B_基础版/B224_锥内添加速度_AddVelocityInCone.md) ｜ 下一篇 [A08 GravityForce](A08_重力_GravityForce.md)
