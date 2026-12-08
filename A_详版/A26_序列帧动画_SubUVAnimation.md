# A26 · 序列帧动画 Sub UV Animation

> 路径 `/Niagara/Modules/Update/SubUV/V2/SubUVAnimation` · 可用阶段 全部（含 Emitter 两段） · Add 分组 序列帧
> 一句话：把 N×N 的序列图按帧播出来。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把一张 N×N 的图集按帧播放，每帧取其中一格贴到 Sprite 上。爆炸、烟雾、火焰序列都靠它。

> **什么时候用**：手绘序列帧动画。想用 UV 翻转/缩放做变化用 `01 Initialize Particle` 的 Sprite UV Mode，不是这个。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按时间播放序列图的子图像。
> **英文原文**：Animates through sub-images of a texture atlas.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Setup（设置）

<details>
<summary>展开：Setup（设置）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **SubUV Lookup Index** | 子图索引 | 选用哪一套子图索引 | **0** | — | — | 换索引改用另一套子图映射 |
| **Renderer Type** | 渲染器类型 | 用 Sprite 还是 Mesh 渲染器 | **Sprite** | `Sprite` / `Mesh` / `Ribbon` / `Light` | — | `Sprite` = 用精灵渲染器；`Mesh` = 用网格渲染器；`Ribbon` = 飘带；`Light` = 光源。切换后出现对应资源字段，取错类型会读不到渲染器 |
| **Sprite / Mesh Renderer** | Sprite / Mesh 渲染器 | 指定具体使用哪个渲染器 | — | — | — | 换渲染器改用另一个资源 |
| **Define SubUV Setup Manually**（高级） | 手动定义子UV设置 | 是否手动指定图集行列数 | 不勾 | — | — | 勾上后用手动尺寸；不勾沿用渲染器上的 SubImage Size |
| **Manual SubImage Size** | 手动子图尺寸 | 手动模式下图集的行列数 | **(8, 8)** | — | — | 改成实际行列数；与图集不符会跳帧（8×8 = 64 帧） |
| **UseStartFrame** | 启用起始帧 | 是否覆盖播放的起始帧（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后由 `Start Frame Range Override`（默认 0）决定起始帧 |
| **UseEndFrame** | 启用结束帧 | 是否覆盖播放的结束帧（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后由 `End Frame Range Override`（默认 **63**）决定结束帧 |
| **Start Frame Offset** | 起始帧偏移 | 在起始帧基础上再偏移几帧 | **0** | — | — | 调大整体播放起点后移 |
| **Random Start Frame** | 随机起始帧 | 是否让每颗粒子随机起始帧 | 不勾 | — | — | 勾上后各粒子错开播放，不再整齐划一 |

</details>

### 3.2 Animation（播放）

<details>
<summary>展开：Animation（播放）</summary>

> 依据 [0E 机制二](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`Random Seed` 为 覆盖种子 = 真 时出现，`Playback Scale Curve Index` 为 使用播放速率缩放 = 真 时出现。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **SubUV Animation Mode** | 子UV动画模式 | 整体按哪种方式播放子图 | **Linear** | `Linear` / `Random` | — | `Linear` = 顺序播放；`Random` = 随机跳帧 |
| **Playback Mode** | 播放模式 | 用 FPS 还是每秒循环次数来驱动 | **Loops Per Second** | `Loops Per Second` / `Frames Per Second` | — | `Loops Per Second` = 每秒循环几遍；`Frames Per Second` = 每秒走几帧 |
| **Frames Per Second** | 每秒帧数 | 每秒播放多少帧 | **64** | — | — | 调大播得更快、时长更短；64 帧图集配 64 FPS = 1 秒播完 |
| **Play Rate** | 播放倍率 | 整体播放速度的倍率 | **1.0** | — | — | 2 = 两倍速，0.5 = 半速 |
| **Evaluation Type** | 求值类型 | 帧推进的求值方式 | **Every Frame** | `Spawn Only` / `Every Frame` | — | `Spawn Only` = 只在出生时取一次；`Every Frame` = 每帧都重新算 |
| **Loop Range Boundary** | 循环范围边界 | 循环按哪种边界规则 | **Wrap** | `Clamp` / `Wrap` | — | `Clamp` = 到头停住；`Wrap` = 到头绕回起点。配合 `Loop Boundary Min/Max`（默认 **(0, 1)**） |
| **Direct Frame Index** | 直接帧号 | 直接指定显示哪一帧 | **0** | — | — | 换数值直接跳到对应帧（某些模式下用） |
| **UsePlayRateScale** | 启用播放速率缩放 | 是否用曲线控制播放速率（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后速率由曲线决定，并出现 `Playback Scale Curve` |
| **Random Change Interval** | 随机换帧间隔 | Random 模式下隔多久换一帧 | **0.1** | — | — | 调大换帧更慢、闪烁更少 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 8×8 爆炸序列 1 秒播完 | 渲染器设 8×8，FPS 64，Play Rate 1 |
| 慢动作爆炸 | Play Rate 0.3 |
| 每粒子不同起始帧 | 勾 Random Start Frame |
| 只播中间 30–50 帧 | 勾 UseStartFrame / UseEndFrame，填起止 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **图集尺寸要和渲染器一致**：手动设 (8,8) 但实际是 4×4，会跳帧。
- **FPS 与图集帧数要配套**：64 帧的图集填 10 FPS 会播 6 秒。
- **End Frame 默认 63**：对应 8×8 图集最后一帧，换图集要改。
- **两个 tab 字段会互相影响**：Setup 里的起止帧决定 Animation 的循环范围。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 图集行列数对上了吗？
2. FPS / Play Rate 算出来的播放时长对吗？
3. 起止帧覆盖到想要的帧了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Sub UV Animation       （2 个 tab + 所有）
├─ Setup       序列图设置、播放模式、起止帧
└─ Animation   播放速率、随机起始帧、循环边界

【文档结构】
A26 · 序列帧动画 Sub UV Animation
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Setup（设置）
   │  └─ 3.2 Animation（播放）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> `ParameterHierarchyRoot.Sections` 是 `Setup` 和 `Animation`，对应面板上两个 tab。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.SubUV Lookup Index | 子图索引 | Int | — | 0 | — |
| Renderer Type | 渲染器类型 | Enum | Sprite / Mesh / Ribbon / Light | Sprite | — |
| Module.Manual SubImage Size | 手动子图尺寸 | Vector 2D | — | (8,8) | — |
| Module.Start Frame Range Override | 起始帧覆盖 | Int | 需勾 UseStartFrame | 0 | ▢ |
| Module.End Frame Range Override | 结束帧覆盖 | Int | 需勾 UseEndFrame | 63 | ▢ |
| Module.Start Frame Offset | 起始帧偏移 | Int | — | 0 | — |
| Random Start Frame | 随机起始帧 | Bool | 勾选 / 不勾选 | 不勾 | — |
| Module.Frames Per Second | 每秒帧数 | Float | — | 64 | — |
| Module.Play Rate | 播放倍率 | Float | — | 1.0 | — |
| Module.Loop Boundary Min/Max | 循环边界 | Vector 2D | — | (0,1) | — |
| Module.Random Change Interval | 随机换帧间隔 | Float | — | 0.1 | — |
| Module.Direct Frame Index | 直接帧号 | Int | — | 0 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A01 初始化粒子](A01_初始化粒子_InitializeParticle.md) —— 正文「Initialize Particle」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A26** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A25 SpriteFacingAndAlignment](A25_Sprite朝向与对齐_SpriteFacingAndAlignment.md) ｜ 下一篇 [A27 KillParticles](A27_杀死粒子_KillParticles.md)
