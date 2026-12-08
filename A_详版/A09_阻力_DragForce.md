# A09 · 阻力 Drag

> 路径 `/Niagara/Modules/Update/Forces/Drag` · 可用阶段 **⑥ 粒子更新（Particle Update）** / ⑥ 粒子更新(模拟阶段) · Add 分组 力
> 一句话：给粒子加一个与速度反向的力，让它慢下来。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每帧按比例削减速度（和/或角速度）。没有它，重力和风力会让粒子无限加速；有了它，速度会收敛到一个终端值。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：直接对粒子速度和/或角速度施加阻力，与质量无关；累加到 Transient.PhysicsDrag 和 Transient.PhysicsRotationalDrag，分别由 Solve Forces and Velocity 和 Solve Rotational Forces And Velocity 应用。
> **英文原文**：Applies Drag directly to particle velocity and/or rotational velocity, irrespective of Mass. Accumulates into Transient.PhysicsDrag and Transient.PhysicsRotationalDrag which are applied in Solve Forces and Velocity and Solve Rotational Forces And Velocity, respectively.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Drag 组

<details>
<summary>展开：Drag 组</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Drag** | 线性阻力 | 削减平动速度的比例 | **1.0** | — | ▢ | 见下表 |
| **Rotational Drag** | 旋转阻力 | 削减角速度的比例 | **1.0** | — | ▢ | 调大旋转衰减更快，粒子不再打转 |

Drag 数值手感：

| 数值 | 手感 |
|---|---|
| 0 | 无阻力，速度一直累加（重力下会无限加速） |
| 0.1–0.3 | 轻微空气阻力，火星、碎片自然减速 |
| 0.5–1.5 | 明显阻力，烟、雾扩散后停住 |
| 3–8 | 几乎立刻停，做「粘稠」「水中」 |

> 它是**每秒削减比例**，不是固定减速度：速度越快，削得越多。所以重力和 Drag 一起用时，会稳定在一个终端速度，而不是停住。

</details>

### 3.2 Mass 组（高级）

<details>
<summary>展开：Mass 组（高级）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Ignore Mass** | 忽略质量 | 阻力是否无视粒子质量 | **勾选** | — | 高级 | 勾上时所有粒子阻力一致；取消后重的粒子减速慢、轻的减速快 |

> 默认勾选 = 官方说明里"irrespective of Mass"的来源。取消勾选后阻力效果会按粒子质量加权。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火星飞散后减速 | Drag 0.3 + Gravity -980 |
| 烟雾缓慢飘 | Drag 1.0 + Gravity -50 + Curl Noise |
| 水下/粘稠 | Drag 5 |
| 子弹不受影响 | Drag 0（或干脆不加这个模块） |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Drag 默认 1.0 不是「关」**：新加就有阻力，做高速粒子要先确认。
- **它不改变方向**，只削速度大小；要改方向用 Curl Noise / Vortex。
- **和 Gravity 同时用**会到终端速度，不是一直加速也不是停住。
- **多个 Drag 模块会叠加**，不是取最大。
- **Ignore Mass 取消后**阻力跟质量挂钩，轻粒子先停、重粒子后停。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 粒子该减速还是该一直飞？要不要 Drag。
2. 数值量级对不对？（0.3 轻微，5 几乎停）
3. 有重力时，终端速度是不是你想要的速度？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Drag
├─ Drag 组
│  ├─ Drag                1.0   （勾选框 Use Linear Drag 画在本行左侧）
│  └─ Rotational Drag     1.0   （勾选框 Use Rotational Drag 画在本行左侧）
└─ Mass 组（高级）
   └─ Ignore Mass         勾选

【文档结构】
A09 · 阻力 Drag
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Drag 组
   │  └─ 3.2 Mass 组（高级）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 面板分两个折叠组：**Drag**（线性 + 旋转阻力）和 **Mass**（高级，控制是否忽略质量）。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Drag | 线性阻力 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1.0 | ▢ |
| Module.Rotational Drag | 旋转阻力 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1.0 | ▢ |
| Module.Ignore Mass | 忽略质量 | Bool | 勾选框 | 勾选 | 高级 |
| Use Linear Drag | 启用线性阻力 | Bool（勾选框） | 勾选框 | 勾选 | ▢ |
| Use Rotational Drag | 启用旋转阻力 | Bool（勾选框） | 勾选框 | 勾选 | ▢ |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A08 重力](A08_重力_GravityForce.md) —— 正文「Gravity」，见 §4 调参参考
- [A10 旋度噪声力](A10_旋度噪声力_CurlNoiseForce.md) —— 正文「Curl Noise」，见 §4 调参参考
- [A13 求解力与速度](A13_求解力与速度_SolveForcesAndVelocity.md) —— 正文「Solve Forces and Velocity」，见 §2 官方说明
- [B101 涡旋力](../B_基础版/B101_涡旋力_VortexForce.md) —— 正文「Vortex」，见 §4 调参参考

</details>

<!-- footer-index -->

---

> **编号 A09** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A08 GravityForce](A08_重力_GravityForce.md) ｜ 下一篇 [A10 CurlNoiseForce](A10_旋度噪声力_CurlNoiseForce.md)
