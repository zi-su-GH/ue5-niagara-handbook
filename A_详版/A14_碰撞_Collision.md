# A14 · 碰撞 Collision

> 路径 `/Niagara/Modules/Collision/Collision` · 可用阶段 **⑥ 粒子更新（Particle Update）** / ⑥ 粒子更新(模拟阶段) · Add 分组 碰撞
> 一句话：让粒子撞到场景后反弹、摩擦、停下。
> **大前提：面板随发射器的「模拟目标」变。** 发射器属性 → 发射器 → **模拟目标 = `CPUSim`** 时是 CPU 面板；**= `GPUComputeSim`** 时是 GPU 面板。两套字段不一样，别拿一套去对另一套。下面按两套分别列。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：每帧从粒子当前位置向前打一条射线，撞到场景就改速度和位置。

> **什么时候用**：火花落地、碎片弹跳、雨雪打在地面。纯视觉飘浮粒子不需要它。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：让粒子与场景发生碰撞，并按弹性/摩擦响应。
> **英文原文**：Collides particles with the scene and applies collision response.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Collision Mode（碰撞方式）

<details>
<summary>展开：Collision Mode（碰撞方式）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **CPU Collision Type** | CPU 碰撞类型 | CPU 粒子用哪种方式查碰撞 | **Ray Traced** | `Ray Traced` / `Analytical Planes` | 仅 CPU | `Ray Traced` = 射线追踪真实场景几何，准但最贵；`Analytical Planes` = 用手写平面，不查场景、最省 |
| **GPU Collision Type** | GPU 碰撞类型 | GPU 粒子用哪种方式查碰撞 | **GPU Depth Buffer** | `GPU Depth Buffer` / `GPU Distance Fields` / `GPU Ray Traces (Experimental)` / `Analytical Planes` | 仅 GPU | `GPU Depth Buffer` = 用深度缓冲，快、最常用；`GPU Distance Fields` = 用距离场，平滑但需场景烘焙；`GPU Ray Traces (Experimental)` = 实验性射线追踪，最准最贵；`Analytical Planes` = 手写平面，不查场景 |
| **Z Depth Query Type** | Z 深度查询类型 | 深度缓冲按哪种方式查询 | **Scene Depth** | `Scene Depth` / `Custom Depth` / `Partial Depth` | 仅 GPU | `Scene Depth` = 查不透明场景深度；`Custom Depth` = 查自定义深度通道（只碰指定物体）；`Partial Depth` = 半透明也能挡，但更贵 |
| **Collision Enabled** | 启用碰撞 | 碰撞的总开关 | 勾选 | — | — | 取消后整个模块不产生碰撞 |

</details>

### 3.2 Collision Radius（碰撞半径）

<details>
<summary>展开：Collision Radius（碰撞半径）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Radius Calculation Type** | 半径算法 | 粒子半径按什么算 | **Sprite** | `Sprite` / `Mesh` / `Custom` | — | `Sprite` = 按 Sprite 尺寸算；`Mesh` = 按网格尺寸算（出现 Mesh Dimensions）；`Custom` = 自己填（出现 Particle Radius） |
| **Method for Calculating Particle Radius** | 粒子半径计算方式 | 半径的具体算法 | **Bounds** | `Bounds` / `Minimum Axis` / `Maximum Axis` | — | `Bounds` = 取包围盒对角线一半，最大最保守；`Minimum Axis` = 取最小轴，最细；`Maximum Axis` = 取最大轴 |
| **Particle Radius Scale** | 粒子半径缩放 | 在算出的半径上再乘的倍率 | **1.0** | — | — | 调大粒子按更大半径碰撞，更容易撞到 |
| **Mesh Dimensions** | 网格尺寸 | 用网格尺寸来算半径 | **(1, 1, 1)** | — | Radius Calculation Type = Mesh | 改尺寸就改算出的半径 |
| **Particle Radius** | 粒子半径 | 直接指定半径 | **1** | — | Radius Calculation Type = Custom | 调大粒子更容易撞到 |

</details>

### 3.3 Bounce（反弹）

