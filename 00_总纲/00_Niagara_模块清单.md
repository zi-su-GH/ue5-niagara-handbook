# Niagara 模块清单 · 自检表

> ## 来源声明（2026-12-01 更新）
>
> **v1 是 AI 凭训练知识写的，v1.1 起按本机引擎实际资源重写，v1.3 补阶段全清单 + 单模块索引。**
>
> | 项 | 内容 |
> |---|---|
> | 核对方式 | 枚举 `$UE5_ROOT/Engine/Plugins/FX/Niagara/Content/Modules/` 全部 283 个资源：262 个 `NiagaraScript` 模块 + 20 个重定向别名 + 1 个枚举 |
> | 版本证据 | `Engine/Build/Build.version` → `5.8.4`，`BranchName = ++UE5+Release-5.8` |
> | 分组依据 | 每个模块的 `Category` 资产标签（Add 菜单分组名），252 条已读出；分组共 52 个 |
> | **阶段归属依据** | 每个模块的 `ModuleUsageBitmask`（引擎位掩码），解码后得到「它能放进哪些执行阶段」——**这是引擎判定，不是推断** |
> | 未核项 | ③ Add 菜单**显示名**：按「资源名去除下划线 + 驼峰分词」生成，未逐条开编辑器比对；④ **弃用标记**：`.uasset` 二进制读不到 `bDeprecated` 取值，不标「已弃用」，只标「同组多版本」；⑤ 单模块文档里标 △ 的字段名按界面分组推断 |
> | 引擎状态 | UE MCP 端口此前不通（EngineWire 已改监听 8090/8091，配置已加回 12029，需重启编辑器生效）；本轮数据用无头 Commandlet 直读引擎资源，等价于 Add 菜单数据源 |
>
> 可信度分级：
> | 部分 | 可信度 | 说明 |
> |---|---|---|
> | 模块**英文名**、**分组归属**、**可用阶段** | **高** | 直接读资源路径 + `Category` + `ModuleUsageBitmask` |
> | 中文译名 | **中高** | 按 UE 中文界面习惯译，个别词与面板实际显示可能不同 |
> | **枚举取值**（形状、碰撞模式等） | **中高** | 从模块资源字符串里核过，未逐条开面板对 |
> | 单模块文档里标 △ 的字段名 | **中** | 按界面分组推断 |
> | 「代价 / 坑」一列 | **中低** | 经验判断，非官方数据 |
>
> 用途不变：**不拿来「学」，拿来「查」和「自检」。**

---

> **入口**：[README.md](../README.md)（导航与术语约定）

> **配套文档**：[0A 全阶段全模块清单](0A_四阶段全模块清单.md)（每个阶段有哪些模块）｜ [0B 单模块全量索引](0B_单模块全量索引.md)（254 篇的编号表） ｜ [0C 数据类型与动态输入](0C_数据类型与动态输入.md) ｜ [0E 字段显隐规律](0E_字段显隐规律_勾选与出现.md)（勾什么时什么出现）

## 0. 四层结构（5.8 版本补充）

<details>
<summary>展开：四层结构（5.8 版本补充）</summary>

| 层 | 中文 | 是什么 | 5.8 注意事项 |
|---|---|---|---|
| **System** | 系统 | 一个完整特效的容器，装多个 Emitter | 5.5+ 起新增 **Stateless Emitter**（无状态发射器）：结构与标准 Emitter 不同，模块在面板上不按常规栈显示（源码标注 `HideInStack`），适合简单效果 |
| **Emitter** | 发射器 | 一个粒子发射源 | 有 Stateful（传统）/ Stateless 两种，Stateless 不支持大部分 Update 模块 |
| **Module** | 模块 | Emitter 里的功能块，按脚本阶段顺序执行 | 分 Spawn / Spawn Burst / Update / Simulation Stage / Emitter Spawn / Emitter Update 五类 |
| **Renderer** | 渲染器 | 决定粒子怎么画 | **渲染器不在 Modules 目录里**，在 Emitter 的 Renderer 栈中单独添加。核心插件注册 7 种，GeometryCache 插件再提供 1 种（见 §4） |

> 执行顺序不能随便调：`Spawn` 段只跑一次，`Update` 段每帧跑；`Solve Forces And Velocity` 必须排在所有 Force 模块之后，否则力不生效。

---

</details>

## 0.5 全阶段总览（已拆为单独文档）

<details>
<summary>展开：全阶段总览（已拆为单独文档）</summary>

| 阶段 | 中文 ｜ 英文 | 能放的模块数 | 看点 |
|---|---|---|---|
| ① | 系统生成 ｜ **System Spawn** | 31 | 整个系统的出生：全局参数、系统级初始化 |
| ② | 系统更新 ｜ **System Update** | 35 | 系统的逐帧更新：System State、生命周期 |
| ③ | 发射器生成 ｜ **Emitter Spawn** | 37 | 发射器自己的初始化：活多久、包围盒、光束 |
| ④ | 发射器更新 ｜ **Emitter Update** | 47 | 决定这一帧生不生、生多少 |
| ⑤ | 粒子生成 ｜ **Particle Spawn** | 174 | 出生那一刻：从哪来、多大、多快 |
| ⑥ | 粒子更新 ｜ **Particle Update** | 203 | 受力、变色、碰撞、死亡 |
| ⑦ | 渲染 ｜ **Renderer** | 8 种渲染器 | 不在模块体系里，单独一个栈 |

> 完整清单（每个模块的分组 / 编号 / Suggested）见 **[0A 全阶段全模块清单](0A_四阶段全模块清单.md)**。
> 每个模块的编号见 **[0B_单模块全量索引.md](0B_单模块全量索引.md)**。

---

</details>

## 0.6 单模块索引（已拆为单独文档）

<details>
<summary>展开：单模块索引（已拆为单独文档）</summary>

254 篇单模块文档：A 系列 A01–A31（详版）+ B 系列 B001–B230（基础版，实存 223 篇，缺 7 号见 0B 文末）。查编号 → **[0B_单模块全量索引.md](0B_单模块全量索引.md)**。

本文档 §1–§5 表格里，每个模块名后面都标了 `[→编号]`，点一下直接跳到那个模块的详情页。

---

</details>

## 1. System 与 Emitter 层（5.8 实际：`Modules/System`、`Modules/Emitter`）

<details>
<summary>展开：System 与 Emitter 层（5.8 实际：`Modules/System`、`Modules/Emitter`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 系统状态 | **System State** [→A28](../A_详版/A28_系统状态_SystemState.md) | System 生命周期、循环方式 | 每个 System 第一个模块 |
| 系统生命周期 | **System Life Cycle** [→B108](../B_基础版/B108_系统生命周期_SystemLifeCycle.md) | System 生命周期控制 | 另有 System State 模块（见 A28） |
| 空闲即结束 | **Complete If Unused** [→B056](../B_基础版/B056_空闲即结束_CompleteIfUnused.md) | 无活跃粒子时提前结束 System | 一次性技能省常驻开销 |
| 发射器状态 | **Emitter State** [→A02](../A_详版/A02_发射器状态_EmitterState.md) | 生命周期、Loop、延迟、可扩展性 | 每个 Emitter 第一个模块，必看 |
| 发射器生命周期 | **Emitter Life Cycle** [→B076](../B_基础版/B076_发射器生命周期_EmitterLifeCycle.md) | Emitter 生命周期控制 | 另有 Emitter State 模块（见 A02） |
| 发射器包围盒 | **Emitter Bounds** [→B031](../B_基础版/B031_发射器包围盒_EmitterBounds.md) | 手动指定包围盒 | GPU 下包围盒算不准导致粒子被剔除时必用 |
| 发射器可扩展性 | **Emitter Scalability** [→B189](../B_基础版/B189_发射器可扩展性_EmitterScalability.md) | 按画质档位开关 Emitter | 做低配降级 |
| 系统可扩展性 | **System Scalability** [→B191](../B_基础版/B191_系统可扩展性_SystemScalability.md) | 按档位调 System 参数 | 同上 |
| 实例数剔除 | **Num Instances Cull** [→B190](../B_基础版/B190_实例数剔除_NumInstancesCull.md) | 同屏实例过多时剔除 | 大量同类特效同屏时防卡 |
| 生成速率 | **Spawn Rate** [→A19](../A_详版/A19_生成速率_SpawnRate.md) | 每秒持续生成 N 个 | 火、烟、雨。与 Burst 混用：总数 = Rate×时长 + Burst 总数 |
| 瞬时爆发 | **Spawn Burst Instantaneous** [→A05](../A_详版/A05_瞬时爆发_SpawnBurst_Instantaneous.md) | 某一瞬间爆发 N 个 | 爆炸、命中火花 |
| 按距离生成 | **Spawn Per Unit** [→A20](../A_详版/A20_按距离生成_SpawnPerUnit.md) | 按移动距离生成 | 拖尾。静止时不出粒子，不是坏了 |
| 按帧生成 | **Spawn Per Frame** [→B202](../B_基础版/B202_按帧生成_SpawnPerFrame.md) | 每帧固定生成 N 个 | 帧率相关，慎用于跨平台 |
| 按触发生成 | **Spawn By Trigger** [→A21](../A_详版/A21_按触发生成_SpawnByTrigger.md) | 由事件/条件触发生成 | 5.x 新增，适合「攒够条件才喷」的逻辑 |
| 从模拟缓存生成 | **Spawn Particles From Sim Cache** [→B201](../B_基础版/B201_从模拟缓存生成_SpawnParticlesFromSimCache.md) | 从 Niagara Sim Cache 采样出生点 | 预烘焙特效 |
| 从其他发射器生成 | **Spawn Particles From Other Emitter** [→B200](../B_基础版/B200_从其他发射器生成_SpawnParticlesFromOtherEmitter.md) | 用另一 Emitter 的粒子位置生粒子 | 火花带烟。开销翻倍 |
| 采样其他发射器粒子 | **Sample Particles From Other Emitter** [→B018](../B_基础版/B018_采样其他发射器粒子_SampleParticlesFromOtherEmitter.md) | 只读另一 Emitter 的粒子属性 | 需要跨 Emitter 数据但不想生粒子 |
| 更新其他发射器粒子 | **Update Particles From Other Emitter** [→B019](../B_基础版/B019_更新其他发射器粒子_UpdateParticlesFromOtherEmitter.md) | 反向写回另一 Emitter | 少见，慎用 |

