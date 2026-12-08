# A04 · 形状位置 Shape Location

> 路径 `/Niagara/Modules/Spawn/Location/V2/ShapeLocation` · 可用阶段 **⑤ 粒子生成（Particle Spawn）**（也允许 Update / Event / ⑥ 粒子更新(模拟阶段)，用于重塑位置） · Add 分组 位置
> 一句话：决定粒子从哪个形状里冒出来。5.x 把 Box / Sphere / Cone / Cylinder / Torus 等旧模块全并进了这一个。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：在粒子出生时给一个位置（可选同时给法线/切线/朝向），让粒子从球体表面、盒体内部、圆锥口等地方冒出来。

> **什么时候用**：几乎所有非「单点发射」的效果都要它。位置给完，`Add Velocity` 再决定往哪飞。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：在指定形状内或表面上生成位置、法线、切线等属性。
> **英文原文**：Places particles within or on the surface of a shape, generating position, normal and tangent attributes.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Shape（形状/粒子出生位置所依附的几何形状）

<details>
<summary>展开：Shape（形状/粒子出生位置所依附的几何形状）</summary>

> **编号与隶属说明**：本段只有 **2 个常驻字段**（换任何形状都在）——`1. Shape Primitive` 和 `2. Apply To Particle Position`。`1.1`～`1.6` 是**选中 `Shape Primitive` 某个值之后才出现的专属输入字段**，所以挂在 `1.` 下面；切换选项后，上一组的专属字段整段消失。

#### 3.1.1 Shape Primitive（形状图元 · 常驻）

<details>
<summary>展开：Shape Primitive（形状图元 · 常驻）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Shape Primitive** | 形状图元 | 决定粒子从哪种几何体里出生，是整段的开关 | Sphere | `Sphere` / `Cylinder` / `Box / Plane` / `Torus` / `Ring / Disc` / `Cone` | — | 可选 `Sphere` / `Cylinder` / `Box / Plane` / `Torus` / `Ring / Disc` / `Cone`；换哪个值，下面 `1.1`～`1.6` 就换成哪一组专属字段——「我找不到你说的参数」最常见就是这个原因 |

##### 3.1.1.1 Sphere（球体）

<details>
<summary>展开：Sphere（球体）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Sphere Radius** | 球半径 | 球体的半径，单位 cm；粒子在这个半径的球内或球面上生成 | 100 | — | Shape Primitive = Sphere | 调大球变大、粒子分布范围更广 |

</details>

##### 3.1.1.2 Cylinder（圆柱）

<details>
<summary>展开：Cylinder（圆柱）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Cylinder Height** | 柱高 | 圆柱沿轴向的高度，单位 cm | **100.0** | — | Shape Primitive = Cylinder | 调高柱体拉长，粒子沿高度方向分布更分散 |
| **Cylinder Radius** | 柱半径 | 圆柱横截面的半径，单位 cm | **100.0** | — | Shape Primitive = Cylinder | 调大柱体变粗 |
| **Cylinder Height Midpoint** | 高度中心 | 高度方向的中心位置，0–1 归一化 | **0.5** | — | Shape Primitive = Cylinder | 0.5 = 居中；调 0 或 1 让分布偏向柱底或柱顶 |

</details>

##### 3.1.1.3 Box / Plane（盒体 / 平面）