<details>
<summary>展开：Bounce（反弹）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Restitution** | 弹性 | 撞完回弹多少的系数 | **0.6** | — | — | 0 = 不弹，1 = 完全弹回，>1 越弹越高 |
| **Restitution Coefficient Blending** | 弹性系数混合 | 同时撞多个碰撞体时弹性怎么合成 | **Ignore** | `Ignore` / `Average` / `Min` / `Max` | 仅 CPU | `Ignore` = 只用第一个碰撞面；`Average` = 取平均；`Min` = 取最小；`Max` = 取最大 |
| **Randomize Collision Normal** | 随机化碰撞法线 | 让碰撞法线带随机偏转 | 不勾 / **0.1** | — | ▢ | 勾上后法线随机偏转 0.1；避免所有粒子弹得一模一样 |
| **Control Roll On Collision** | 碰撞时控制翻滚 | 是否让碰撞影响粒子的滚转 | 不勾 | — | — | 勾上后粒子撞地面会带滚动 |

</details>

### 3.4 Friction（摩擦）

<details>
<summary>展开：Friction（摩擦）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Simple Friction** | 简单摩擦 | 是否只用单一摩擦系数 | 勾选 | — | — | 勾选 = 用单一 Friction；取消后出现 Static Friction 那组 |
| **CPU Friction Blending** | CPU 摩擦混合 | 多个碰撞面的摩擦怎么合成 | **Ignore** | `Ignore` / `Average` / `Min` / `Max` | 仅 CPU | `Ignore` = 只用第一个碰撞面；`Average` = 取平均；`Min` = 取最小；`Max` = 取最大 |
| **Friction** | 摩擦 | 沿表面滑动的动摩擦 | **0.25** | — | — | 越大越容易停 |
| **Friction During a Bounce** | 反弹时的摩擦 | 反弹瞬间额外施加的摩擦 | **0.0** | — | — | 调大弹跳时也快速损失水平速度 |
| **Static Friction** | 静摩擦 | 在动摩擦之外还要额外克服的摩擦 | **0.5** | — | Simple Friction = False | 调大粒子更难被推动 |
| **Static Friction Engagement Speed** | 静摩擦生效速度 | 静摩擦开始起作用的速度阈值 | **1** | — | Simple Friction = False | 调大只有更快的碰撞才触发静摩擦 |

</details>

### 3.5 Analytical Collision Planes（解析平面）

<details>
<summary>展开：Analytical Collision Planes（解析平面）</summary>

> 不用场景几何，手写两块无限大的平面当碰撞面。CPU 面板可完整定义两块平面；GPU 面板只剩调试模式。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Analytical Collision Plane Space** | 解析平面坐标空间 | 平面的法线/位置按哪个空间解释 | **Simulation** | `Simulation` / `World` / `Local` | 仅 CPU | `Simulation` = 跟模拟空间走（发射器动地板跟着动）；`World` = 固定世界坐标；`Local` = 跟发射器本地坐标 |
| **Analytical Collision Normal 1** | 平面 1 法线 | 第一块平面朝哪 | **(0, 0, 1)** | — | 仅 CPU | 改朝向就改这块虚拟地面的倾斜方向 |
| **Analytical Collision Plane Position 1** | 平面 1 位置 | 第一块平面在哪 | **(0, 0, -1000000000)** | — | 仅 CPU | 改 Z 就改地面高度；默认 -1e9 等于没有地面 |
| **Analytical Collision Normal 2** | 平面 2 法线 | 第二块平面朝哪 | **(0, 0, 1)** | — | 仅 CPU | 同上 |
| **Analytical Collision Plane Position 2** | 平面 2 位置 | 第二块平面在哪 | **(0, 0, -1000000000)** | — | 仅 CPU | 同上 |
| **Analytical Plane Debug Mode** | 解析平面调试模式 | 调试时画哪颗粒子的平面 | **First Particle (First Execution Index)** | — | — | 换选项改调试显示的粒子 |
| **Debug Plane 1 Extents** | 调试平面 1 尺寸 | 调试方块的宽高 | **(100, 100)** | — | 仅 CPU | 只影响调试显示大小 |
| **Debug Plane 1 Color** | 调试平面 1 颜色 | 平面 1 的调试颜色 | **红** | — | 仅 CPU | 只影响调试显示 |
| **Debug Plane 2 Extents** | 调试平面 2 尺寸 | 调试方块的宽高 | **(100, 100)** | — | 仅 CPU | 只影响调试显示大小 |
| **Debug Plane 2 Color** | 调试平面 2 颜色 | 平面 2 的调试颜色 | **绿** | — | 仅 CPU | 只影响调试显示 |

</details>

### 3.6 Depth Buffer（深度缓冲，仅 GPU）

<details>
<summary>展开：Depth Buffer（深度缓冲，仅 GPU）</summary>