---

</details>

## 2. Spawn 组（出生那一刻：初始化 / 位置 / 速度 / 朝向）

<details>
<summary>展开：Spawn 组（出生那一刻：初始化 / 位置 / 速度 / 朝向）</summary>

### 2.1 初始化

<details>
<summary>展开：初始化</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 初始化粒子 | **Initialize Particle** [→A01](../A_详版/A01_初始化粒子_InitializeParticle.md) | 生命、颜色、Sprite/Mesh 大小、位置、质量初值（速度在 Add Velocity） | 面板按 Mode 动态展开字段。V1/V2 两份资源，新建默认 V2 |
| 初始化飘带 | **Initialize Ribbon** [→B104](../B_基础版/B104_初始化飘带_InitializeRibbon.md) | 飘带专属初始化 | 用 Ribbon Renderer 时必加，替代 Initialize Particle |
| 首帧 | **First Frame** [→B107](../B_基础版/B107_首帧_FirstFrame.md) | 仅粒子第一帧执行 | 需要「出生瞬间一次」的逻辑 |

</details>

### 2.2 位置（`Spawn/Location`）

<details>
<summary>展开：位置（`Spawn/Location`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 形状位置 | **Shape Location** [→A04](../A_详版/A04_形状位置_ShapeLocation.md) | 统一形状出生：点/球/盒/锥/柱/环/盘/平面/自定义网格 | 另有 Box/Sphere 等独立 Location 模块（见 B112/B127） |
| 盒形位置 | **Box Location** [→B112](../B_基础版/B112_盒形位置_BoxLocation.md) | 长方体范围内出生 | 另有 Shape Location（见 A04） |
| 球形位置 | **Sphere Location** [→B127](../B_基础版/B127_球形位置_SphereLocation%28V2%29.md) | 球/半球/球壳 | 另有 Shape Location（见 A04） |
| 锥形位置 | **Cone Location** [→B113](../B_基础版/B113_锥形位置_ConeLocation.md) | 锥形喷射 | 枪口、喷火 |
| 柱形位置 | **Cylinder Location** [→B114](../B_基础版/B114_柱形位置_CylinderLocation.md) | 圆柱/圆环柱 | 光柱、喷泉 |
| 环形位置 | **Torus Location** [→B131](../B_基础版/B131_环形位置_TorusLocation.md) | 甜甜圈/环状 | 环形法阵 |
| 网格位置 | **Grid Location** [→B117](../B_基础版/B117_网格位置_GridLocation%28V2%29.md) | 规则网格布点 | 矩阵、扫描线 |
| 噪声位置 | **Curl Noise Location** [→B086](../B_基础版/B086_噪声位置_CurlNoiseLocation.md) | 噪声扰动出生位置 | 让分布不规整 |
| 绕点旋转 | **Rotate Around Point** [→B121](../B_基础版/B121_绕点旋转_RotateAroundPoint%28V2%29.md) | 出生点绕某点旋转 | 环绕型特效 |
| 静态网格位置 | **Static Mesh Location** [→B129](../B_基础版/B129_静态网格位置_StaticMeshLocation.md) | 从静态网格表面出生 | 物体表面燃焰、破碎 |
| 骨骼网格位置 | **Skeletal Mesh Location** [→A23](../A_详版/A23_骨骼网格位置_SkeletalMeshLocation.md) | 从骨骼网格体表面出生 | 角色身上挂特效 |
| 骨骼网格表面位置 | **Skeletal Mesh Surface Location** [→A31](../A_详版/A31_骨骼网格表面位置_SkeletalMeshSurfaceLocation.md) | 只在骨骼网格表面 | 皮肤上的火 |
| 骨骼位置 | **Skeletal Mesh Skeleton Location** [→B122](../B_基础版/B122_骨骼位置_SkeletalMeshSkeletonLocation.md) | 从骨骼点出生 | 骨点挂点 |
| 插槽位置 | **Socket Location** [→B124](../B_基础版/B124_插槽位置_SocketLocation.md) | 从 Socket 出生 | 武器口、法杖尖 |
| 系统位置 | **System Location** [→B130](../B_基础版/B130_系统位置_SystemLocation.md) | 用 System 的位置分布 | 多 Emitter 共享分布 |
| 网格内生成 | **Spawn Particles In Grid** [→B125](../B_基础版/B125_网格内生成_SpawnParticlesInGrid.md) | 网格内批量布点 | 群体、阵列 |
| 从模拟缓存采样位置 | **Sample Particles From Sim Cache** [→B065](../B_基础版/B065_从模拟缓存采样粒子_SampleParticlesFromSimCache.md) | 读缓存里的位置 | 预烘焙 |

</details>

### 2.3 速度与朝向

<details>
<summary>展开：速度与朝向</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 添加速度 | **Add Velocity** [→A06](../A_详版/A06_添加速度_AddVelocity.md) | 初速度（方向+大小） | 喷射、飞散。与重力配合才自然 |
| 锥内添加速度 | **Add Velocity In Cone** [→B224](../B_基础版/B224_锥内添加速度_AddVelocityInCone.md) | 在锥形范围内给速度 | 喷口散开 |
| 从点添加速度 | **Add Velocity From Point** [→B223](../B_基础版/B223_从点添加速度_AddVelocityFromPoint.md) | 由某点向外给速度 | 爆炸四散 |
| 缩放速度 | **Scale Velocity** [→B228](../B_基础版/B228_缩放速度_ScaleVelocity.md) | 速度乘系数 | 调强弱的快捷手段 |
| 应用初始力 | **Apply Initial Forces** [→A12](../A_详版/A12_应用初始力_ApplyInitialForces.md) | 在 Spawn 段先解一次力 | 用了 Force 模块但首帧要立即有响应时加 |
| 初始网格朝向 | **Initial Mesh Orientation** [→A16](../A_详版/A16_初始网格朝向_InitialMeshOrientation.md) | Mesh 渲染器的初始朝向 | 用 Mesh 必须设，否则朝向乱飞。当前版本有 V2/V3 两代资源 |
| 初始网格旋转 | **Initial Mesh Rotation** [→B172](../B_基础版/B172_初始网格旋转_InitialMeshRotation.md) | 初始朝向 | 另有 Initial Mesh Orientation（见 A16） |
| 初始网格旋转速率 | **Initial Mesh Rotation Rate** [→B173](../B_基础版/B173_初始网格旋转速率_InitialMeshRotationRate.md) | 初始自转速率 | 碎片翻滚 |
| 初始角速度 | **Initial Rotational Velocity** [→B183](../B_基础版/B183_初始角速度_InitialRotationalVelocity.md) | 刚体角速度初值 | 与 Mass/物理相关模块配合 |
| 初始贴花朝向 | **Initial Decal Orientation** [→B047](../B_基础版/B047_初始贴花朝向_InitialDecalOrientation.md) | 贴花朝向初值 | 贴花渲染器 |

---

</details>

</details>

## 3. Update 组（活着的时候每帧变化）

<details>
<summary>展开：Update 组（活着的时候每帧变化）</summary>

### 3.1 力（`Update/Forces`）

