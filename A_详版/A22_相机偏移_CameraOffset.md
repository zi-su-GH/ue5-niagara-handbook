# A22 · 相机偏移 Camera Offset

> 路径 `/Niagara/Modules/Update/Camera/CameraOffset` · 可用阶段 **⑤ 粒子生成（Particle Spawn）** / **⑥ 粒子更新** · Add 分组 相机
> 一句话：把粒子位置往镜头方向推一点，解决「面片感太强」和「贴地穿模」。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：沿粒子到相机的方向把位置挪一段距离。正数 = 往相机靠近，负数 = 推远。

> **什么时候用**：Sprite 面片贴地时一半埋进地面；粒子被模型挡住；想让特效「浮在镜头前」。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：沿相机方向偏移粒子位置。
> **英文原文**：Offsets particle position along the camera direction.

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

### 3.1 Camera Offset Amount（偏移距离）

<details>
<summary>展开：Camera Offset Amount（偏移距离）</summary>

| 项 | 值 |
|---|---|
| 默认 | **0** |

改了会怎样：

- **+5 ~ +20**：往相机推，面片浮在物体前面，解决穿模。
- **-5 ~ -20**：推远，让特效稍微退到物体后面。
- **0**：不偏移（默认值）。

它是按**粒子到相机的方向**算的，所以每个粒子偏移方向略有不同——这正是它比固定 `Position Offset` 好用的地方。

</details>

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

| 想要 | 配法 |
|---|---|
| 贴地火星不埋地 | +5 ~ +10 |
| 屏幕空间光斑 | +20 ~ +50 |
| 特效退到角色后面 | -10 |
| 不用偏移 | 0（默认） |

### 4.1 坑

<details>
<summary>展开：坑</summary>

- **默认 0**：不填等于没加。
- **它是每帧执行的**：放 Update 段时相机移动会让粒子跟着飘；只想出生时偏移就放 Spawn 段。
- **正值是往相机靠近**：调过头会挡住角色。

</details>

### 4.2 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 偏移方向对吗？正值靠近镜头。
2. 放在 Spawn 还是 Update？Update 会跟随相机。
3. 量级对吗？（cm）

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 面板结构

<details>
<summary>展开：面板结构</summary>

```
Camera Offset           （无 tab、无折叠分组，只有一行）
└─ Camera Offset Amount  0

【文档结构】
A22 · 相机偏移 Camera Offset
   ├─ 1. 用途
   ├─ 2. 官方说明（引擎原文 + 中译）
   ├─ 3. 字段逐个说
   │  └─ 3.1 Camera Offset Amount（偏移距离）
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
|---|---|---|---|---|---|---|
| Module.Camera Offset Amount | 相机偏移距离 | Float | 常数 / 动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 0 | — |

</details>

</details>

<!-- footer-index -->

---

> **编号 A22** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [A21 SpawnByTrigger](A21_按触发生成_SpawnByTrigger.md) ｜ 下一篇 [A23 SkeletalMeshLocation](A23_骨骼网格位置_SkeletalMeshLocation.md)
