# B211 · 一次性执行 Do Once

> 路径 `/Niagara/Modules/Update/Utility/DoOnce` · 可用阶段 **③ 发射器生成（Emitter Spawn） · ① 系统生成 · ② 系统更新 · ④ 发射器更新 · ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 工具
> 一句话：记录触发条件在此前帧是否曾为真；若从未为真则 Execute 返回 true，之后一直返回 false。触发条件可填任意布尔表达式
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> 自动生成条目，用途待补。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：记录触发条件在此前帧是否曾为真；若从未为真则 Execute 返回 true，之后一直返回 false。触发条件可填任意布尔表达式。

> **英文原文**：The module keeps track of wheither it's trigger condition has ever been true in previous frames. If not, the Execute attribute from this module returns true. If it has returned true in a previous frame it will return false.

One can populate the Trigger Condition with any type of equation that can be evaluted as true or false. For instance, the user can return true if a value comparision finds "X" to be greater than "Y."

Trigger Condition 可以填入任何能求值为真或假的表达式。例如，当比较发现 X 大于 Y 时返回 true。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 坑

<details>
<summary>展开：坑</summary>

> 自动生成条目，调参待补。

</details>

### 4.2 自检 3 问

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

### 5.1 元数据

<details>
<summary>展开：元数据</summary>

| 项 | 值 |
|---|---|
| Add 菜单分组 | Utility |
| 可用阶段（引擎位掩码） | ③ 发射器生成 · ① 系统生成 · ② 系统更新 · ④ 发射器更新 · ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Utility/DoOnce` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B211** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B210 DebugDraw](B210_调试绘制_DebugDraw.md) ｜ 下一篇 [B212 EmitterFrameCounter](B212_发射器帧计数器_EmitterFrameCounter.md)