<details>
<summary>展开：Box / Plane（盒体 / 平面）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Box / Plane Mode** | 盒体 / 平面模式 | 决定这一组用三维盒还是二维平面，只切换下面显示哪两个字段，彼此并列 | Box | — | Shape Primitive = Box / Plane | Box 显示 Box Size + Box Midpoint；Plane 显示 Plane Size + Plane Midpoint |
| **Box Size** | 盒体尺寸 | 仅 Mode = Box 时显示，盒体三边长度，单位 cm | **(100, 100, 100)** | — | Shape Primitive = Box / Plane | 100 = 1 米；调大盒体变大 |
| **Box Midpoint** | 盒体中心 | 仅 Mode = Box 时显示，盒中心在局部空间的位置，0–1 归一化 | **(0.5, 0.5, 0.5)** | — | Shape Primitive = Box / Plane | 0.5 = 居中；调 0 或 1 让盒体偏向一侧。不是厘米，填 100 会把盒推到很远 |
| **Plane Size** | 平面尺寸 | 仅 Mode = Plane 时显示，平面 XY 尺寸，单位 cm | **(100, 100)** | — | Shape Primitive = Box / Plane | 调大平面变大；做地面撒点用它 |
| **Plane Midpoint** | 平面中心 | 仅 Mode = Plane 时显示，平面中心位置，0–1 归一化 | **(0.5, 0.5)** | — | Shape Primitive = Box / Plane | 0.5 = 居中 |

</details>

##### 3.1.1.4 Torus（圆环体）

<details>
<summary>展开：Torus（圆环体）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Torus Mode** | 圆环模式 | 分段按钮，决定下面是普通圆环还是环面纽结，是本组的开关 | Torus | `Torus` / `TorusKnot` | Shape Primitive = Torus | `Torus` = 普通圆环（显示 Large Radius / Handle Radius）；`TorusKnot` = 环面纽结（显示 Knot Ring Loops / Knot Helix Loops / Torus Knot Tube Radius） |

###### 3.1.1.4.1 Torus 模式（Torus Mode = Torus 时出现）

<details>
<summary>展开：Torus 模式（Torus Mode = Torus 时出现）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Large Radius** | 大圆半径 | 圆环中心到管截面中心的半径，单位 cm | **100.0** | — | Torus Mode = Torus | 调大整个圈变大 |
| **Handle Radius** | 管半径 | 管子本身的粗细，单位 cm | **25.0** | — | Torus Mode = Torus | 调大管子变粗 |

</details>

###### 3.1.1.4.2 TorusKnot 模式（Torus Mode = TorusKnot 时出现）

<details>
<summary>展开：TorusKnot 模式（Torus Mode = TorusKnot 时出现）</summary>

> 这组字段用来调环面纽结的缠绕方式：p、q 决定结的形状，管半径决定要不要再包一层管子。默认值：`Knot Ring Loops`=5、`Knot Helix Loops`=2、`Torus Knot Tube Radius`=10.0。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Knot Ring Loops** | 环向圈数（p） | 绕大圈多少次，公式里的 p；仅 TorusKnot 模式显示，取整数 | **5** | — | Torus Mode = TorusKnot | 调大主圈上的缠绕次数变多，结更复杂 |
| **Knot Helix Loops** | 螺旋圈数（q） | 绕管截面多少次，公式里的 q；仅 TorusKnot 模式显示，取整数 | **2** | — | Torus Mode = TorusKnot | 调大管子自身缠绕更密 |
| **Torus Knot Tube Radius** | 纽结管半径 | 沿环面纽结额外生成的一层管子，把结再包一圈 | 不勾 / **10.0** | — | Torus Mode = TorusKnot | 受行首 `Enable Torus Knot Radius` 勾选框控制：不勾时数值灰掉不生效，勾上后多出一层包覆管 |

</details>

###### 3.1.1.4.3 环面纽结是什么形状 · p/q 公式出处

<details>
<summary>展开：环面纽结是什么形状 · p/q 公式出处</summary>

**形状**：一根线在甜甜圈（环面）表面上绕着走，同时做两种绕圈——绕大圈 p 次、绕小截面 q 次，最后首尾接上，形成一个打结的闭环。p=5、q=2 就是引擎默认值，是个五瓣形的结。

**公式在哪**：不在 C++ / shader 源码里，而在引擎自带的 Niagara 函数资产 **`/Niagara/Functions/ParametricTorusKnot`**（本机 `Engine/Plugins/FX/Niagara/Content/Functions/ParametricTorusKnot.uasset`）里的 `NiagaraNodeCustomHlsl` 节点。资产里用 `Numeric::Mul` 把「采样角 t」分别乘 p、q 得到 u、v，再走 `Cosine` / `Sine` 算坐标。

