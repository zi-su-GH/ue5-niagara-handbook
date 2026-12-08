# A30 · 视野遮罩 View Mask

> 路径 `/Niagara/Modules/Update/Camera/ViewMask` · 可用阶段 **③ 发射器生成（Emitter Spawn） · ① 系统生成 · ② 系统更新 · ④ 发射器更新 · ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 通用
> 一句话：按粒子到视口边缘的距离分配 0-1 遮罩值、并用布尔量标记粒子在视野内还是视野外，常用于只保留视野内粒子来做场景氛围。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：按粒子到活动视口边缘的距离，给每个粒子分配一个 0-1 的遮罩 / 区域值，同时打上一个布尔标记表示它在视野内还是视野外。拿到这个遮罩值后，就可以在后续模块里据此裁掉视野外的粒子、或让边缘粒子做渐隐过渡。

> **什么时候用**：做场景氛围（雾、雪、萤火、飘浮尘埃这类铺满场景的粒子）时，只保留相机看得到的粒子，省掉视野外的渲染与模拟开销；也常配合边缘遮罩做「靠近画面边缘渐隐」的软过渡。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：按粒子到视口边缘的距离分配 0-1 遮罩值，并标记粒子在视野内还是视野外。

> **英文原文**：Assign a 0-1 mask/region value to particles based on their distance to the edge of the active viewport.

In addition, tag particles with a bool signifying if they are inside or outside the view.

此外，还会用一个布尔值标记粒子是在视野内还是视野外。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Mask（遮罩）

<details>
<summary>展开：Mask（遮罩）</summary>

> 本组决定「视野外区域尺寸」怎么算。默认值见表格。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| Outside View Size Mode | 视野外尺寸模式 | 选择视野外遮罩尺寸的计算方式 | **User Defined** | `From View` / `User Defined` | — | `From View` = 按视锥算；`User Defined` = 用自己填的尺寸 |
| Module.Scale | 缩放 | 参与遮罩判定的网格三轴缩放 | (0, 0, 0) | — | 高级 | 调大→按更大的网格算视野外区域 |
| Module.Mesh Renderer Info | 网格渲染器信息 | 从网格渲染器动态读取网格缩放信息 | — | — | 高级 | 接入渲染器的实际缩放，使判定与渲染结果一致 |
| Module.Mesh Scale Multiplier | 网格缩放倍数 | 在网格渲染器缩放基础上再乘的倍数 | 1 | — | — | 调大→视野外判定区域按更大的网格算 |

</details>

### 3.2 Camera Setup（相机设置）

<details>
<summary>展开：Camera Setup（相机设置）</summary>

> 本组给出重建视锥所需的相机参数；要和实际渲染相机一致，否则遮罩会算错。默认值见表格。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| Module.FOV Angle | 视场角 | 相机 FOV（度），用于重建视锥 | 90 | — | — | 调大→视野更宽，更多粒子被判为视野内 |
| Module.Near Plane | 近平面 | 相机近裁剪面距离 | 0 | — | — | 调整视锥近端的起点 |
| Aspect Ratio Axis Contstraint | 宽高比轴约束 | 宽高比按哪个轴约束 | **Maintain X-Axis FOV** | `Maintain X-Axis FOV` / `Maintain Y-Axis FOV` | — | `Maintain X-Axis FOV` = 锁水平视角；`Maintain Y-Axis FOV` = 锁垂直视角 |
| Module.Aspect Ratio | 宽高比 | 视口宽高比 | 1.7777 | — | — | 设成目标分辨率比例，避免视锥比例失真（1.7777 ≈ 16:9） |
| Module.Near / Far Distance | 近远距离 | 参与遮罩判定的粒子距离区间 | (0, ~1e18) | — | — | 收窄区间→只让某段距离内的粒子参与判定 |

</details>

### 3.3 Particle Setup（粒子设置）

<details>
<summary>展开：Particle Setup（粒子设置）</summary>

> 本组是粒子自身的尺寸 / 位置与边缘过渡参数。默认值见表格。

