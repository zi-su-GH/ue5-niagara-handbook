# B019 · 更新其他发射器粒子 Update Particles From Other Emitter

> 路径 `/Niagara/Modules/AttributeReader/UpdateParticlesFromOtherEmitter` · 可用阶段 **⑥ 粒子更新（Particle Update） · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 属性读取
> 一句话：采样另一发射器的粒子属性，可回写覆盖位置/速度；若用于覆盖，应放在 Solve Forces and Velocity 之后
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

> **中文译文**：采样另一发射器的粒子属性，可回写覆盖位置/速度；若用于覆盖，应放在 Solve Forces and Velocity 之后。

> **英文原文**：Sample the attributes of particles in another emitter.

Cost increases linearly as additional attributes are sampled, regardless of whether they are applied or only written as outputs, so only sample the ones you need.

每多采一个属性，开销就线性增加——不管你是真的用它还是只写成输出，所以只采你需要的属性。

NOTE: Unexpected results can occur if both emitters are not in the same coordinate space (local vs. world)

注意：如果两个发射器不在同一坐标空间（局部 vs 世界），可能出现意外结果。

This emitter should go after Solve Forces and Velocity if it's used to override position and velocity.

如果用这个发射器来覆盖位置和速度，它应放在 Solve Forces and Velocity（求解力与速度）之后。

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
| 可用阶段（引擎位掩码） | ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/AttributeReader/UpdateParticlesFromOtherEmitter` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B019** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B018 SampleParticlesFromOtherEmitter](B018_采样其他发射器粒子_SampleParticlesFromOtherEmitter.md) ｜ 下一篇 [B020 InitializeAudioPlayer](B020_初始化音频播放器_InitializeAudioPlayer.md)
