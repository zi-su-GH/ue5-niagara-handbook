# A24 · Sprite 大小缩放 Scale Sprite Size

> 路径 `/Niagara/Modules/Update/Size/ScaleSpriteSize`（5.0–5.3 曾叫 Sprite Size Scale） · 可用阶段 **⑥ 粒子更新（Particle Update）** / ⑥ 粒子更新(模拟阶段) · Add 分组 大小
> 一句话：按年龄缩放 Sprite 大小。火球膨胀、烟雾扩散靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：在 `01 Initialize Particle` 给的初始尺寸上再**乘**一个倍率。它是 Update 段的持续变化，初始值是 Spawn 段给的。

> **什么时候用**：爆炸火球膨胀、烟雾扩散、粒子逐渐缩小消失。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按曲线或常数缩放 Sprite 大小。
> **英文原文**：Scales the sprite size by a curve or factor.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Scale Sprite Size Mode（四种模式）

<details>
<summary>展开：Scale Sprite Size Mode（四种模式）</summary>

> 依据 [0E 机制一](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`Scale Sprite Size Mode` 是静态开关，选中哪个模式就出现对应的字段组。

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Uniform** | 等比缩放，单值。2 = 两倍大（出现 `Uniform Scale Factor`，默认 **1.0**） |
| **Uniform Curve** | 按曲线等比变化。默认选中（出现 `Uniform Curve Sprite Scale`、`Uniform Curve Index`，默认 曲线） |
| **Non-Uniform** | XY 分开填，拉长/压扁（出现 `Scale Factor`，默认 **(1, 1)**） |
| **Non-Uniform Curve** | 两轴各自按曲线变化（出现 `Non-Uniform Curve Scale`、`Curve Index`，默认 **(1, 1)**） |

> 曲线模式的横轴通常绑 `Particles.NormalizedAge`（0 = 出生，1 = 生命终点）。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火球膨胀 | Uniform Curve，曲线从 (0,1) 升到 (1,3) |
| 烟雾扩散 | Uniform Curve，曲线 1 → 5 |
| 碎片拉长 | Non-Uniform，Scale Factor (3, 1) |
| 逐渐消失 | Uniform，动态输入绑 `1 - NormalizedAge` |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **它是乘不是设**：100 × 2 = 200；初始尺寸为 0 时乘多少还是 0。
- **默认 Uniform Curve**：新建就带曲线，没配曲线的情况下可能大小不变或异常。
- **非等比会变形**：XY 差太多会看出拉伸。
- **和 Initialize Particle 的 Sprite Size 是同一条链**：两处都改会叠乘。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 初始尺寸给对了吗？（01 Initialize Particle）
2. 曲线横轴是 NormalizedAge 吗？
3. 两处尺寸有没有叠乘过头？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Scale Sprite Size       （无 tab、无折叠分组）
├─ Scale Sprite Size Mode   Uniform / Uniform Curve / Non-Uniform / Non-Uniform Curve
├─ Uniform：Uniform Scale Factor 1.0
├─ Uniform Curve：Uniform Curve Sprite Scale / Curve Index
├─ Non-Uniform：Scale Factor (1,1)
└─ Non-Uniform Curve：Non-Uniform Curve Scale (1,1) / Curve Index

【文档结构】
A24 · Sprite 大小缩放 Scale Sprite Size
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Scale Sprite Size Mode（四种模式）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> `StaticSwitchDefaultValue = 1`，即默认第二项 **Uniform Curve**。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Scale Sprite Size Mode | 缩放模式 | Enum | `Uniform` / `Uniform Curve` / `Non-Uniform` / `Non-Uniform Curve` | Uniform Curve | — |
| Module.Uniform Scale Factor | 等比倍率 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1.0 | — |
| Module.Uniform Curve Sprite Scale | 等比曲线 | Curve | — | — | — |
| Module.Uniform Curve Index | 曲线索引 | Int | — | 0 | — |
| Module.Scale Factor | 非等比倍率 | Vector 2D | — | (1,1) | — |
| Module.Non-Uniform Curve Scale | 非等比曲线倍率 | Vector 2D | — | (1,1) | — |
| Module.Non-Uniform Curve Index | 曲线索引 | Int | — | 0 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A01 初始化粒子](A01_初始化粒子_InitializeParticle.md) —— 正文「Initialize Particle」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A24** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A23 SkeletalMeshLocation](A23_骨骼网格位置_SkeletalMeshLocation.md) ｜ 下一篇 [A25 SpriteFacingAndAlignment](A25_Sprite朝向与对齐_SpriteFacingAndAlignment.md)
