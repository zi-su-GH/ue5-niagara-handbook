# B222 · 噪声值 Vector Noise Value

> 路径 `/Niagara/Modules/Update/Utility/VectorNoiseValue` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 工具
> 一句话：工具类模块，输出噪声向量；默认采样中分辨率烘焙 curl 噪声，也可采样向量场资源或 simplex（开销更高）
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

> **中文译文**：工具类模块，输出噪声向量；默认采样中分辨率烘焙 curl 噪声，也可采样向量场资源或 simplex（开销更高）。

> **英文原文**：This is a utility module. It returns a noise vector as a module output for use further down the stack.

Samples a medium resolution baked tiling curl noise by default, can optionally sample a vector field asset or a simplex derived curl function directly at increased cost.

默认采样中分辨率的烘焙可平铺 Curl Noise；也可以选择以更高开销直接采样向量场资产或由 Simplex 导出的 Curl 函数。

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
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Utility/VectorNoiseValue` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B222** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B221 Update_MS_VertexAnimationTools_MorphTargets](B221_Update_MS_VertexAnimationTools_MorphTargets_Update_MS_VertexAnimationTools_MorphTargets.md) ｜ 下一篇 [B223 AddVelocityFromPoint](B223_从点添加速度_AddVelocityFromPoint.md)