<details>
<summary>展开：力（`Update/Forces`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 重力 | **Gravity Force** [→A08](../A_详版/A08_重力_GravityForce.md) | 施加重力 | 碎屑、掉落。值按场景尺度调 |
| 阻力 | **Drag Force** [→A09](../A_详版/A09_阻力_DragForce.md) | 线性/二次阻力 | 烟、雾、减速碎片 |
| 旋度噪声力 | **Curl Noise Force** [→A10](../A_详版/A10_旋度噪声力_CurlNoiseForce.md) | 噪声扰动运动 | **「自然感」的关键**，很多新手漏用。当前版本有 V1/V2，V2 参数更全 |
| 矢量噪声力 | **Vector Noise Force** [→B100](../B_基础版/B100_矢量噪声力_VectorNoiseForce.md) | 方向性噪声场 | 定向风感 |
| 涡旋力 | **Vortex Force** [→B101](../B_基础版/B101_涡旋力_VortexForce.md) | 绕轴旋转 | 龙卷、能量漩涡。半径/强度敏感 |
| 点吸引力 | **Point Attraction Force** [→B096](../B_基础版/B096_点吸引力_PointAttractionForce%28V2%29.md) | 吸向某点 | 吸附、聚合。有 V2 |
| 线吸引力 | **Line Attraction Force** [→B090](../B_基础版/B090_线吸引力_LineAttractionForce.md) | 吸向某条线 | 电流、光束收束 |
| 风力 | **Wind Force** [→B102](../B_基础版/B102_风力_WindForce.md) | 定向风 | 与 Drag 搭配才有空气感 |
| 加速度 | **Acceleration Force** [→A11](../A_详版/A11_加速度_AccelerationForce.md) | 恒定加速度 | 上升气流、下坠 |
| 弹簧力 | **Spring Force** [→B099](../B_基础版/B099_弹簧力_SpringForce.md) | 拉回平衡位置 | 弹性抖动 |
| 限制力 | **Limit Force** [→B089](../B_基础版/B089_限制力_LimitForce.md) | 限幅 | 防速度爆掉 |
| 空气阻力 | **Aerodynamic Drag** [→B084](../B_基础版/B084_空气阻力_AerodynamicDrag.md) | 带方向的空气阻力 | 更真实的飞行粒子 |

> ⚠️ 5.x 关键变化：加了 Force 模块后**必须**跟一个 **Solve Forces And Velocity（求解力与速度）**，否则力不出效果。老教程里没这一步，因为那是 4.x 的写法。

</details>

### 3.2 求解与速度（`Modules/Solvers`、`Update/Velocity`）

<details>
<summary>展开：求解与速度（`Modules/Solvers`、`Update/Velocity`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 求解力与速度 | **Solve Forces And Velocity** [→A13](../A_详版/A13_求解力与速度_SolveForcesAndVelocity.md) | 把累加的力积分成速度和位置 | 用任何 Force 模块后必加，且在最后 |
| 求解旋转力与角速度 | **Solve Rotational Forces And Velocity** [→B098](../B_基础版/B098_求解旋转力与角速度_SolveRotationalForcesAndVelocity.md) | 角速度积分 | 刚体旋转 |
| 应用旋转矢量 | **Apply Rotation Vector** [→B187](../B_基础版/B187_应用旋转矢量_ApplyRotationVector.md) | 直接给旋转 | 简化写法 |
| 初始力应用 | **Apply Initial Forces** [→A12](../A_详版/A12_应用初始力_ApplyInitialForces.md) | 见 §2.3 | — |
| 继承速度 | **Inherit Velocity** [→B226](../B_基础版/B226_继承速度_InheritVelocity.md) | 继承父级/组件速度 | 挂在飞行物上的尾焰 |
| 缩放速度 | **Scale Velocity** [→B228](../B_基础版/B228_缩放速度_ScaleVelocity.md) | 速度系数 | — |
| 涡旋速度 | **Vortex Velocity** [→B230](../B_基础版/B230_涡旋速度_VortexVelocity.md) | 直接给绕轴速度（不经过力） | 比 Vortex Force 便宜 |
| 对齐速度到随机轴 | **Align Velocity To Random Axis** [→B225](../B_基础版/B225_对齐速度到随机轴_AlignVelocityToRandomAxis.md) | 速度方向随机偏转 | 碎片乱飞 |
| 精确速度回算 | **Calculate Accurate Velocity** [→B184](../B_基础版/B184_精确速度回算_CalculateAccurateVelocity.md) | 由位置差回算速度 | 后处理求解器，位置驱动型效果 |

</details>

### 3.3 生命周期（`Update/Lifetime`）

<details>
<summary>展开：生命周期（`Update/Lifetime`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 粒子状态 | **Particle State** [→A03](../A_详版/A03_粒子状态_ParticleState.md) | 生命、归一化年龄 | 5.x 里 **Update Age 已并入此模块**，老的 Update Age 只是重定向 |
| 杀死粒子 | **Kill Particles** [→A27](../A_详版/A27_杀死粒子_KillParticles.md) | 满足条件删粒子 | 掉到地面以下、飞出范围。不删会累积 |
| 体积内杀死 | **Kill Particles In Volume** [→B105](../B_基础版/B105_体积内杀死粒子_KillParticlesInVolume.md) | 进入某体积范围即删 | 出画即清 |
| 首帧 | **First Frame** [→B107](../B_基础版/B107_首帧_FirstFrame.md) | 仅第一帧 | — |

</details>

### 3.4 颜色 / 大小 / 朝向（`Update/Color`、`Update/Size`、`Update/Orientation`）

<details>
<summary>展开：颜色 / 大小 / 朝向（`Update/Color`、`Update/Size`、`Update/Orientation`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 颜色 | **Color** [→B038](../B_基础版/B038_颜色_Color.md) | 直接设颜色 | 静态色 |
| 颜色缩放 | **Scale Color** [→A15](../A_详版/A15_颜色缩放_ScaleColor.md) | 按生命曲线乘颜色 | **消散「渐变而非整段消失」靠这个** |
| 按速度缩放颜色 | **Scale Color By Speed** [→B040](../B_基础版/B040_按速度缩放颜色_ScaleColorBySpeed.md) | 速度映射颜色 | 高速发亮 |
| 按速度矢量缩放颜色 | **Scale Color By Velocity** [→B041](../B_基础版/B041_按速度矢量缩放颜色_ScaleColorByVelocity.md) | 速度方向映射 | — |
| 缩放Sprite 大小 | **Scale Sprite Size** [→A24](../A_详版/A24_Sprite大小缩放_ScaleSpriteSize.md) | 按生命曲线改 Sprite 大小 | 与 Scale Color 同步最自然。5.0–5.3 曾叫 Sprite Size Scale，现为别名 |
| 按速度缩放Sprite 大小 | **Scale Sprite Size By Speed** [→B197](../B_基础版/B197_按速度缩放Sprite大小_ScaleSpriteSizeBySpeed.md) | 速度映射尺寸 | — |
| 按速度矢量缩放Sprite 大小 | **Sprite Size Scale By Velocity** [→B198](../B_基础版/B198_按速度矢量缩放Sprite大小_SpriteSizeScaleByVelocity.md) | 速度方向映射尺寸 | — |
| 缩放网格大小 | **Scale Mesh Size** [→B195](../B_基础版/B195_缩放网格大小_ScaleMeshSize.md) | Mesh 尺寸曲线 | 5.0–5.3 曾叫 Mesh Size Scale |
| 按速度缩放网格大小 | **Scale Mesh Size By Speed** [→B196](../B_基础版/B196_按速度缩放网格大小_ScaleMeshSizeBySpeed.md) | 速度映射 Mesh 尺寸 | — |
| Sprite 旋转速率 | **Sprite Rotation Rate** [→B179](../B_基础版/B179_SpriteRotationRate_SpriteRotationRate.md) | Sprite 自转 | 碎屑翻滚。旧文档写成 Sprite Rotation，5.8 实际名带 Rate |
| Sprite 朝向与对齐 | **Sprite Facing and Alignment** [→A25](../A_详版/A25_Sprite朝向与对齐_SpriteFacingAndAlignment.md) | 朝向模式 + 对齐速度/自定义矢量 | Align Sprite to Velocity、Sprite Facing 这两个旧名在引擎里已不存在 |
| 网格旋转速率 | **Mesh Rotation Rate** [→B174](../B_基础版/B174_网格旋转速率_MeshRotationRate.md) | Mesh 自转 | — |
| 网格旋转力 | **Mesh Rotation Force** [→B094](../B_基础版/B094_网格旋转力_MeshRotationForce%28V2%29.md) | 用扭矩转 Mesh | 需配 Solve Rotational |
| 更新网格朝向 | **Update Mesh Orientation** [→A17](../A_详版/A17_更新网格朝向_UpdateMeshOrientation.md) | 统一处理 Mesh 朝向链 | 当前版本有 V2/V3 |
| 网格看向矢量 | **Orient Mesh To Vector** [→B177](../B_基础版/B177_网格看向矢量_OrientMeshToVector%28V2%29.md) | 朝速度/指定矢量 | 飞刀、箭 |
| 网格看向相机 | **Orient Mesh To Camera** [→B175](../B_基础版/B175_网格看向相机_OrientMeshToCamera.md) | 面向镜头 | 假体积感 |
| 对齐Sprite到网格朝向 | **Align Sprite To Mesh Orientation** [→B170](../B_基础版/B170_对齐Sprite到网格朝向_AlignSpriteToMeshOrientation.md) | Sprite 跟随 Mesh 朝向 | 混合渲染 |
| 初始网格旋转速率 | **Initial Mesh Rotation Rate** [→B173](../B_基础版/B173_初始网格旋转速率_InitialMeshRotationRate.md) | 见 §2.3 | — |

</details>

### 3.5 画面相关（Camera / SubUV / 纹理 / 材质）

