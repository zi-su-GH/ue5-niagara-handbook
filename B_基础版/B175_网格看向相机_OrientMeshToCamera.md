# B175 · 网格看向相机 Orient Mesh To Camera

> 路径 `/Niagara/Modules/Update/Orientation/V2/OrientMeshToCamera` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 朝向
> 一句话：警告：该模块仅在 GPU 模拟下于编辑器窗口实时预览；CPU 模拟需绑定相机，用 Simulate 再 Possess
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

> **中文译文**：警告：该模块仅在 GPU 模拟下于编辑器窗口实时预览；CPU 模拟需绑定相机，用 Simulate 再 Possess。

> **英文原文**：WARNING: THIS MODULE ONLY PREVIEWS LIVE IN THE EDITOR WINDOW AS A GPU SIMULATION.

CPU simulations need a bound camera, so to preview this module in the editor on CPU sims, hit simulate and then possess.

CPU 模拟需要绑定相机，因此要在编辑器的 CPU 模拟中预览该模块，请点击 Simulate（模拟）然后 Possess（控制）。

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
| Add 菜单分组 | Orientation |
| 可用阶段（引擎位掩码） | ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段) |
| 资源路径 | `/Niagara/Modules/Update/Orientation/V2/OrientMeshToCamera` |

</details>

</details>

<!-- footer-index -->

---

> **编号 B175** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B174 MeshRotationRate](B174_网格旋转速率_MeshRotationRate.md) ｜ 下一篇 [B176 OrientMeshToVector](B176_网格看向矢量_OrientMeshToVector.md)
