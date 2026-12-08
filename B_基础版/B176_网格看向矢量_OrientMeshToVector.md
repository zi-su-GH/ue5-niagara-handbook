# B176 · 网格看向矢量 Orient Mesh To Vector

> 路径 `/Niagara/Modules/Update/Orientation/OrientMeshToVector` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 朝向
> 一句话：（引擎未提供官方描述，以 §1 用途为准）
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：让模型的某根轴对准一个方向（通常是速度），做飞刀、箭、子弹的「顺飞向」。它是直接设定朝向，不走物理。

> **什么时候用**：属于「Orientation」组，可用阶段 ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)。遇到与「Orientation」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：（引擎未提供官方描述）

> **英文原文**：（无）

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

> 飞刀/箭顺速度：Vector To Orient 绑 `Particles.Velocity`。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 模型翻面 → Mesh Axis 选成了反向轴。
- 速度接近 0 时方向抖动，要加最小速度判断。
- 和 `Mesh Rotation Rate` 同时写朝向会互相覆盖。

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

### 5.2 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Override Quat | 覆盖四元数 | Bool | 勾选 / 不勾选 | 直接指定的朝向 |

</details>

### 5.3 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Look At Direction | 朝向方向 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 模型看向哪个方向 |
| Module.Override Incoming Orientation | 覆盖传入朝向 | Bool | 勾选 / 不勾选 | 开启后用本模块的朝向替换原有的 |
| Module.Override Quaternion | 覆盖四元数 | Bool | 勾选 / 不勾选 | 直接指定的朝向 |
| Module.Reference Axis Vector | 参考轴矢量 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 构建参考系的第二根轴，让朝向更稳定 |

</details>

### 5.4 元数据

<details>
<summary>展开：元数据</summary>

| 项 | 值 |
|---|---|
| Add 菜单分组 | Orientation |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Orientation/OrientMeshToVector` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B176** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B175 OrientMeshToCamera](B175_网格看向相机_OrientMeshToCamera.md) ｜ 下一篇 [B177 OrientMeshToVector](B177_网格看向矢量_OrientMeshToVector%28V2%29.md)