**公式是啥**（引擎 Custom HLSL 原文，位置向量部分）：

```hlsl
float c_add_a_mul_cosv = float(c + a * cosv);
Torus.x = c_add_a_mul_cosv * cosu;
Torus.y = c_add_a_mul_cosv * sinu;
Torus.z = a * sinv;
```

| 符号 | 对应面板字段 | 默认值 | 含义 |
|---|---|---|---|
| `c` | Large Radius | 100 | 大圈半径：环面中心到管截面中心的距离 |
| `a` | Handle Radius | 25 | 管半径：管子本身有多粗 |
| `u` | Angle × Ring Loops (p) | — | 绕大圈的角度，p 决定绕几圈 |
| `v` | Angle × Helix Loops (q) | — | 绕管截面的角度，q 决定绕几圈 |
| `Torus` | 输出的位置 | — | 粒子出生点坐标 |

**什么意思**：`(c + a·cos v)` 是先算出「在管截面上走到哪」，它决定这一刻离中心轴多远；再乘 `cos u` / `sin u` 把这点绕大圈摆到对应方位；`z = a·sin v` 给出高度。u 转得快（p 大）就多绕大圈，v 转得快（q 大）就多绕管子，两者叠加就成了结。后面还有一阶导 `TorusTangent`、二阶导 `TorusNormal`、`cross` 出的 `TorusBitangent`，分别给粒子提供切线、法线、副切线方向。

> 字段描述原文：Ring Loops `(p)` = "How many times to loop around the main circle of the torus itself"；Helix Loops `(q)` = "How many times to loop around the cylinder which wraps itself around the main circle of the torus."

</details>

</details>

##### 3.1.1.5 Ring / Disc（圆环 / 圆盘）

<details>
<summary>展开：Ring / Disc（圆环 / 圆盘）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Ring / Disc Mode** | 环 / 盘模式 | 平面环的形态，分段按钮切换 | Circle | `Circle` / `Hexagon` | Shape Primitive = Ring / Disc | `Circle` = 正圆环；`Hexagon` = 六边形环 |
| **Ring Radius** | 环半径 | 环的半径，单位 cm | **100.0** | — | Shape Primitive = Ring / Disc | 调大环变大；做地面法阵、扩散圈用它 |

</details>

##### 3.1.1.6 Cone（圆锥）

<details>
<summary>展开：Cone（圆锥）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Cone Mode** | 圆锥模式 | 分段下拉，决定下面是圆锥还是楔形，整组字段跟着换。引擎描述：圆锥 = 圆锥面与球的交集，楔形 = 棱锥与球的交集 | Spherical Cone | — | Shape Primitive = Cone | Spherical Cone → 角度那套（`1.6.1`）；Spherical Wedge → 楔形那套（`1.6.2`） |
| **Cone Length** | 锥长 | 两种模式共有，圆锥 / 楔形的长度，单位 cm | **50.0** | — | Shape Primitive = Cone | 调长锥体拉长，粒子喷射更远 |

###### 3.1.1.6.1 Spherical Cone 模式（Cone Mode = Spherical Cone 时出现）

<details>
<summary>展开：Spherical Cone 模式（Cone Mode = Spherical Cone 时出现）</summary>

> 这一模式用一个张角 + 径向角控制圆锥，锥形截面是圆。默认值：Cone Angle 30.0 / Cone Inner Angle 0.0 / Cone Radial Angle 360.0 / Cone Angle Type Degrees。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Cone Angle** | 锥角 | 圆锥的张角，单位由 Cone Angle Type 决定 | **30.0** | — | Cone Mode = Spherical Cone | 调大喷射口更宽、更散 |
| **Cone Inner Angle** | 内锥角 | 锥体内部留空的角，字段名真名是 `Cone Inner Angle`（不是 Inner Cone Angle） | **0.0** | — | Cone Mode = Spherical Cone | 大于 0 会在锥中心挖空一圈，做空心锥喷 |
| **Cone Radial Angle** | 径向角 | 圆锥在圆周方向展开的角度 | **360.0** | — | Cone Mode = Spherical Cone | 360 = 完整一圈；调小变成扇形缺口 |
| **Cone Angle Type** | 角度制 | 上面角度值的单位 | Degrees | — | Cone Mode = Spherical Cone | 可选 `Degrees` 等；换成弧度制数值含义跟着变 |
| **Flatten Endcaps** | 压平端盖 | 是否把锥体两端的盖压平（资产真名 `Enable Flattened Endcaps`） | 不勾 | — | Cone Mode = Spherical Cone | 勾上后端点分布从曲面变成平面 |

