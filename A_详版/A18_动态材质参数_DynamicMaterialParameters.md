# A18 · 动态材质参数 Dynamic Material Parameters

> 路径 `/Niagara/Modules/Update/Material/DynamicMaterialParameters`（另有 1/2/3 号变体） · 可用阶段 全部（Spawn / Update / Event / Simulation / Emitter / System） · Add 分组 材质
> 一句话：从粒子属性往材质里塞参数，让材质跟着粒子变。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：把粒子属性（`Particles.Age`、`NormalizedAge`、自定义 float 等）写到材质的动态参数里。材质里同名参数就会跟着 每颗粒子变化。

> **什么时候用**：按生命改颜色、按速度改发光、每粒子随机纹理偏移。注意：用 Sprite 渲染器时还需要材质本身是 Niagara 可写参数的类型。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：把粒子数据写入材质动态参数。
> **英文原文**：Writes particle data into dynamic material parameters.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Write Parameter Index N：每组参数槽的结构

<details>
<summary>展开：Write Parameter Index N：每组参数槽的结构</summary>

每组由「一个总开关 + 类型下拉 + 若干输入行」组成。

#### 3.1.1 Write Parameter Index N（总开关）

<details>
<summary>展开：Write Parameter Index N（总开关）</summary>

| 字段 / 选项 | 改了会怎样 |
|---|---|
| ☑ 勾选（**Index 0 默认勾选**，1/2/3 默认不勾） | 启用这一组；不勾整组灰掉 |
| ☐ 不勾 | 不写，材质参数保持原值 |

</details>

#### 3.1.2 Write Parameter Index N（类型下拉，选它决定出现哪些行）

<details>
<summary>展开：Write Parameter Index N（类型下拉，选它决定出现哪些行）</summary>

> 显隐关系：下面各行的字段都受「写入参数索引 N」的类型取值控制——选到对应类型该行才出现，不满足就整行消失（机制二，见 [0E 显隐规律](../00_总纲/0E_字段显隐规律_勾选与出现.md)）。N = 0 / 1 / 2 / 3，四组结构相同；`Param 4` 是唯一同时挂 Float 与 Vector + Float 两个值的字段。以下按 Index 与类型拆成子小节，每节表上方标出触发条件。

| 类型 | 出现的字段 | 默认值 | 显隐机制 |
|---|---|---|---|
| **Float** | `Index N Param 1–4`（4 个 float 槽） | **0** | 写入参数索引 N = Float / Vector + Float |
| **Vector 2D** | `Index N Vector2D 1/2` | **(0,0)** | 写入参数索引 N = Vector 2D |
| **Vector + Float** | `Index N Vector 1` + `Index N Param 4` | **(0,0,0)** / 0 | 写入参数索引 N = Vector + Float |
| **Vector 4** | `Index N Vector 4` | **(0,0,0,0)** | 写入参数索引 N = Vector 4 |
| **Linear Color** | `Index N Linear Color` | **(1,1,1,1)** | 写入参数索引 N = Linear Color |

</details>

#### 3.1.3 Index 0（写入参数索引 0）

<details>
<summary>展开：Index 0（写入参数索引 0）</summary>

##### 3.1.3.1 Float（写入参数索引 0 = Float 时出现，见 0E 机制二）

<details>
<summary>展开：Float（写入参数索引 0 = Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 0 Param 1` | 参数 1 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 0 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 0 Param 2` | 参数 2 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 0 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 0 Param 3` | 参数 3 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 0 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 0 Param 4` | 参数 4 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 0 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |

</details>

##### 3.1.3.2 Vector 2D（写入参数索引 0 = Vector 2D 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 2D（写入参数索引 0 = Vector 2D 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 0 Vector2D 1` | 二维向量 1 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 0 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |
| `Module.Index 0 Vector2D 2` | 二维向量 2 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 0 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |

</details>

##### 3.1.3.3 Vector + Float（写入参数索引 0 = Vector + Float 时出现，见 0E 机制二）