<details>
<summary>展开：画面相关（Camera / SubUV / 纹理 / 材质）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 相机偏移 | **Camera Offset** [→A22](../A_详版/A22_相机偏移_CameraOffset.md) | 朝摄像机方向偏移 | 平面感太强时用 |
| 视野遮罩 | **View Mask** [→A30](../A_详版/A30_视野遮罩_ViewMask.md) | 只保留视野内粒子 | 减少无谓渲染 |
| 视野回收 | **View Recycler** [→B072](../B_基础版/B072_视野回收_ViewRecycler.md) | 出屏粒子回收复用 | 大量常驻粒子 |
| 相机距离缩放属性 | **Scale Attributes By Camera Distance** [→B067](../B_基础版/B067_按相机距离缩放属性_ScaleAttributesByCameraDistance.md) | 按距离缩放 | LOD 式淡化 |
| 保持相机内粒子尺寸 | **Maintain In Camera Particle Scale** [→B032](../B_基础版/B032_保持相机内尺寸_MaintainInCameraParticleScale.md) | 固定屏幕尺寸 | 屏幕空间特效 |
| 序列帧动画 | **Sub UV Animation** [→A26](../A_详版/A26_序列帧动画_SubUVAnimation.md) | 播放序列帧 | 贴图切 N×N 网格，帧数要对上。V2 为当前版本 |
| 序列帧纹理采样 | **Sub UV Texture Sample** [→B206](../B_基础版/B206_序列帧纹理采样_SubUV_TextureSample.md) | 按帧号采样贴图 | 自定义序列逻辑 |
| 纹理采样 | **Sample Texture** [→B205](../B_基础版/B205_纹理采样_SampleTexture.md) | 采任意纹理 | 噪声贴图驱动 |
| 世界对齐纹理采样 | **World Aligned Texture Sample** [→B207](../B_基础版/B207_世界对齐纹理采样_WorldAlignedTextureSample.md) | 世界坐标采样 | 地面纹理对齐 |
| 伪体积纹理采样 | **Sample Pseudo Volume Texture** [→B204](../B_基础版/B204_伪体积纹理采样_SamplePseudoVolumeTexture.md) | 伪体积采样 | 烟团 |
| 动态材质参数 | **Dynamic Material Parameters** [→A18](../A_详版/A18_动态材质参数_DynamicMaterialParameters.md) | 传参给材质 | 需要材质侧接参 |
| 粒子颜色参数 | **Particle Color Params** [→B039](../B_基础版/B039_粒子颜色参数_ParticleColorParams.md) | 把粒子色传给材质参数 | 材质读粒子色 |

</details>

### 3.6 位置 / 碰撞 / 工具（`Update/Position`、`Collision`、`Utility`）

<details>
<summary>展开：位置 / 碰撞 / 工具（`Update/Position`、`Collision`、`Utility`）</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 偏移位置 | **Offset Position** [→A07](../A_详版/A07_偏移位置_OffsetPosition.md) | 直接位移 | 简单位移 |
| 抖动位置 | **Jitter Position** [→B118](../B_基础版/B118_抖动位置_JitterPosition.md) | 随机抖动 | 静电、毛刺 |
| 约束到平面 | **Constrain Position To Plane** [→B057](../B_基础版/B057_约束到平面_ConstrainPositionToPlane.md) | 锁在某平面 | 地面贴片 |
| 继承源移动 | **Inherit Source Movement** [→B088](../B_基础版/B088_继承源移动_InheritSourceMovement.md) | 随源移动 | 挂件特效 |
| 重建相机投影 | **Recreate Camera Projection** [→B033](../B_基础版/B033_重建相机投影_RecreateCameraProjection.md) | 由屏幕空间反投影 | 屏幕特效 |
| 碰撞 | **Collision** [→A14](../A_详版/A14_碰撞_Collision.md) | 与场景碰撞 | 火花弹地。GPU 模式下能力受限，以编辑器报错为准 |
| 碰撞查询 | **Collision Query** [→B003](../B_基础版/B003_碰撞查询_CollisionQuery.md) | 查碰撞法线/位置 | 需要反弹方向时配 Collision 用 |
| 碰撞查询与响应 | **Collision Query And Response** [→B004](../B_基础版/B004_碰撞查询与响应_CollisionQueryAndResponse.md) | 查询+反弹一步到位 | 5.x 推荐的组合版 |
| 解析式碰撞查询 | **Analytical Collision Query** [→B035](../B_基础版/B035_解析碰撞查询_AnalyticalCollisionQuery.md) | 用解析几何算碰撞 | 便宜，无场景依赖 |
| 场景深度测试 | **Scene Depth Test** [→B007](../B_基础版/B007_场景深度测试_SceneDepthTest.md) | 用深度缓冲判遮挡 | GPU 软粒子、贴地 |
| 距离场碰撞 | **Niagara Distance Field Collisions** [→B006](../B_基础版/B006_距离场碰撞_NiagaraDistanceFieldCollisions.md) | 用距离场做碰撞 | 比射线便宜的大场景碰撞 |
| 碰撞线性冲量 | **Collision Linear Impulse** [→B002](../B_基础版/B002_碰撞线性冲量_CollisionLinearImpulse.md) | 撞后加速度冲量 | 反弹力道 |
| 添加角速度 | **Add Rotational Velocity** [→B181](../B_基础版/B181_添加角速度_AddRotationalVelocity.md) | 撞后加旋转 | 碎片撞地旋转 |
| 一次性执行 | **Do Once** [→B211](../B_基础版/B211_一次性执行_DoOnce.md) | 只执行一次 | 触发开关 |
| 按时间插值 | **Interpolate Over Time** [→B147](../B_基础版/B147_按时间插值_InterpolateOverTime.md) | 时间插值到目标值 | 平滑过渡 |
| 粒子属性插值 | **Lerp Particle Attributes** [→B148](../B_基础版/B148_粒子属性插值_LerpParticleAttributes.md) | 两个属性按系数混合 | 混合状态 |
| 时间轴 | **Timeline** [→B070](../B_基础版/B070_时间轴_Timeline.md) | 简单时间曲线 | 定时事件 |
| 帧计数器 | **Frame Counter** [→B213](../B_基础版/B213_帧计数器_FrameCounter.md) | 帧号 | 帧驱动逻辑 |
| 发射器帧计数器 | **Emitter Frame Counter** [→B212](../B_基础版/B212_发射器帧计数器_EmitterFrameCounter.md) | Emitter 局部帧号 | — |
| 随时间累加 | **Increment Over Time** [→B215](../B_基础版/B215_随时间累加_IncrementOverTime.md) | 每帧加固定量 | 计数器 |
| 噪声函数 | **Curl Noise** [→B209](../B_基础版/B209_噪声函数_CurlNoise.md) | 取噪声值（不作为力） | 自定义运动 |
| 噪声值 | **Vector Noise Value** [→B222](../B_基础版/B222_噪声值_VectorNoiseValue.md) | 取矢量噪声值 | 同上 |
| 粒子分组 | **Partition Particles** [→B216](../B_基础版/B216_粒子分组_PartitionParticles.md) | 给粒子分 ID 组 | 分批次处理 |
| 调试绘制 | **Debug Draw** [→B210](../B_基础版/B210_调试绘制_DebugDraw.md) | 画线/画点调试 | 只有 CPU 能画 |
| 异步 GPU 追踪 | **Async GPU Trace** [→B208](../B_基础版/B208_异步GPU追踪_AsyncGPUTrace.md) | GPU 射线追踪 | 高级用法 |
| GBuffer 采样 | **Sample GBuffer** | 读 GBuffer | 屏幕空间效果 |
| GBuffer 查询 | **Query GBuffer** | 查询式读 GBuffer | — |
| 时间插值（标量） | **Temporal Lerp Float** [→B156](../B_基础版/B156_时间插值标量_TemporalLerp_Float.md) | 跨帧平滑 | 抗抖动 |
| 时间插值（矢量） | **Temporal Lerp Vector** [→B157](../B_基础版/B157_时间插值矢量_TemporalLerp_Vector.md) | 跨帧平滑 | — |

</details>

### 3.7 质量 / 质量-物理 / 邻域 / 状态机