</details>

###### 3.1.1.6.2 Spherical Wedge 模式（Cone Mode = Spherical Wedge 时出现）

<details>
<summary>展开：Spherical Wedge 模式（Cone Mode = Spherical Wedge 时出现）</summary>

> 这一模式把「一个张角」拆成水平、垂直两个角，锥形截面是矩形（棱锥），做出方形扇区。默认值：两个角都是 45.0。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Wedge Horizontal Angle** | 楔形水平角 | 楔形在水平方向的张角。引擎描述："If Wedge is enabled, this controls the horizontal cone amount" | **45.0** | — | Cone Mode = Spherical Wedge | 调大水平方向更宽；只在 Spherical Wedge 模式显示 |
| **Wedge Vertical Angle** | 楔形垂直角 | 楔形在垂直方向的张角。引擎描述："If Wedge is enabled, this controls the vertical cone amount" | **45.0** | — | Cone Mode = Spherical Wedge | 调大垂直方向更高；只在 Spherical Wedge 模式显示 |

> 两种模式共用的只有 `Cone Length`；`Cone Angle` / `Cone Inner Angle` / `Cone Radial Angle` / `Cone Angle Type` / `Flatten Endcaps` 是 Spherical Cone 专属，`Wedge Horizontal Angle` / `Wedge Vertical Angle` 是 Spherical Wedge 专属。切换 Cone Mode 后专属字段整段换掉。

</details>

</details>

</details>

#### 3.1.2 Apply To Particle Position（位置输出方式 · 高级）

<details>
<summary>展开：Apply To Particle Position（位置输出方式 · 高级）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Apply To Particle Position** | 位置输出方式 | 算出的位置写到哪；换任何形状这一行都在，位于每段末尾 | Apply | — | 高级 | `Apply` 直接写进 `Particles.Position`，粒子就在这里出生；`Output` 只把结果输出到模块输出、不写粒子位置，粒子位置不变（容易误判「模块没生效」） |

</details>

</details>

### 3.2 Distribution（怎么撒点）

<details>
<summary>展开：Distribution（怎么撒点）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Surface Only Band Thickness** | 仅表面薄层厚度 | 只在形状表面一层薄壳里撒点，不填满内部 | 不勾 / **0.0** | — | ▢ | 勾上后粒子集中在表面；数值调大薄壳变厚，0 等于纯表面。做「空心壳」用它 |
| **Spawn Group Mask** | 生成组掩码 | 按 Spawn Group 位掩码过滤，只让指定组生成 | 不勾 / **0** | — | ▢ | 改掩码位就换掉哪些组能出粒子；多组生成器协同时用，不勾则不过滤 |
| **Randomness Mode** | 随机模式 | 随机求值方式，一般不动 | **Simulation Defaults** | — | 高级 | `Simulation Defaults` / `Determinisitic` / `Non-Deterministic` 三选一，决定随机是跟随仿真默认、固定还是每帧变化 |
| **Random Seed** | 随机种子 | 固定随机种子，让结果可复现 | 不勾 / **0** | — | ▢ | 勾上并填定值后每次预览结果一致，方便对比调参；不勾则每次随机 |

> 这四个字段前面都有独立勾选框，不勾时右边数值是灰的、不生效（见 [0E 机制四](../00_总纲/0E_字段显隐规律_勾选与出现.md)）。

</details>

### 3.3 Transform（整体变换）

<details>
<summary>展开：Transform（整体变换）</summary>

