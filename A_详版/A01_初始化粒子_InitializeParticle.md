# A01 · 初始化粒子 Initialize Particle

> 路径 `/Niagara/Modules/Spawn/Initialization/V2/InitializeParticle` · 执行阶段 **⑤ 粒子生成（Particle Spawn）** · Add 分组 初始化
> 一句话：粒子出生那一刻的全部初始值都在这里定。
> **这是最常调的模块。** 面板是**动态展开式**：Mode 下拉换一个选项，下面的字段跟着变——所以「我找不到你说的字段」多半是模式没选对。
> 枚举值来自引擎枚举资源（`ENiagara_ColorInitializationMode`、`ENiagara_LifetimeMode`、`ENiagara_MassInitializationMode`、`ENiagara_PositionInitializationMode`、`ENiagara_SizeScaleMode`）；字段清单见文末附录。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：初始化粒子通用属性；未勾选的项沿用此前设置的值。

> **什么时候用**：属于「Initialization」组，可用阶段 见文档开头。遇到与「Initialization」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：初始化粒子通用属性；未勾选的项沿用此前设置的值。
> **英文原文**：Initialize common particle attributes. If a value is unchecked, pass through a previously set value for that attribute.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Point Attributes（点 / 粒子通用属性）

<details>
<summary>展开：Point Attributes（点 / 粒子通用属性）</summary>

> 这是第一张折叠卡，展开后依次是 Lifetime → Color → Position → Mass → Material Random 五行。

#### 3.1.1 Lifetime

<details>
<summary>展开：Lifetime</summary>

> **用途**：控制粒子活多久。它同时决定**峰值粒子数**（≈ Spawn Rate × 平均生命）和「什么时候集体消失」。

| Lifetime Mode 选项 | 会出现哪些字段 | 默认值 | 改了会怎样 |
|---|---|---|---|
| **Direct Set** | `Lifetime` | **1.0 秒** | 所有粒子寿命相同，同一时刻集体死亡 |
| **Random** | `Lifetime Min`、`Lifetime Max`、`Lifetime Randomness Mode` | Min/Max **0 / 0**；Randomness **Simulation Defaults** | 每颗粒子在区间内随机死 |

> **默认值的坑**：Random 下 Min/Max 都是 **0**，不填就是「出生即死」，看起来像没生成粒子。至少把 Max 填上（如 0.5–1.5）。

</details>

#### 3.1.2 Color

<details>
<summary>展开：Color</summary>

> **用途**：决定粒子**出生时**的颜色。`Scale Color` 是在这个颜色上**乘**曲线，所以这里给的是基础色。

##### 3.1.2.1 Color Mode：4 个选项分别展开什么

<details>
<summary>展开：Color Mode：4 个选项分别展开什么</summary>

| Color Mode | 出现的字段 | 默认值 | 改了会怎样 |
|---|---|---|---|
| **Unset** | 无 | — | 完全不动颜色，沿用上游/渲染器默认（通常白色） |
| **Direct Set** | `Color` | **(1,1,1,1) 纯白不透明** | 所有粒子同一色，最可控 |
| **Random Range** | `Color Minimum`、`Color Maximum`、`Color Channel Mode` | Min **(0,0,0,1) 黑** / Max **(1,1,1,1) 白** | 在两色之间随机；默认黑↔白，会出灰阶 |
| **Random Hue/Saturation/Value** | `Color`、`Hue Shift Range`、`Saturation Range`、`Value Range`、`Alpha Scale Range` + 4 个勾选框 | `Color` 白；四个 Range 全 **(0,0)** | 以基础色为锚做 HSV 偏移 |

> 面板上 `Hue Shift Range` / `Saturation Range` / `Value Range` / `Alpha Scale Range` 每行前面**都有一个勾选框**（对应 `AdjustHue` / `AdjustSaturation` / `AdjustValue` / `AdjustAlpha`），不勾的那一项不参与调整。
> 显隐机制（0E）：`Hue Shift Range` ← 行首勾选框 调整色相（AdjustHue），勾上才生效（机制四）；`Saturation Range` ← 行首勾选框 调整饱和度（AdjustSaturation），勾上才生效（机制四）；`Value Range` ← 行首勾选框 调整明度（AdjustValue），勾上才生效（机制四）；`Alpha Scale Range` ← 行首勾选框 调整透明度（AdjustAlpha），勾上才生效（机制四）。

