# A17 · 更新网格朝向 Update Mesh Orientation

> 路径 `/Niagara/Modules/Update/Orientation/V3/UpdateMeshOrientation` · 可用阶段 **⑥ 粒子更新（Particle Update）** / Event / ⑥ 粒子更新(模拟阶段) · Add 分组 朝向
> 一句话：每帧更新 Mesh 的朝向。默认让模型面朝速度方向——飞刀、箭、子弹靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把模型的朝向按「速度 / 自定义方向 / 角速度」每帧更新。它是 `17 Initial Mesh Orientation` 的 Update 版，但两者可以只用一个。

> **什么时候用**：飞刀顺飞行方向、碎片翻滚、箭矢插地、模型始终面向镜头。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：更新粒子的网格朝向。
> **英文原文**：Updates the mesh orientation of particles.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Orientation Method（选方法）

<details>
<summary>展开：Orientation Method（选方法）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **默认（第一项）** | 用 `Rotation Vector` + `Rotation Rate` + `Facing Direction` 这一整套，最常用 |
| **多向量方法** | 展开 Facing / Side / Up 三个方向向量，可分别绑不同属性 |
| **其它** | 源码枚举 `ENiagara_UpdateMeshOrientationMode`，含旋转速率 / 面朝向量等变体 |

> 这一项决定下面出现哪些字段。默认方法下最该关注的是 Facing Direction 和 Rotation Rate。

</details>

### 3.2 Rotation Vector / Rotation Rate / Facing Direction（默认方法的主要字段）

<details>
<summary>展开：Rotation Vector / Rotation Rate / Facing Direction（默认方法的主要字段）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Vector** | 旋转轴 | 绕哪根轴旋转 | **(1, 0, 0)** | — | — | 换轴改变旋转方向 |
| **Rotation Rate** | 旋转速率 | 每秒转多少度 | **1** | — | — | 0 = 不转，调大转得更快；90–360 做碎片翻滚 |
| **Facing Direction** | 朝向向量 | 模型正面要朝向的方向 | **(1, 0, 0)** | — | — | 换绑定的向量改变模型面朝方向；绑 `Particles.Velocity` 就顺着飞向 |
| **Side Direction** | 侧向向量 | 模型侧面的朝向（多向量方法用） | **(0, 1, 0)** | — | — | 换向量改变侧面朝向 |
| **Up Direction** | 上方向量 | 模型顶部的朝向（多向量方法用） | **(0, 0, 1)** | — | — | 换向量改变顶部朝向 |
| **Facing Interpolation** | 朝向插值 | 是否让朝向变化平滑过渡（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上朝向平滑转向，数值控制过渡快慢；不勾直接跳变 |
| **Stabilization Mode** | 稳定模式 | 用哪种方式稳定朝向 | **Orient To Vector(s)** | `Rotation Rate` / `Orient To Vector(s)` / `Orient to Position` / `Flight Orientation` / `Rolling Orientation` | — | `Rotation Rate` = 按角速度转；`Orient To Vector(s)` = 对齐到方向向量；`Orient to Position` = 看向某点；`Flight Orientation` = 飞行姿态；`Rolling Orientation` = 翻滚姿态 |
| **Mesh Radius Calculation Method** | 网格半径计算方式 | 自动计算网格半径的方法 | **Maximum Axis** | `Bounds` / `Minimum Axis` / `Maximum Axis` | — | `Bounds` = 包围盒对角线一半（最大）；`Minimum Axis` = 最小轴（最细）；`Maximum Axis` = 最大轴 |
| **Surface Normal** | 表面法线 | 贴地对齐时参照的法线方向 | **(0, 0, 1)** | — | — | 换法线改变模型贴地姿态 |
| **Banking Angle Min / Max** | 倾斜角 | 转弯时允许的倾斜角度范围 | **(-10, 10)** | — | — | 范围越大转弯倾斜越明显；调小更平 |
| **Velocity Orientation Convergence Rate** | 速度朝向收敛速率 | 朝向追上速度方向的快慢 | **0** | — | — | 调大更快对准速度；0 不额外收敛 |
| **Upright Roll Correction Speed** | 直立滚转校正速度 | 自动回正到直立的速度 | **0** | — | — | 调大回正更快；0 不校正 |
| **Mesh Renderer Index** | 渲染器索引 | 多 Mesh 渲染器时指定用哪一个 | **0** | — | — | 换索引改用另一个渲染器（0 = 第一个） |

