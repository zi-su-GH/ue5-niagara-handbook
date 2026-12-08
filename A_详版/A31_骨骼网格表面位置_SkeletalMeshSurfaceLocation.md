# A31 · 骨骼网格表面位置 Skeletal Mesh Surface Location

> 路径 `/Niagara/Modules/Spawn/Location/SkeletalMeshSurfaceLocation` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 位置
> 一句话：从骨骼网格表面生成粒子，角色身上挂火、挂电、冒烟都靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：在骨骼网格的表面采样位置作为粒子的出生点，并可沿表面法线把粒子推开一点、继承网格自身的运动速度、再沿法线补一份向外飞的速度。三个数值各由一个行首勾选框控制，不勾时该数值不生效。

> **什么时候用**：角色燃烧、通电、冒寒气，让火焰/电弧贴着模型表面出生；需要表面采样时，用「沿法线外移」让粒子从皮肤上浮起来而不是陷进模型里；希望粒子跟着角色跑动时，打开速度继承。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：从骨骼网格表面生成粒子。
> **英文原文**：Spawn particles from the surface of a Skeletal mesh.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 出生位置偏移（Offset Spawn Position）

<details>
<summary>展开：出生位置偏移（Offset Spawn Position）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Offset Spawn Position Along Mesh Normal** | 沿网格法线偏移出生位置 | 沿采样点的表面法线把粒子往外推多远，让粒子浮在表面外而不是贴死或陷进去 | **1** | — | ▢ | 勾上后数值调大浮得更高、更不容易穿模；填 0 等于贴着表面出生；不勾时这项完全不起作用 |

</details>

### 3.2 出生速度（Inherit Velocity / Add Velocity From Mesh Normals）

<details>
<summary>展开：出生速度（Inherit Velocity / Add Velocity From Mesh Normals）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Inherit Velocity From Mesh Amount** | 继承网格速度倍率 | 粒子出生时继承骨骼网格运动速度的倍率 | **1** | — | ▢ | 勾上后倍率为 1 时粒子跟着网格一起动；调大跟得更紧，调小更飘；不勾则完全不带网格运动 |
| **Add Velocity Along Mesh Normals** | 沿网格法线添加速度 | 出生时沿表面法线再加一份速度，让粒子从表面向外喷出 | **1** | — | ▢ | 勾上后数值调大粒子沿法线飞得更快、散得更开；不勾则没有这份法线方向的速度 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火焰贴着角色表面烧 | 勾 `Enable Offset Spawn Position`，`Offset Spawn Position Along Mesh Normal` 给一个小正值 |
| 火星从表面向外迸出 | 勾 `Add Velocity From Mesh Normals`，调大 `Add Velocity Along Mesh Normals` |
| 火焰跟着角色跑动 | 勾 `Inherit Velocity`，`Inherit Velocity From Mesh Amount` 保持 1 |
| 角色站定、粒子只从原地冒 | 三个勾选框都不勾，三个数值都不生效 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **三个数值框默认不生效**：`Enable Offset Spawn Position` / `Inherit Velocity` / `Add Velocity From Mesh Normals` 三项默认都是不勾，勾选框画在对应数值行左侧。只改数值不勾框，等于没改。
- **法线外移不是万能的**：`Offset Spawn Position Along Mesh Normal` 沿表面法线推粒子，模型法线方向异常（反面、缩放非均匀）时外推方向也会跟着歪。
- **速度继承默认倍率为 1**：角色瞬移或高速冲刺时，勾上 `Inherit Velocity` 会让粒子继承这份运动，可能被甩出去；不想要跟动就别勾。
- **本模块只管出生**：它把出生位置和初速度写好就结束了，后续受力（重力、阻力、风）由更新段的力模块负责。
- **要按骨骼/插槽/顶点/三角面精确采样位置**：那类需求用 [A23 Skeletal Mesh Location](A23_骨骼网格位置_SkeletalMeshLocation.md)，本模块只暴露法线外移和两项速度相关设置。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 三个行首勾选框，哪几个真的勾上了？没勾的那一行数值不生效。
2. 粒子是贴着表面还是浮在外面？需要浮起来就勾 `Enable Offset Spawn Position` 并给 `Offset Spawn Position Along Mesh Normal` 一个正值。
3. 角色跑动或闪现时粒子跟不跟？跟的话勾 `Inherit Velocity`，但闪现可能被甩飞。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Skeletal Mesh Surface Location  （无 tab、无分组，SECTIONS[] 为空）
├─ Enable Offset Spawn Position        [勾选框] → 控制下面一行的数值
├─ Offset Spawn Position Along Mesh Normal    1
├─ Inherit Velocity                    [勾选框] → 控制下面一行的数值
├─ Inherit Velocity From Mesh Amount          1
├─ Add Velocity from Mesh Normals       [勾选框] → 控制下面一行的数值
└─ Add Velocity Along Mesh Normals            1

【文档结构】
A31 · 骨骼网格表面位置 Skeletal Mesh Surface Location
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 出生位置偏移（Offset Spawn Position）
   │  └─ 3.2 出生速度（Inherit Velocity / Add Velocity From Mesh Normals）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 3 个数值字段各带一个行首勾选框：勾选框是开关，右边数值只在勾上后生效（见 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)）。默认值见表格。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 本模块面板可调项共 6 个：3 个布尔勾选框 + 3 个数值字段。勾选框画在对应数值行左侧，故正文中不单列勾选框行，合并写在宿主行的显隐机制列。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Enable Offset Spawn Position | 启用出生位置偏移 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Offset Spawn Position Along Mesh Normal | 沿网格法线偏移出生位置 | Float | — | 1 | ▢ |
| Module.Inherit Velocity | 继承网格速度 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Inherit Velocity From Mesh Amount | 继承网格速度倍率 | Float | — | 1 | ▢ |
| Module.Add Velocity from Mesh Normals | 沿网格法线添加速度 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Add Velocity Along Mesh Normals | 沿网格法线添加速度大小 | Float | — | 1 | ▢ |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A06 添加速度](A06_添加速度_AddVelocity.md) —— 正文「Add Velocity」，见 §3 字段逐个说
- [A23 骨骼网格位置](A23_骨骼网格位置_SkeletalMeshLocation.md) —— 正文「Skeletal Mesh Location」，见 §4 调参参考

</details>

<!-- footer-index -->

---

> **编号 A31** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A30 ViewMask](A30_视野遮罩_ViewMask.md) ｜ 下一篇 → 回总表（这是最后一篇详版）