</details>

##### 3.1.2.2 Color Channel Mode：3 个选项（仅 Random Range 下出现）

<details>
<summary>展开：Color Channel Mode：3 个选项（仅 Random Range 下出现）</summary>

| 选项 | 默认 | 改了会怎样 | 副作用 |
|---|---|---|---|
| **Link RGB / Link A** | ✔ 默认 | RGB 一起随机，Alpha 单独 | 颜色干净 |
| **Link RGBA** | — | RGB 与 Alpha 一起随机 | 可能「越透明越暗」 |
| **Random Individual Channels** | — | R/G/B 各自独立随机 | 变化最大，**容易脏色** |

</details>

##### 3.1.2.3 Color Randomness Mode

<details>
<summary>展开：Color Randomness Mode</summary>

`Simulation Defaults` / `Determinisitic` / `Non-Deterministic`，默认**第一项**。控制随机值的求值方式，调效果时不用动。

</details>

</details>

#### 3.1.3 Position

<details>
<summary>展开：Position</summary>

> **用途**：决定粒子**出生位置**从哪来。它和 Shape Location 是竞争关系，后执行的会覆盖。

| 选项 | 出现的字段 | 默认值 | 改了会怎样 |
|---|---|---|---|
| **Unset** | 无 | — | 不改位置，完全交给位置模块 |
| **Direct Set** | `Position` | **(0,0,0)** | 所有粒子强制从该坐标出生，覆盖位置模块结果 |
| **Simulation Position** | 无额外字段 | ✔ **默认** | 用模拟中的位置值 |

**Position Offset 是单独一行，前面带勾选框**（`UsePositionOffset`，默认**不勾**）：

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Position Offset` | 位置偏移 | 在起始位置基础上再加的偏移量 | **(0,0,0)** | — | — | 数值越大整体抬得越高；Spawn 段是一次性挪动，Update 段每帧叠加会持续位移 |
| `Position Offset Coordinate Space` | 位置偏移坐标空间 | 偏移量按哪个坐标空间解释 | World | — | — | 换选项改变偏移参照的轴：World 按世界轴，Local 按局部轴 |

> 显隐机制（0E）：`Position Offset` ← 行首勾选框 启用位置偏移（UsePositionOffset），勾上才生效（机制四）；`Position Offset Coordinate Space` ← 启用位置偏移 = 勾选 时出现（机制二）。

</details>

#### 3.1.4 Mass

<details>
<summary>展开：Mass</summary>

> **用途**：影响碰撞反弹、受力响应。纯视觉特效用默认即可，做碎片手感才调。

| 选项（面板原文） | 出现的字段 | 默认值 | 改了会怎样 |
|---|---|---|---|
| **Unset / (Mass of 1)** | 无 | ✔ 默认 | 质量固定 1 |
| **Direct Set** | `Mass` | **1.0** | 指定质量；越大越沉、反弹越小 |
| **Random** | `Mass Min`、`Mass Max`、`Mass Randomness Mode` | **0.75 / 1.25** | 每粒子在区间随机；这是本模块唯一「开箱可用」的随机组 |

</details>

#### 3.1.5 Material Random（本组最后一行）

<details>
<summary>展开：Material Random（本组最后一行）</summary>

> **用途**：给每颗粒子一个随机值，写进材质的 `MaterialRandom` 参数，用来做「同批粒子材质略有差异」。
> 面板上这一行**本身带勾选框**（就是 `Write Material Random`，默认**勾选**），不勾时右边的值不写入。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Write Material Random`（勾选框） | 写入材质随机数 | 是否把随机值写入材质参数的总开关（勾选框画在 `Material Random` 行左侧） | ✔ 勾选 | — | — | 勾选框画在 `Material Random` 行左侧（机制四），取消勾选后不再写材质随机值 |
| `Material Random` | 材质随机 | 写进材质 `MaterialRandom` 参数的随机值 | **0**（也可接动态输入，如 `Calculate Random Range Float`） | — | — | 数值改变每颗粒子的材质随机结果；换成 0–1 的 Random Range 可得均匀分布 |

