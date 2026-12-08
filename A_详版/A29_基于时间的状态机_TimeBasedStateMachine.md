# A29 · 基于时间的状态机 Time Based State Machine

> 路径 `/Niagara/Modules/Update/StateChange/TimeBasedStateMachine` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(模拟阶段)** · Add 分组 工具
> 一句话：按时间把粒子在「开 / 关」两态之间来回切换，输出 0~1 的 `Particles.Module.OnOffPercentage`，是三段式技能节奏的节拍器。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：按时间推进一个「开 / 关」状态机，输出 float `Particles.Module.OnOffPercentage`——1 表示开、0 表示关，两态之间按 Lerp 时间平滑过渡。

> **什么时候用**：需要一个随时间自动跑的「节奏开关」时。三段式技能最典型：起手蓄力（切到开、缓慢过渡）→ 命中爆发（保持开）→ 消散余韵（切到关、缓慢过渡）。把 `OnOffPercentage` 接到 Size / Color / Spawn 等属性上，同一批粒子就能跟着节奏走。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：输出 float（Particles.Module.OnOffPercentage）表示粒子处于状态 1（开）还是状态 2（关）。
> **英文原文**：The module will output a float (Particles.Module.OnOffPercentage) to indicate if the particle is in state 1(on) or 2(off).

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 开/关时长与过渡（Duration & Lerp）

<details>
<summary>展开：开/关时长与过渡（Duration & Lerp）</summary>

> 这四个字段决定一个完整循环的节奏：在「开」停多久、在「关」停多久、以及两次切换各花多久。调它们就是在写技能的节拍。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Module.On Duration** | 开启持续时长 | 保持「开」状态的时长（秒），此间 `OnOffPercentage` = 1 | 1 | — | — | 调大 → 开得更久；调小 → 开更短促 |
| **Module.Off Duration** | 关闭持续时长 | 保持「关」状态的时长（秒），此间 `OnOffPercentage` = 0 | 1 | — | — | 调大 → 关得更久；调小 → 关更短促 |
| **Module.Lerp Time To ON** | 切到开的过渡时长 | 由关切到开时，`OnOffPercentage` 从 0 插值到 1 所花的时间 | 1 | — | — | 调大 → 起手更柔和；调小 → 近乎瞬开 |
| **Module.Lerp Time To Off** | 切到关的过渡时长 | 由开切到关时，`OnOffPercentage` 从 1 插值到 0 所花的时间 | 1 | — | — | 调大 → 消散更柔和；调小 → 近乎瞬关 |

> 一个循环的总时长约为 `On Duration + Off Duration`（过渡时间叠加在切换点上）。先定两段时长，再用 Lerp 修手感。

</details>

### 3.2 时序与初始状态（Timing & Initial）

<details>
<summary>展开：时序与初始状态（Timing & Initial）</summary>

> 这四个字段不决定「开多久、关多久」，而是决定状态机从哪里起跑、每帧走多大步子、以及输出是否翻转。属于低频改动项。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Module.Initial Start Time** | 初始起始时间 | 状态机起始的时间偏移（秒），决定⑤ 粒子生成时落在循环的哪一点 | 0 | — | — | 调大 → 一生成就处于循环中后段，可错开多批粒子的节奏 |
| **Module.Tick Delta** | 每帧时间增量 | 每帧推进状态机所用的时间步长 | 引擎 DeltaTime | — | — | 面板上绑定引擎的 `DeltaTime`（不是数值 0）；手动改会打乱循环节奏 |
| **Module.Is Initialization Frame** | 是否初始化帧 | 标记当前帧是否为初始化帧 | False | — | 高级 | 一般不改；勾上会把本帧当首帧处理 |
| **Module.Invert On Off Percentage** | 反转开关百分比 | 把输出的 `OnOffPercentage` 取反（1↔0） | False | — | ▢ | 勾上 → 开/关两段互换，起手与消散对调 |

> `Initial Start Time` 是错峰利器：多批粒子给它不同的偏移，就能让「蓄力→爆发」此起彼伏，而不是齐刷刷一起亮。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 三段式技能 | `On Duration` 定爆发时长，`Off Duration` 定蓄力/余韵间隔，两个 Lerp Time 决定起手与消散的柔和度 |
| 硬开关（无过渡） | 两个 Lerp Time 都调小，让 `OnOffPercentage` 近乎瞬间跳变 |
| 开/关对调 | 勾 `Invert On Off Percentage`，不必互换两个 Duration |
| 多批粒子错峰 | 各批给不同的 `Initial Start Time` |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **四个时长默认都是 1**：开 1 秒、关 1 秒、切换各 1 秒，节奏偏「均分」，三段式技能需要重新配。
- **过渡时间不是间隔**：Lerp Time 是切换过程本身的耗时，不是「切完之后再等多久」，别拿它当 `Off Duration` 用。
- **Tick Delta 别手滑**：它由引擎喂入，手动改会破坏循环的时间基准。
- **Invert 只翻输出**：Duration 仍是原样，只是 1 / 0 的含义对调；接 Size / Color 时要重新想清楚哪段是「亮」。
- **模块顺序要对**：先让本模块算出 `OnOffPercentage`，后面消费它的模块再读，放反了拿到的是上一帧的值。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 开 / 关两段时长是按技能节奏定的，还是全留默认 1？
2. 三段式的「蓄力—爆发—消散」分别落在哪个字段上，接到了哪些下游属性？
3. 想硬切还是柔和过渡？两个 Lerp Time 调对了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

- Add 菜单分组：Utility；有 1 个折叠分组 **Initialization**。
- Bool 的 `False` 即不勾选。

```
Time Based State Machine
├─ Lerp Time To Off         1.0
├─ Lerp Time To ON          1.0
├─ Off Duration             1.0
├─ On Duration              1.0
├─ Invert On Off Percentage 不勾
├─ Tick Delta               引擎 DeltaTime
├─ ▼ Initialization（折叠）
│  └─ Initial Start Time    0.0
└─ ▼（更下方还有一个折叠组）
```

```
【文档结构】
A29 · 基于时间的状态机 Time Based State Machine
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 开/关时长与过渡（Duration & Lerp）
   │  └─ 3.2 时序与初始状态（Timing & Initial）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   └─ 5. 附录 · 面板字段
      ├─ 5.1 面板结构
      └─ 5.2 面板字段表
```

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 面板字段分「主区域（6 个平铺）+ Initialization 折叠组（Initial Start Time）」，下方另有一个折叠组。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Lerp Time To ON | 切到开的过渡时长 | Float | 常数 / 动态输入 | 1 | — |
| Module.Lerp Time To Off | 切到关的过渡时长 | Float | 常数 / 动态输入 | 1 | — |
| Module.Off Duration | 关闭持续时长 | Float | 常数 / 动态输入 | 1 | — |
| Module.On Duration | 开启持续时长 | Float | 常数 / 动态输入 | 1 | — |
| Module.Tick Delta | 每帧时间增量 | Float | 引擎 DeltaTime | 引擎 DeltaTime | — |
| Module.Invert On Off Percentage | 反转开关百分比 | Bool | 勾选 / 不勾选 | False | ▢ |
| Module.Initial Start Time | 初始起始时间 | Float | 常数 / 动态输入 | 0 | — |
| Module.Is Initialization Frame | 是否初始化帧 | Bool | 勾选 / 不勾选 | False | 高级 |

</details>

</details>

<!-- footer-index -->

---

> **编号 A29** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A28 SystemState](A28_系统状态_SystemState.md) ｜ 下一篇 [A30 ViewMask](A30_视野遮罩_ViewMask.md)
