# A06 · 添加速度 Add Velocity

> 路径 `/Niagara/Modules/Spawn/Velocity/AddVelocity` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / ⑥ 粒子更新(模拟阶段) · Add 分组 速度
> 一句话：给粒子一个初始速度。5.8 把「直线 / 从点发散 / 锥内」三种模式并进了这一个模块。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：决定粒子「出生往哪飞、飞多快」。它只写初速度，不管后续受力——重力、阻力、风都在 Update 段的力模块里。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按指定模式给粒子添加速度。
> **英文原文**：Adds velocity to particles using the selected velocity mode.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Velocity Mode（三种模式）

<details>
<summary>展开：Velocity Mode（三种模式）</summary>

| 选项（面板原文） | 改了会怎样 |
|---|---|
| **Linear** | 所有粒子同一个方向向量，最常用。默认 (0, 0, 50) = 朝上 50 cm/s |
| **From Point** | 从一个点向外发散，越远越快；做爆点、喷泉 |
| **In Cone** | 在一个锥角范围内随机方向；做枪口、喷口 |

#### 3.1.1 Linear（直线）

<details>
<summary>展开：Linear（直线）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Velocity** | 速度向量 | 设定粒子飞行的方向和速率，单位 cm/s，Z 向上为正 | **(0, 0, 50)** | — | — | 改向量就改飞行方向，改长度就改快慢 |
| **Velocity Speed Scale** | 速度倍率 | 在速度向量之上再乘一个整体倍率 | **1.0** | — | — | 1.0 = 原速，0.5 = 半速；做随机快慢时接动态输入 |

</details>

#### 3.1.2 From Point（从点发散）

<details>
<summary>展开：From Point（从点发散）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Velocity Speed** | 速度大小 | 从原点向外飞的基础速度 | **25** | — | — | 调大粒子飞得更快 |
| **Constrain To Radius** | 约束在半径内 | 距离衰减的总开关 + 约束半径值；不勾时所有粒子一律满速 | **0.0** | — | ▢ | 勾上才启用「越远越慢」；数值是约束半径 |
| **Radius Falloff Near / Far** | 衰减起止距离 | 速度开始衰减和衰减到底的两个距离 | **(1.0, 0.0)** | — | ▢ | 挪动起止距离，速度开始掉和掉到底的位置跟着挪 |
| **Radius Falloff Exponent** | 衰减指数 | 衰减曲线的陡峭程度 | **1.0** | — | ▢ | 调大曲线更陡，速度掉得更急 |
| **Invert Velocity Falloff** | 反转速度衰减 | 把衰减方向反过来（内快外慢 ↔ 外快内慢） | 不勾 | — | ▢ | 勾上后内外快慢对调 |
| **Random Seed** | 随机种子 | 固定随机序列的起点 | **0** | — | ▢ | 填固定值后每次预览的随机结果一致，方便对比调参 |
| **Fixed Random Seed** | 固定随机种子 | 是否用写死的种子（不随预览变化） | 不勾 | — | ▢ | 勾上后种子完全锁死 |
| **Randomness Mode** | 随机模式 | 随机数的求值方式 | **Simulation Defaults** | — | 高级 | 换 `Determinisitic` 每次结果固定、`Non-Deterministic` 每帧都变 |
| **Velocity Origin** | 速度原点 | 发散的中心点，粒子从这里向外飞 | **(0, 0, 0)**（面板默认绑 `SimulationPosition`） | — | — | 挪动原点就挪动发散的源头；发射器一动中心跟着动 |
| **Origin Offset** | 原点偏移 | 在原点基础上再加的偏移 | **(0, 0, 0)** | — | — | 整体平移发散中心 |
| **Origin Offset Coordinate Space** | 原点偏移坐标空间 | 偏移按世界还是局部解释 | **Local** | — | — | 换空间后偏移方向跟着换 |
| **Default Position** | 默认位置 | 取不到原点时兜底用的位置 | 绑 `Particles.Position` | — | 高级 | 一般不动 |