> 显隐机制（0E）：`Write Material Random` 是行首勾选框，勾上才生效（机制四）；`Material Random` ← 行首勾选框 写入材质随机数（Write Material Random），勾上才生效（机制四），且为高级项。

> **更正**：上一版我把这块放进「高级」折叠区，是错的——它就在 Point Attributes 组末尾，不需要展开任何折叠。

</details>

</details>

### 3.2 Sprite Attributes

<details>
<summary>展开：Sprite Attributes</summary>

> 展开后依次是 Sprite Size Mode → Sprite Rotation Mode → Sprite UV Mode。
（面片：尺寸 / 角度 / UV）

> **用途**：决定面片的**初始尺寸、角度、UV**。这些值是基准，Update 段的 Size / Rotation 模块会继续乘。

#### 3.2.1 Sprite Size Mode（5 项）

<details>
<summary>展开：Sprite Size Mode（5 项）</summary>

| 选项（面板原文） | 会出现哪些字段 | 默认值 | 含义与坑 |
|---|---|---|---|
| **Unset** | 无 | ✔ 默认 | 不改尺寸，用渲染器默认（通常 25） |
| **Uniform** | `Uniform Sprite Size` | **0** | 单值，长宽相等（cm）。**0 = 完全看不见**，必须填，如 10–40 |
| **Non-Uniform** | `Sprite Size`（X, Y） | **(0, 0)** | 长宽分开填。拖尾、光束用；两个 0 同样看不见 |
| **Random Uniform** | `Uniform Sprite Size Min`、`Uniform Sprite Size Max` | **0 / 0** | 每粒子等比随机。都是 0 时全不可见 |
| **Random Non-Uniform** | `Sprite Size Min`、`Sprite Size Max`（各含 X,Y） | **(0,0) / (0,0)** | XY 各自随机，碎片、不规则烟团用 |

> 选 Random 系列时下面还会多一行 **`Sprite Size Randomness Mode`**（默认 `Simulation Defaults`）。
> **一句话记法**：除 Unset 外默认全 0，选了就得填数。（枚举里就是这五个名字，下拉按此顺序排列。）

</details>

#### 3.2.2 Sprite Rotation Mode（4 项，不是 2 项）

<details>
<summary>展开：Sprite Rotation Mode（4 项，不是 2 项）</summary>

> 枚举 `ENiagara_SpriteRotationMode`，面板里的顺序：Unset → Random → Direct Angle (Degrees) → Direct Normalized Angle (0-1)。默认 **Unset**。

| 选项（面板原文） | 会出现哪些字段 | 默认值 | 含义与坑 |
|---|---|---|---|
| **Unset** | 无 | ✔ 默认 | 不改角度 |
| **Random** | `Sprite Rotation Angle Min`、`Sprite Rotation Angle Max`、`Sprite Rotation Randomness Mode` | **0 / 0** + Simulation Defaults | 每粒子随机角度。**默认 0/0 等于没随机**，至少把 Max 填 360 |
| **Direct Angle (Degrees)** | `Sprite Rotation Angle` | **0（度）** | 按角度给：90 = 四分之一圈 |
| **Direct Normalized Angle (0-1)** | `Sprite Rotation Angle` | **0（0–1）** | 按归一化给：0.5 = 180°、1 = 360° |

> 两个 Direct 用的是**同一个字段名**，只差单位。写曲线用 Normalized 版省事——曲线默认就是 0–1，不用再乘 360。

</details>

#### 3.2.3 Sprite UV Mode（5 项）

<details>
<summary>展开：Sprite UV Mode（5 项）</summary>

> 枚举 `ENiagara_UVFlippingMode`。控制的是**贴图 UV 的镜像翻转**，不是裁切。默认 **Unset**。

| 选项（面板原文） | 会出现哪些字段 | 含义 |
|---|---|---|
| **Unset** | 无（这一项没有子项） | 不翻转 |
| **Random X** | `Sprite UV Scale` | 每粒子随机沿 U 方向镜像 |
| **Random Y** | `Sprite UV Scale` | 每粒子随机沿 V 方向镜像 |
| **Random X / Y** | `Sprite UV Scale` | U、V 各自独立随机 |
| **Custom** | `Sprite UV Scale` | 手动指定翻转 |