| 字段 | 中文 | 意思 | 默认 | 可选项 | 显隐机制 | 改了会怎样 |
|---|---|---|---|---|---|---|
| Module.Border Percent Min | 边界百分比下限 | 粒子中心距视口边缘多近（按视口百分比）开始进入边缘过渡 | 1 | — | — | 调大→更早进入边缘过渡区 |
| Module.Border Percent Max | 边界百分比上限 | 粒子被完全判为视野外的百分比终点 | 2 | — | — | 调大→过渡带更宽、淡出更缓 |
| Module.Diameter | 直径 | 粒子直径，用于边缘判定补偿 | 0 | — | — | 调大→按更大的体积判定边缘 |
| Module.SpriteSize | 精灵尺寸 | Sprite 宽高，边缘百分比计算的基准 | (50, 50) | — | 高级 | 设成实际 sprite 尺寸，边缘判定才准 |
| Module.Sprite Size Multiplier | 精灵尺寸倍数 | sprite 尺寸的额外倍数 | 1 | — | — | 微调边缘补偿量 |
| Module.Position | 位置 | 参与判定的粒子本地位置偏移 | (0, 0, 0) | — | 高级 | 调整判定所用的位置基准 |

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 只留视野内粒子 | 按实际相机填 FOV Angle / Aspect Ratio，再用 Border Percent Min / Max 收一下边缘 |
| 边缘软过渡 | 拉开 Border Percent Min 与 Max 的差值，过渡带更宽 |
| 用 Mesh 而非 Sprite 做遮罩 | 接好 Mesh Renderer Info，再配 Mesh Scale Multiplier |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **相机参数要和渲染一致**：FOV Angle / Aspect Ratio 与实际相机或分辨率对不上，视锥就算错，遮罩跟着错。
- **Border Percent 是百分比**：Min / Max 按视口百分比算，别当成像素或世界单位。
- **Near / Far Distance 远端默认是 ~1e18**（近似无穷）：只想处理近处粒子时，要手动把远端收窄。
- **「高级」项默认折叠**：Scale / Mesh Renderer Info / SpriteSize / Position 属于高级项，展开后才见。
- **Mesh Renderer Info 是动态输入**：要接好网格渲染器来源，否则网格相关判定可能取不到值。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 相机 FOV / 宽高比和实际渲染一致吗？
2. 用的是 Sprite 还是 Mesh，对应的尺寸字段设对了吗？
3. 边缘过渡带（Border Percent Min / Max）调到视觉舒服的宽窄了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

面板有 3 个可折叠分组，本文档章节顺序与面板一致：

- **Mask（遮罩）** —— 视野外尺寸模式与网格尺寸相关项
- **Camera Setup（相机设置）** —— 重建视锥所需的相机参数
- **Particle Setup（粒子设置）** —— 粒子尺寸、位置与边缘过渡参数

默认值来自 MCP 解码的模块变量；静态开关的 0 号值 = 枚举第一项。

```

【文档结构】
A30 · 视野遮罩 View Mask
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  ├─ 3.1 Mask（遮罩）
   │  ├─ 3.2 Camera Setup（相机设置）
   │  └─ 3.3 Particle Setup（粒子设置）
   ├─ 4. 调参参考
   │  ├─ 4.1 坑
   │  └─ 4.2 自检 3 问
   └─ 5. 附录 · 面板字段
      ├─ 5.1 面板结构
      └─ 5.2 面板字段表
```

</details>

### 5.2 面板字段表

<details>
<summary>展开：面板字段表</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 默认值 | 显隐机制 |
|---|---|---|---|---|---|
| Outside View Size Mode | 视野外尺寸模式 | Enum | `From View` / `User Defined` | User Defined | — |
| Module.Scale | 缩放 | Vector3 | — | (0, 0, 0) | 高级 |
| Module.Mesh Renderer Info | 网格渲染器信息 | 动态输入 | — | — | 高级 |
| Module.Mesh Scale Multiplier | 网格缩放倍数 | Float | — | 1 | — |
| Module.FOV Angle | 视场角 | Float | — | 90 | — |
| Module.Near Plane | 近平面 | Float | — | 0 | — |
| Aspect Ratio Axis Contstraint | 宽高比轴约束 | Enum | `Maintain X-Axis FOV` / `Maintain Y-Axis FOV` | Maintain X-Axis FOV | — |
| Module.Aspect Ratio | 宽高比 | Float | — | 1.7777 | — |
| Module.Near / Far Distance | 近远距离 | Vector2 | — | (0, ~1e18) | — |
| Module.Border Percent Min | 边界百分比下限 | Float | — | 1 | — |
| Module.Border Percent Max | 边界百分比上限 | Float | — | 2 | — |
| Module.Diameter | 直径 | Float | — | 0 | — |
| Module.SpriteSize | 精灵尺寸 | Vector2 | — | (50, 50) | 高级 |
| Module.Sprite Size Multiplier | 精灵尺寸倍数 | Float | — | 1 | — |
| Module.Position | 位置 | Vector3 | — | (0, 0, 0) | 高级 |

</details>

</details>

<!-- footer-index -->

---

> **编号 A30** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A29 TimeBasedStateMachine](A29_基于时间的状态机_TimeBasedStateMachine.md) ｜ 下一篇 [A31 SkeletalMeshSurfaceLocation](A31_骨骼网格表面位置_SkeletalMeshSurfaceLocation.md)
