# A28 · 系统状态 System State

> 路径 `/Niagara/Modules/System/SystemState` · 可用阶段 **② 系统更新（System Update）** · Add 分组 生命周期
> 一句话：管整个 System 活多久、循环几圈、停下后怎么处理，并把 `System.Age` / `System.ExecutionState` 同步给子发射器。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：管理 System 的年龄与执行状态——推进 `System.Age`、按循环设置决定系统跑几圈，并在系统进入非激活状态时决定自身与子发射器怎么收尾（官方原话见下一章）。

> **什么时候用**：System Update 阶段本来就该有一个 System State；它和 Emitter State 是两套独立开关，一个管整个系统，一个管单个发射器。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：管理 System.Age 与执行状态，子④ 发射器更新状态时同步。
> **英文原文**：Manages the System.Age value as well as the System.ExecutionState as the child emitters update their states.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Loop Behavior（循环行为）

<details>
<summary>展开：Loop Behavior（循环行为）</summary>

静态开关 Loop Behavior 决定大方向，其余是数值与勾选框。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Loop Behavior** | 循环行为 | 决定系统按什么方式循环 | **Infinite** | `Infinite` / `Multiple` / `Once` | — | `Infinite` = 无限循环；`Multiple` = 循环指定次数；`Once` = 只播一次 |
| **Module.Loop Duration** | 循环时长 | 每一圈持续多久（秒） | **5** | — | — | 调大每圈更久，系统停留更长时间；调小切换更频繁 |
| **Module.Loop Delay** | 循环延迟 | 每圈之间的停顿（秒） | **0** | — | ▢ | 调大间隔更长，可做「喷一下、停一下」的脉冲；不勾就等于 0 |
| **Module.Recalculate Duration Each Loop** | 每圈重算时长 | 是否每一圈重新计算循环时长 | **False** | — | ▢ | 勾上后可按曲线/参数逐圈改变时长，开销略升 |
| **Module.Delay First Loop Only** | 仅首圈延迟 | 延迟是否只发生在第一圈之前 | **False** | — | ▢ | 勾上只在开头停顿一次；不勾每圈都按 Loop Delay 停顿 |
| **Module.Loop Count** | 循环次数 | 一共循环几圈 | **1** | — | — | 调大需要更多圈才结束，配合带次数的循环项使用 |

#### 3.1.1 Loop Behavior（循环方式）

<details>
<summary>展开：Loop Behavior（循环方式）</summary>

- 静态开关（sw=True），默认 **Infinite**。
- 可选项：`Infinite` = 无限循环；`Multiple` = 循环指定次数；`Once` = 只播一次。
- 它只决定「怎么循环」；具体时长看 `Module.Loop Duration`，次数看 `Module.Loop Count`，停顿看 `Module.Loop Delay`。

</details>

#### 3.1.2 循环时长与循环延迟

<details>
<summary>展开：循环时长与循环延迟</summary>

> `Module.Loop Delay` 默认 **0**，但由勾选框 **UseLoopDelay** 控制生效：不勾时右边数值框是灰的，写了数也不会用。这是最容易「改了没反应」的一项。

- `Module.Loop Duration` 默认 **5**（秒），比 Emitter State 的 1.0 长，别照搬。
- `Module.Recalculate Duration Each Loop`、`Module.Delay First Loop Only` 均为 Bool，默认 **False**。
- `Module.Loop Count` 为 Int，默认 **1**。

</details>

</details>

### 3.2 Inactive Response（非激活响应）

<details>
<summary>展开：Inactive Response（非激活响应）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Inactive Response** | 非激活响应 | 系统进入非激活状态后，系统与子发射器/粒子怎么处理 | **Awaken** | `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish` | — | `Awaken` = 强制叫醒；`Sleep and Let Particles Finish` = 停止生成、粒子活完可再醒；`Sleep and Clear Particles` = 停生成并清粒子、可再醒；`Kill Immediately` = 立刻全杀不可醒；`Kill After Particles Finish` = 粒子活完再杀、不可醒 |

#### 3.2.1 Inactive Response（停下来的处理）

<details>
<summary>展开：Inactive Response（停下来的处理）</summary>

- 静态开关（sw=True），默认 **Awaken**；可选项 `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish`，含义见上表。
- 它管的是**整个 System** 停下后的处理；每个 Emitter 自己也有一个 Inactive Response，两者独立，别混。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 长时间循环的系统特效 | `Module.Loop Duration` 调大；Loop Behavior 保持默认 Infinite |
| 有限次数脉冲 | `Module.Loop Count` 设为次数，勾 `UseLoopDelay` 填间隔 |
| 逐圈变速 | 勾 `Module.Recalculate Duration Each Loop` |
| 只在开头停顿 | 勾 `Module.Delay First Loop Only` |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认 Infinite**（无限循环）：要做一次性效果得改成 Once，别以为默认是只播一次。
- **Loop Delay 默认 0，且由 UseLoopDelay 控制**：填了数不勾框等于没填。
- **Loop Duration 默认 5**：比 Emitter State 的 1.0 长，别照搬别处的数字。
- **两个 Inactive Response 是两套**：System 的管全局，Emitter 的管单个发射器。
- **下拉项按本模块枚举为准**：不要照抄其他模块的选项名。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 系统该播一圈、N 圈还是一直播？Loop Behavior 的下拉项选对了吗？
2. `Module.Loop Duration = 5` 是你要的时长吗？`UseLoopDelay` 勾上了吗（不勾 = 0 不生效）？
3. 停下时要粒子自然收尾还是立刻清场？Inactive Response 默认 Awaken（叫醒），是不是你要的？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

- 面板**没有 tab、没有分组**：模块图里 `SECTIONS[]` 为空，所有字段平铺在一页。
- 顶部两项是**静态开关**（Loop Behavior 默认 Infinite / Inactive Response 默认 Awaken）；其余是勾选框与数值框。
- 本文档按概念重新分组，不按面板顺序；默认值来自 MCP 解码模块变量，静态开关的 0 号值 = 枚举第一项。

```

【文档结构】
A28 · 系统状态 System State
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Loop Behavior（循环行为）
   │  └─ 3.2 Inactive Response（非激活响应）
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

> 默认值与枚举项名对应引擎源码 `ENiagaraLoopBehavior` / `ENiagaraExecutionStateManagement`。

</details>

### 5.3 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Loop Behavior | 循环行为 | Enum（静态开关） | `Infinite` / `Multiple` / `Once` | Infinite | — |
| Inactive Response | 非激活响应 | Enum（静态开关） | `Awaken` / `Sleep and Let Particles Finish` / `Sleep and Clear Particles` / `Kill Immediately` / `Kill After Particles Finish` | Awaken | — |
| UseLoopDelay | 启用循环延迟 | Bool（勾选框） | 勾选 / 不勾选 | 不勾 | ▢ |

</details>

### 5.4 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Loop Duration | 循环时长 | Float | — | **5** | — |
| Module.Loop Delay | 循环延迟 | Float | — | **0** | ▢ |
| Module.Recalculate Duration Each Loop | 每圈重算时长 | Bool | 勾选 / 不勾选 | **False** | ▢ |
| Module.Delay First Loop Only | 仅首圈延迟 | Bool | 勾选 / 不勾选 | **False** | ▢ |
| Module.Loop Count | 循环次数 | Int | — | **1** | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A02 发射器状态](A02_发射器状态_EmitterState.md) —— 正文「Emitter State」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A28** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A27 KillParticles](A27_杀死粒子_KillParticles.md) ｜ 下一篇 [A29 TimeBasedStateMachine](A29_基于时间的状态机_TimeBasedStateMachine.md)