> `Sprite UV Scale` 默认 **(1,1)** = 用整张贴图；小于 1 只取一块。它和 `Sub UV Animation` 是两套东西——帧动画走 27 号文档。

</details>

</details>

### 3.3 Mesh Attributes

<details>
<summary>展开：Mesh Attributes</summary>

> 展开后依次是 Mesh Scale Mode → Mesh Renderer Array Visibility Mode。用 Sprite 渲染器时整组无效。
（网格）

> **用途**：只对 **Mesh Renderer** 生效（用 Sprite 渲染器时整组无效）。

#### 3.3.1 Mesh Scale Mode（5 项）

<details>
<summary>展开：Mesh Scale Mode（5 项）</summary>

| 选项 | 会出现哪些字段 | 默认值 | 含义与坑 |
|---|---|---|---|
| **Unset** | 无 | ✔ 默认 | 不改，模型按资产原始尺寸 |
| **Uniform** | `Mesh Uniform Scale` | **0** | 单值等比。**0 = 缩成一个点**，必须填（1 = 原始大小） |
| **Non-Uniform** | `Mesh Scale`（X, Y, Z） | **(1, 1, 1)** | XYZ 分开，会把模型拉变形 |
| **Random Uniform** | `Mesh Uniform Scale Min`、`Max` | **0 / 0** | 每粒子等比随机，默认 0/0 会全部消失 |
| **Random Non-Uniform** | `Mesh Scale Min`、`Max` | **(0,0,0) / (0,0,0)** | 各轴随机，碎片感强 |

> 选 Random 系列时下面多一行 **`Mesh Scale Randomness Mode`**。

</details>

#### 3.3.2 Mesh Renderer Array Visibility Mode（3 项）

<details>
<summary>展开：Mesh Renderer Array Visibility Mode（3 项）</summary>

| 选项 | 会出现哪些字段 | 默认值 | 含义 |
|---|---|---|---|
| **Unset** | 无 | ✔ 默认 | 用渲染器默认 |
| **Direct Set** | `Mesh Renderer Mesh Index` | **0** | 固定用 Mesh 数组第几个（0 = 第一个） |
| **Random** | `Mesh Renderer Random Seed` | **0** | 每粒子在数组里随机取一个 |

> 渲染器里只有一个 Mesh 时，这行不用管。

</details>

</details>

### 3.4 Ribbon Attributes（飘带）

<details>
<summary>展开：Ribbon Attributes（飘带）</summary>

#### 3.4.1 先说「飘带」是什么

<details>
<summary>展开：先说「飘带」是什么</summary>

**Ribbon Renderer 把一串粒子首尾连成一条带子**。Sprite 渲染器是「一颗粒子 = 一张面片」，Ribbon 是「很多粒子 = 一条连续的面片」：

```
Sprite:    ●   ●   ●   ●        四个独立点
Ribbon:    ●━━━●━━━●━━━●        连成一条带，能做拖尾、刀光、激光、水流
```

所以：**只有 Emitter 挂了 Ribbon Renderer，而且粒子被连成一串时，这一组三项才有东西可改**。用 Sprite / Mesh 渲染器时，这三项写什么都不会有可见变化——这就是你「调了没看出区别」的最可能原因。

</details>

#### 3.4.2 Ribbon Width / Facing / Twist Mode：三个下拉分别控制什么（改了会怎样）

<details>
<summary>展开：Ribbon Width / Facing / Twist Mode：三个下拉分别控制什么（改了会怎样）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| **Ribbon Width Mode** | 改变**这条带子的宽度**。5 → 40 就是细线变粗带。它写进 `Particles.RibbonWidth`，是**初始值**，后面可用 `B186_缩放飘带宽度_ScaleRibbonWidth.md` 按生命变化 |
| **Ribbon Facing Mode** | 决定带子**朝哪个方向摊开**。写进 `Particles.RibbonFacing`——**但只有在 Ribbon 渲染器的 Facing Mode 选 `Custom` 或 `CustomSideVector` 时才生效**；渲染器默认是 `Screen`（永远面向镜头），此时这个向量被完全忽略 |
| **Ribbon Twist Mode** | 让带子沿长度方向**扭转**。0 = 平带；90 = 带子侧过来（正面看变细）；180 = 翻面。做螺旋光带、飘动布条时调 |

