# A02 · 发射器状态 Emitter State

> 路径 `/Niagara/Modules/Emitter/EmitterState` · 可用阶段 **④ 发射器更新（Emitter Update）** · Add 分组 发射器
> 一句话：决定这个发射器活多久、循环几次、不活跃时怎么处理、以及 scalability 怎么裁剪。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：管理发射器的生命周期（活多久、循环几次、停了以后粒子怎么办）与可扩展性（按距离/可见性裁剪）。

> **什么时候用**：Emitter Update 阶段本来就该有一个 Emitter State；一个 System 里多个 Emitter 各自有一份。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：管理生命周期行为。
> **英文原文**：Manages the Life Cycle behavior

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Life Cycle（生命周期）

<details>
<summary>展开：Life Cycle（生命周期）</summary>

#### 3.1.1 Life Cycle Mode（生命周期由谁管）

<details>
<summary>展开：Life Cycle Mode（生命周期由谁管）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **System**（✔ 默认） | 由 System 统一算生命周期再传给子 Emitter。**多个 Emitter 共用一套循环时选它，开销更低** |
| **Self** | 这个 Emitter 自己算，可以设成和 System 不一样的长度/次数。要「特效整体 3 秒，某个子发射器只播 1 秒」时选它 |

> 源码注释：把生命周期交给 System 计算在多数情况下是显著优化；选 Self 才会用下面这些本 Emitter 的循环参数。

</details>

#### 3.1.2 Inactive Response（进入非激活状态时怎么办）

