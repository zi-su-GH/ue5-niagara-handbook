# A21 · 按触发生成 Spawn by Trigger

> 路径 `/Niagara/Modules/Emitter/SpawnByTrigger` · 可用阶段 **④ 发射器更新（Emitter Update）** / **① 系统生成** · Add 分组 生成
> 一句话：由条件/事件触发才生成，而不是固定速率。5.x 新增。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：当 `Trigger` 为真时喷一发。Trigger 可以绑事件、属性比较、蓝图传进来的值。

> **什么时候用**：受击冒火花、脚步扬尘、按玩家输入生成。比起「每帧检查再手动调 Spawn Burst」，这个模块直接集成在栈里。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：当触发值为真时生成指定数量的粒子。
> **英文原文**：Spawns particles when the trigger input is true.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Spawn Count** | 喷发数量 | 每次触发生成多少粒子 | **1** | — | — | 调大每次触发喷得更多 |
| **Trigger** | 触发输入 | 决定是否触发生成的输入值 | **0** | — | — | 0 不触发，非 0 触发；换绑定来源改变触发条件（常绑 `Generate Event` / 属性比较结果） |
| **Trigger Interval** | 触发间隔 | 两次触发之间的最小间隔（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后至少间隔 `1.0` 秒，防止同一帧连喷；调大触发更稀疏 |
| **Trigger Count** | 触发数量 | 限制总共能触发多少次（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后总次数上限为 `5`，用完不再生成；调大可用次数更多 |
| **Spawn Group**（高级） | 生成组 | 这一批粒子归属的生成组编号 | **0** | — | 高级 | 换编号归入不同组，配合 Group Mask 控制只让某组生成 |

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 受击冒火花 | Trigger 绑事件，Spawn Count 20，勾 Interval 0.1 |
| 一次性机关 | 勾 Trigger Count = 1 |
| 每步扬尘 | Trigger 绑脚步事件，Count 5，Interval 0.2 |
| 不限次但防连喷 | 勾 Interval，不勾 Count |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Trigger 默认 0**：不接任何东西就永远不生成。
- **Interval 和 Count 都是 inline 勾选**：不勾时数值是灰的，填了也没用。
- **触发是「边沿」还是「电平」**：Trigger 持续为真时，Interval 决定是否会重复喷。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Trigger 绑了什么？会不会一直为真？
2. 需要限流吗？Interval 勾了吗？
3. 要限制总次数吗？Count 勾了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Spawn by Trigger       （无 tab、无折叠分组）
├─ Spawn Count         1
├─ Trigger             0
├─ Trigger Interval    ☐ → 1.0
├─ Trigger Count       ☐ → 5
└─ 高级：Spawn Group 0

【文档结构】
A21 · 按触发生成 Spawn by Trigger
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 依据 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`TriggerIntervalSwitch` / `TriggerCountSwitch` 是行首勾选框，勾上后对应数值才生效。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Spawn Count | 生成数量 | Int | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1 | — |
| Module.Trigger | 触发输入 | Float | 0 / 非 0 | 0 | — |
| Module.Trigger Interval | 触发间隔 | Float | 需勾开关 | 1.0 | ▢ |
| TriggerIntervalSwitch | 启用触发间隔 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Trigger Count | 触发次数上限 | Int | 需勾开关 | 5 | ▢ |
| TriggerCountSwitch | 启用触发次数上限 | Bool（inline 勾选） | 勾选 / 不勾选 | 不勾 | — |
| Module.Spawn Group | 生成组 | Int（高级） | — | 0 | 高级 |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A05 瞬时爆发](A05_瞬时爆发_SpawnBurst_Instantaneous.md) —— 正文「Spawn Burst」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A21** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A20 SpawnPerUnit](A20_按距离生成_SpawnPerUnit.md) ｜ 下一篇 [A22 CameraOffset](A22_相机偏移_CameraOffset.md)