<details>
<summary>展开：质量 / 质量-物理 / 邻域 / 状态机</summary>

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| 按体积算质量 | **Calculate Mass And Rotational Inertia By Volume** [→B135](../B_基础版/B135_按体积算质量与转动惯量_CalculateMassAndRotationalInertiaByVolume.md) | 质量与转动惯量 | 刚体化粒子 |
| 按质量算尺寸 | **Calculate Size And Rotational Inertia By Mass** [→B136](../B_基础版/B136_按质量算尺寸与转动惯量_CalculateSizeAndRotationalInertiaByMass.md) | 反推尺寸 | 质量守恒表现 |
| 质量变化时更新速度 | **Update Velocity On Mass Change** [→B137](../B_基础版/B137_质量变化时更新速度_UpdateVelocityOnMassChange.md) | 质量守恒的动量修正 | 膨胀/收缩 |
| 设置邻域网格分辨率 | **Neighbor Query Set Resolution** [→B103](../B_基础版/B103_设置邻域网格分辨率_NeighborQuery_SetResolution.md) | 初始化邻域查询 | 粒子间交互第一步 |
| 加入邻域查询 | **Add Particle To Neighbor Query** [→B048](../B_基础版/B048_加入邻域查询_AddParticleToNeighborQuery.md) | 把粒子注册进网格 | 同上 |
| 计算邻居 | **Calculate Neighbors** [→B051](../B_基础版/B051_计算邻居_CalculateNeighbors.md) | 求出邻居列表 | 群集、避障 |
| 采样邻居 | **Sample Neighbors** [→B064](../B_基础版/B064_采样邻居_SampleNeighbors.md) | 读取邻居属性 | 同上 |
| 邻居行为 | **Neighbor Behaviours** [→B059](../B_基础版/B059_邻居行为_NeighborBehaviours.md) | 用邻居数据驱动分离/聚合 | 鸟群、鱼群 |
| 邻域可视化 | **Neighbor Query Visualize** [→B060](../B_基础版/B060_邻域可视化_NeighborQuery_Visualize.md) | 调试邻域网格 | 只在调试期开 |
| 基于时间的状态机 | **Time Based State Machine** [→A29](../A_详版/A29_基于时间的状态机_TimeBasedStateMachine.md) | 按时间切状态 | 多段式特效，替手写条件 |
| 混合空间 | **Blend Space** [→B049](../B_基础版/B049_混合空间_BlendSpace.md) | 按参数混合两套粒子属性 | — |

---

</details>

</details>

## 4. Render 组（核心 7 种 + GeometryCache 插件 1 种；不在 Modules 目录）

<details>
<summary>展开：Render 组（核心 7 种 + GeometryCache 插件 1 种；不在 Modules 目录）</summary>

> **Sprite 不是「粒子」。** Sprite 指渲染时朝向镜头的那张 2D 面片；粒子（Particle）是模拟里的数据单位。一个 Emitter 有 N 个粒子，Sprite 渲染器把每个粒子画成一块面片，所以「Sprite 大小」说的是面片多大，不是粒子多大。
> 之所以不译成「精灵」：引擎 zh-Hans 本地化文件里本来就是 `Sprite渲染器`（保留英文），查 `Engine.locres` 可以确认；译成「精灵」反而和面板上的字对不上。

| 中文 | 英文 | 做什么 | 何时用 / 坑 |
|---|---|---|---|
| Sprite 渲染器 | **Sprite Renderer** | 2D 面片，永远朝镜头 | 90% 的粒子。大量重叠 = Overdraw，最贵的一项 |
| 网格渲染器 | **Mesh Renderer** | 真 3D 模型 | 碎片、石块、飞刀。比 Sprite 贵 |
| 飘带渲染器 | **Ribbon Renderer** | 带状拖尾 | 挥砍轨迹、光带。需配 Initialize Ribbon / Ribbon Width |
| 光源渲染器 | **Light Renderer** | 发射真实光源 | 爆炸照亮场景。**极贵**，粒子数必须很少 |
| 贴花渲染器 | **Decal Renderer** | 投到地面/表面 | 灼烧痕、AOE 圈。需地面有可投影材质 |
| 组件渲染器 | **Component Renderer** | 每粒子挂一个真实组件（Static Mesh / Decal / 光源组件） | 量大直接崩，只适合个位数粒子 |
| 体积渲染器 | **Volume Renderer** | 体积雾/云渲染 | 体积烟，需体积材质 |
| 几何体缓存渲染器 | **Geometry Cache Renderer** | 每粒子播一段几何体缓存动画 | 依赖 Geometry Cache，开销大 |

> 选型一句话：能 Sprite 就 Sprite；要体积感上 Mesh；要轨迹上 Ribbon；要点亮场景才上 Light（且只放几颗）；要挂真实物件才用 Component。

---

</details>

## 5. 其余分组速查（5.8 有、旧版清单一整个漏掉的部分）

<details>
<summary>展开：其余分组速查（5.8 有、旧版清单一整个漏掉的部分）</summary>

| 分组 | 模块（中文 ｜ 英文） | 用途 |
|---|---|---|
| 音效 | 播放音频 **Play Audio** [→B021](../B_基础版/B021_播放音频_PlayAudio.md) ｜ 循环音频 **Play Looping Audio** [→B022](../B_基础版/B022_循环音频_PlayLoopingAudio.md) ｜ 常驻音频 **Play Persistent Audio** [→B023](../B_基础版/B023_常驻音频_PlayPersistentAudio.md) ｜ 初始化音频播放器 **Initialize Audio Player** [→B020](../B_基础版/B020_初始化音频播放器_InitializeAudioPlayer.md) ｜ 设置初始音频参数 **Set Initial Audio Parameter** [→B024](../B_基础版/B024_设置初始音频参数_SetInitialAudioParameter.md) ｜ 更新常驻音频 **Update Persistent Audio** [→B025](../B_基础版/B025_更新常驻音频_UpdatePersistentAudio.md) | 粒子带声 |
| 事件 | 生成死亡事件 **Generate Death Event** [→B078](../B_基础版/B078_生成死亡事件_GenerateDeathEvent.md) ｜ 生成碰撞事件 **Generate Collision Event** [→B077](../B_基础版/B077_生成碰撞事件_GenerateCollisionEvent.md) ｜ 生成位置事件 **Generate Location Event** [→B079](../B_基础版/B079_生成位置事件_GenerateLocationEvent.md) ｜ 接收死亡事件 **Receive Death Event** [→B081](../B_基础版/B081_接收死亡事件_ReceiveDeathEvent.md) ｜ 接收碰撞事件 **Receive Collision Event** [→B080](../B_基础版/B080_接收碰撞事件_ReceiveCollisionEvent.md) ｜ 接收位置事件 **Receive Location Event** [→B082](../B_基础版/B082_接收位置事件_ReceiveLocationEvent.md) | Emitter 之间靠事件联动，替代 For-Emitter 开销 |
| 光束 | 生成光束 **Spawn Beam** [→B029](../B_基础版/B029_生成光束_SpawnBeam.md) ｜ 更新光束 **Update Beam** [→B030](../B_基础版/B030_更新光束_UpdateBeam.md) ｜ 光束发射器设置 **Beam Emitter Setup** [→B026](../B_基础版/B026_光束发射器设置_BeamEmitterSetup.md) ｜ 光束宽度 **Beam Width** [→B027](../B_基础版/B027_光束宽度_BeamWidth.md) ｜ 缩放光束宽度 **Scale Beam Width** [→B028](../B_基础版/B028_缩放光束宽度_ScaleBeamWidth.md) | 激光、闪电 |
| 飘带 | 初始化飘带 **Initialize Ribbon** [→B104](../B_基础版/B104_初始化飘带_InitializeRibbon.md) ｜ 飘带宽度 **Ribbon Width** ｜ 缩放飘带宽度 **Scale Ribbon Width** [→B186](../B_基础版/B186_缩放飘带宽度_ScaleRibbonWidth.md) | 带状拖尾 |
| 骨骼网格遍历 | 初始化遍历 **Initialize Traverse Skeletal Mesh** [→B159](../B_基础版/B159_初始化骨骼网格遍历_InitializeTraverseSkeletalMesh.md) ｜ 准备遍历 **Prepare Traverse Skeletal Mesh** [→B161](../B_基础版/B161_准备骨骼网格遍历_PrepareTraverseSkeletalMesh.md) ｜ 遍历骨骼网格 **Traverse Skeletal Mesh** [→B166](../B_基础版/B166_遍历骨骼网格_TraverseSkeletalMesh.md) ｜ 应用遍历更新 **Apply Traverse Skeletal Mesh Update** [→B158](../B_基础版/B158_应用遍历更新_ApplyTraverseSkeletalMeshUpdate.md) | 沿骨骼网格表面流动的粒子（5.3+） |
| 约束 | 摆锤设置 **Pendulum Setup** [→B044](../B_基础版/B044_摆锤设置_PendulumSetup.md) ｜ 摆锤约束 **Pendulum Constraint** [→B043](../B_基础版/B043_摆锤约束_PendulumConstraint.md) ｜ 保持两点距离 **Maintain A Set Distance Between Points** [→B042](../B_基础版/B042_保持两点距离_MaintainA_SetDistanceBetweenPoints.md) ｜ 连杆约束 **Calculate Link Constraint** [→B001](../B_基础版/B001_连杆约束_CalculateLinkConstraint.md) | 绳索、链子 |
| 贴花 | 贴花属性 **Decal Attributes** [→B046](../B_基础版/B046_贴花属性_Decal_Attributes.md) ｜ 初始贴花朝向 **Initial Decal Orientation** [→B047](../B_基础版/B047_初始贴花朝向_InitialDecalOrientation.md) ｜ 更新贴花朝向 **Update Decal Orientation** [→B180](../B_基础版/B180_更新贴花朝向_UpdateDecalOrientation.md) | 贴花型特效 |
| 数组 | 填充浮点/整型/布尔/向量/向量2D/向量4/颜色/位置/四元数数组 **Fill Float / Int / Bool / Vector / Vector2D / Vector4 / Color / Position / Quaternion Array** | 批量写属性 |
| 环境采样 | 采样景观 **Sample Landscape** [→B106](../B_基础版/B106_采样景观_SampleLandscape.md) ｜ 采样运行时虚拟纹理 **Sample Runtime Virtual Texture** [→B188](../B_基础版/B188_采样运行时虚拟纹理_SampleRuntimeVirtualTexture.md) ｜ 采样 Actor **Sample Actor** [→B008](../B_基础版/B008_采样Actor_SampleActor.md) ｜ Actor 位置 **Actor Location** [→B111](../B_基础版/B111_ActorLocation_ActorLocation.md) | 贴地、贴地形 |
| 数据导出 | 导出粒子数据到蓝图 **Export Particle Data To Blueprint** [→B083](../B_基础版/B083_导出粒子数据到蓝图_ExportParticleDataToBlueprint.md) | 只 CPU，逐帧拷数据 |
| 遮罩 | 锥形遮罩 **Cone Mask** [→B153](../B_基础版/B153_锥形遮罩_ConeMask.md) ｜ 区域遮罩 **Region Mask** [→B134](../B_基础版/B134_区域遮罩_RegionMask.md) | 限制造型范围 |
| 数学 | 淡出 **Fade Over Time** [→B144](../B_基础版/B144_随时间淡出_FadeOverTime.md) ｜ 楔形位置 **Wedge Location** [→B132](../B_基础版/B132_楔形位置_WedgeLocation.md) ｜ 矩形布点 **Place Particles On A Rectangle** [→B217](../B_基础版/B217_矩形布点_PlaceParticlesOnA_Rectangle.md) ｜ 追踪移动距离 **Track Distance Traveled** [→B151](../B_基础版/B151_追踪移动距离_TrackDistanceTraveled.md) 等十余个 | 计算辅助 |