##### 3.1.2.1 距离衰减怎么算（用一组好算的数讲）

<details>
<summary>展开：距离衰减怎么算（用一组好算的数讲）</summary>

用 **Speed=100、Near=0、Far=100、Exponent=1** 讲——这组词让曲线是一根直线，最容易看懂。

**引擎执行顺序（四步）**：

1. 量距离 `d` = 粒子出生点到原点的距离
2. 归一化 `t = (d − Near) ÷ (Far − Near)`，夹在 0~1；基准值代入就是 `t = d ÷ 100`
3. 翻转 + 弯曲 `falloff = (1 − t) ^ Exponent`；基准值 E=1 就是 `falloff = 1 − d/100`
4. 合成 `速度 = Speed × falloff`；方向另算（原点指向粒子）

基准值下：d=20→80、d=50→50、d=80→20、d=100→0。方向由原点指向粒子，与上式的速度大小无关。

**改一个数，看哪里变**（数值是 d=20 / 50 / 80 处的速度）：

| 改法 | 曲线怎么变 | 20 / 50 / 80 |
|---|---|---|
| 只改 Speed=200 | 整条抬高翻倍，形状不变 | 160 / 100 / 40 |
| 只改 Near=50 | 前 50 单位满速，之后才掉 | 100 / 100 / 40 |
| 只改 Far=60 | 横向压扁，60 就到 0 | 67 / 17 / 0 |
| 只改 Exponent=3 | 前段陡降、后段拖尾 | 51 / 13 / 1 |

**Exponent=10 的坑**：d=20 时 falloff 已掉到 `0.89¹⁰≈0.31`，d=30 接近 0——变化全挤在离中心 30 单位内，满速再调小就完全看不出效果。想看清楚衰减，先把 Exponent 调回 1。

> 公式骨架：`NormalizeDistanceRange` 归一化 + `Pow` 弯曲线。Exponent 落在 `^E`（E 越大越陡）。E=1 时两种写法同为直线，上面的基准讲解不受影响。

</details>

</details>

#### 3.1.3 In Cone（锥内随机）

<details>
<summary>展开：In Cone（锥内随机）</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Cone Axis** | 锥轴 | 锥口朝向哪根轴 | **(1, 0, 0)** | — | — | 默认朝 +X，换方向锥口就转过去 |
| **Cone Angle** | 锥角 | 外锥半角，决定散开的最大范围 | **45°** | — | — | 越大散得越开 |
| **Inner Cone Angle** | 内锥角 | 内锥半角，做成空心锥（中间不喷） | **0°** | — | — | 调大中间空洞越大；等于 Cone Angle 时几乎没有可用方向 |
| **Cone Angle Mode** | 角度模式 | 锥角按哪种单位解释 | **Degrees** | — | — | `Degrees` / `Normalized Angle (0-1)` / `Radians` |
| **Velocity Speed** | 速度大小 | 锥内粒子的基础速度 | **25** | — | — | 调大粒子飞得更快 |
| **Speed Falloff From Cone Axis** | 离锥轴速度衰减 | 按离锥轴的距离衰减速度的强度 | **0.7** | — | ▢ | 勾上后越靠锥边缘越慢、中间最快；数值调大边缘掉得更多 |
| **Distribution Along Cone Axis** | 沿锥轴分布 | 沿锥轴方向分配速度，做「中间快边缘慢」 | **0.5** | — | ▢ | 勾上后速度按轴向分布；数值挪动快慢偏哪一头 |

</details>

</details>

### 3.2 Rotation（速度方向怎么转）

<details>
<summary>展开：Rotation（速度方向怎么转）</summary>