> 只有 GPU 面板有这一组，CPU 面板没有。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Allow Offscreen Depth Buffer Collision Particles** | 允许离屏深度缓冲碰撞粒子 | 碰撞后的粒子离开屏幕还留不留 | 不勾 | — | — | 勾上后离屏的碰撞粒子继续存活 |
| **Kill Occluded Particles** | 杀死被遮挡粒子 | 被别的物体挡住的粒子是否清掉 | 勾选 | — | — | 取消后遮挡粒子不被删 |
| **Max Distance To Collision Plane** | 到碰撞平面的最大距离 | 深度缓冲碰撞的最远距离 | **10000000.0** | — | — | 1e7 基本等于不限；调小则超出距离的粒子不参与碰撞 |
| **Maximum time offscreen** | 最大离屏时长 | 粒子离屏多久后清掉（秒） | 勾选 / **1.0** | — | ▢ | 勾上后按此秒数清屏外粒子；调大离屏更久才删 |

</details>

### 3.7 Rest（静止）

<details>
<summary>展开：Rest（静止）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Enable Rest State** | 启用静止状态 | 静止状态的总开关 | 勾选 | — | — | 取消后粒子碰撞后不会进入静止、一直微弹 |
| **Manually Enter Rest** | 手动进入静止 | 强制粒子进入静止 | 不勾 | — | — | 勾上不靠自动判定，直接停 |
| **Max Number Of Collisions** | 最大碰撞次数 | 每帧最多处理几次碰撞 | 不勾 / **1** | — | ▢ | 勾上后按次数限制；不勾不限制 |
| **Maximum Penetration Correction Distance** | 穿透修正上限 | 每帧最多修正多少穿透 | **0.5** | — | — | 调大修正更狠，可能把粒子弹出去 |
| **Percentage of Penetration Before Rest** | 进入静止前的穿透百分比 | 穿透多少才判定静止 | **1.0** | — | — | 调大要陷得更深才算停 |
| **Rest State Time Range** | 静止判定窗口 | 判定进入静止状态的时间窗口 | **0.5** | — | — | 调大要静止更久才算停下 |
| **Valid Collision Plane Normal For Rest** | 静止用的有效碰撞平面法线 | 判定静止时认可哪种朝向的碰撞面 | 不勾 / **(0, 0, 1)** | — | ▢ | 勾上后只认对齐这个法线的面；改法线改「哪个朝向的面算能停」 |

> 做「碎片落地后停住不动」必须开 Rest State，否则会一直微弹。

</details>

### 3.8 Age Colliding Particles（碰撞粒子老化）

<details>
<summary>展开：Age Colliding Particles（碰撞粒子老化）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Advanced Aging Rate** | 加速老化速率 | 发生碰撞的粒子年龄走多快 | 不勾 / **0.0** | — | ▢ | 勾上后碰撞粒子按此速率加速老化；0 = 不加速 |

</details>

### 3.9 Kill Particles（碰撞即杀死）

<details>
<summary>展开：Kill Particles（碰撞即杀死）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Kill On Collision** | 碰撞即杀死 | 撞到就把粒子删掉 | 不勾 / **1** | — | ▢ | 勾上做「打到地面消失」 |

</details>

### 3.10 DebugDraw（调试绘制，仅 CPU）

<details>
<summary>展开：DebugDraw（调试绘制，仅 CPU）</summary>

> 只有 CPU 面板有这一组。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **DebugDraw** | 调试绘制 | 用调试渲染器画出碰撞信息 | 关闭 | — | 仅 CPU | 打开后预览里能看到碰撞法线/平面 |
| **重载最大行实例** | 重载最大行实例 | 调试绘制的实例上限 | **0** | — | 仅 CPU | 0 = 不限制 |

</details>

### 3.11 Trace Properties（射线查询，仅 CPU）

<details>
<summary>展开：Trace Properties（射线查询，仅 CPU）</summary>

