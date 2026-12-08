# A03 · 粒子状态 Particle State

> 路径 `/Niagara/Modules/Update/Lifetime/ParticleState` · 可用阶段 **⑥ 粒子更新（Particle Update）** · Add 分组 生命周期
> 一句话：管理粒子的年龄与死亡。5.x 里 **Update Age 已并入这个模块**，老的 Update Age 只是重定向别名。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每帧把 `Particles.Age += Engine.DeltaTime`，然后按勾选框决定：到寿命就杀、到寿命就归零重播、或永远不死。
> 同时算出 `Particles.NormalizedAge`（0 = 刚出生，1 = 活满一生），供各种曲线当时间轴用。

> **什么时候用**：Particle Update 阶段默认就应该有它。想让粒子「自然老死 / 循环 / 无限活着」，改的是这里，不是手动写 Kill。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：管理粒子年龄 / 生命。取当前 `Particles.Age`，每帧加上 `Engine.DeltaTime`；若开启生命循环且关闭「寿命到点杀死」，年龄超过 `Particles.Lifetime` 后会归零重播；若关闭「寿命到点杀死」，粒子无限活着；否则年龄超过寿命时粒子死亡。归一化年龄存进 `Particles.NormalizedAge`（0 = 出生，1 = 活满一生），方便做动画区间。
> **英文原文**：Manages Particle Age/Lifetime. Takes the current Particles.Age attribute and updates it by adding Engine.DeltaTime. If "Enable Particle Lifetime Looping" is set and "Kill Particles When Lifetime Has Elapsed" is unset then Particles.Age will wrap around to 0 after exceeding Particles.Lifetime. Else if "Kill Particles When Lifetime Has Elapsed" is disabled the particle lives indefinitely. Otherwise the particle is killed when Particles.Age exceeds Particles.Lifetime. A normalized version of Particles.Age is stored in Particles.NormalizedAge…

> 注：官方英文里的 `Enable Particle Lifetime Looping` 是旧叫法，面板上现在叫 **Loop Particles Lifetime**。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Particle State（三个勾选框 + 两个数据输入）

<details>
<summary>展开：Particle State（三个勾选框 + 两个数据输入）</summary>

#### 3.1.1 Kill Particles When Lifetime Has Elapsed（寿命到点杀死）

<details>
<summary>展开：Kill Particles When Lifetime Has Elapsed（寿命到点杀死）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☑ 勾选（✔ **默认**） | `Particles.Age > Particles.Lifetime` 时**删掉粒子**。正常火焰、烟雾、爆炸都靠它自然收尾 |
| ☐ 不勾 | 粒子**不会因寿命而死**，会一直活着，除非你手动用 `Kill Particles` 模块或让 Emitter 结束 |

> 这是这一组的主开关。勾上时下面两项显现，取消时隐藏。
> 显隐机制（0E）：本行是静态开关（机制一）；关掉它（= False）时 `Loop Particles Lifetime` 才出现（机制二）。

</details>

#### 3.1.2 Loop Particles Lifetime（循环粒子寿命）

<details>
<summary>展开：Loop Particles Lifetime（循环粒子寿命）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☐ 不勾（✔ 默认） | 不循环，年龄一直涨 |
| ☑ 勾选 | 年龄超过 `Lifetime` 后**归零重播**，粒子永远不死。曲线、序列帧、颜色变化会跟着从头来一遍 |

> **必须同时关掉第 1 项才生效**（官方说明里写得很清楚：Kill 开着时优先杀死，循环不会触发）。这是最容易配错的一对。
> 显隐机制（0E）：`Module.Loop Particles Lifetime` ← 寿命到点杀死粒子 = False 时出现（机制二）。

</details>

#### 3.1.3 Let Infinitely Lived Particles Die When Emitter Deactivates（发射器停用后无限生命粒子也死）

<details>
<summary>展开：Let Infinitely Lived Particles Die When Emitter Deactivates（发射器停用后无限生命粒子也死）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☐ 不勾（✔ 默认） | Emitter 停用时，无限寿命的粒子**继续存在**，要等手动 Kill |
| ☑ 勾选 | Emitter 一停用，这些无限寿命粒子**立刻清掉**，避免残留 |

> 只有「前两项都不让粒子死」时这一项才有意义——也就是你故意做了无限生命的粒子（如常驻光晕、拖尾锚点）。