> **Cascade 转换组**（`CascadeConversion_*`：光照属性 / 初始网格旋转 / 轨道 / 解算轨道）只用于把旧 Cascade 效果迁过来，做新特效不用碰。

---

</details>

## 6. 常用「效果配方」（模块名已按 5.8 修正）

<details>
<summary>展开：常用「效果配方」（模块名已按 5.8 修正）</summary>

| 要做的效果 | Emitter 组成 | 关键模块（5.8 名） |
|---|---|---|
| **爆炸火球** | 核心球 + 外围烟 + 火星 | Shape Location（Sphere）+ Add Velocity + Scale Color + Scale Sprite Size + Curl Noise Force + Solve Forces And Velocity（烟）+ Collision（火星） |
| **枪口火花** | 短促锥形喷射 + 少量烟 | Spawn Burst Instantaneous + Shape Location（Cone）+ Gravity Force + Drag Force + Solve Forces And Velocity |
| **地面 AOE** | 范围环 + 中心爆发 + 光柱 | Shape Location（Ring）+ Decal Renderer + Scale Color + Add Velocity（径向） |
| **受击爆发** | 命中点短爆 + 闪白 | Spawn Burst Instantaneous 极短 + Scale Color（瞬间白→透明） |
| **三段式技能** | 起手蓄力 → 命中爆发 → 消散余韵 | 三个 Emitter，用 Emitter State 的 Delay 错开，或用 **Time Based State Machine** |
| **拖尾** | 沿路径持续生成 | Spawn Per Unit + Sprite Facing and Alignment + Ribbon 或 Sprite |
| **场景氛围** | 大范围低频粒子 | GPU + Spawn Rate 低 + Curl Noise Force + 长生命 + View Mask |
| **角色身上挂火** | 表面燃焰 | Skeletal Mesh Surface Location + Add Velocity + Curl Noise Force + Solve Forces And Velocity |

---

</details>

## 7. 自检问句（每做完一段问自己）

<details>
<summary>展开：自检问句（每做完一段问自己）</summary>

- [ ] 这段用了几个 Emitter？各自负责什么？（说不出来 = 没想清）
- [ ] 用的是 CPU 还是 GPU？为什么？（对着 `B1_选型笔记.md` 三问回答）
- [ ] **用了 Force 模块，后面跟 Solve Forces And Velocity 了吗？**（5.x 最高频的坑）
- [ ] 消散是渐变还是整段消失？（截 3 帧连续图验证）
- [ ] 有没有该用的模块没用？（对照 §1–§5 扫一遍）
- [ ] 有没有名字对不上、其实已经改名/合并的模块？（典型：Align Sprite to Velocity → Sprite Facing and Alignment；Update Age → Particle State）
- [ ] Curl Noise Force 用了吗？（没有的话，运动多半太机械）
- [ ] 粒子峰值多少？（写进 `B1_参数.txt`）

---

</details>

## 8. 更正记录

<details>
<summary>展开：更正记录</summary>