> 本段有三处显隐：**Scale Mode** 决定 Non Uniform Scale 是否生效；**Rotation Mode** 像 Shape Primitive 一样切换整组旋转字段；**Offset Mode** 决定 Shape Origin 是否出现。以下按机制拆开。

#### 3.3.1 Scale（缩放：Transform Order / Scale Mode / Non Uniform Scale / Apply Owner Scale）

<details>
<summary>展开：Scale（缩放：Transform Order / Scale Mode / Non Uniform Scale / Apply Owner Scale）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Transform Order** | 变换顺序 | 三种变换的先后顺序 | **Scale / Rotate / Offset** | — | — | 可选 `Scale / Rotate / Offset` 或 `Scale / Offset / Rotate`；顺序不同，偏移会不会被旋转带着转就不一样 |
| **Scale Mode** | 缩放模式 | 形状整体缩放的总开关 | **Default** | — | — | `Default` 用 Non Uniform Scale；`None` 不缩放 |
| **Non Uniform Scale** | 非均匀缩放 | XYZ 分别缩放形状 | **(1, 1, 1)** | — | Scale Mode = Default | 把球拉成椭球、把盒压扁都用它；保持 (1,1,1) 等于不缩放 |
| **Apply Owner Scale** | 继承拥有者缩放 | 是否继承拥有者（Emitter/System）的缩放 | 不勾 | — | ▢ | 勾上后随父级一起放大缩小；不勾则只按本模块自己的缩放 |

</details>

#### 3.3.2 旋转（Rotation Mode 切换整组字段）

<details>
<summary>展开：旋转（Rotation Mode 切换整组字段）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Mode** | 旋转模式 | 形状自身的旋转方式 | **Default** | — | — | `Default` / `Axis Angle` / `Yaw / Pitch / Roll` / `Quaternion` / `Matrix` / `None` 六选一；换哪个值，下面整组旋转字段跟着换 |
| **Rotation Coordinate Space** | 旋转坐标空间 | 旋转在局部还是世界空间解释 | **Local** | — | Rotation Mode = Default / Yaw Pitch Roll / Axis Angle | `Local` 跟着发射器转，`World` 固定在世界坐标 |

##### 3.3.2.1 Rotation Mode = Axis Angle 时出现

<details>
<summary>展开：Rotation Mode = Axis Angle 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Angle** | 旋转角度 | 绕轴旋转的角度 | **0.0** | — | Rotation Mode = Axis Angle | 默认 0 = 不转；填多少就转多少 |
| **Rotation Axis** | 旋转轴 | 旋转轴方向 | **(1, 0, 0)** | — | Rotation Mode = Axis Angle | 默认绕 X 轴；换向量就换转轴 |
| **Rotation Angle Type** | 旋转角度类型 | 上面角度的单位制 | 索引 0 | — | Rotation Mode = Axis Angle | 换单位制，同一数值代表的角度跟着变 |

</details>

##### 3.3.2.2 Rotation Mode = Yaw / Pitch / Roll 时出现

<details>
<summary>展开：Rotation Mode = Yaw / Pitch / Roll 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Yaw / Pitch / Roll** | 偏航 / 俯仰 / 滚转 | 三个欧拉角分别控制偏航 / 俯仰 / 滚转 | **(0, 0, 0)** | — | Rotation Mode = Yaw / Pitch / Roll | 默认全 0 = 不转；改哪个角就绕对应轴转 |

</details>

##### 3.3.2.3 Rotation Mode = Quaternion 时出现

<details>
<summary>展开：Rotation Mode = Quaternion 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Quaternion** | 旋转四元数 | 用四元数表示旋转 | **(0, 0, 0, 1)** | — | — | 默认 (0,0,0,1) = 单位四元数，不转；改分量即改朝向 |
| **Invert Rotation Quaternion** | 反转旋转四元数 | 是否把四元数方向反过来 | 不勾 | — | — | 勾上反转四元数方向 |
| **Rotation Angle Type** | 旋转角度类型 | 角度单位制 | 索引 0 | — | — | 换单位制，角度数值的含义跟着变 |
| **Additional Yaw / Pitch / Roll** | 附加偏航 / 俯仰 / 滚转 | 在四元数之上再叠加一组欧拉角 | **(0, 0, 0)** | — | ▢ | 默认全 0 = 不叠加；勾上并改角度即在四元数旋转上再叠一层 |

