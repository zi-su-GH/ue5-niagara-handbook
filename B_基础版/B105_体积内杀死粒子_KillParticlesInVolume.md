# B105 · 体积内杀死粒子 Kill Particles In Volume

> 路径 `/Niagara/Modules/Update/Lifetime/KillParticlesInVolume` · 可用阶段 **⑤ 粒子生成（Particle Spawn） · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)** · Add 分组 销毁
> 一句话：粒子位于解析形状（盒/平面/板/球）内时杀死，可反转判定。在 Update 段使用时应开启插值生成，否则新粒子会闪现一帧
> 数据源：路径 / 分组 / 可用阶段 / 官方英文原文 = 引擎资源直读（高）；中文译名与分组中文名 = 人工翻译（中高）。 坑与配法 = 手写经验（中低）。
> **本篇为基础版**（自动生成）：官方说明原样收录，详细字段以编辑器面板为准。

---

## 1. 用途

<details open>
<summary>展开：用途</summary>

> **它做什么**：粒子进入（或离开）一个盒/球/平面范围就被删掉，替代自己写条件表达式。做「出房间即清场」时开 Invert。

> **什么时候用**：属于「Kill」组，可用阶段 ⑤ 粒子生成 · ⑥ 粒子更新 · ⑥ 粒子更新(事件) · ⑥ 粒子更新(模拟阶段)。遇到与「Kill」相关的问题优先考虑它；如果同类效果已经由别的模块实现，不要重复叠加。具体参数见下方字段表，坑与配法在文末。

</details>

## 2. 官方说明（引擎原文 + 中译）

<details open>
<summary>展开：官方说明（引擎原文 + 中译）</summary>

> **中文译文**：粒子位于解析形状（盒/平面/板/球）内时杀死，可反转判定。在 Update 段使用时应开启插值生成，否则新粒子会闪现一帧。

> **英文原文**：Kill Particles if they are inside of a  series of analytical shapes. Can compare against a box, plane, slab (two planes facing inward), or sphere. The result can also be inverted.

Should be used with Interpolated Spawn turned on when used in an update script, otherwise any newly spawned particles will appear for one frame, then die.

在更新脚本中使用时，应开启 Interpolated Spawn（插值生成），否则新生成的粒子会先出现一帧然后死亡。

</details>

## 3. 字段逐个说

<details>
<summary>展开：字段逐个说</summary>

> 自动生成条目，调参待补。字段以编辑器面板为准。

</details>

## 4. 调参参考

<details>
<summary>展开：调参参考</summary>

### 4.1 常用配法

<details>
<summary>展开：常用配法</summary>

> 出房间即清场：开 Invert，体积包住要保留的区域。

</details>

### 4.2 坑

<details>
<summary>展开：坑</summary>

- Invert 理解反了：开 = 体积内保留。
- 体积在局部空间时会跟着发射器跑。
- 先删再碰撞，顺序影响表现。

</details>

### 4.3 自检 3 问

<details>
<summary>展开：自检 3 问</summary>

1. 这个模块解决的是我当前的问题，还是「看起来该用」？
2. 它放对阶段了吗？（放错阶段引擎会拒绝，见 0A 全阶段总览）
3. 加完前后截帧对比，效果真的变了吗？

</details>

</details>

## 5. 附录 · 面板字段

<details>
<summary>展开：附录 · 面板字段</summary>

### 5.1 补充说明

<details>
<summary>展开：补充说明</summary>

> 面板可调项 **14** 个（已剔除内部变量）。

</details>

### 5.2 模式 / 开关

<details>
<summary>展开：模式 / 开关</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Kill Shape | 杀死形状 | Bool | 勾选 / 不勾选 | 用盒 / 球 / 平面等哪种范围判定 |

</details>

### 5.3 具体字段

<details>
<summary>展开：具体字段</summary>

| 字段 ｜ 英文 | 中文 | 类型 | 可选项 | 作用 |
|---|---|---|---|---|
| Module.Volume Origin | 体积中心 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 杀死体积的中心点 |
| Module.Sphere Radius | 球半径 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 球形范围半径 |
| Module.Invert Volume | 反转体积判定 | Bool | 勾选 / 不勾选 | 开启 = 在体积内保留、外面删除 |
| Module.Box Size | 盒子尺寸 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 杀死体积的盒形范围大小 |
| Module.Origin Offset | 原点偏移 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 体积/力场中心相对发射器的偏移 |
| Module.Plane Normal | 平面法线 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 杀死平面的朝向 |
| Module.Slab Axis | 板轴 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 两平面夹层的中轴 |
| Module.Slab Width | 板宽 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 两个平面的间距 |
| Module.Cone Axis | 锥轴 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 锥的朝向 |
| Module.Cone Angle | 锥角 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 粒子相对锥轴的最大偏角，越大越散 |
| Module.Cone Length | 锥长 | Float | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 沿轴方向的作用长度 |
| Module.Kill Volume Enabled | 启用杀死体积 | Bool | 勾选 / 不勾选 | 总开关 |
| Module.Position | 位置 | Vector 3f | 常数，或动态输入 → [0C](../00_总纲/0C_数据类型与动态输入.md) | 粒子坐标 |

</details>

</details>

<!-- footer-index -->

---

> **编号 B105** ｜ [主清单](../00_总纲/00_Niagara_模块清单.md) ｜ [0A 阶段总览](../00_总纲/0A_四阶段全模块清单.md) ｜ [0B 全量索引](../00_总纲/0B_单模块全量索引.md) ｜ [0C 数据类型](../00_总纲/0C_数据类型与动态输入.md) ｜ 上一篇 [B104 InitializeRibbon](B104_初始化飘带_InitializeRibbon.md) ｜ 下一篇 [B106 SampleLandscape](B106_采样景观_SampleLandscape.md)
