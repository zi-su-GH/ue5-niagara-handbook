# B174 · 网格旋转速率 Mesh Rotation Rate

> 路径 `/Niagara/Modules/Update/Orientation/MeshRotationRate` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 朝向
> 一句话：（引擎未提供官方描述，以 §1 用途为准）
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：让 Mesh 自己转，做碎片翻滚、飞刀旋转。它只写角速度，最终朝向要由 `Update Mesh Orientation` 合成。

> **什么时候用**：属于「Orientation」组，可用阶段 ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)。遇到与「Orientation」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> 自动生成条目，官方说明待补。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 常用配法

<details>
<summary>展开：常用配法</summary>

> 碎片翻滚：绕一个轴给 90–360 °/s；三轴同值等于绕对角轴转。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 转了但朝向不变 → 缺 `Update Mesh Orientation`。
- 一帧转 180° 以上会闪烁。
- 没有初始朝向时，起始角度是随机的。

</details>

### 4.3 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个模块解决的是我当前的问题，还是「看起来该用」？
2. 它放对阶段了吗？（放错阶段引擎会拒绝，见 0A 全阶段总览）
3. 加完前后截帧对比，效果真的变了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 补充说明

<details>
<summary>展开：补充说明</summary>

> 面板可调项 **5** 个（已剔除内部变量）。

</details>

### 5.2 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Yaw | 偏航 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 绕竖轴旋转角度 |
| Module.Pitch | 俯仰 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 绕横轴旋转角度 |
| Module.Roll | 滚转 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 绕前轴旋转角度 |
| Module.Rotation Rate | 旋转速率 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 每秒转多少度 |
| Module.Coordinate Space | 坐标空间 | Enum | `World` / `Local` / `Simulation` | 世界 / 局部 / 模拟空间，决定方向与位置按哪个空间算 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B174** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B173 InitialMeshRotationRate](B173_初始网格旋转速率_InitialMeshRotationRate.md) ｜ 下一篇 [B175 OrientMeshToCamera](B175_网格看向相机_OrientMeshToCamera.md)
