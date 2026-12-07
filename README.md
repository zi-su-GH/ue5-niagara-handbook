# UE5 Niagara 模块手册

UE 5.8.4 Niagara **每个模块**一篇文档：它们是什么、放在哪个阶段、每个字段怎么调、坑在哪。254 篇，按引擎资源路径逐个实读生成，不是从教程抄的。

拿来「查」和「自检」，不是入门教程。想知道 Niagara 怎么用，先去看官方示例；想知道 `Shape Location` 的 `Cone Inner Angle` 到底是内角还是外角，翻这里。

## 从哪开始

| 你要做的事 | 打开 |
|---|---|
| 按编号找某一篇 | [0B_单模块全量索引.md](0B_单模块全量索引.md)（A01–A31 + B001–B230 全表） |
| 看某阶段能放哪些模块 | [0A_四阶段全模块清单.md](0A_四阶段全模块清单.md) |
| 判断这库靠不靠谱 | [00_Niagara_模块清单.md](00_Niagara_模块清单.md) 顶部「来源声明」 |
| 查数据类型 / 动态输入 | [0C_数据类型与动态输入.md](0C_数据类型与动态输入.md) |
| 字段为什么灰着不出现 | [0E_字段显隐规律_勾选与出现.md](0E_字段显隐规律_勾选与出现.md) |
| 想按这套格式写自己的 | [0F_模板规范.md](0F_模板规范.md) |

## 两种详细度

- **详版（A 系列，31 篇）**：手写。面板字段逐个说、所有可选项、常用配法、坑、自检 3 问。字段名和默认值经 MCP（C++ 反射 `inspect_object`）实读，部分对照实机截图。
- **基础版（B 系列，223 篇）**：自动生成。官方说明中英原文 + 可用阶段 + Add 分组 + 资源路径 + 自检问句。字段表以编辑器面板为准；没手写调参的地方统一标「自动生成条目，调参待补」，这是说清楚「这格是空的」，不是遗漏。
- 有 8 篇 B 补了手写配法与坑（B095 / B100 / B101 / B102 / B105 / B174 / B176 / B195），接近详版。
- 同一模块的多个版本**各占一篇**，以资源路径是否含 `/V2/` 区分，V2 篇文件名和标题带 `(V2)`。

## 数据从哪来

枚举引擎目录 `$UE5_ROOT/Engine/Plugins/FX/Niagara/Content/Modules/` 下全部 283 个资源：262 个 `NiagaraScript` 模块 + 20 个重定向别名 + 1 个枚举。每个模块读两样东西：

- `Category` 资产标签 → Add 菜单分组
- `ModuleUsageBitmask` 位掩码 → 能放进哪些执行阶段（引擎判定，不是推断）

262 个模块里有 254 条路径已建篇（约 97%）。剩下 8 条全是同模块的旧版本路径或别名，处置写在 `_tools/index_report.md`。

**别全信。** 分级表在 00 顶部：模块名/路径/分组/阶段是高可信（实读），中文译名和中译是中高（人工翻译），坑与配法是中低（经验判断，不是官方数据）。字段名前缀 `△` 表示按界面分组推断、没核对过。

## 机器可读

- `modules_index.json` / `modules_index.csv` — 254 篇的结构化索引：编号、中文名、英文名、资源路径、可用阶段（圈号 + 中文名）、分组、详细度、文件名。CSV 带 BOM，Excel 双击能开。
- `_tools/index_report.md` — 索引与 0B 索引的双向核对结果、未覆盖模块清单、差异处置。
- `CHANGELOG.md` — 架构级变更记录。

## 自己跑

需要 Python 3.8+，无第三方依赖。

```bash
export UE5_ROOT="/path/to/UE_5.8"   # 只想跑索引校验可以不设

python _tools/validate.py           # 内链 / 编号缺口 / footer 锚点 / 文件名空格
python _tools/build_index.py        # 重建 modules_index.json + .csv
python _tools/refold.py             # 按标题层级重排折叠块（幂等）
```

`UE5_ROOT` 不设时，覆盖率对照自动跳过，索引照常生成——别人的机器上也能跑。

## 许可

文档内容（所有 `.md`）© 2026 zi-su-GH，采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans)：可转载、翻译、改编、商用，注明来源即可。完整法律文本见 [LICENSE](LICENSE)。

`_tools/` 下的脚本采用 MIT，见 [LICENSE-MIT](LICENSE-MIT)。

文档里的模块名、路径、参数事实来自 Unreal Engine，版权归 Epic Games；本项目只记录这些事实并给出解释与经验判断，与 Epic 无隶属关系。

## 目录

```
README.md              入口（本文件）
LICENSE / LICENSE-MIT  文档 CC BY 4.0 / 脚本 MIT
CHANGELOG.md           架构级变更记录
00_Niagara_模块清单.md  主清单 + 来源声明 + 可信度分级
0A_四阶段全模块清单.md  按阶段查
0B_单模块全量索引.md    按编号查
0C_数据类型与动态输入.md
0E_字段显隐规律_勾选与出现.md
0F_模板规范.md          文档骨架规范
A01–A31_*.md           详版 31 篇
B001–B230_*.md         基础版 223 篇
modules_index.json     机器可读索引
modules_index.csv
_tools/                validate / build_index / refold
```

---

*共 254 篇 · 覆盖 UE 5.8.4 · 最后更新 2026-12-07*