</details>

##### 3.3.2.4 Rotation Mode = Matrix 时出现

<details>
<summary>展开：Rotation Mode = Matrix 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Matrix** | 旋转矩阵 | 直接手写旋转矩阵（高级） | 未给常量 | — | Rotation Mode = Matrix | 填什么矩阵就按什么方式旋转；引擎未提供默认常量值，必须自己填 |

</details>

</details>

#### 3.3.3 Offset（偏移：Offset Mode / Shape Origin / Transform Method）

<details>
<summary>展开：Offset（偏移：Offset Mode / Shape Origin / Transform Method）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Offset Mode** | 偏移模式 | 是否在形状原点之外再加一段偏移 | **None** | — | — | `None` 不额外偏移；`Default` 用 Shape Origin 加一个偏移 |
| **Shape Origin** | 形状原点 | 形状原点取哪来的位置 | **StackContext.Position** | — | Offset Mode = Default | 默认用当前栈上下文的位置（通常是发射器位置）；也可以改成别的向量 |
| **Transform Method** | 变换方式 | 用哪套参数做变换 | **Default** | — | 高级 | `Default` 用上面这套参数；`Custom Matrix` 改成手写变换矩阵（高级） |

> 以上显隐关系对应引擎的 VisibleCondition / EditCondition / bInlineEditConditionToggle，详见 [0E 字段显隐规律](../00_总纲/0E_字段显隐规律_勾选与出现.md)。默认值来自 VarData 字节解码。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 地面圆形法阵 | Shape = `Ring / Disc`，Mode = Circle，`Ring Radius` 200 |
| 方形区域撒雪 | Shape = `Box / Plane` + Mode = `Plane`，Plane Size (500,500) |
| 球面爆炸 | Shape = `Sphere`，勾 `Surface Only Band Thickness`，厚度 0 |
| 锥形火焰 | Shape = `Cone`，`Cone Length` 80、`Cone Angle` 25、`Cone Radial Angle` 360 |
| 椭球分布 | Shape = `Sphere` + `Non Uniform Scale` (1, 1, 0.3) |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **换形状字段全变**：Box 的 Box Size 在 Sphere 下不存在，别硬找。
- **Box Midpoint 是 0–1 归一化**，不是厘米；填 100 会把盒体推到很远。
- **Surface Only Band Thickness 不勾时数值无效**，灰的。
- **Apply To Particle Position = Output** 时粒子位置不会变，容易误判「模块没生效」。
- **Rotation Coordinate Space = Local** 时，发射器一转形状跟着转；要世界固定就改 World。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Shape Primitive 选对了吗？选完有没有出现预期字段？
2. 位置是「在内部」还是「只在表面」？Band Thickness 处理了吗？
3. 形状的缩放/旋转会跟着发射器变吗？Coordinate Space 确认过吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

   └─ 6. 相关模块

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Shape Location
├─ tab：Transform ｜ Distribution ｜ Shape ｜ 所有
├─ Shape          （几何体本身：哪个形状、多大、放哪）
├─ Distribution   （怎么在形状里撒点：表面、随机种子、分组）
└─ Transform      （整体缩放 / 旋转 / 偏移）

【文档结构】
A04 · 形状位置 Shape Location
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Shape（形状/粒子出生位置所依附的几何形状）
   │  ├─ 3.2 Distribution（怎么撒点）
   │  └─ 3.3 Transform（整体变换）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

