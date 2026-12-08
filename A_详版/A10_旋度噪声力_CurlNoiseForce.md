# A10 · 旋度噪声力 Curl Noise Force

> 路径 `/Niagara/Modules/Update/Forces/V2/CurlNoiseForce` · 可用阶段 **⑥ 粒子更新（Particle Update）**（也允许 ⑤ 粒子生成 / Event / ⑥ 粒子更新(模拟阶段)） · Add 分组 力
> 一句话：用噪声场推粒子，让运动不规律。自然感就靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：在空间里采样一个噪声场，给粒子一个**沿场流动**的推力。它不会把粒子推开或吸过来，只让它们「乱得自然」。

> **什么时候用**：烟、雾、火焰边缘、魔法粒子。想要方向性湍流用 `Vector Noise Force`，想要整体流动用 `Wind Force`。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：用旋度噪声场给粒子施加力，产生自然的湍流运动。
> **英文原文**：Applies force from a curl noise field to create natural turbulence.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Noise Strength / Frequency / Quality（核心三项）

<details>
<summary>展开：Noise Strength / Frequency / Quality（核心三项）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Noise Strength** | 噪声强度 | 噪声场施加的推力大小 | **10** | — | — | 10 很轻，50–200 才看得出明显翻滚；上千会把粒子打散成噪点 |
| **Noise Frequency** | 噪声频率 | 噪声的尺度，决定涡旋多大 | **50** | — | — | 数值越大涡旋越细碎，越小流动越平缓；50 属于中等 |
| **Noise Quality / Cost** | 噪声质量 | 噪声采样的精度 | **Baked (High)** | `Baked (Low)` / `Baked (Medium)` / `Baked (High)` / `Evaluated (Ultra)` | — | `Baked (Low/Medium/High)` = 预计算噪声，越来越顺滑但越来越占内存；`Evaluated (Ultra)` = 实时算，最顺最贵 |

> 这两个数是配合用的：**Strength 决定「推多狠」，Frequency 决定「涡多大」**。只加 Strength 不加 Frequency，粒子会被整团推走而不是打旋。

</details>

### 3.2 Mask Curl Noise / Pan Noise / Bias Noise（遮罩与偏置，可选）

<details>
<summary>展开：Mask Curl Noise / Pan Noise / Bias Noise（遮罩与偏置，可选）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Mask Curl Noise** | 遮罩旋度噪声 | 让力只在锥形范围内生效（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上才按锥遮罩；出现的字段见 2.1 |
| **Pan Noise Field** | 平移噪声场 | 噪声场随时间平移的速度向量 | **(0, 0, 0)** | — | ▢ | 勾上做出「风在流动」的感觉，数值是平移速度 |
| **Bias Noise Field** | 偏置噪声场 | 给噪声加方向偏置的向量 | **(0, 0, 0)** | — | ▢ | 勾上让整体往某边偏，数值是偏置方向 |

#### 3.2.1 Mask Curl Noise 勾选后出现

<details>
<summary>展开：Mask Curl Noise 勾选后出现</summary>

> 当 **Mask Curl Noise 勾选（= 真）** 时出现（见 0E 机制二）。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Curl Noise Cone Mask Axis** | 遮罩锥轴 | 遮罩锥的朝向 | **(0, 0, 0)** | — | Mask Curl Noise = 勾选 | 改方向就改锥口朝哪；默认 (0,0,0) |
| **Curl Noise Cone Mask Angle** | 遮罩锥角 | 遮罩锥的开角 | **45** | — | Mask Curl Noise = 勾选 | 调大锥形范围更宽 |
| **Curl Noise Cone Mask Falloff Angle** | 遮罩衰减角 | 遮罩锥边缘的过渡角 | **45** | — | Mask Curl Noise = 勾选 | 调大锥边缘过渡更柔和 |

</details>

</details>

### 3.3 Coordinate Space / Random Seed / Randomize Noise Sample（高级项）

