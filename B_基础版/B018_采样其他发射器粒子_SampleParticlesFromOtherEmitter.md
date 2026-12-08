# B018 · 采样其他发射器粒子 Sample Particles From Other Emitter

> 路径 `/Niagara/Modules/AttributeReader/SampleParticlesFromOtherEmitter` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** · Add 分组 属性读取
> 一句话：采样另一发射器的粒子属性；每多采一个属性开销线性增加，且两个发射器须在同一坐标空间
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

> **中文译文**：采样另一发射器的粒子属性；每多采一个属性开销线性增加，且两个发射器须在同一坐标空间。

> **英文原文**：Sample the attributes of particles in another emitter.

Cost increases linearly as additional attributes are sampled, regardless of whether they are applied or only written as outputs, so only sample the ones you need.

每多采一个属性，开销就线性增加——不管你是真的用它还是只写成输出，所以只采你需要的属性。

NOTE: Unexpected results can occur if both emitters are not in the same coordinate space (local vs. world)

注意：如果两个发射器不在同一坐标空间（局部 vs 世界），可能出现意外结果。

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
| Add 菜单分组 | Attribute Reader |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 |
| 资源路径 | `/Niagara/Modules/AttributeReader/SampleParticlesFromOtherEmitter` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B018** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B017 FillVectorArray](B017_填充向量数组_FillVectorArray.md) ｜ 下一篇 [B019 UpdateParticlesFromOtherEmitter](B019_更新其他发射器粒子_UpdateParticlesFromOtherEmitter.md)