> 只有 CPU 面板有这个 tab。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Z Depth Query Type** | Z 深度查询类型 | 深度缓冲按哪种方式查询 | **Scene Depth** | `Scene Depth` / `Custom Depth` / `Partial Depth` | 仅 CPU | `Scene Depth` = 查不透明场景深度；`Custom Depth` = 查自定义深度通道；`Partial Depth` = 半透明也能挡，更贵 |
| **Max Distance To Collision Plane** | 到碰撞平面的最大距离 | 解析平面碰撞的最远距离 | **1e7** | — | 仅 CPU | 1e7 基本等于不限；调小则超出距离的粒子不参与解析平面碰撞 |
| **CPU Trace Vector Length Multiplier** | CPU 追踪矢量长度倍率 | 射线长度相对速度的倍率 | **5** | — | 仅 CPU | 调大射线更长，更不容易穿墙 |
| **Max CPU Trace Length** | CPU 最大追踪长度 | 射线最大长度（cm），是长度的上限 | **500** | — | 仅 CPU | 500 = 5 米；调小容易穿墙 |
| **Kill Offscreen Particles** | 杀死屏幕外粒子 | 粒子离开画面后清掉 | 不勾 / **1** | — | 仅 CPU · ▢ | 勾上后出现 `Maximum time offscreen`，调大离屏更久才删 |
| **Kill Particles Lodged Within Meshes** | 杀死卡在网格内的粒子 | 清掉卡在模型里的粒子 | 不勾 | — | 仅 CPU | 打开后卡住的粒子被删，不会一直留在网格里 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 火花弹地 | Restitution 0.4、Friction 0.5、开 Rest State |
| 碎片乱弹 | Restitution 0.7、勾 Randomize Collision Normal |
| 落地即消失 | 勾 Kill On Collision |
| 预览里测碰撞（虚拟地面，CPU） | CPU Collision Type 选 Analytical，Plane Position 1 的 Z 设 0 |
| 预览里测碰撞（虚拟地面，GPU） | GPU Collision Type 选 Analytical，再到发射器里定义平面 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **先看模拟目标**：CPU 和 GPU 两套面板字段不一样，照错面板对字段会找不到。切换在发射器属性 → 发射器 → 模拟目标。
- **碰撞不生效**：先看 Collision Enabled 是不是没勾，再确认射线长度（CPU 的 Max Trace Length 500 太短会穿墙）。
- **解析平面没接住（CPU）**：Plane Position 的 Z 默认是 -1e9（等于没有地面），要自己改成 0。
- **必须放在 `Solve Forces And Velocity` 之后**，否则弹完又被引擎速度覆盖。
- **Rest State 不开**会一直微弹，看着像抖。
- **GPU 粒子只能用距离场或解析平面**，场景深度碰撞不支持 GPU。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 发射器的模拟目标是 CPU 还是 GPU？对的是哪套面板？
2. 放在 Solve Forces 之后了吗？弹性/摩擦量级对吗？（0.6 / 0.25 是默认）
3. 落地后要停住还是继续弹？决定 Rest State。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

**CPU 面板**（模拟目标 = CPUSim，顶部 4 个 tab：Collision / Response / Rest / Trace Properties + 所有）

```
CPU 面板 ·「所有」视图下 9 个折叠组
├─ Collision Mode                 CPU 碰撞类型、总开关
├─ Collision Radius               半径算法
├─ Bounce                        弹性、弹性混合、法线随机、翻滚
├─ Friction                      简单摩擦、CPU 摩擦混合、动摩擦、反弹摩擦
├─ Analytical Collision Planes   两块虚拟平面：坐标空间 / 法线 / 位置 / 调试
├─ Rest                          静止开关、穿透修正、静止窗口
├─ Age Colliding Particles       碰撞粒子加速老化
├─ Kill Particles                碰撞即杀死
└─ DebugDraw                     调试绘制
（另有 Trace Properties tab：Z 深度查询、最大追踪长度、离屏/卡网格杀死）

【文档结构】
A14 · 碰撞 Collision
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Collision Mode（碰撞方式）
   │  ├─ 3.2 Collision Radius（碰撞半径）
   │  ├─ 3.3 Bounce（反弹）
   │  ├─ 3.4 Friction（摩擦）
   │  ├─ 3.5 Analytical Collision Planes（解析平面）
   │  ├─ 3.6 Depth Buffer（深度缓冲，仅 GPU）
   │  ├─ 3.7 Rest（静止）
   │  ├─ 3.8 Age Colliding Particles（碰撞粒子老化）
   │  ├─ 3.9 Kill Particles（碰撞即杀死）
   │  ├─ 3.10 DebugDraw（调试绘制，仅 CPU）
   │  └─ 3.11 Trace Properties（射线查询，仅 CPU）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   ├─ 5. 附录 · 面板字段
   │  ├─ 5.1 面板结构
   │  └─ 5.2 面板字段表
   └─ 6. 相关模块
```

