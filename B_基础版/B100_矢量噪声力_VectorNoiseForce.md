# B100 · 矢量噪声力 Vector Noise Force

> 路径 `/Niagara/Modules/Update/Forces/VectorNoiseForce` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)** · Add 分组 Forces
> 一句话：给粒子一个带方向的噪声推力，做出「被风吹的湍流」。
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。

> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：给粒子一个带方向的噪声推力，做出「被风吹的湍流」。和 `Curl Noise Force` 的区别是它有方向偏置，能把整团粒子往一边带走。

> **什么时候用**：属于「Forces」组，可用阶段 ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(模拟阶段)。遇到与「Forces」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见 §5.1 字段表，坑与配法在 §4。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：向 Transient.PhysicsForce 注入随机噪声。

> **英文原文**：Introduce Random Noise into Transient.PhysicsForce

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

> 定向湍流：风沙 50–200 起步，频率 0.1–0.5；要卷动用 Curl Noise。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- 强度直接上千会把粒子打散成噪点。
- 频率太高像电视雪花，看不出「流」。
- 和 `Wind Force` 叠太猛，先算总强度。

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

### 5.1 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 面板可调项 **3** 个（已剔除内部变量）。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Random Noise Time Interval | 噪声随机间隔 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 多久换一次随机噪声 |
| Module.Use Random Noise Time Interval | 启用随机噪声间隔 | Bool | 勾选 / 不勾选 | 开关 |
| Module.Force Amount | 力大小 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 施加的力强度 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B100** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B099 SpringForce](B099_弹簧力_SpringForce.md) ｜ 下一篇 [B101 VortexForce](B101_涡旋力_VortexForce.md)