<details>
<summary>展开：Coordinate Space / Random Seed / Randomize Noise Sample（高级项）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Coordinate Space** | 坐标空间 | 噪声场按世界还是局部采样 | **World** | — | — | Local 时发射器一动噪声跟着动 |
| **Random Seed** | 随机种子 | 固定噪声分布，用来复现同一套噪声 | **11** | — | 高级 | 调参对比时固定它；换种子就换一套噪声图案 |
| **Randomize Noise Sample** | 逐粒子随机采样 | 每颗粒子采不同位置 | 开 | — | — | 关掉会整团同步动 |
| **Write to Intrinsic Parameters** | 写入内置属性 | 把计算结果写回内置属性 | 开 | — | — | 关掉结果只留在本模块，不写回属性 |
| **Scale Curl Lookup By Engine Owner Scale** | 按拥有者缩放噪声采样 | 噪声采样是否跟随拥有者缩放 | 开 | — | — | 关掉则不受拥有者缩放影响 |
| **Randomization Vector** | 随机化向量 | 每颗粒子采样点的偏移量 | **(0.65, 0.125, 0.37)** | — | 高级 | 改数值就改采样偏移的分布 |
| **Debug Every N Particles / Force Line Length** | 每N粒子调试 / 力线长度 | 调试可视化：每隔几颗粒子画一条力线、力线画多长 | 8 / 5 | — | — | 数值调小画得更密，调大更稀 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 轻烟飘动 | Strength 20、Frequency 30，配 Drag 1.0 |
| 火焰翻滚 | Strength 120、Frequency 80 |
| 魔法粒子乱舞 | Strength 300、Frequency 150，开 Pan Noise |
| 只在一个锥里乱 | 开 Mask Curl Noise，Cone Mask Angle 30 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Strength 与 Frequency 要一起调**：只加一边会变成「整团被推走」或「完全看不出变化」。
- **必须配合 `Solve Forces And Velocity`**：不加它，力只写进属性，不会变成速度。
- **Coordinate Space = Local** 时，发射器旋转会让噪声场跟着转，看起来像「风跟着物体走」。
- **开销**：噪声采样是 GPU 大头，粒子多时优先降 Quality。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 后面有没有 `Solve Forces And Velocity`？
2. Strength / Frequency 是不是一起调的？
3. 需要方向性吗？要方向就换 Vector Noise / Wind。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Curl Noise Force        （无 tab、无折叠分组）
├─ Noise Strength       10
├─ Noise Frequency      50
├─ Noise Quality / Cost 4 项（默认 Baked (High)）
├─ Mask Curl Noise      ☐ → Cone Mask Axis / Angle / Falloff Angle
├─ Pan Noise            ☐ → Pan Noise Field
├─ Bias Noise           ☐ → Bias Noise Field
└─ 高级：Coordinate Space / Random Seed / Randomize Noise Sample / Write to Intrinsic Parameters / 调试项

【文档结构】
A10 · 旋度噪声力 Curl Noise Force
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Noise Strength / Frequency / Quality（核心三项）
   │  ├─ 3.2 Mask Curl Noise / Pan Noise / Bias Noise（遮罩与偏置，可选）
   │  └─ 3.3 Coordinate Space / Random Seed / Randomize Noise Sample（高级项）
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

> 依据 0E 机制二：Cone Mask 三行（Axis / Angle / Falloff Angle）同受 `Mask Curl Noise` 控制，勾上才出现。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Noise Strength | 噪声强度 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 10 | — |
| Module.Noise Frequency | 噪声频率 | Float | — | 50 | — |
| Noise Quality / Cost | 噪声质量 | Enum（4 项） | `Baked (Low)` / `Baked (Medium)` / `Baked (High)` / `Evaluated (Ultra)` | Baked (High) | — |
| Mask Curl Noise | 锥形遮罩 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Curl Noise Cone Mask Axis | 遮罩锥轴 | Vector 3f | — | (0,0,0) | ▢ |
| Module.Curl Noise Cone Mask Angle | 遮罩锥角 | Float | — | 45 | ▢ |
| Module.Curl Noise Cone Mask Falloff Angle | 遮罩衰减角 | Float | — | 45 | ▢ |
| Pan Noise | 噪声平移 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Pan Noise Field | 平移场 | Vector 3f | — | (0,0,0) | ▢ |
| Bias Noise | 噪声偏置 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Bias Noise Field | 偏置场 | Vector 3f | — | (0,0,0) | ▢ |
| Coordinate Space | 坐标空间 | Enum（高级） | `Simulation` / `World` / `Local` | World | — |
| Module.Random Seed | 随机种子 | Int（高级） | — | 11 | 高级 |
| Randomize Noise Sample | 逐粒子随机采样 | Bool（高级） | 勾选 / 不勾选 | 开 | — |
| Write to Intrinsic Parameters | 写入内置属性 | Bool（高级） | 勾选 / 不勾选 | 开 | — |
| Module.Randomization Vector | 随机化向量 | Vector 3f（高级） | — | (0.65,0.125,0.37) | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A09 阻力](A09_阻力_DragForce.md) —— 正文「Drag」，见 §4 调参参考
- [A13 求解力与速度](A13_求解力与速度_SolveForcesAndVelocity.md) —— 正文「Solve Forces And Velocity」，见 §4 调参参考
- [B102 风力](../B_基础版/B102_风力_WindForce.md) —— 正文「Wind」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A10** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A09 DragForce](A09_阻力_DragForce.md) ｜ 下一篇 [A11 AccelerationForce](A11_加速度_AccelerationForce.md)