**GPU 面板**（模拟目标 = GPUComputeSim，顶部同样是 Collision / Response / Rest / Trace Properties + 所有）

```
GPU 面板 ·「所有」视图下 9 个折叠组
├─ Collision Mode                 GPU 碰撞类型、总开关、Z 深度查询
├─ Collision Radius               半径算法
├─ Bounce                        弹性、法线随机、翻滚（无弹性混合）
├─ Friction                      简单摩擦、动摩擦、反弹摩擦（无 CPU 摩擦混合）
├─ Analytical Collision Planes   只剩调试模式（平面定义在别处）
├─ Depth Buffer                  离屏存活、杀死遮挡粒子、最大平面距离、离屏时长
├─ Rest                          静止开关、穿透修正、静止窗口
├─ Age Colliding Particles       碰撞粒子加速老化
└─ Kill Particles                碰撞即杀死
```

**两套的差异**：

| 组 | CPU | GPU |
|---|---|---|
| Collision Mode | 只有 `CPU Collision Type` | `GPU Collision Type` + `Z Depth Query Type` |
| Bounce | 多一个 `Restitution Coefficient Blending` | 无 |
| Friction | 多一个 `CPU Friction Blending` | 无 |
| Analytical Collision Planes | 完整的平面定义（坐标空间/法线/位置/调试） | 只剩 `Analytical Plane Debug Mode` |
| Depth Buffer | 无此组 | 有此组（4 个字段） |
| DebugDraw | 有此组 | 无 |
| Trace Properties | 有此 tab | 无此 tab |