> **两个常见的「没反应」陷阱**
> 1. **Facing Vector 被忽略**：渲染器 Facing Mode 默认是 `Screen`，必须改成 `Custom` 才读这个值。另外 `CustomSideVector` 模式**不支持 Twist**（源码注释明确写了）。
> 2. **Twist 看不出来**：需要先有可见宽度的带子（Width 调到 20+），且带子至少有 2 段（≥3 颗粒子），否则扭了也没形状变化。

</details>

#### 3.4.3 为什么你调三个值都没变化——按这个顺序查

<details>
<summary>展开：为什么你调三个值都没变化——按这个顺序查</summary>

1. **Emitter 有没有 Ribbon Renderer？** Renderer 栈里只有 Sprite 的话，这一组完全是空转。要先加 Ribbon Renderer，并给它一个材质（否则带子可能透明不可见）。
2. **粒子有没有连成一串？** 渲染器靠 `Particles.RibbonLinkOrder` 排序连接粒子。没写这个属性时带子不会正确成形。官方 Beam 模板里的做法是用 `Set Attribute` 把 `Particles.RibbonLinkOrder` 写成 `Particles.NormalizedAge`，让粒子按年龄首尾相连。
3. **粒子数够不够？** 只有 1 颗粒子时连不出带子，至少 2 颗，想看出 Twist 要 3 颗以上。
4. **Facing Mode 是不是 Screen？** 是的话 Facing Vector 怎么改都没用，见上表。

</details>

#### 3.4.4 最小试验（30 秒看出差别）

<details>
<summary>展开：最小试验（30 秒看出差别）</summary>

1. 在 Emitter 上加 **Ribbon Renderer**，材质用引擎自带的默认半透明材质。
2. 加一个 `Set Attribute`（Particle Update 阶段）：`Particles.RibbonLinkOrder` ← `Particles.NormalizedAge`。
3. Spawn Rate 给 20，Lifetime 给 2 秒，让带子上同时有 40 颗粒子。
4. 回到本模块：`Ribbon Width Mode = Direct Set`，Width 从 **5 改到 40** ——这时应该立刻看到细线变粗带。
5. 再改 `Twist` 0 → 90 → 180，观察带子翻转。
6. 想测 Facing：把 Ribbon 渲染器的 Facing Mode 改成 `Custom`，再改 Facing Vector。

> 官方说明「Initialize Particle 已内置 Ribbon 初始化」指的是**宽度 / 朝向 / 扭转的初始值**，不包括粒子连接顺序——`RibbonLinkOrder` 仍需自己写。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火花：小而亮、生命短 | Lifetime `Random` 0.3–0.6 · Color `Direct Set` 亮黄偏白 · Sprite Size `Random Uniform` 5–10 |
| 烟：大、灰、生命长 | Lifetime 3–5 · Color `Random Range` 深灰两色、Alpha 0.3 · Size `Random Uniform` 100–200 |
| 同色系随机 | Color `Random Hue/Saturation/Value`，Hue Shift 给 ±10° 左右 |
| 碎片随机 | Size `Random Non-Uniform` · Rotation `Random` 0–360 |
| 材质每粒子略有差异 | 勾选 `Write Material Random`，`Material Random` 换成 Random Range Float 0–1 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Color Mode 换了字段就变**，别照别人的面板找字段。
- **Alpha 忘了给**：默认不透明，要半透必须显式调。
- **Sprite Size 与 Scale Sprite Size 是「乘」**：25 × 2 = 50。
- **两个 Direct（角度制 / 归一化）容易填错量级**：归一化下填 90 会转 90 圈。
- **Mass 影响碰撞手感**：弹地火星可试 0.1–0.5。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 每个 Mode 是否选对？选完有没有出现预期字段？
2. Alpha 到 0 的时机和 Scale Color 淡出同步吗？
3. 尺寸会被 Update 段乘掉多少？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

   └─ 6. 相关模块

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