<details>
<summary>展开：Vector + Float（写入参数索引 0 = Vector + Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 0 Vector 1` | 三维向量 | 三维向量参数（XYZ），给材质一个方向或位置 | **(0,0,0)** | 写入参数索引 0 = Vector + Float | — | 改 XYZ 即改方向/位置，某分量调大就往那根轴正方向走 |
| `Module.Index 0 Param 4` | 参数 4 | 浮点参数，带行内勾选框；和上面的三维向量配成一组再塞一个标量 | **0** | 写入参数索引 0 = Vector + Float | — | 值直接成为材质参数值，调大调小改变材质里对应效果 |

</details>

##### 3.1.3.4 Vector 4（写入参数索引 0 = Vector 4 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 4（写入参数索引 0 = Vector 4 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 0 Vector 4` | 四维向量 | 四维向量参数（XYZW），四个分量一起写进材质同名参数 | **(0,0,0,0)** | 写入参数索引 0 = Vector 4 | — | 四个分量各自可调，材质拆开用时改哪个就动哪一路 |

</details>

##### 3.1.3.5 Linear Color（写入参数索引 0 = Linear Color 时出现，见 0E 机制二）

<details>
<summary>展开：Linear Color（写入参数索引 0 = Linear Color 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 0 Linear Color` | 线性颜色 | 线性空间颜色参数（RGBA），逐粒子给材质上色 | **(1,1,1,1)** | 写入参数索引 0 = Linear Color | — | 改 RGB 变色相/亮度，改 A 变透明度；默认纯白不透明 |

</details>

</details>

#### 3.1.4 Index 1（写入参数索引 1）

<details>
<summary>展开：Index 1（写入参数索引 1）</summary>

##### 3.1.4.1 Float（写入参数索引 1 = Float 时出现，见 0E 机制二）

<details>
<summary>展开：Float（写入参数索引 1 = Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 1 Param 1` | 参数 1 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 1 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 1 Param 2` | 参数 2 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 1 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 1 Param 3` | 参数 3 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 1 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 1 Param 4` | 参数 4 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 1 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |

</details>

##### 3.1.4.2 Vector 2D（写入参数索引 1 = Vector 2D 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 2D（写入参数索引 1 = Vector 2D 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 1 Vector2D 1` | 二维向量 1 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 1 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |
| `Module.Index 1 Vector2D 2` | 二维向量 2 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 1 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |

</details>

##### 3.1.4.3 Vector + Float（写入参数索引 1 = Vector + Float 时出现，见 0E 机制二）

<details>
<summary>展开：Vector + Float（写入参数索引 1 = Vector + Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 1 Vector 1` | 三维向量 | 三维向量参数（XYZ），给材质一个方向或位置 | **(0,0,0)** | 写入参数索引 1 = Vector + Float | — | 改 XYZ 即改方向/位置，某分量调大就往那根轴正方向走 |
| `Module.Index 1 Param 4` | 参数 4 | 浮点参数，带行内勾选框；和上面的三维向量配成一组再塞一个标量 | **0** | 写入参数索引 1 = Vector + Float | — | 值直接成为材质参数值，调大调小改变材质里对应效果 |

</details>

##### 3.1.4.4 Vector 4（写入参数索引 1 = Vector 4 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 4（写入参数索引 1 = Vector 4 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 1 Vector 4` | 四维向量 | 四维向量参数（XYZW），四个分量一起写进材质同名参数 | **(0,0,0,0)** | 写入参数索引 1 = Vector 4 | — | 四个分量各自可调，材质拆开用时改哪个就动哪一路 |

</details>

##### 3.1.4.5 Linear Color（写入参数索引 1 = Linear Color 时出现，见 0E 机制二）

<details>
<summary>展开：Linear Color（写入参数索引 1 = Linear Color 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 1 Linear Color` | 线性颜色 | 线性空间颜色参数（RGBA），逐粒子给材质上色 | **(1,1,1,1)** | 写入参数索引 1 = Linear Color | — | 改 RGB 变色相/亮度，改 A 变透明度；默认纯白不透明 |

</details>

</details>

#### 3.1.5 Index 2（写入参数索引 2）

<details>
<summary>展开：Index 2（写入参数索引 2）</summary>

##### 3.1.5.1 Float（写入参数索引 2 = Float 时出现，见 0E 机制二）

<details>
<summary>展开：Float（写入参数索引 2 = Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 2 Param 1` | 参数 1 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 2 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 2 Param 2` | 参数 2 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 2 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 2 Param 3` | 参数 3 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 2 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 2 Param 4` | 参数 4 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 2 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |

</details>

##### 3.1.5.2 Vector 2D（写入参数索引 2 = Vector 2D 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 2D（写入参数索引 2 = Vector 2D 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 2 Vector2D 1` | 二维向量 1 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 2 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |
| `Module.Index 2 Vector2D 2` | 二维向量 2 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 2 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |

