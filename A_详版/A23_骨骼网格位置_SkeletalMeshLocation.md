# A23 · 骨骼网格位置 Skeletal Mesh Location

> 路径 `/Niagara/Modules/Spawn/Location/V2/SkeletalMeshLocation`（旧路径是无 V2 的重定向） · 可用阶段 **⑤ 粒子生成（Particle Spawn）**（也允许 Update / Event / Simulation） · Add 分组 位置
> 一句话：从骨骼网格表面出生粒子，角色身上挂火、挂电、挂灰都靠它。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：在骨骼网格的骨头、插槽、顶点或三角面上采样位置（可选法线、速度、朝向），让粒子贴着角色生成。

> **什么时候用**：角色燃烧、武器拖尾从刀尖发出、衣服上冒寒气。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：从骨骼网格采样位置等属性，用于⑤ 粒子生成。
> **英文原文**：Samples positions and other attributes from a skeletal mesh.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Skeletal Mesh / Mesh Sampling Type（主要字段）

<details>
<summary>展开：Skeletal Mesh / Mesh Sampling Type（主要字段）</summary>

#### 3.1.1 Skeletal Mesh（骨骼网格）

<details>
<summary>展开：Skeletal Mesh（骨骼网格）</summary>

要采样的 Skeletal Mesh 资源。不填 = 没有来源，模块不工作。

</details>

#### 3.1.2 Mesh Sampling Type（采样类型）

<details>
<summary>展开：Mesh Sampling Type（采样类型）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Bone** | 从骨骼位置采样。配 `Bone Sampling Mode` 和 `Bone / Socket Index` |
| **Socket** | 从插槽采样，适合「刀尖」「枪口」这种具名挂点 |
| **Vertex** | 从网格顶点采样，配 `Vertex ID`（默认 0） |
| **Triangle** | 从三角面采样，配 `Triangle ID` 和 `Triangle Coordinate`（默认 **(0.333, 0.333, 0.333)** 三角形中心） |

</details>

#### 3.1.3 Sampled Position Offset / Inherit Velocity (Scale)（位置与运动）

<details>
<summary>展开：Sampled Position Offset / Inherit Velocity (Scale)（位置与运动）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Sampled Position Offset** | 采样位置偏移 | 在采样到的位置基础上再加的偏移 | **(0,0,0)** | — | — | 数值越大整体离采样点越远 |
| **Inherit Velocity (Scale)** | 继承速度倍率 | 继承骨骼/网格移动速度的倍率 | **1.0** | — | — | 1 全继承，0 不继承；调大粒子跟得更猛 |
| **Inherited Velocity Speed Limit** | 继承速度上限 | 限制继承速度的上限（勾选框画在本行左侧） | 不勾 | — | ▢ | 调大允许更快（默认 **250**）；调小更防角色瞬移时粒子被甩飞 |
| **Offset Position Along Sampled Normal** | 沿采样法线偏移位置 | 是否沿采样法线把粒子推到表面外（勾选框画在本行左侧） | 不勾 | — | ▢ | 勾上后数值调大浮得更高（默认 **1**）；0 贴表面 |

</details>

#### 3.1.4 高级

<details>
<summary>展开：高级</summary>

`Random Seed`、`Override Random Seed`、`Randomness Mode`、`Position / Velocity / Orientation / Scale Coordinate Space`（决定采样值按哪个空间解释）、`Interpolate Mesh Sampling`（在 Update 段跟帧插值）、`Write To Particle Position`、`Source Movement Scale`（默认 (1,1,1)）。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 角色全身冒火 | Mesh Sampling Type = Triangle / Vertex，配随机种子 |
| 刀尖拖尾 | Socket 模式，绑武器插槽名 |
| 脚步灰尘 | Bone 模式，选脚骨 |
| 贴着表面不穿模 | 勾 Offset Position Along Sampled Normal，填 1–3 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **旧路径是无 V2 的重定向**：文档和资源都用 `/Spawn/Location/V2/`，直接读旧路径的 `VersionData` 什么也读不到。
- **Sampling Type 一换字段全变**：Bone 有 Bone Index，Triangle 有 Triangle Coordinate。
- **速度继承默认 1**：角色瞬移时粒子会被甩飞，勾 Speed Limit。
- **骨骼网格必须有效**：没有 Skeleton 或没勾选骨骼更新，采样会失败。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Sampling Type 选对了吗？对应字段填了吗？
2. 采样位置需不需要沿法线外移？
3. 速度继承会不会过猛？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Skeletal Mesh Location  （3 个未命名 Section，面板上按折叠段显示）
├─ Skeletal Mesh              骨骼网格资源
├─ Mesh Sampling Type         采样类型：Bone / Socket / Vertex / Triangle
├─ Bone Sampling Mode / Bone / Socket Index
├─ Vertex ID / Triangle ID / Triangle Coordinate
├─ Sampled Position Offset    (0,0,0)
├─ Inherit Velocity (Scale)   1.0
└─ 高级：Random Seed / Coordinate Space / Orientation / 速度限制 / 插值

【文档结构】
A23 · 骨骼网格位置 Skeletal Mesh Location
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Skeletal Mesh / Mesh Sampling Type（主要字段）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

> 面板共 40+ 个变量，Section 名为空，这里按功能分组描述。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Skeletal Mesh | 骨骼网格 | Asset | — | — | — |
| Mesh Sampling Type | 采样类型 | Enum | Bone / Socket / Vertex / Triangle | Bone | — |
| Bone Sampling Mode | 骨骼采样模式 | Enum | `Random (Filtered Bones)` / `Random (Unfiltered Bones)` / `Random (All Bones)` / `Direct (Filtered Bones)` / `Direct (Unfiltered Bones)` / `Direct (All Bones)` | Random (All Bones) | — |
| Module.Bone / Socket Index | 骨骼/插槽索引 | Int | — | 0 | — |
| Module.Vertex ID | 顶点 ID | Int | — | 0 | — |
| Module.Triangle ID | 三角形 ID | Int | — | 0 | — |
| Module.Triangle Coordinate | 三角形重心坐标 | Vector 3f | — | (0.333,0.333,0.333) | ▢ |
| Module.Sampled Position Offset | 采样位置偏移 | Vector 3f | — | (0,0,0) | — |
| Module.Inherit Velocity (Scale) | 继承速度倍率 | Float | — | 1.0 | — |
| Module.Inherited Velocity Speed Limit | 继承速度上限 | Float | 需勾开关 | 250 | ▢ |
| Module.Offset Position Along Sampled Normal | 沿法线偏移 | Float | 需勾开关 | 1 | ▢ |
| Module.Random Seed | 随机种子 | Int（高级） | — | 0 | ▢ |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A07 偏移位置](A07_偏移位置_OffsetPosition.md) —— 正文「Offset Position」，见 §3 字段逐个说

</details>

<!-- footer-index -->

---

> **编号 A23** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A22 CameraOffset](A22_相机偏移_CameraOffset.md) ｜ 下一篇 [A24 ScaleSpriteSize](A24_Sprite大小缩放_ScaleSpriteSize.md)
