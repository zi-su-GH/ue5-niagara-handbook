# A25 · Sprite 朝向与对齐 Sprite Facing and Alignment

> 路径 `/Niagara/Modules/Update/Renderers/Sprite/SpriteFacingAndAlignment` · 可用阶段 全部（含 Emitter 两段） · Add 分组 精灵
> 一句话：控制 Sprite 朝哪看、长边对哪个方向。**Align Sprite to Velocity、Sprite Facing 这两个旧名在引擎里已不存在。**

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：写两个向量——`Facing`（面朝哪）和 `Alignment`（精灵的长边沿哪）。Sprite 渲染器拿这两个向量决定面片怎么摆。

> **什么时候用**：拖尾顺着速度方向拉长、闪电沿法线立起来、Sprite 不做 billboard 而是固定朝向。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：设置 Sprite 的朝向与对齐向量。
> **英文原文**：Sets the sprite facing and alignment vectors.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Write Alignment（写入对齐）与 Sprite Alignment

<details>
<summary>展开：Write Alignment（写入对齐）与 Sprite Alignment</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☑ 勾选（✔ **默认**） | 把 `Sprite Alignment` 写给渲染器，决定精灵的长边方向 |
| ☐ 不勾 | 不改对齐向量 |

`Sprite Alignment` 默认 **(0,0,0)**。典型用法：绑 `Particles.Velocity`，让拖尾顺着飞行方向拉长。

</details>

### 3.2 Write Facing（写入朝向）与 Sprite Facing

<details>
<summary>展开：Write Facing（写入朝向）与 Sprite Facing</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☑ 勾选（✔ **默认**） | 把 `Sprite Facing` 写给渲染器，决定面片朝哪个方向 |
| ☐ 不勾 | 不改朝向向量 |

`Sprite Facing` 默认 **(0,0,0)**。典型用法：绑相机方向做 billboard，或绑表面法线。

> 两个开关**默认都是勾上的**（`StaticSwitchDefaultValue = 1`）。不想要某个向量就把对应开关取消。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 拖尾顺速度拉长 | Write Alignment 勾，Sprite Alignment 绑 `Particles.Velocity` |
| 闪电沿法线立起 | Write Facing 勾，Sprite Facing 绑碰撞法线 |
| 完全由渲染器控制 | 两个开关都不勾 |
| 固定朝向 | 直接填一个常量向量 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **两个开关默认都勾**：填了 0 向量会覆盖渲染器原本的朝向，看起来像「精灵变扁/消失」。
- **Facing 和 Alignment 不是同一个东西**：前者是面朝哪，后者是长边沿哪。搞混会得到旋转 90° 的结果。
- **需要渲染器配合**：Sprite Renderer 的 Facing Mode 决定它读不读这些值（Custom 才读）。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 两个开关哪些真需要勾？
2. 向量绑对了吗？Velocity 还是 Normal？
3. 渲染器的 Facing Mode 支持读这些值吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Sprite Facing and Alignment   （无 tab、无折叠分组）
├─ Write Alignment ☑  →  Sprite Alignment (0,0,0)
└─ Write Facing    ☑  →  Sprite Facing   (0,0,0)

【文档结构】
A25 · Sprite 朝向与对齐 Sprite Facing and Alignment
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Write Alignment（写入对齐）与 Sprite Alignment
   │  └─ 3.2 Write Facing（写入朝向）与 Sprite Facing
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   └─ 5. 附录 · 面板字段
      ├─ 5.1 面板结构
      └─ 5.2 面板字段表
```

> 面板只有 2 个字段，其余是 `StackContext.SpriteAlignment` / `SpriteFacing` 内部变量。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 依据 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)：`Write Alignment` / `Write Facing` 是行首勾选框，勾上后对应的向量才生效。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Write Alignment | 写入对齐 | Bool（inline 勾选） | 勾选 / 不勾选 | ✔ 勾选 | — |
| Module.Sprite Alignment | 对齐向量 | Vector 3f | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0,0,0) | ▢ |
| Write Facing | 写入朝向 | Bool（inline 勾选） | 勾选 / 不勾选 | ✔ 勾选 | — |
| Module.Sprite Facing | 朝向向量 | Vector 3f | 常数 / 动态输入 | (0,0,0) | ▢ |

</details>

</details>

<!-- footer-index -->

---

> **编号 A25** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A24 ScaleSpriteSize](A24_Sprite大小缩放_ScaleSpriteSize.md) ｜ 下一篇 [A26 SubUVAnimation](A26_序列帧动画_SubUVAnimation.md)