【文档结构】
A14 · 碰撞 Collision
   ├─ 0. 用途
   ├─ 官方说明（引擎原文 + 中译）
   ├─ 一、Collision Mode（碰撞方式）
   ├─ 二、Collision Radius（碰撞半径）
   ├─ 三、Bounce（反弹）
   ├─ 四、Friction（摩擦）
   ├─ 五、Analytical Collision Planes（解析平面）
   ├─ 六、Depth Buffer（深度缓冲，仅 GPU）
   ├─ 七、Rest（静止）
   ├─ 八、Age Colliding Particles（碰撞粒子老化）
   ├─ 九、Kill Particles（碰撞即杀死）
   ├─ 十、DebugDraw（调试绘制，仅 CPU）
   ├─ 十一、Trace Properties（射线查询，仅 CPU）
   ├─ 十二、调参参考
   │  ├─ 坑
   │  └─ 自检 3 问
   └─ 附录 · 面板字段

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Module.Collision Enabled | 启用碰撞 | Bool | 勾选框 | 勾选 | — |
| CPU Collision Type | CPU 碰撞类型 | Enum | `Ray Traced` / `Analytical Planes` | Ray Traced | 仅 CPU |
| GPU Collision Type | GPU 碰撞类型 | Enum | `GPU Depth Buffer` / `GPU Distance Fields` / `GPU Ray Traces (Experimental)` / `Analytical Planes` | GPU Depth Buffer | 仅 GPU |
| Z Depth Query Type | Z 深度查询类型 | Enum | `Scene Depth` 等 | Scene Depth | 仅 GPU（CPU 在 Trace Properties） |
| Radius Calculation Type | 半径算法 | Enum | `Sprite` / `Mesh` / `Custom` | Sprite | — |
| Method for Calculating Particle Radius | 半径计算方式 | Enum | `Bounds` 等 | Bounds | — |
| Module.Particle Radius Scale | 半径缩放 | Float | — | 1.0 | — |
| Module.Particle Radius | 粒子半径 | Float | — | 1 | Radius Calculation Type = Custom |
| Module.Mesh Dimensions | 网格尺寸 | Vector 3f | — | (1,1,1) | Radius Calculation Type = Mesh |
| Module.Restitution | 弹性 | Float | 0–1 | 0.6 | — |
| Restitution Coefficient Blending | 弹性混合 | Enum | `Ignore` 等 | Ignore | 仅 CPU |
| Module.Randomize Collision Normal | 法线随机量 | Float | — | 0.1 | ▢ |
| Module.Control Roll On Collision | 碰撞翻滚 | Bool | 勾选框 | 不勾 | — |
| Module.Simple Friction | 简单摩擦 | Bool | 勾选框 | 勾选 | — |
| CPU Friction Blending | CPU 摩擦混合 | Enum | `Ignore` 等 | Ignore | 仅 CPU |
| Module.Friction | 摩擦 | Float | — | 0.25 | — |
| Module.Friction During a Bounce | 反弹摩擦 | Float | — | 0.0 | — |
| Module.Static Friction | 静摩擦 | Float | — | 0.5 | Simple Friction = False |
| Module.Static Friction Engagement Speed | 静摩擦生效速度 | Float | — | 1 | Simple Friction = False |
| Module.Analytical Collision Plane Space | 平面坐标空间 | Enum | `Simulation` / `World` | Simulation | 仅 CPU |
| Module.Analytical Collision Normal 1 | 平面 1 法线 | Vector 3f | — | (0,0,1) | 仅 CPU |
| Module.Analytical Collision Plane Position 1 | 平面 1 位置 | Vector 3f | — | (0,0,-1e9) | 仅 CPU |
| Module.Analytical Collision Normal 2 | 平面 2 法线 | Vector 3f | — | (0,0,1) | 仅 CPU |
| Module.Analytical Collision Plane Position 2 | 平面 2 位置 | Vector 3f | — | (0,0,-1e9) | 仅 CPU |
| Analytical Plane Debug Mode | 调试模式 | Enum | — | First Particle | — |
| Module.Debug Plane 1 Extents | 调试平面 1 尺寸 | Vector 2f | — | (100,100) | 仅 CPU |
| Module.Debug Plane 1 Color | 调试平面 1 颜色 | Linear Color | — | 红 | 仅 CPU |
| Module.Debug Plane 2 Extents | 调试平面 2 尺寸 | Vector 2f | — | (100,100) | 仅 CPU |
| Module.Debug Plane 2 Color | 调试平面 2 颜色 | Linear Color | — | 绿 | 仅 CPU |
| Module.Allow Offscreen Depth Buffer Collision Particles To Live After a Bounce | 离屏碰撞粒子存活 | Bool | 勾选框 | 不勾 | 仅 GPU |
| Module.Kill Occluded Particles | 杀死遮挡粒子 | Bool | 勾选框 | 勾选 | 仅 GPU |
| Module.Max Distance To Collision Plane | 到平面最大距离 | Float | — | 1e7 | 仅 GPU（CPU 在 Trace Properties） |
| Module.Maximum time offscreen | 最大离屏时长 | Float | — | 1.0 | 仅 GPU · ▢ |
| Module.Enable Rest State | 启用静止状态 | Bool | 勾选框 | 勾选 | — |
| Module.Manually Enter Rest | 手动进入静止 | Bool | 勾选框 | 不勾 | — |
| Module.Max Number Of Collisions | 最大碰撞次数 | Int | — | 1 | ▢ |
| Module.Maximum Penetration Correction Distance | 穿透修正上限 | Float | — | 0.5 | — |
| Module.Percentage of Penetration Before Rest | 静止前穿透百分比 | Float | — | 1.0 | — |
| Module.Rest State Time Range | 静止判定窗口 | Float | — | 0.5 | — |
| Module.Valid Collision Plane Normal For Rest | 有效静止法线 | Vector 3f | — | (0,0,1) | ▢ |
| Module.Advanced Aging Rate | 加速老化速率 | Float | — | 0.0 | ▢ |
| Module.Kill On Collision | 碰撞即杀死 | Bool | 勾选框 | 不勾 | ▢ |
| Module.DebugDraw | 调试绘制 | Object | — | 关闭 | 仅 CPU |
| Module.Max CPU Trace Length | 最大射线长度 | Float | — | 500 | 仅 CPU |
| Module.CPU Trace Vector Length Multiplier | 射线长度倍率 | Float | — | 5 | 仅 CPU |

</details>

</details>

## 6. 相关模块

<details>
<summary>展开：相关模块</summary>

> 仅收本页正文已提及的模块，不做领域推断。每条注明正文里的原写法与所在小节。

- [A13 求解力与速度](A13_求解力与速度_SolveForcesAndVelocity.md) —— 正文「Solve Forces And Velocity」，见 §4 调参参考
- [A27 杀死粒子](A27_杀死粒子_KillParticles.md) —— 正文「Kill Particles」，见 §3 字段逐个说

</details>

<!-- footer-index -->

---

> **编号 A14** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A13 SolveForcesAndVelocity](A13_求解力与速度_SolveForcesAndVelocity.md) ｜ 下一篇 [A15 ScaleColor](A15_颜色缩放_ScaleColor.md)