</details>

##### 3.1.5.3 Vector + Float（写入参数索引 2 = Vector + Float 时出现，见 0E 机制二）

<details>
<summary>展开：Vector + Float（写入参数索引 2 = Vector + Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 2 Vector 1` | 三维向量 | 三维向量参数（XYZ），给材质一个方向或位置 | **(0,0,0)** | 写入参数索引 2 = Vector + Float | — | 改 XYZ 即改方向/位置，某分量调大就往那根轴正方向走 |
| `Module.Index 2 Param 4` | 参数 4 | 浮点参数，带行内勾选框；和上面的三维向量配成一组再塞一个标量 | **0** | 写入参数索引 2 = Vector + Float | — | 值直接成为材质参数值，调大调小改变材质里对应效果 |

</details>

##### 3.1.5.4 Vector 4（写入参数索引 2 = Vector 4 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 4（写入参数索引 2 = Vector 4 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 2 Vector 4` | 四维向量 | 四维向量参数（XYZW），四个分量一起写进材质同名参数 | **(0,0,0,0)** | 写入参数索引 2 = Vector 4 | — | 四个分量各自可调，材质拆开用时改哪个就动哪一路 |

</details>

##### 3.1.5.5 Linear Color（写入参数索引 2 = Linear Color 时出现，见 0E 机制二）

<details>
<summary>展开：Linear Color（写入参数索引 2 = Linear Color 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 2 Linear Color` | 线性颜色 | 线性空间颜色参数（RGBA），逐粒子给材质上色 | **(1,1,1,1)** | 写入参数索引 2 = Linear Color | — | 改 RGB 变色相/亮度，改 A 变透明度；默认纯白不透明 |

</details>

</details>

#### 3.1.6 Index 3（写入参数索引 3）

<details>
<summary>展开：Index 3（写入参数索引 3）</summary>

##### 3.1.6.1 Float（写入参数索引 3 = Float 时出现，见 0E 机制二）

<details>
<summary>展开：Float（写入参数索引 3 = Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 3 Param 1` | 参数 1 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 3 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 3 Param 2` | 参数 2 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 3 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 3 Param 3` | 参数 3 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 3 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |
| `Module.Index 3 Param 4` | 参数 4 | 浮点参数，每个带行内勾选框；把这个标量写进材质同名参数 | **0** | 写入参数索引 3 = Float | — | 值直接成为材质参数值，调大调小按材质里怎么用（当透明度改浓淡、当亮度改明暗） |

</details>

##### 3.1.6.2 Vector 2D（写入参数索引 3 = Vector 2D 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 2D（写入参数索引 3 = Vector 2D 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 3 Vector2D 1` | 二维向量 1 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 3 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |
| `Module.Index 3 Vector2D 2` | 二维向量 2 | 二维向量参数（U/V 两个分量），常当纹理偏移或屏幕坐标用 | **(0,0)** | 写入参数索引 3 = Vector 2D | — | 改 U/V 两个分量，调大往一个方向偏、调小往反方向偏 |

</details>

##### 3.1.6.3 Vector + Float（写入参数索引 3 = Vector + Float 时出现，见 0E 机制二）

<details>
<summary>展开：Vector + Float（写入参数索引 3 = Vector + Float 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 3 Vector 1` | 三维向量 | 三维向量参数（XYZ），给材质一个方向或位置 | **(0,0,0)** | 写入参数索引 3 = Vector + Float | — | 改 XYZ 即改方向/位置，某分量调大就往那根轴正方向走 |
| `Module.Index 3 Param 4` | 参数 4 | 浮点参数，带行内勾选框；和上面的三维向量配成一组再塞一个标量 | **0** | 写入参数索引 3 = Vector + Float | — | 值直接成为材质参数值，调大调小改变材质里对应效果 |

</details>

##### 3.1.6.4 Vector 4（写入参数索引 3 = Vector 4 时出现，见 0E 机制二）

<details>
<summary>展开：Vector 4（写入参数索引 3 = Vector 4 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 3 Vector 4` | 四维向量 | 四维向量参数（XYZW），四个分量一起写进材质同名参数 | **(0,0,0,0)** | 写入参数索引 3 = Vector 4 | — | 四个分量各自可调，材质拆开用时改哪个就动哪一路 |

