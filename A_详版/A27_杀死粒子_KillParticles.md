# A27 · 杀死粒子 Kill Particles

> 路径 `/Niagara/Modules/Update/Lifetime/KillParticles` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / **⑥ 粒子更新** / Event / ⑥ 粒子更新(模拟阶段) · Add 分组 销毁
> 一句话：满足条件就删粒子。不加它，粒子会一直堆到性能崩。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把 `Kill Particles` 输入为真的粒子立刻删掉。是条件式清场的最直接手段。

> **什么时候用**：碰到障碍就消失、超出范围就删、受击立刻清。`03 Particle State` 管「自然老死」，这个管「主动杀」。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：杀死输入为真的粒子。
> **英文原文**：Kills particles where the input is true.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Kill Particles（杀死条件）

<details>
<summary>展开：Kill Particles（杀死条件）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0**（不杀） |
| 类型 | Float / 布尔语义：0 = 假，非 0 = 真 |

改了会怎样：

- **0**：什么都不做（默认值）。
- **1**：杀掉所有粒子（如果直接填常数 1，模块一运行就全清）。
- 接动态输入：绑一个条件表达式，比如「位置 Z < 0」「距离相机 > 5000」，按条件杀。

> 它是**输入引脚**而不是「勾选框」——数值框右边可以接动态输入，这是它的用法核心。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 掉到地面以下就删 | Kill Particles 绑 `Particles.Position.Z < 0` 的布尔结果 |
| 超出距离就删 | 绑距离比较 |
| 碰到障碍就删 | 绑碰撞事件属性 |
| 立即清场 | 直接填 1（但通常想要的是 `Emitter State` 的 Kill / Complete） |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认 0**：不加条件就什么也不做。
- **直接填 1 会全灭**：调试时别手滑填常数 1。
- **和 Particle State 的 Kill 重复**：自然死亡交给 Particle State，条件删除交给它，别两处都设。
- **Event 段里用**：可以接 `Receive Event` 的属性，做「收到事件就杀」。
- **位置要在逻辑之后**：先算条件，最后放 Kill，否则用的是上一帧的值。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Kill 输入绑了什么条件？
2. 和 Particle State 的自然死亡分工清楚吗？
3. 模块顺序对吗？条件算完才杀。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Kill Particles          （无 tab、无折叠分组，只有一行）
└─ Kill Particles       0

【文档结构】
A27 · 杀死粒子 Kill Particles
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Kill Particles（杀死条件）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 模块图只有 2 个变量，另一个 `DataInstance.Alive` 是内部变量。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Kill Particles | 杀死条件 | Float（布尔语义） | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A02 发射器状态](A02_发射器状态_EmitterState.md) —— 正文「Emitter State」，见 §4 调参参考
- [A03 粒子状态](A03_粒子状态_ParticleState.md) —— 正文「Particle State」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A27** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A26 SubUVAnimation](A26_序列帧动画_SubUVAnimation.md) ｜ 下一篇 [29 CalculateLinkConstraint](../B_基础版/B001_连杆约束_CalculateLinkConstraint.md)
