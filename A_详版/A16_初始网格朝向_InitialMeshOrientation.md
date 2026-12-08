# A16 · 初始网格朝向 Initial Mesh Orientation

> 路径 `/Niagara/Modules/Spawn/Orientation/V3/InitialMeshOrientation` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / Event · Add 分组 朝向
> 一句话：给模型一个**出生朝向**。用 Mesh Renderer 时才有意义。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：决定 Mesh 粒子出生时哪根轴朝哪个方向。它只设**初始**朝向，后续旋转靠 `18 Update Mesh Orientation` 或 `Mesh Rotation Rate`。

> **什么时候用**：模型需要「顺着某个方向摆正」时——碎片按速度摆、光柱按法线立起来。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：设置粒子的初始网格朝向。
> **英文原文**：Sets the initial mesh orientation of particles.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Mesh Orientation Mode** | 朝向模式 | 决定初始朝向怎么产生 | **System** | — | — | `Random` 每粒子随机初始角度；`System` 用下面的向量设定 |
| **Orientation Vector** | 朝向向量 | 朝向的目标方向 | **(1, 0, 0)** | — | — | 改变模型对准的方向；模型对应轴会转到这个向量上 |
| **Mesh Axis To Orient** | 模型被对齐的轴 | 模型上用来对准朝向向量的那根轴 | **(1, 0, 0)** | — | — | 换轴会改变模型摆放姿态（填错常差 90°） |
| **Rotation Coordinate Space** | 旋转坐标空间 | 叠加旋转按哪个坐标空间解释（勾选框 `Use Rotation Vector` 画在本行左侧，勾上才生效） | **Mesh** | `Simulation` / `World` / `Local` / `Mesh` | ▢ | `Simulation` = 跟模拟空间；`World` = 世界坐标；`Local` = 发射器本地；`Mesh` = 网格本地 |
| **Orientation Coordinate Space** | 朝向坐标空间 | 朝向向量按哪个坐标空间解释 | **Simulation** | `Simulation` / `World` / `Local` | — | `Simulation` = 跟模拟空间；`World` = 世界坐标；`Local` = 发射器本地 |
| **Orientation Matrix** | 朝向矩阵 | 直接用矩阵指定朝向 | — | — | — | 换矩阵即换整体朝向（高级，一般由蓝图/参数接入） |
| **Orientation Quaternion** | 朝向四元数 | 用四元数指定朝向 | **(0,0,0,1)** | — | — | 换四元数即换整体朝向（高级） |
| **Random Seed** | 随机种子 | Random 模式下随机朝向的种子 | **1**（高级） | — | 高级 | 换种子得到另一组随机朝向；同种子结果可复现 |

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 碎片随机朝向 | Mesh Orientation Mode = Random |
| 模型 +X 朝速度 | Orientation Vector 绑 `Particles.Velocity`，Mesh Axis To Orient (1,0,0) |
| 倒插在地面的钉子 | Mesh Axis To Orient (0,0,1)，Orientation Vector (0,0,1)，配合法线 |
| 所有模型统一角度 | Use Rotation Vector 勾上，Rotation 填角度 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **用 Sprite 渲染器时整组无效**：只对 Mesh Renderer 生效。
- **Mesh Axis To Orient 搞反**：模型本身哪根轴是「正前方」要看模型，填错会转 90°。
- **Coordinate Space 选错**：Local 时跟着发射器转，World 时固定。
- **这是初始值**：后续有 Update Mesh Orientation / Mesh Rotation Rate 会覆盖。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 用的是 Mesh Renderer 吗？
2. 模型的哪根轴是正面？Mesh Axis To Orient 对了吗？
3. 后续还有模块在改朝向吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Initial Mesh Orientation  （无 tab、无折叠分组）
├─ Mesh Orientation Mode     （Random / System / ...）
├─ Orientation Vector       (1,0,0)
├─ Mesh Axis To Orient      (1,0,0)
├─ Use Rotation Vector      ☐ → Rotation (0,0,0) / Rotation Coordinate Space
├─ Orientation Coordinate Space
└─ 高级：Orientation Matrix / Quaternion / Random Seed

【文档结构】
A16 · 初始网格朝向 Initial Mesh Orientation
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

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Mesh Orientation Mode | 朝向模式 | Enum | `Random` / `System` 等（来自 `ENiagara_MeshOrientationOptions`） | System | — |
| Module.Orientation Vector | 朝向向量 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1,0,0) | — |
| Module.Mesh Axis To Orient | 模型被对齐的轴 | Vector 3f | — | (1,0,0) | — |
| Use Rotation Vector | 使用旋转向量 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Rotation | 旋转 | Vector 3f | — | (0,0,0) | — |
| Rotation Coordinate Space | 旋转坐标空间 | Enum | `Simulation` / `World` / `Local` / `Mesh` | Mesh | ▢ |
| Orientation Coordinate Space | 朝向坐标空间 | Enum | `Simulation` / `World` / `Local` | Simulation | — |
| Module.Orientation Quaternion | 朝向四元数 | Vector 4f | — | (0,0,0,1) | — |
| Module.Random Seed | 随机种子 | Int（高级） | — | 1 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A17 更新网格朝向](A17_更新网格朝向_UpdateMeshOrientation.md) —— 正文「Update Mesh Orientation」，见 §1 用途
- [B174 网格旋转速率](../B_基础版/B174_网格旋转速率_MeshRotationRate.md) —— 正文「Mesh Rotation Rate」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A16** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A15 ScaleColor](A15_颜色缩放_ScaleColor.md) ｜ 下一篇 [A17 UpdateMeshOrientation](A17_更新网格朝向_UpdateMeshOrientation.md)