| 日期 | 改了什么 |
|---|---|
| 2026-12-01 | **v0**：凭训练知识初版，未联网核实 |
| 2026-12-01 | 补 §0.1「15 分钟自核法」 |
| 2026-12-01 | **v1.1**：按本机 UE 5.8.4 引擎资源重建 §1–§5。具体更正：③**Align Sprite to Velocity**、**Sprite Facing** 在 5.x 已合并为 **Sprite Facing and Alignment**，旧名不存在；④**Sprite Rotation** → **Sprite Rotation Rate**；⑤**Update Age** 已并入 **Particle State**；⑥新增 5.x 必需的 **Solve Forces And Velocity**（旧清单完全没提，是最容易踩的坑）；⑦补 **Spawn Per Frame / Spawn By Trigger / Emitter Life Cycle / Emitter Bounds / Apply Initial Forces**；①渲染器由 5 种补到 **7 种**（补 Component、Volume）；②补音效 / 事件 / 光束 / 飘带 / 骨骼网格遍历 / 约束 / 贴花 / 数组 / 环境采样 / 数据导出 / 遮罩 11 个分组；⑧全部模块名改中英对照 |
| 2026-12-01 | **v1.3**：③§0.5 重写为**四阶段全模块清单**——不再只列典型模块，而是把 262 个模块按 `Category` 分组、按 `ModuleUsageBitmask` 分阶段全部列出，每组标索引；④每个阶段补 **Suggested** 栏；⑤新增 **⑦ 渲染阶段**，渲染器由 7 种补到 **8 种**（补几何体缓存渲染器）；⑥§0.6 索引更新为 **01–28 篇**，01 改为 **Initialize Particle**（最常调）；⑦单模块文档全部重写，增加「所有可选项」列 |
| 2026-12-01 | **v1.3.1**：术语修正——「精灵」全部改回 **Sprite**。依据：引擎 `Engine.locres`（zh-Hans）里 Niagara 用的是 `Sprite渲染器`，保留英文；「精灵」只在 UI 那套本地化里出现。§4 增加 Sprite ≠ 粒子的辨析 |
| 2026-12-01 | **v1.4**：单模块文档扩到 **257 篇（覆盖 262 个模块的 98%）**：28 篇手写详版 + 8 篇升级详版（涡旋力 / 点吸引力 / 矢量噪声力 / 风力 / 缩放网格大小 / 网格旋转速率 / 网格看向矢量 / 体积内杀死）+ 221 篇基础版（官方说明原文 + 可用阶段 + 路径 + 自检）。**每篇文末都加简易索引**（上/下一篇 + 回总表），§0.5 每个模块行都标编号，§0.6 改为全量索引表（编号 / 分组 / 阶段 / 详细度） |
| 2026-12-01 | **v1.5**：③§0.5 / §0.6 拆成独立文档 `0A_四阶段全模块清单.md`、`0B_单模块全量索引.md`，00 只留一个四行总览和指路链接；④§1–§5 的每张表里，模块名后面都加了 `[→编号]` 直跳链接（共 183 处），看到 `**System State** [→A28_]` 就能点进详情；⑤全部 257 篇文档页脚统一为「编号 ｜ 主清单 ｜ 0A ｜ 0B ｜ 上一篇 ｜ 下一篇」 |
| 2026-12-01 | **v1.6**：③257 篇文档统一改名 `NN_中文_English.md`（例：`A01_初始化粒子_InitializeParticle.md`），全库链接同步更新、0 死链；④基础版官方说明全部补中文译文（170 条不重复原文 + 26 条详版补译），保留英文原文对照；⑤文件名中的括号去掉，避免 Markdown 链接被截断 |
| 2026-12-01 | **v1.6.1**：修复 47 篇文档的「官方说明」错误占位——此前因英文原文含 `\r\n`，匹配失败被误标为「无官方描述」，且出现两个 `## 2.` 标题。已按原始数据重建全部 229 篇基础文档，中文译文按英文原文重新匹配，全库 0 死链、0 占位残留、0 重复标题 |
| 2026-12-01 | **v1.7**：按实机截图 + 引擎枚举资源重写 `01_初始化粒子`：Color Mode 四种（`Unset` / `Direct Set` / `Random Range` / `Random Hue/Saturation/Value`）及各模式下的字段、`Color Channel Mode` 三种、补上漏掉的 `Position Mode`（Unset / Direct Set / Simulation Position）+ `Position Offset`、`Mass Mode`（Unset / (Mass of 1) / Direct Set / Random）；枚举值取自 `ENiagara_*InitializationMode` 等枚举资源，不再靠推断 |
| 2026-12-01 | **v1.8**：UE 重启后用 MCP（3000 端点 + C++ 反射 `inspect_object`）重查 36 篇详版模块：通过 `NiagaraScript → Source → NodeGraph → NiagaraScriptVariable` 读出真实字段名与显示条件，共 525+ 次反射调用，29 篇字段表已替换为「MCP 实读」；Initialize Particle 保留截图校对正文并追加 MCP 字段附录；4 个模块（Collision / Emitter State / Shape Location / Skeletal Mesh Location）图里没有暴露变量，标注为推断。被限流的 3 篇已重试补抓 |
| 2026-12-01 | **v1.9**：新增 `0C_数据类型与动态输入.md`：按实机截图列出 Float / Vector 2D 的 Suggested 动态输入及选中后出现的参数，给出 Lerp / Random Range / Curve 三种常用玩法；31 篇字段表新增「默认类型」「可选类型」两列，可选类型统一写 `suggest → 0C`；所有文档页脚加 0C 链接 |
| 2026-12-01 | **v2.0**：交叉验证（源码 / 资源 / MCP）后修正：③无状态发射器措辞按 `NiagaraStatelessEmitter.h` 改为「模块不按常规栈显示」；④渲染器改为「核心 7 种 + GeometryCache 插件 1 种」，注明 Material Renderer 未注册；⑤模块路径全库 257 条校验通过；⑥四阶段覆盖逐项核对无漏；⑦新增 `0D_交叉验证报告.md` |
| 2026-12-01 | **v2.1**：详版文档补「用途」层：③每篇加 `## 0. 用途`（它做什么 + 什么时候用）；④各参数段前加 `> **用途**` 说明；⑤01 的 Color / Sprite / Mesh / Position / Mass 模式表新增「选它会怎样 / 什么时候选」列；⑥升级篇补回「常用配法 / 坑」 |
| 2026-12-01 | **v2.2**：修正字段表根本性错误——此前把 `Module.DeltaTime`、`Particles.Age` 等**内部变量**当成面板字段。新增过滤规则（剔除 `Particles.*`/`Engine.*`/`DataInstance.*` 等，保留 `Module.` 带空格的真实字段），31 篇重出表；226 个字段补中文名与作用；类型区分 Enum / Bool / Float / Vector；0D 报告按用户要求移到 `_old_v1/` |
| 2026-12-01 | **v2.3**：过滤规则修正——上一版把 `Module.Gravity` 这类**真实输入**也当内部变量删了（重力只剩 1 项）。新规则只排除 `Particles.*`/`Engine.*`/`DataInstance.*`/`Output.*`/`DeltaTime`/`Write*`，32 篇共 **273 个字段**有中文名 + 作用 + 类型；Particle State 从 13 行垃圾表收敛到 4 项真实字段 |
| 2026-12-01 | **v2.4**：补全中文翻译——字段表中文列此前对未收录字段直接回显英文。新增 60 条字段译名（加速度/吸引强度/俯仰/偏航/滚转/参数写入开关等），现 273 个字段**中文列 0 处英文残留**；同步修正 Bool 判定（`Die When` / `Invert` 等不再误标 Float） |
| 2026-12-01 | **v2.5**：01 的 Sprite / Mesh 两段改为「选项 → 出现哪些字段 → 默认值 → 含义」四列表，默认值由 MCP 解码字节得出（Sprite Size 0、Mesh Uniform Scale 0、Mesh Scale 1,1,1、Mass Min/Max 0.75/1.25、Ribbon Width 5 等）；其余 31 篇字段表新增「可选项」列（Enum 列全部取值 / Bool 列勾选与否 / 数值列指向 0C 动态输入） |
| 2026-12-01 | **v2.6**：全量自查（36 篇详版）：③表头/分隔列数 0 错；④中文列 0 处英文残留；⑤「可选项」列 100% 有值（4 个未知 Mode 标『面板下拉』）；⑥通用兜底（『以面板为准』）修到 0 处；⑦01 的 10 个关键默认值与解码结果 10/10 一致；①02/04/15 三篇手工表标注『未经 MCP 核对』；②修正 4 处指向不存在模式表的引用 |
| 2026-12-01 | **v2.7**：按实机截图 + MCP 读静态开关节点修正 01 的 Sprite 三段：**Sprite Rotation Mode 实际 4 项**（`Unset` / `Random` / `Direct Angle (Degrees)` / `Direct Normalized Angle (0-1)`，此前只写了 2 项且选项名错）；**Sprite UV Mode 实际 5 项**（`Unset` / `Random X` / `Random Y` / `Random X / Y` / `Custom`，来自 `ENiagara_UVFlippingMode`）；附录「模式 / 开关」表的可选项列全部换成真实枚举文字（含随机模式的 `Simulation Defaults` / `Determinisitic` / `Non-Deterministic`），不再写「见上方模式表」 |
| 2026-12-01 | **v2.8**：01 按面板真实分组重排——`ParameterHierarchyRoot` 实读四个分组 **Point / Sprite / Mesh / Ribbon**：③Mass 归入 Point Attributes（不是独立组，用户截图从 Mesh 开始所以看不到）；④Mesh 组补 `Mesh Renderer Array Visibility Mode`（3 项，Direct Set→Mesh Index、Random→Random Seed）；⑤Ribbon 改成「3 个下拉、默认全 Unset、选 Direct Set 才出现 Width 5 / Facing Vector (0,0,1) / Twist 0」；⑥高级段删掉错放的 `Random Seed`、`Interpolated Spawning`，只留 `Write Material Random`（默认勾选）与 `Material Random` |
| 2026-12-01 | **v2.9**：01 完全按用户实机面板顺序重排——顶部 tab（Ribbon/Mesh/Sprite/Point/所有）说明 + 四组顺序 Point→Sprite→Mesh→Ribbon；正文 1–8 段与面板一一对应：1 Lifetime（含 Lifetime Randomness Mode）/ 2 Color（含 4 个 Adjust 勾选框、Color Randomness Mode）/ 3 Position（Position Offset 单独一行带勾选）/ 4 Mass / 5 Material Random（在 Point 组末尾，带勾选框，不是「高级」）/ 6 Sprite / 7 Mesh / 8 Ribbon；末尾补回配法、坑、自检 |
| 2026-12-01 | **v2.10**：01 按四个可折叠大类重排章节层级——`一、Point Attributes`（含 1 Lifetime / 2 Color / 3 Position / 4 Mass / 5 Material Random）、`二、Sprite Attributes`、`三、Mesh Attributes`、`四、Ribbon Attributes`，与面板四个 `▶` 折叠头一一对应；调参参考独立为第五章 |
| 2026-12-01 | **v2.11**：01 的 Ribbon Attributes 重写为「飘带是什么 + 三项各改了会怎样 + 调了没反应的 4 步排查 + 30 秒最小试验」。源码核对：`NiagaraConstants.cpp`（Width 单位 Unreal units、Twist 单位度、Facing 取决于渲染器 Facing Mode）、`NiagaraRendererRibbons.cpp:2218`（仅 Custom / CustomSideVector 才读 Facing Vector，后者不支持 Twist）；补上 `Particles.RibbonLinkOrder` 连接顺序说明 |
| 2026-12-01 | **v2.12**：02 Emitter State 按用户实机截图 + MCP 实读重写——两个折叠大类 Life Cycle / Scalability；24 个静态开关、59 个变量中筛出面板项，默认值由 `VarData` 解码（Loop Duration 1.0、Inactive Response = Complete、Loop Behavior = Infinite、MaxDistance 5000、Visibility Cull Delay 1.0 等）；枚举选项取自 `ENiagara_EmitterStateOptions` / `ENiagaraInactiveMode` / `ENiagaraEmitterScalabilityMode_Limited` / `ENiagaraEmitterLifeCycleMode` / `ENiagara_InfiniteLoopDuration` |
| 2026-12-01 | **v2.13**：02 展开 `Scalability Mode` 细节——System（跟随 System/Effect Type 的 scalability，一处控制全部 Emitter）vs Self（本 Emitter 自己算，才启用下面的距离/视锥裁剪）；补 Min/Max Distance 的 inline 勾选二级开关、Scale Spawn Count、Cull Delay 1.0；三个 Response 下拉的 5 个选项取自源码 `ENiagaraExecutionStateManagement`（`NiagaraTypes.h:598`），默认值由 VarData 索引解出（Min=Awaken、Max/Visibility=Sleep and Let Particles Finish） |
| 2026-12-01 | **v2.14**：03 Particle State 按用户实机截图 + MCP 实读重写——面板 5 行（3 个勾选框 + Lifetime / DeltaTime 两个数据接线）与优先级关系（Kill 开着时 Loop 不生效）；勾选框默认值来自静态开关 `StaticSwitchDefaultValue=1` 与 VarData 字节；修正旧文档把 `Loop Particles Lifetime` 误标为 Int / 把 `Engine.DeltaTime` 当内部变量剔除的错误 |
| 2026-12-02 | **v2.15**：04 Shape Location 按用户实机截图 + MCP 实读重写——三段折叠 Shape / Distribution / Transform（顶部 4 个 tab 只过滤）；155 个变量中筛出面板项，补 Box/Plane/Sphere/Cylinder/Cone/Torus/Ring 各形状专属参数与默认值（Box Size 100³、Midpoint 0.5³、Non Uniform Scale 1³、Plane 100²、Cone Length 50 等）；枚举取自 `ENiagara_LocationShapes` / `ENiagara_BoxPlaneMode` / `ENiagara_TransformOrder` / `ENiagara_ScaleMode` / `ENiagara_RotationMode` / `ENiagara_OffsetMode` / `ENiagara_TransformType` |
| 2026-12-02 | **v2.16**：05 Spawn Burst 按同一套规律重写——确认该模块无 `ParameterHierarchyRoot.Sections`，所以面板无 tab；6 个面板项（Spawn Time 0 / Spawn Count 0 / Use Spawn Probability inline 勾选 + Probability 1.0 / Spawn Group 0 高级 / Age 绑 Emitter.LoopedAge 高级）；补「Count 默认 0 = 不喷」等坑 |
| 2026-12-02 | **v2.17**：05 补 `Loop Count Limit`（inline 勾选 + 默认 1，前 N 圈才喷），并按截图调整顺序；06–10 按同一规律重写——06 AddVelocity（5.8 已并入 Linear / From Point / In Cone 三模式，默认 Velocity (0,0,50)、Speed 25、Cone Angle 45）、07 AddVelocityInCone（旧版 7 字段，Strength 默认 0）、08 OffsetPosition（Offset/Jitter 两套，Jitter Amount 5、Gizmo 20）、09 Gravity（(0,0,-980)、Coordinate Space 默认 World）、10 Drag（仅 Drag 0.25）；**发现脚本源要取最高 index**（SpawnBurst 的 Source_1 才有 Loop Count Limit） |
| 2026-12-02 | **v2.18**：11–20 按统一规律重写。MCP 取最高 index 脚本源：11 CurlNoiseForce（Source_3，Strength 10 / Frequency 50）、12 Acceleration（(0,0,0)）、13 ApplyInitialForces（-1 继承）、14 SolveForces（Limit Acceleration / Clamp Velocity 1000 / Rotational Solver 三个勾选）、15 Collision（4 个 tab：Collision / Response / Rest / Trace Properties，Restitution 0.6 / Friction 0.25）、16 ScaleColor（3 种 Scale Mode）、17 InitialMeshOrientation V3、18 UpdateMeshOrientation V3（50+ 变量）、19 DynamicMaterialParameters（4 个参数槽 + 类型展开）、20 SpawnRate（Rate 1 + Probability） |
| 2026-12-02 | **v2.19**：21–28 按统一规律重写——21 SpawnPerUnit（1/厘米，Max Threshold 5000、Tolerance 0.1）、22 SpawnByTrigger（Count 1 / Trigger 0 / Interval 1 / Count 上限 5，两个 inline 勾选）、23 CameraOffset（单字段 0）、24 SkeletalMeshLocation（Source_3，40+ 变量，3 个空名 Section；Bone/Socket/Vertex/Triangle 四种采样）、25 ScaleSpriteSize（4 模式，默认 Uniform Curve，来源 `ENiagara_ScaleSpriteSize`）、26 SpriteFacingAndAlignment（仅 2 字段，两个 inline 开关默认勾选）、27 SubUVAnimation（2 个 tab：Setup / Animation，FPS 64、End Frame 63）、28 KillParticles（单字段 0） |
| 2026-12-02 | **v2.20**：04 Shape Location 按 5 张实机截图修正各形状专属字段——Torus 用 `Large Radius` 100 / `Handle Radius` 25（不是 Ring Radius / Tube 10）、Ring / Disc Mode 分段 Circle/Hexagon、Cone 字段为 `Cone Inner Angle` / `Cone Angle Type` / `Flatten Endcaps` / Cone Mode Spherical Cone、Cylinder Height/Radius 100 + Midpoint 0.5、Sphere Radius 100；替换此前按变量名推断的描述 |
| 2026-12-03 | **v2.21**：04 按实机截图多轮校正排版——Shape 段改为「2 个常驻字段 + 分层序号 1.1～1.6」；TorusKnot 补 Knot Ring/Helix Loops + 管半径；补环面纽结 p/q 公式出处（引擎函数资产 `ParametricTorusKnot.uasset` 的 Custom HLSL）；Cone 补 Spherical Wedge 模式（Wedge 水平/垂直角 45）；全库清除「你截图/当前值」表述，只留默认值 + 改了会怎样 |
| 2026-12-03 | **v2.22**：新增 `0E_字段显隐规律_勾选与出现.md`——从 36 模块 / 544 变量 / 63 静态开关的元数据实读总结出四种显隐机制（静态开关换整组 / VisibleCondition 按值显隐 / EditCondition 灰掉 / 行首勾选框 + 高级项），附全库样例与排查口诀；00、0C 导航加 0E 链接 |
| 2026-12-04 | **v2.23**：③07 AddVelocityInCone 降级为基础版——它是旧版独立模块（5.8 已并入 06 的 In Cone 模式），当初按编号 A01–28 机械切详版时误收，现按重要程度修正；0A/0B 索引同步标「基础版」。④08 OffsetPosition 面板结构修正——MCP 实读 `ParameterHierarchyRoot.Children` 发现 4 个 `NiagaraHierarchyScriptCategory`（General / Jitter / Direct / Debug Draw），此前误写「无折叠分组」；补正文与附录缺失的 `Position to Offset` 字段 |
| 2026-12-04 | **v2.24**：编号体系重排——详版改 `D01`–`D27`（原 01–28 去掉降级的 07），基础版改 `B001`–`B230`（原 029–257 + 07 按语义插在 Add Velocity From Point 之后 = B224）；257 个文件改名，全库链接、页脚编号、H1 标题、0A/0B 索引同步。总表（00/0A/0B/0C/0E）不加前缀。校验：死链 0、表格列数 0 错、折叠平衡 0 错。另：0A 的 ③ 发射器生成 Suggested 由推断值改为截图实测（新建暂存区模块 · 直接设置新参数 · Spawn Per Unit · Spawn Rate） |
| 2026-12-04 | **v2.25**：③详版前缀 D→A（A01–A31，Windows 排序在 B 前）；④升 4 个常用模块为详版：System State(A28) / Time Based State Machine(A29) / View Mask(A30) / Skeletal Mesh Surface Location(A31)，字段来自 MCP 实读，0A/0B/00 索引同步标详版；⑤0A 新增「① 系统生成 System Spawn」(31 模块) 与「② 系统更新 System Update」(35 模块) 两块，按 ModuleUsageBitmask bit11/bit12 实读归类；⑥Suggested 栏：③–⑥ 块已有截图实测值，①② 两块注明截图未取到 |
| 2026-12-07 | **v2.26**：结构与引用审计，正文技术内容未动。①28 处 `[→Dxx]` 锚文本改为 `[→Axx]`，D 前缀全库清零；②0B 文末新增「缺号说明」，登记 6 个缺号 B071/B087/B109/B123/B220/B227（均标 [待核]，附推断：v2.24 重排生成 230 个 B 号位、现存 224 篇，差额为去重删除）；③0B 删掉开头重复的第二段声明，「257 篇 / 98%」改为实测 **255 篇**（A31 + B224，覆盖 254 条资源路径，约 97%，统计日期 2026-12-07），「V1/V2 合并到同一篇」改为「多版本各占一篇，以路径含 `/V2/` 区分」；④7 对多版本文件的 V2 篇加「(V2)」后缀并在 H1、0B 行、相邻 footer 同步（B094/B096/B117/B121/B127/B142/B177）；⑤`A24`/`A25` 文件名空格改下划线，全库引用同步；⑥新增 `_tools/validate.py`（内链完整 / 编号缺号已声明 / footer-index 锚点 / 文件名无空格），实测四项 ALL PASS |
| 2026-12-07 | **v2.27**：可读性重构（结构改动，技术内容未动）。①删重复篇 B163（与 B073 同资源），其官方全文中译并入 B073，号位登记进 0B 缺号说明；②新增 `0F_模板规范.md`，定义 8 段统一骨架，254 篇 A/B 全部按规范重排：章节改阿拉伯数字层级（1 用途 / 2 官方说明 / 3 字段 / 4 调参 / 5 附录）、【文档结构】示意图同步重生成；③折叠降噪：≤5 行正文小节全部展开，仅面板结构树 / 字段表 / 元数据保留折叠；④术语统一：「本篇为自动生成条目」改「本篇为基础版（自动生成）」，全库分类称谓只用详版 / 基础版；⑤阶段名首现补圈号与中英对照（如 ⑤ 粒子生成（Particle Spawn））；⑥引言块统一为「路径 · 可用阶段 · Add 分组」+「一句话」；⑦新增 README.md 作为唯一入口（导航、可信度分级指向、A/B 区别、_old_v1 归档声明）；⑧批量迁移由一次性脚本 `_tools/restructure.py` 执行，改前全库备份在 `cache/niagara_backup_20261207_1430（未入库）`，脚本用完已删（可据备份 + 0F 规范重建）。校验 ALL PASS：254 篇、内链 0 失效 |
| | 待办：引擎编辑器开着时，逐条比对 Add 菜单显示名与弃用标记（本轮读不到 `bDeprecated`，仅标了同组多版本）；单模块文档里标 △ 的字段名为按界面分组推断，待开编辑器逐条核 |

</details>
