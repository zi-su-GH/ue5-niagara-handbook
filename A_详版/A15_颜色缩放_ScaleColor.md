# A15 · 颜色缩放 Scale Color

> 路径 `/Niagara/Modules/Update/Color/ScaleColor` · 可用阶段 **⑥ 粒子更新（Particle Update）** / Event / ⑥ 粒子更新(模拟阶段) · Add 分组 颜色
> 一句话：按粒子年龄乘一个颜色/曲线，做出「渐变消失」。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把当前颜色**乘**上一个系数。它是 Initialize Particle 给出的「基础色」之上的第二层，不会覆盖初始色。

> **什么时候用**：火花由亮变暗、烟雾淡出、受击闪白、按速度变色。想「颜色从 A 渐变到 B」用它，不要用 Add/Set Color。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按倍数缩放粒子颜色（含 Alpha）。
> **英文原文**：Scales the particle color (including alpha) by a factor.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Scale Mode（三种模式）

<details>
<summary>展开：Scale Mode（三种模式）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **RGB and Alpha Separately** | RGB 和透明度分开控制。做「颜色不变、只淡出」最常用（出现 `Scale RGB`、`Scale Alpha`，默认 (1,1,1) / **1**） |
| **RGBA Together** | 一次给四个通道的倍率（出现 `Scale RGBA`，默认 **(1,1,1,1)**） |
| **RGBA Linear Color Curve** | 用颜色曲线按年龄采样，做复杂渐变（出现 `Linear Color Curve`、`Curve Index`） |

#### 3.1.1 字段细节

<details>
<summary>展开：字段细节</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Scale RGB** | RGB 倍率 | RGB 三通道的缩放倍率 | **(1,1,1)** | — | ▢ | (1,1,1) 不变；(0,0,0) 变黑；大于 1 会提亮甚至过曝 |
| **Scale Alpha** | Alpha 倍率 | 透明度的缩放倍率 | **1** | — | ▢ | 1 不变，0 完全透明（粒子消失）；调小逐渐淡出 |
| **Scale RGBA** | 四通道倍率 | 第二个模式下 RGB 与 Alpha 的合并倍率 | **(1,1,1,1)** | — | ▢ | 四通道一起缩放，调小整体变暗变透明 |
| **Linear Color Curve** | 颜色曲线 | 按年龄采样颜色的曲线 | — | — | — | 换曲线改变颜色随年龄的变化；X 轴通常是 `Normalized Age` |
| **Curve Index** | 曲线索引 | 多曲线时取哪一条 | **0** | — | — | 换索引改用另一条曲线 |

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火花由亮变暗 | Scale RGB 从 (2,2,2) 降到 (0.2,0.2,0.2)，接 Normalized Age 曲线 |
| 烟雾淡出 | Scale Alpha 从 1 降到 0 |
| 受击闪白 | Scale RGB 瞬间给 (3,3,3)，配短脉冲曲线 |
| 按生命渐变色 | Scale Mode = Curve，Linear Color Curve 拉一条从亮黄到暗红的渐变 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **它是「乘」不是「设」**：基础色是黑的（0,0,0），乘任何值还是黑。基础色要在 Initialize Particle 里给。
- **Scale > 1 会过曝**：HDR 下亮度会溢出，一般 1–2 就够。
- **Alpha 忘了降**：粒子到寿命时突然消失，就是没有淡出曲线。
- **曲线 X 轴**：用 `Particles.NormalizedAge` 才能按生命进度走，用 `Emitter.Age` 会按发射器时间走。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 基础色在 Initialize Particle 给了吗？
2. Alpha 的淡出曲线接了吗？
3. 曲线横轴用的是 Normalized Age 吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Scale Color             （无 tab、无折叠分组）
├─ Scale Mode           RGB and Alpha Separately / RGBA Together / RGBA Linear Color Curve
├─ RGB and Alpha Separately：Scale RGB (1,1,1) / Scale Alpha 1
├─ RGBA Together：Scale RGBA (1,1,1,1)
└─ RGBA Linear Color Curve：Linear Color Curve / Curve Index

【文档结构】
A15 · 颜色缩放 Scale Color
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Scale Mode（三种模式）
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
| Scale Mode | 缩放模式 | Enum | `RGB and Alpha Separately` / `RGBA Together` / `RGBA Linear Color Curve` | RGB and Alpha Separately | — |
| Module.Scale RGB | RGB 倍率 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1,1,1) | ▢ |
| Module.Scale Alpha | Alpha 倍率 | Float | 常数 / 动态输入 | 1 | ▢ |
| Module.Scale RGBA | 四通道倍率 | Linear Color | — | (1,1,1,1) | ▢ |
| Module.Linear Color Curve | 颜色曲线 | Curve | — | — | — |
| Module.Curve Index | 曲线索引 | Int | — | 0 | — |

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

> **编号 A15** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A14 Collision](A14_碰撞_Collision.md) ｜ 下一篇 [A16 InitialMeshOrientation](A16_初始网格朝向_InitialMeshOrientation.md)