</details>

### 3.3 高级项

<details>
<summary>展开：高级项</summary>

`Delta Time`（引擎提供）、`Write to Orientation`、`Override Quat` + `Override Incoming Orientation`、`Reference Axis Vector`、`Facing / Side / Up Coordinate Space` 等。默认不用动。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 飞刀顺飞向 | Facing Direction 绑 `Particles.Velocity`，Rotation Rate 0 |
| 碎片翻滚 | Rotation Rate 90–360，Rotation Vector 给随机轴 |
| 平滑转身 | 开 Facing Interpolation，Rate 2–5 |
| 贴地碎片 | Surface Normal 绑碰撞法线，开 Stabilization |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Binder 要对**：飞刀绑 Velocity，绑成 Position 会朝原点。
- **Orientation Method 一换，字段全变**：先确认模式再找参数。
- **默认 Rotation Rate = 1**：几乎看不出转，要翻滚得调到 90+。
- **和 Mesh Rotation Rate 同时写朝向会打架**：两者选一个。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Orientation Method 选对了吗？
2. Facing Direction 绑的是什么？Velocity 还是别的？
3. 还需要 `Initial Mesh Orientation` 吗？通常只用一个。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Update Mesh Orientation  （无 tab、无折叠分组）
├─ Orientation Method        默认 / 多向量 / ...
├─ 默认方法：Rotation Vector / Rotation Rate / Facing Direction 等
├─ Stabilization Mode        默认
├─ Mesh Radius Calculation Method
└─ 高级：Delta Time / Write to Orientation / Override Quat / 各 Coordinate Space

【文档结构】
A17 · 更新网格朝向 Update Mesh Orientation
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Orientation Method（选方法）
   │  ├─ 3.2 Rotation Vector / Rotation Rate / Facing Direction（默认方法的主要字段）
   │  └─ 3.3 高级项
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 这个模块字段极多，大部分随 `Orientation Method` 展开。先掌握默认那套。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Orientation Method | 朝向方法 | Enum | `Rotation Rate` / `Orient To Vector(s)` / `Orient to Position` / `Flight Orientation` / `Rolling Orientation` | Rotation Rate | — |
| Module.Rotation Vector | 旋转轴 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1,0,0) | — |
| Module.Rotation Rate | 旋转速率 | Float | — | 1 | — |
| Module.Facing Direction | 朝向向量 | Vector 3f | — | (1,0,0) | — |
| Module.Side Direction | 侧向向量 | Vector 3f | — | (0,1,0) | — |
| Module.Up Direction | 上方向量 | Vector 3f | — | (0,0,1) | — |
| Facing Interpolation | 朝向插值 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Facing Interpolation Rate | 插值速率 | Float | — | 1 | — |
| Stabilization Mode | 稳定模式 | Enum | `Rotation Rate` / `Orient To Vector(s)` / `Orient to Position` / `Flight Orientation` / `Rolling Orientation` | Orient To Vector(s) | — |
| Module.Banking Angle Min / Max | 倾斜角 | Vector 2D | — | (-10,10) | — |
| Module.Mesh Renderer Index | 渲染器索引 | Int | — | 0 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A16 初始网格朝向](A16_初始网格朝向_InitialMeshOrientation.md) —— 正文「Initial Mesh Orientation」，见 §1 用途
- [B174 网格旋转速率](../B_基础版/B174_网格旋转速率_MeshRotationRate.md) —— 正文「Mesh Rotation Rate」，见 §4 调参参考

</details>

<!-- footer-index -->

---

> **编号 A17** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A16 InitialMeshOrientation](A16_初始网格朝向_InitialMeshOrientation.md) ｜ 下一篇 [A18 DynamicMaterialParameters](A18_动态材质参数_DynamicMaterialParameters.md)