</details>

##### 3.1.6.5 Linear Color（写入参数索引 3 = Linear Color 时出现，见 0E 机制二）

<details>
<summary>展开：Linear Color（写入参数索引 3 = Linear Color 时出现，见 0E 机制二）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| `Module.Index 3 Linear Color` | 线性颜色 | 线性空间颜色参数（RGBA），逐粒子给材质上色 | **(1,1,1,1)** | 写入参数索引 3 = Linear Color | — | 改 RGB 变色相/亮度，改 A 变透明度；默认纯白不透明 |

</details>

</details>

#### 3.1.7 每行前面的小勾选框

<details>
<summary>展开：每行前面的小勾选框</summary>

每个输入行（如 `Param 1`）前面有 inline 勾选框（`IndexNFloat0Write` 等），**不勾就不会写入**，勾上才把值送到材质。

> 这就是最常见的「我填了值但材质没反应」——行首勾选框没勾。

</details>

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 按生命淡出材质 | Index 0 勾，类型 Float，Param 1 绑 `Particles.NormalizedAge` |
| 每粒子随机颜色 | Index 0 勾，类型 Linear Color，绑随机色 |
| 按速度发光 | Index 0 勾，Float，绑 `Particles.Velocity` 的 Length |
| 一次改两个参数 | Index 0 和 Index 1 都勾 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **材质里要有同名参数**：名字对不上写了也没用。
- **行首勾选框**：不勾 = 不写，灰的数值框不起作用。
- **Index 0 默认勾选**：不用的话要手动关掉，否则材质参数会被 0 覆盖。
- **Dynamic Material Parameter 与 Material Random 是两回事**：后者是 01 里那个勾选框，这里是逐参数写入。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 材质里参数名对上了吗？
2. Index 总开关和行首勾选都勾了吗？
3. 类型选对了吗？（Float / Vector / Color）

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Dynamic Material Parameters   （4 个折叠段 + 所有）
├─ Write Parameter Index 0   ☑（默认勾）→ 类型下拉 + 4 个 float / 2 个 Vector2D / Vector / Vector4 / Linear Color
├─ Write Parameter Index 1   ☐
├─ Write Parameter Index 2   ☐
└─ Write Parameter Index 3   ☐

【文档结构】
A18 · 动态材质参数 Dynamic Material Parameters
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Write Parameter Index N：每组参数槽的结构
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   └─ 5. 附录 · 面板字段
      ├─ 5.1 面板结构
      └─ 5.2 面板字段表
```

> `ParameterHierarchyRoot.Sections` 是 4 个空名 Section，对应面板上的 4 组参数槽。每组结构一样。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

> 模块图共 70+ 个变量，4 组结构相同，下面只列一组的模板。

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Write Parameter Index N | 写入参数组 N | Enum（开关） | 类型下拉决定字段 | Index 0 勾选，其余不勾 | — |
| Module.Index N Param 1–4 | 参数 1–4 | Float（各带 inline 勾选） | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | 写入参数索引 N = Float / Vector + Float |
| Module.Index N Vector2D 1/2 | 二维向量 1/2 | Vector 2D | — | (0,0) | 写入参数索引 N = Vector 2D |
| Module.Index N Vector 1 | 三维向量 | Vector 3f | — | (0,0,0) | 写入参数索引 N = Vector + Float |
| Module.Index N Vector 4 | 四维向量 | Vector 4f | — | (0,0,0,0) | 写入参数索引 N = Vector 4 |
| Module.Index N Linear Color | 线性颜色 | Linear Color | — | (1,1,1,1) | 写入参数索引 N = Linear Color |

</details>

</details>

<!-- footer-index -->

---

> **编号 A18** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A17 UpdateMeshOrientation](A17_更新网格朝向_UpdateMeshOrientation.md) ｜ 下一篇 [A19 SpawnRate](A19_生成速率_SpawnRate.md)