- 顶部 4 个 tab：**Ribbon / Mesh / Sprite / Point / 所有** —— 只是按渲染器过滤显示，不改变字段。
- 下面 4 个**可折叠大类**，顺序固定：**Point Attributes → Sprite Attributes → Mesh Attributes → Ribbon Attributes**。
- 本文档把这四类作为四个「章」，每章下面再按面板行序号展开——章节顺序与面板一致。
- 这四类就是上图的四个 `▶` 折叠头；展开哪个，下面才会出现对应字段。

```

【文档结构】
A01 · 初始化粒子 Initialize Particle
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Point Attributes（点 / 粒子通用属性）
   │  ├─ 3.2 Sprite Attributes
   │  ├─ 3.3 Mesh Attributes
   │  └─ 3.4 Ribbon Attributes（飘带）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  ├─ 5.2 补充说明
   │  ├─ 5.3 模式 / 开关
   │  └─ 5.4 具体字段
   └─ 6. 相关模块
```

</details>

### 5.2 补充说明

<details>
<summary>展开：补充说明</summary>

> 面板可调项 **66** 个（已剔除内部变量）。

</details>

### 5.3 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Sprite Size Mode | Sprite 大小模式 | Enum | `Unset` / `Uniform` / `Non-Uniform` / `Random Uniform` / `Random Non-Uniform` | Unset | — |
| Sprite Rotation Mode | Sprite 旋转模式 | Enum | `Unset` / `Random` / `Direct Angle (Degrees)` / `Direct Normalized Angle (0-1)` | Unset | — |
| Sprite UV Mode | Sprite UV 模式 | Enum | `Unset` / `Random X` / `Random Y` / `Random X / Y` / `Custom` | Unset | — |
| Mesh Scale Mode | 网格缩放模式 | Enum | `Unset` / `Uniform` / `Non-Uniform` / `Random Uniform` / `Random Non-Uniform` | Unset | — |
| Lifetime Mode | 生命模式 | Enum | `Direct Set` / `Random` | Direct Set | — |
| Color Mode | 颜色模式 | Enum | `Unset` / `Direct Set` / `Random Range` / `Random Hue/Saturation/Value` | Direct Set | — |
| Color Channel Mode | 颜色通道模式 | Enum | `Link RGB / Link A` / `Link RGBA` / `Random Individual Channels` | RGB 与 Alpha 一起随机还是分开 | — |
| Position Mode | 位置模式 | Enum | `Unset` / `Direct Set` / `Simulation Position` | 出生位置从哪来 | — |
| Mass Mode | 质量模式 | Enum | `Unset / (Mass of 1)` / `Direct Set` / `Random` | 质量怎么给 | — |
| Sprite Size Randomness Mode | Sprite 大小随机模式 | Enum | `Simulation Defaults` / `Determinisitic` / `Non-Deterministic` | 随机取值的求值方式（引擎原文拼写如此） | 高级 |
| Sprite Rotation Randomness Mode | Sprite 旋转随机模式 | Enum | 同上 | 同上 | 高级 |
| Sprite UV Randomness Mode | Sprite UV 随机模式 | Enum | 同上 | 同上 | 高级 |
| Mesh Scale Randomness Mode | 网格缩放随机模式 | Enum | 同上 | 同上 | 高级 |
| Lifetime Randomness Mode | 生命随机模式 | Enum | 同上 | 同上 | 高级 |
| Mass Randomness Mode | 质量随机模式 | Enum | 同上 | 同上 | 高级 |
| Color Randomness Mode | 颜色随机模式 | Enum | 同上 | 同上 | 高级 |
| Write Material Random | 写入材质随机 | Bool | 勾选 / 不勾选 | 把随机值写回材质参数 | ▢ |
| UsePositionOffset | 启用位置偏移 | Bool | 勾选 / 不勾选 | 勾上才应用下面的偏移值 | ▢ |
| AdjustHue | 调整色相 | Bool | 勾选 / 不勾选 | 开启后色相参与 HSV 调整 | ▢ |
| AdjustSaturation | 调整饱和度 | Bool | 勾选 / 不勾选 | 开启后饱和度参与调整 | ▢ |
| AdjustValue | 调整明度 | Bool | 勾选 / 不勾选 | 开启后明度参与调整 | ▢ |
| AdjustAlpha | 调整透明度 | Bool | 勾选 / 不勾选 | 控制是否对 Alpha 做 HSV 调整 | ▢ |