- 顶部 4 个 tab 只是过滤，`所有` 会把三段一起显示。
- 三个 `▶` 是可折叠段，顺序固定 Shape → Distribution → Transform。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 模块图共 155 个变量，下表只列面板可调项，已剔除 `Particles.*`、`StackContext.*`、`Local.*` 等内部变量。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Shape Primitive | 形状 | Enum | `Sphere` / `Cylinder` / `Box / Plane` / `Torus` / `Ring / Disc` / `Cone` | Sphere | — |
| Box / Plane Mode | 盒体/平面模式 | Enum | `Box` / `Plane` | Box | — |
| Apply To Particle Position | 位置输出方式 | Enum | `Apply` / `Output` | Apply | — |
| Transform Order | 变换顺序 | Enum | `Scale / Rotate / Offset` / `Scale / Offset / Rotate` | Scale / Rotate / Offset | — |
| Scale Mode | 缩放模式 | Enum | `Default` / `None` | Default | — |
| Rotation Mode | 旋转模式 | Enum | `Default` / `Axis Angle` / `Yaw / Pitch / Roll` / `Quaternion` / `Matrix` / `None` | Default | — |
| Rotation Coordinate Space | 旋转坐标空间 | Enum | `Simulation` / `World` / `Local` | Local | Rotation Mode = Default / Yaw Pitch Roll / Axis Angle |
| Offset Mode | 偏移模式 | Enum | `Default` / `None` | None | — |
| Transform Method | 变换方式 | Enum | `Default` / `Custom Matrix` | Default | 高级 |
| Randomness Mode | 随机模式 | Enum | `Simulation Defaults` / `Determinisitic` / `Non-Deterministic` | Simulation Defaults | 高级 |
| Module.Box Size | 盒体尺寸 | Vector 3f | 常数 / 动态输入 | (100,100,100) | — |
| Module.Box Midpoint | 盒体中心 | Vector 3f | 0–1 归一化 | (0.5,0.5,0.5) | — |
| Module.Plane Size | 平面尺寸 | Vector 2D | — | (100,100) | — |
| Module.Plane Midpoint | 平面中心 | Vector 2D | 0–1 归一化 | (0.5,0.5) | — |
| Module.Non Uniform Scale | 非均匀缩放 | Vector 3f | — | (1,1,1) | Scale Mode = Default |
| Module.Apply Owner Scale | 继承拥有者缩放 | Bool | 勾选 / 不勾选 | 不勾 | ▢ |
| Module.Surface Only Band Thickness | 仅表面薄层厚度 | Float | — | 0.0 | ▢ |
| Module.Spawn Group Mask | 生成组掩码 | Int | — | 0 | ▢ |
| Module.Random Seed | 随机种子 | Int | — | 0 | ▢ |
| Module.Shape Origin | 形状原点 | Vector 3f | 动态输入（默认 `StackContext.Position`） | 上下文位置 | Offset Mode = Default |
| Module.Large Radius | 圆环大半径 | Float | — | 100 | — |
| Module.Handle Radius | 圆环管半径 | Float | Torus 模式 | 25 | — |
| Module.Knot Ring Loops | 环向圈数（p） | Int | TorusKnot 模式 | 5 | — |
| Module.Knot Helix Loops | 螺旋圈数（q） | Int | TorusKnot 模式 | 2 | — |
| Module.Torus Knot Tube Radius | 纽结管半径 | Float | 勾选框 Enable Torus Knot Radius | 10.0 | — |
| Module.Cone Inner Angle | 内锥角 | Float | Spherical Cone 模式 | 0 | — |
| Module.Cone Radial Angle | 锥径向角 | Float | — | 360 | — |
| Module.Wedge Horizontal Angle | 楔形水平角 | Float | Spherical Wedge 模式 | 45 | — |
| Module.Wedge Vertical Angle | 楔形垂直角 | Float | Spherical Wedge 模式 | 45 | — |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A06 添加速度](A06_添加速度_AddVelocity.md) —— 正文「Add Velocity」，见 §1 用途

</details>

<!-- footer-index -->

---

> **编号 A04** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A03 ParticleState](A03_粒子状态_ParticleState.md) ｜ 下一篇 [A05 SpawnBurst](A05_瞬时爆发_SpawnBurst_Instantaneous.md)