<details>
<summary>展开：Inactive Response（进入非激活状态时怎么办）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Complete (Let Particles Finish then Kill Emitter)**（✔ 默认） | 停止生成，**已有粒子正常活完**，全死光后 Emitter 变 Complete |
| **Continue (Emitter Deactivates But Doesn't Die Until System Does)** | Emitter 停用但不销毁，一直等到 System 结束；粒子不受影响 |
| **Kill (Emitter and Particles Die Immediately)** | Emitter 和所有粒子**立刻全灭**，没有淡出余地 |

> 这是最影响手感的一项：想让爆炸尾巴自然收掉用默认 Complete；要「切状态立刻清场」用 Kill。

</details>

#### 3.1.3 Loop Behavior（循环方式）

<details>
<summary>展开：Loop Behavior（循环方式）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Infinite**（✔ 默认） | 永不因时长进入非激活；火焰、雨、雾用这个 |
| **Once** | `Emitter.Age > Loop Duration` 后进入非激活；一次性技能用 |
| **Multiple** | 循环 `Loop Count` 次，且最后一次时长走完才结束；脉冲用 |

> 选 Multiple 时才出现 **Loop Count**（默认 **1**，整数）。

</details>

#### 3.1.4 Loop Duration / Loop Delay（时长与间隔）

<details>
<summary>展开：Loop Duration / Loop Delay（时长与间隔）</summary>

> 显隐关系：**Loop Duration / Loop Delay / Recalculate Duration Each Loop** 都是 `Life Cycle Mode = Self` 才出现（见 [0E 机制二](../00_总纲/0E_字段显隐规律_勾选与出现.md)）；**Delay First Loop Only** 是 `Loop Behavior = Infinite / Multiple` 才出现。选 System 时这些字段整组消失。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Loop Duration Mode** | 循环时长模式 | 一圈时长用固定值还是不限 | Fixed | — | 高级 | `Fixed` 用下面固定时长；`Infinite` 不封顶 |
| **Loop Duration** | 循环时长 | 每一圈持续多久 | **1.0 秒** | — | Life Cycle Mode = Self | 调大每圈更久、每圈粒子数（≈ Spawn Rate × Duration）更多；同时是 `NormalizedLoopAge` 的归一化基准 |
| **Recalculate Duration Each Loop** | 每圈重算时长 | 是否每圈重新计算循环时长 | 不勾 | — | Life Cycle Mode = Self ▢ | 勾上后每圈按曲线/参数重算时长，可做变速节奏，开销略升 |
| **Loop Delay** | 循环延迟 | 每圈之间停顿多久 | 不勾 / **0.0 秒** | — | Life Cycle Mode = Self ▢ | 调大间隔更长，做「喷一下、停一下」的脉冲 |
| **Delay First Loop Only** | 仅首圈延迟 | 延迟是否只作用于第一圈之前 | 不勾 | — | Loop Behavior = Infinite / Multiple ▢ | 勾上只首圈前延迟一次；不勾每圈都延迟 |

> `Loop Delay` 的勾选框是总开关，右边 0.0 的数值框在不勾时是灰的、不生效。

</details>

</details>

### 3.2 Scalability（可扩展性 / 裁剪）

<details>
<summary>展开：Scalability（可扩展性 / 裁剪）</summary>

#### 3.2.1 Scalability Mode（完整版）

<details>
<summary>展开：Scalability Mode（完整版）</summary>

> **用途**：决定「画质降级 / 距离裁剪 / 视锥裁剪」这套规则由谁说了算。它和上面的 Life Cycle Mode 是**两套独立系统**——裁剪让 Emitter 睡着，但不会强制它进入 Complete/Kill，移回范围还能醒。

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **System**（✔ 默认） | 完全跟随 **System 资产 / Effect Type 里的 scalability 设置**。System 统一算好距离比例（`System.Age`、`DistanceFraction`）再传给每个 Emitter——**一处改，所有 Emitter 一起变**，开销也更低。此时本组下面的 `Enable Distance Culling` / `Enable Visibility Culling` 等设置基本被绕过 |
| **Self** | 这个 Emitter **自己算裁剪**，才会启用下面的 Min/Max Distance、Visibility Cull Delay 等字段。适合「同一个 System 里，某个 Emitter 要比别的更早起睡 / 更晚醒」 |

> 只有选 **Self** 时下面这些字段才可填。切回 System 后下面改了也多半不生效——这是很常见的「调了没反应」。

**Self 模式下逐项展开**

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Enable Distance Culling** | 启用距离裁剪 | 是否按距离区间裁剪 | 不勾 | — | — | 勾上后按比例 `Emitter.Scalability.DistanceFraction` 判断是否超出距离区间 |
| ├ **MinDistance** | 最小距离 | 离相机多近算「太近」 | 不勾 / **0.0** | — | ▢ | 调大近处裁剪范围更大；离相机近于该值时触发 `Min Distance Response` |
| ├ **MaxDistance** | 最大距离 | 离相机多远算「太远」 | 不勾 / **5000.0** | — | ▢ | 调小远处更早裁剪；离相机远于该值时触发 `Max Distance Response` |
| └ **Scale Spawn Count** | 按距离缩放生成数 | 是否按距离缩放生成数量 | 不勾 | — | ▢ | 勾上后近处多、远处少；否则超出范围只会睡/杀，不会渐变 |
| **Enable Visibility Culling** | 启用可见性裁剪 | 是否按视锥裁剪 | 不勾 | — | — | 勾上后按视锥判断，出画面触发 `Visibility Cull Response` |
| ├ **Visibility Cull Response** | 视锥外响应 | 出视野后怎么处理 | **Sleep and Let Particles Finish** | — | ▢ | 换选项改变出视野后的处理（5 项见下表） |
| └ **Visibility Cull Delay** | 可见性裁剪延迟 | 离开视野多久才触发 | **1.0 秒** | — | ▢ | 调大更晚才裁剪，防止镜头轻轻一晃就睡着 |
| **Reset Age On Awaken** | 唤醒时重置年龄 | 醒来时是否把年龄归零 | 不勾 | — | — | 勾上醒来从头重播这一圈；不勾接着原进度继续 |

> **MinDistance / MaxDistance / Scale Spawn Count 前面的小勾选框不能漏**：不勾时数值是灰的、不生效。这是 UI 的 inline toggle（机制四），跟「Enable Distance Culling」是两级开关。

**三个 Response 下拉的 5 个选项**（源码 `ENiagaraExecutionStateManagement`，`NiagaraTypes.h:598`）

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Awaken** | 强制叫醒 |
| **Sleep and Let Particles Finish** | 停止生成，已有粒子正常活完；年龄继续走，满足条件可 Complete；✔ 可醒 |
| **Sleep and Clear Particles** | 停止生成，**立刻清掉**已有粒子；年龄继续走；✔ 可醒 |
| **Kill Immediately** | 立刻 Complete 并杀光所有粒子；✘ 不可醒 |
| **Kill After Particles Finish** | 先让粒子活完，再 Complete 并杀掉；✘ 不可醒 |

> `Min Distance Response` / `Max Distance Response` / `Visibility Cull Response` 三个下拉用同一套选项，默认值分别是 **Awaken** / **Sleep and Let Particles Finish** / **Sleep and Let Particles Finish**。
> 想做「离远了睡、走近了自动恢复」，选 Sleep 系；想彻底省掉，选 Kill 系（但走近不会自己回来）。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 一次性技能 | Loop Behavior = `Once`，Loop Duration = 动画时长，Inactive Response = `Complete` |
| 持续火焰 / 雨 | Loop Behavior = `Infinite`（默认即可） |
| 三段脉冲 | Loop Behavior = `Multiple`，Loop Count = 3，勾 Loop Delay 填间隔 |
| 切状态立刻清场 | Inactive Response = `Kill` |
| 远景省性能 | Scalability Mode = `Self` + 勾 Enable Distance Culling |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认是 Infinite**：做一次性技能忘了改，会一直重播。
- **Loop Duration 影响总量**：Rate × Duration 决定每圈粒子数，不只是节奏。
- **Life Cycle Mode = System 时，Self 那一套循环参数可能不生效**：要单独控制某个 Emitter 就切 Self。
- **多个 Emitter 错峰**：优先用 Loop Delay，别去改 Spawn Burst 的 Spawn Time 硬凑。
- **Loop Delay 不上钩 = 不生效**：数值框灰色就是没开。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 该播一次、三次还是一直播？Loop Behavior 对了吗？
2. Loop Duration 是按动画长度设的，还是随手填的？
3. 停下来的表现是「粒子活完」还是「立刻消失」？Inactive Response 选对了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

- 顶部 2 个 tab：**Life Cycle / Scalability / 所有** —— 只是过滤显示哪一组，不改字段。
- 下面 2 个可折叠大类：**Life Cycle → Scalability**。
- 本文档章节顺序与面板一致。默认值来自 MCP 解码模块变量；静态开关的 0 号值 = 枚举第一项。

```

【文档结构】
A02 · 发射器状态 Emitter State
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Life Cycle（生命周期）
   │  └─ 3.2 Scalability（可扩展性 / 裁剪）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  ├─ 5.2 补充说明
   │  ├─ 5.3 模式 / 开关
   │  └─ 5.4 具体字段
   └─ 6. 相关模块
```

</details>

### 5.2 补充说明

<details>
<summary>展开：补充说明</summary>

> 模块图共 59 个变量，下表只列**面板可调项**，已剔除 `System.*`、`Emitter.*`、`Engine.*`、`Transient.*`、`Local.*` 等内部接线变量。

</details>

### 5.3 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Life Cycle Mode | 生命周期模式 | Enum | `System` / `Self` | System | — |
| Scalability Mode | 可扩展性模式 | Enum | `System` / `Self` | System | — |
| Loop Behavior | 循环行为 | Enum | `Infinite` / `Once` / `Multiple` | Infinite | — |
| Loop Duration Mode | 循环时长模式 | Enum | `Fixed` / `Infinite` | Fixed | 高级 |
| Inactive Response | 非激活响应 | Enum | `Complete (Let Particles Finish then Kill Emitter)` / `Continue (Emitter Deactivates But Doesn't Die Until System Does)` / `Kill (Emitter and Particles Die Immediately)` | Complete | — |
| Enable Distance Culling | 启用距离裁剪 | Bool | 勾选 / 不勾选 | 不勾 | — |
| Enable Visibility Culling | 启用可见性裁剪 | Bool | 勾选 / 不勾选 | 不勾 | — |
| Scale Spawn Count | 按距离缩放生成数 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| UseLoopDelay | 启用循环延迟 | Bool | 勾选 / 不勾选 | 不勾 | — |
| Delay First Loop Only | 仅首圈延迟 | Bool | 勾选 / 不勾选 | 不勾 | Loop Behavior = Infinite / Multiple ▢ |
| Recalculate Duration Each Loop | 每圈重算时长 | Bool | 勾选 / 不勾选 | 不勾 | Life Cycle Mode = Self ▢ |
| Reset Age On Awaken | 唤醒时重置年龄 | Bool | 勾选 / 不勾选 | 不勾 | — |

</details>

### 5.4 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Loop Duration | 循环时长 | Float | — | 1.0 | Loop Duration Mode = Fixed |
| Module.Loop Count | 循环次数 | Int | — | 1 | Loop Behavior = Multiple |
| Module.Loop Delay | 循环延迟 | Float | — | 0.0 | 勾 UseLoopDelay |
| Module.MaxDistance | 最大距离 | Float | — | 5000 | 勾 Enable Distance Culling |
| Module.MinDistance | 最小距离 | Float | — | 0 | 勾 Enable Distance Culling |
| Module.Spawn Count Scale By Distance | 按距离缩放生成数 | Float | — | — | 勾 Scale Spawn Count |
| Module.Visibility Cull Delay | 可见性裁剪延迟 | Float | — | 1.0 | 勾 Enable Visibility Culling |
| Module.Max Distance Response | 超远响应 | Enum | `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish` | Sleep and Let Particles Finish | 勾 Enable Distance Culling |
| Module.Min Distance Response | 超近响应 | Enum | `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish` | Awaken | 勾 Enable Distance Culling |
| Module.Visibility Cull Response | 视锥外响应 | Enum | `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish` | Sleep and Let Particles Finish | 勾 Enable Visibility Culling |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A05 瞬时爆发](A05_瞬时爆发_SpawnBurst_Instantaneous.md) —— 正文「Spawn Burst」，见 §4 调参参考
- [A19 生成速率](A19_生成速率_SpawnRate.md) —— 正文「Spawn Rate」，见 §3 字段逐个说

</details>

<!-- footer-index -->

---

> **编号 A02** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A01 InitializeParticle](A01_初始化粒子_InitializeParticle.md) ｜ 下一篇 [A03 ParticleState](A03_粒子状态_ParticleState.md)
