# B195 · 缩放网格大小 Scale Mesh Size

> 路径 `/Niagara/Modules/Update/Size/ScaleMeshSize` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 大小
> 一句话：按缩放系数缩放 Spawn 段设定的初始 Mesh 尺寸
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：Mesh 渲染器专用的大小曲线，对应 Sprite 的 `Scale Sprite Size`。调错模块（调了 Sprite 版）在 Mesh 上完全没反应。

> **什么时候用**：属于「Size」组，可用阶段 ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)。遇到与「Size」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按缩放系数缩放 Spawn 段设定的初始 Mesh 尺寸。

> **英文原文**：Takes the initial mesh scale as set in the spawn script, and scales it by a scale factor.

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

> Mesh 版大小曲线：火球膨胀、碎片收缩。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 只改一个轴会把模型拉变形。
- 曲线末端不归位，粒子会「啪」地缩小。
- Mesh 渲染器下调 Sprite 版完全没变化。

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

> 面板可调项 **2** 个（已剔除内部变量）。

</details>

### 5.2 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Scale Factor | 缩放系数 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 乘在初始值上的倍数 |
| Module.Initial Mesh Scale | 初始网格缩放 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | Spawn 段设定的原始缩放，作为乘法基准 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B195** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B194 ApplyOwnerScaleToAttributes](B194_应用主缩放_ApplyOwnerScaleToAttributes.md) ｜ 下一篇 [B196 ScaleMeshSizeBySpeed](B196_按速度缩放网格大小_ScaleMeshSizeBySpeed.md)