</details>

### 5.4 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Module.Lifetime | 生命 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1 | — |
| Module.Mass | 质量 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1 | — |
| Module.Sprite Rotation Angle | Sprite 旋转角度 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Mesh Scale | 网格缩放 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1.0, 1.0, 1.0) | — |
| Module.Material Random | 材质随机 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | ▢ |
| Module.Color | 颜色 | Linear Color | 颜色选择器，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1.0, 1.0, 1.0, 1.0) | — |
| Module.Sprite UV Scale | Sprite UV 缩放 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1.0, 1.0) | — |
| Module.Mesh Uniform Scale Max | 网格等比缩放上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Uniform Sprite Size Max | 统一大小上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Sprite Size Max | Sprite 大小上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | — |
| Module.Uniform Sprite Size | 统一 Sprite 大小 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Uniform Sprite Size Min | 统一大小下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Sprite Size | Sprite 大小 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | — |
| Module.Sprite Size Min | Sprite 大小下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | — |
| Module.Mesh Uniform Scale | 网格等比缩放 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Mesh Scale Min | 网格缩放下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 0.0) | — |
| Module.Mesh Scale Max | 网格缩放上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 0.0) | — |
| Module.Mesh Uniform Scale Min | 网格等比缩放下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Lifetime Min | 生命下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Color Maximum | 颜色上限 | Linear Color | 颜色选择器，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (1.0, 1.0, 1.0, 1.0) | — |
| Module.Lifetime Max | 生命上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Color Minimum | 颜色下限 | Linear Color | 颜色选择器，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 0.0, 1.0) | — |
| Module.Hue Shift Range | 色相偏移范围 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | ▢ |
| Module.Saturation Range | 饱和度范围 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | ▢ |
| Module.Value Range | 明度范围 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | ▢ |
| Module.Alpha Scale Range | Alpha 缩放范围 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0) | ▢ |
| Module.Sprite Rotation Angle Min | 旋转角度下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | 高级 |
| Module.Sprite Rotation Angle Max | 旋转角度上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | 高级 |
| Module.Position Offset | 位置偏移 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 0.0) | ▢ |
| Module.Position Offset Coordinate Space | 位置偏移坐标空间 | Enum | `World` / `Local` / `Simulation` | 0 | ▢ |
| Module.Mass Max | 质量上限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 1.25 | — |
| Module.Mass Min | 质量下限 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0.75 | — |
| Module.Mesh Renderer Info | 网格渲染器信息 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | — | — |
| Module.Mesh Renderer Mesh Index | 网格渲染器网格索引 | Int | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Mesh Renderer Random Seed | 网格渲染器随机种子 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |
| Module.Position | 位置 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 0.0) | — |
| Module.Ribbon Width | 飘带宽度 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 5 | — |
| Module.Ribbon Twist | 飘带扭转 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | — | — |
| Module.Ribbon Facing Vector | 飘带朝向矢量 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | (0.0, 0.0, 1.0) | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A04 形状位置](A04_形状位置_ShapeLocation.md) —— 正文「Shape Location」，见 §3 字段逐个说
- [A15 颜色缩放](A15_颜色缩放_ScaleColor.md) —— 正文「Scale Color」，见 §3 字段逐个说
- [A19 生成速率](A19_生成速率_SpawnRate.md) —— 正文「Spawn Rate」，见 §3 字段逐个说
- [A24 Sprite 大小缩放](A24_Sprite大小缩放_ScaleSpriteSize.md) —— 正文「Scale Sprite Size」，见 §4 调参参考
- [A26 序列帧动画](A26_序列帧动画_SubUVAnimation.md) —— 正文「Sub UV Animation」，见 §3 字段逐个说

</details>

<!-- footer-index -->

---

> **编号 A01** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 下一篇 [A02 EmitterState](A02_发射器状态_EmitterState.md)
