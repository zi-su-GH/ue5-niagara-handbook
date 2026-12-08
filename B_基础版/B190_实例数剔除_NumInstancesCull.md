# B190 · 实例数剔除 Num Instances Cull

> 路径 `/Niagara/Modules/Scalability/NumInstancesCull` · 可用阶段 **① 系统生成（System Spawn）** · Add 分组 可扩展性
> 一句话：已弃用。若世界中已有实例过多，生成时立即剔除整个 System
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

> **中文译文**：已弃用。若世界中已有实例过多，生成时立即剔除整个 System。

> **英文原文**：DEPRECATED.

Culls a System immediately at spawn if there are too many instances already in the world.

如果场景中已有太多实例，就在生成时立即剔除该 System。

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
| Add 菜单分组 | Scalability |
| 可用阶段（引擎位掩码） | ① 系统生成 |
| 资源路径 | `/Niagara/Modules/Scalability/NumInstancesCull` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B190** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B189 EmitterScalability](B189_发射器可扩展性_EmitterScalability.md) ｜ 下一篇 [B191 SystemScalability](B191_系统可扩展性_SystemScalability.md)