> 简单说：Rotation 是把上面算出的速度整体再转一次。做「同一套速度、每个发射器朝向不同」时用它，比改 Velocity 向量省事。`Rotation Mode` 是开关，选中哪个值，下面 `2.1`～`2.4` 就出现哪一组字段（见 [0E 机制二](../00_总纲/0E_字段显隐规律_勾选与出现.md)）。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Mode** | 旋转模式 | 选速度整体再转一次的方式，是本组的开关 | **Default** | — | — | `Default` / `Axis Angle` / `Yaw / Pitch / Roll` / `Quaternion` / `Matrix` / `None`；换哪个值，`2.1`～`2.4` 就出现哪一组 |

#### 3.2.1 Rotation Mode = Axis Angle 时出现

<details>
<summary>展开：Rotation Mode = Axis Angle 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Angle** | 旋转角度 | 绕轴旋转多少度 | **0.0** | — | Rotation Mode = Axis Angle | 默认 0 = 不转，调大转得更多 |
| **Rotation Axis** | 旋转轴 | 绕哪根轴转 | **(1, 0, 0)** | — | Rotation Mode = Axis Angle | 默认绕 X 轴，换轴转向就变 |
| **Rotation Angle Type** | 旋转角度类型 | 角度按哪种单位制解释 | **Degrees** | `Degrees` / `Radians` | Rotation Mode = Axis Angle | 切 `Degrees` / `Radians`，同一个数值含义不同 |
| **Rotation Coordinate Space** | 旋转坐标空间 | 旋转在局部还是世界空间解释 | **Local** | — | Rotation Mode = Axis Angle | Local 跟着发射器朝向转，World 按世界固定轴转 |

</details>

#### 3.2.2 Rotation Mode = Yaw / Pitch / Roll 时出现

<details>
<summary>展开：Rotation Mode = Yaw / Pitch / Roll 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Yaw / Pitch / Roll** | 偏航 / 俯仰 / 滚转 | 三个欧拉角，分别控制偏航 / 俯仰 / 滚转 | **(0, 0, 0)** | — | Rotation Mode = Yaw / Pitch / Roll | 默认全 0 = 不转；改哪个轴就往哪个方向转 |
| **Rotation Angle Type** | 旋转角度类型 | 角度按哪种单位制解释 | **Degrees** | `Degrees` / `Radians` | Rotation Mode = Yaw / Pitch / Roll | 切 `Degrees` / `Radians`，同一个数值含义不同 |
| **Rotation Coordinate Space** | 旋转坐标空间 | 旋转在局部还是世界空间解释 | **Local** | — | Rotation Mode = Yaw / Pitch / Roll | Local 跟着发射器朝向转，World 按世界固定轴转 |

</details>

#### 3.2.3 Rotation Mode = Quaternion 时出现

<details>
<summary>展开：Rotation Mode = Quaternion 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Quaternion** | 旋转四元数 | 用四元数表示这次整体旋转 | **(0, 0, 0, 1)** | — | — | 默认单位四元数 = 不转；换四元数就转起来 |
| **Invert Rotation Quaternion** | 反转旋转四元数 | 把四元数方向反过来 | 不勾 | — | — | 勾上反转四元数方向，转向相反 |
| **Rotation Angle Type** | 旋转角度类型 | 角度按哪种单位制解释 | **Degrees** | — | — | 切 `Degrees` / `Radians`，同一个数值含义不同 |
| **Additional Yaw / Pitch / Roll** | 附加偏航 / 俯仰 / 滚转 | 在四元数之上再追加一层欧拉角旋转 | **(0, 0, 0)** | — | ▢ | 勾上后多转一层；调大追加的旋转量变大 |

</details>

#### 3.2.4 Rotation Mode = Matrix 时出现

<details>
<summary>展开：Rotation Mode = Matrix 时出现</summary>

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| **Rotation Matrix** | 旋转矩阵 | 直接手写旋转矩阵（高级） | 未给常量 | — | Rotation Mode = Matrix | 换成别的矩阵就换成别的旋转，一般不用手改 |