</details>

#### 3.1.4 Lifetime / DeltaTime（两个数据输入行）

<details>
<summary>展开：Lifetime / DeltaTime（两个数据输入行）</summary>

| 行 | 实际来源 | 含义 | 改了会怎样 |
|---|---|---|---|
| **Lifetime** | 绿色「粒子」= `Particles.Lifetime` | 粒子的寿命长度（秒）。一般由 `01 Initialize Particle` 的 Lifetime 写入，这里只是读取显示 | 通常**不用动**；要改寿命去 Initialize Particle 改 |
| **DeltaTime** | 灰色「引擎」= `Engine.DeltaTime` | 每帧时间步长（秒），用来推进年龄 | **不要动**。改成固定值会让特效速度和帧率脱钩 |

> 这两个值在 UE 的 Data Interface 面板里显示为「已绑定的输入」，不是普通数字框——它们本身就是某处算出来的结果。想看动态输入怎么换，见 [0C 数据类型与动态输入](../00_总纲/0C_数据类型与动态输入.md)。
> 显隐机制（0E）：模块内部对应的 `Module.Lifetime` / `Module.DeltaTime` 为高级项（默认折叠）。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 正常粒子（活够就死） | Kill ☑（默认），Loop ☐ |
| 无限循环（如旋转光环） | Kill ☐ + Loop ☑ |
| 永生但发射器停就清 | Kill ☐ + Loop ☐ + Let Infinitely… ☑ |
| 手动控制死亡时机 | Kill ☐，然后在别处用 `Kill Particles` 模块 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Loop 和 Kill 同时开等于没开 Loop**：Kill 优先，粒子到寿命直接死。
- **关掉 Kill 但什么都没补**：粒子会真的一直活着，数量只增不减，时间久了掉帧。
- **DeltaTime 不要用固定值**：会破坏时间缩放（暂停、慢动作）和帧率无关性。
- **`NormalizedAge` 只在 Kill 开启时有 0→1 的意义**：循环模式下它会归零重来。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 粒子靠什么结束？Lifetime 到点死、循环、还是手动 Kill？
2. 开了 Loop 吗？那 Kill 是不是已经关掉？
3. 如果粒子永生，Emitter 停用时它们该留着还是清掉？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Particle State
├─ Kill Particles When Lifetime Has Elapsed   ☑（默认勾选）
├─ Loop Particles Lifetime                    ☐
├─ Let Infinitely Lived Particles Die When…    ☐
├─ Lifetime    ← 粒子 Lifetime    （数据输入，不是勾选框）
└─ DeltaTime   ← 引擎 DeltaTime   （数据输入，不是勾选框）

【文档结构】
A03 · 粒子状态 Particle State
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Particle State（三个勾选框 + 两个数据输入）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

- 前 3 行是**勾选框**，决定「什么时候死」。
- 后 2 行是**数据接线显示**：绿色「粒子」= `Particles.Lifetime`，灰色「引擎」= `Engine.DeltaTime`。右键可以改成动态输入，但一般不要动。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 模块图共 14 个变量；下表只列面板上的 5 行，已剔除 `Output.Module.FirstFrame`、`Transient.*` 等内部变量。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Kill Particles When Lifetime Has Elapsed | 寿命到点杀死 | Bool（静态开关） | 勾选 / 不勾选 | ✔ **勾选** | — |
| Module.Loop Particles Lifetime | 循环粒子寿命 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Let Infinitely Lived Particles Die When Emitter Deactivates | 发射器停用后无限生命粒子也死 | Bool | 勾选 / 不勾选 | 不勾 | — |
| Particles.Lifetime | 生命 | Float（数据输入） | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 由 Initialize Particle 写入 | — |
| Engine.DeltaTime | 时间步长 | Float（数据输入） | 引擎提供 | 每帧时间 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A01 初始化粒子](A01_初始化粒子_InitializeParticle.md) —— 正文「Initialize Particle」，见 §3 字段逐个说
- [A27 杀死粒子](A27_杀死粒子_KillParticles.md) —— 正文「Kill Particles」，见 §2 官方说明

</details>

<!-- footer-index -->

---

> **编号 A03** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A02 EmitterState](A02_发射器状态_EmitterState.md) ｜ 下一篇 [A04 ShapeLocation](A04_形状位置_ShapeLocation.md)