> `Rotation Angle Type` 在 Axis Angle / Quaternion / Yaw-Pitch-Roll 三种模式下都出现；`Rotation Coordinate Space` 在 Default / Yaw-Pitch-Roll / Axis Angle 下出现——所以在这几组里重复列出，不是笔误。默认值来自 MCP VarData 字节解码。

</details>

</details>

### 3.3 高级

<details>
<summary>展开：高级</summary>

`Random Seed` / `Override Seed` / `Fixed Random Seed` / `Randomness Mode`：固定随机结果用，调参对比时才需要。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 向上喷 | Linear，Velocity (0,0,300) |
| 球形爆炸 | From Point，Velocity Speed 400，Use Falloff 关 |
| 枪口火花 | In Cone，Cone Axis 朝前，Cone Angle 25，Speed 800 |
| 空心锥（中间空） | In Cone，Inner Cone Angle 15 |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **Velocity 单位是 cm/s**：50 只有半米每秒，做爆炸要几百上千。
- **Cone Axis 默认 +X**，不是 +Z；喷口朝上要自己改。
- **From Point 的 Origin 在局部空间**，发射器一动中心跟着动。
- **Velocity Speed Scale 与 Speed 是乘法**：两个都调会叠乘。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. Velocity Mode 选对了吗？选完有没有出现预期字段？
2. 速度量级对不对？（cm/s，不是 m/s）
3. 后面还有没有力模块在改速度？初速度只决定起点。

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Add Velocity            （无 tab、无折叠分组）
├─ Velocity Mode        Linear / From Point / In Cone   ← 换它，下面整段字段跟着换
├─ Linear：Velocity / Velocity Speed Scale
├─ From Point：Velocity Origin / Velocity Speed / 衰减组
├─ In Cone：Cone Axis / Cone Angle / Inner Cone Angle / Cone Angle Mode / Velocity Speed
├─ Rotation 组（Rotation Mode 决定显示哪些）
└─ 高级：Random Seed / Override Seed / Fixed Random Seed / Randomness Mode

【文档结构】
A06 · 添加速度 Add Velocity
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Velocity Mode（三种模式）
   │  ├─ 3.2 Rotation（速度方向怎么转）
   │  └─ 3.3 高级
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   └─ 5. 附录 · 面板字段
      ├─ 5.1 面板结构
      └─ 5.2 面板字段表
```

> 该模块没有 `ParameterHierarchyRoot.Sections`，所以面板没有 tab。

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|---|
| Velocity Mode | 速度模式 | Enum | `Linear` / `From Point` / `In Cone` | Linear | — |
| Module.Velocity | 速度向量 | Vector 3f | 常数 / 动态输入 | (0,0,50) | — |
| Module.Velocity Speed | 速度大小 | Float | — | 25 | — |
| Module.Velocity Speed Scale | 速度倍率 | Float | — | 1.0 | — |
| Module.Cone Axis | 锥轴 | Vector 3f | — | (1,0,0) | — |
| Module.Cone Angle | 锥角 | Float | 角度制 | 45 | — |
| Module.Inner Cone Angle | 内锥角 | Float | — | 0 | — |
| Cone Angle Mode | 角度模式 | Enum | `Degrees` / `Normalized Angle (0-1)` / `Radians` | Degrees | — |
| Rotation Mode | 旋转模式 | Enum | `Default` / `Axis Angle` / `Yaw / Pitch / Roll` / `Quaternion` / `Matrix` / `None` | Default | — |
| Module.Rotation Coordinate Space | 旋转坐标空间 | Enum | `Simulation` / `World` / `Local` | Local | Rotation Mode = Default / Yaw-Pitch-Roll / Axis Angle |

</details>

</details>

<!-- footer-index -->

---

> **编号 A06** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A05 SpawnBurst](A05_瞬时爆发_SpawnBurst_Instantaneous.md) ｜ 下一篇 [B224 AddVelocityInCone](../B_基础版/B224_锥内添加速度_AddVelocityInCone.md)
