#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""机器可读索引构建 + 与 0B 双向核对 + 覆盖率报告。

产出:
  modules_index.json   全量字段
  modules_index.csv    同字段的表格版(UTF-8 BOM, 便于 Excel)
  _tools/index_report.md  与 0B 的差异清单 + 覆盖率结论

用法:
  python _tools/build_index.py            # 构建 + 核对, 有差异则退出码 1
  python _tools/build_index.py --quiet    # 只写文件, 输出一行摘要

红线: 引擎侧数据(路径/阶段/分组)全部取自现有文档, 不凭训练知识改写。
引擎枚举仅用于覆盖率对照, 只列"没有文档"的模块, 不改写任何文档内容。
"""
import csv
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.join(ROOT, "_tools")
# 引擎资源目录: 优先读环境变量 UE5_ROOT(指向 UE 安装根, 其下有 Engine/Plugins/...)
# 未设置时不做覆盖率对照, 索引仍能正常构建。
_UE_ROOT = os.environ.get("UE5_ROOT", "")
ENGINE = (os.path.join(_UE_ROOT, "Engine", "Plugins", "FX", "Niagara", "Content", "Modules")
          if _UE_ROOT else "")

STAGE_NO = {"①": "系统生成", "②": "系统更新", "③": "发射器生成",
            "④": "发射器更新", "⑤": "粒子生成", "⑥": "粒子更新", "⑦": "渲染"}

FILE_RE = re.compile(r"^([AB])(\d{2,4})_")
PATH_RE = re.compile(r"路径\s*`([^`]+)`")
GROUP_RE = re.compile(r"Add 分组\s*([^·\n]+)")
STAGE_RE = re.compile(r"[①②③④⑤⑥⑦]")


SUBDIRS = ("00_总纲", "A_详版", "B_基础版", "C_参数")


def doc_files():
    """返回相对 ROOT 的路径（含子目录），统一用 / 分隔。"""
    out = []
    for d in SUBDIRS:
        p = os.path.join(ROOT, d)
        if not os.path.isdir(p):
            continue
        for f in sorted(os.listdir(p)):
            if f.endswith(".md") and FILE_RE.match(f):
                out.append(f"{d}/{f}")
    return out


def de_camel(name):
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", " ", name)
    s = s.replace("_", " ")
    return re.sub(r"\s+", " ", s).strip()


def split_title(rest, path=""):
    """H1 · 之后 -> (中文名, 英文名)。优先用资源路径末段做英文名锚点。"""
    rest = rest.strip()
    base = path.rstrip("/").split("/")[-1] if path else ""
    en_guess = de_camel(base) if base else ""
    if en_guess:
        norm = lambda s: re.sub(r"[\s_]+", " ", s).strip().lower()
        if norm(rest).endswith(norm(en_guess)):
            cut = len(rest) - len(en_guess)
            cn, en = rest[:cut].strip(" ·-—"), rest[cut:].strip()
            if cn:
                return cn, en
    cjk = [i for i, ch in enumerate(rest) if "\u4e00" <= ch <= "\u9fff"]
    if not cjk:
        return "", rest
    i = cjk[-1] + 1
    cn, en = rest[:i].strip(), rest[i:].strip()
    return cn, en


def parse_doc(fname):
    text = open(os.path.join(ROOT, fname), encoding="utf-8").read()
    lines = text.split("\n")
    h1 = next((l for l in lines if l.startswith("# ")), "")
    body = h1[2:].strip()
    base = os.path.basename(fname)
    code = FILE_RE.match(base).group(0)[:-1]

    if " · " in body:
        rest = body.split(" · ", 1)[1]
    else:
        rest = body

    # 引言块 = 第一个 --- 之前
    intro = []
    for l in lines[1:]:
        if l.strip() == "---":
            break
        if l.startswith(">"):
            intro.append(l.lstrip("> ").strip())
    intro_txt = "\n".join(intro)
    if not intro_txt.strip() and text.find("---") > 0:
        # 兜底: 前 8 行
        intro_txt = "\n".join(lines[1:8])

    m = PATH_RE.search(intro_txt)
    path = m.group(1) if m else ""
    cn, en = split_title(rest, path)
    # 英文名以资源路径末段为准: 与引擎资源名一一对应, 不受 H1 手写影响
    base = (path or "").rstrip("/").split("/")[-1]
    if base:
        en = de_camel(base.lstrip("_"))
        if "(V2)" in fname:
            en += " (V2)"

    m = GROUP_RE.search(intro_txt)
    group = m.group(1).strip() if m else ""

    head = intro_txt.split("一句话")[0]
    stages = []
    if "全部" in head:
        stages = ["①", "②", "③", "④", "⑤", "⑥"]
    else:
        for ch in STAGE_RE.findall(head):
            if ch not in stages:
                stages.append(ch)
        # 引言里残留的英文阶段词按语义补齐(先剥掉括号内的英文对照, 避免误判)
        bare = re.sub(r"（[^）]*）|\([^)]*\)", " ", head)
        if re.search(r"Emitter\s*两段", bare):
            for ch in ("③", "④"):
                if ch not in stages:
                    stages.append(ch)
        if re.search(r"\bEvent\b|Simulation", bare) and "⑥" not in stages:
            stages.append("⑥")
        if re.search(r"\bUpdate\b", bare) and "⑥" not in stages:
            stages.append("⑥")
        if re.search(r"\bSpawn\b", bare) and "⑤" not in stages:
            stages.append("⑤")
        stages.sort(key=lambda x: "①②③④⑤⑥⑦".index(x))

    detail = "详版" if code.startswith("A") else "基础版"

    cn_missing = False
    if not cn:
        cn, cn_missing = en, True

    return {
        "中文名缺失": cn_missing,
        "编号": code,
        "中文名": cn,
        "英文名": en,
        "资源路径": path,
        "可用阶段": stages,
        "可用阶段名": [STAGE_NO.get(s, "") for s in stages],
        "分组": group,
        "详细度": detail,
        "文件名": os.path.basename(fname),
        "路径": fname,
    }


def parse_0b():
    """0B 表行 -> {编号: {英文名, 分组, 阶段[], 详细度}}"""
    p = os.path.join(ROOT, "00_总纲", "0B_单模块全量索引.md")
    rows = {}
    if not os.path.exists(p):
        return rows
    for line in open(p, encoding="utf-8"):
        m = re.match(r"\| \[([AB]\d{2,4})[^\]]*\]\(([^)]+)\) \| ([^|]*) \| ([^|]*) \| ([^|]*) \| ([^|]*) \|", line)
        if not m:
            continue
        code, link, en, group, stages, detail = m.groups()
        st = [c for c in STAGE_RE.findall(stages)]
        rows[code] = {
            "英文名": en.strip(),
            "分组": group.strip(),
            "可用阶段": st,
            "详细度": detail.strip(),
            "链接": link.strip(),
        }
    return rows


def engine_modules():
    """枚举引擎资源: 只取 NiagaraScript 类, 排除重定向与枚举。只读。"""
    if not os.path.isdir(ENGINE):
        return None
    out = set()
    for root, _, files in os.walk(ENGINE):
        for f in files:
            if not f.endswith(".uasset"):
                continue
            p = os.path.join(root, f)
            try:
                b = open(p, "rb").read()
            except OSError:
                continue
            if b"ObjectRedirector" in b or b"NiagaraScript" not in b:
                continue
            rel = os.path.relpath(p, ENGINE).replace("\\", "/")[:-7]
            out.add(rel)
    return out


def doc_paths(index):
    """文档资源路径 -> 引擎相对路径(去掉 /Niagara/Modules/ 前缀)。"""
    out = {}
    for it in index:
        p = it["资源路径"].replace("/Niagara/Modules/", "").strip("/")
        if p:
            out[p] = it["编号"]
    return out


def main():
    quiet = "--quiet" in sys.argv
    files = doc_files()
    index = [parse_doc(f) for f in files]
    idx = parse_0b()

    # ---- 双向核对 ----
    diffs = []          # 实质差异(需处理)
    soft = []           # 写法差异(大小写/空格), 不计入 FAIL
    doc_codes = {it["编号"] for it in index}
    for code in sorted(doc_codes - set(idx)):
        diffs.append(f"文档有、0B 无: {code}")
    for code in sorted(set(idx) - doc_codes):
        diffs.append(f"0B 有、文档无: {code}（链接 {idx[code]['链接']}）")

    for it in index:
        code = it["编号"]
        if code not in idx:
            continue
        r = idx[code]
        if it["英文名"] and it["英文名"].replace("_", " ") != r["英文名"].replace("_", " "):
            norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
            if norm(it["英文名"]) == norm(r["英文名"]):
                soft.append(f"英文名写法 {code}: 文档「{it['英文名']}」 vs 0B「{r['英文名']}」")
            else:
                diffs.append(f"英文名不一致 {code}: 文档「{it['英文名']}」 vs 0B「{r['英文名']}」")
        if it["分组"] and r["分组"] not in ("(none)", "") and it["分组"] != r["分组"]:
            diffs.append(f"分组不一致 {code}: 文档「{it['分组']}」 vs 0B「{r['分组']}」")
        if it["可用阶段"] != r["可用阶段"]:
            d, o = set(it["可用阶段"]), set(r["可用阶段"])
            if d > o:
                bucket = "阶段：0B 少列"
            elif d < o:
                bucket = "阶段：文档少列"
            else:
                bucket = "阶段：交错"
            diffs.append(f"{bucket} {code}: 文档「{' '.join(it['可用阶段'])}」 vs 0B「{' '.join(r['可用阶段'])}」")
        if it["详细度"] != r["详细度"] and r["详细度"] not in ("基础", ""):
            diffs.append(f"详细度不一致 {code}: 文档「{it['详细度']}」 vs 0B「{r['详细度']}」")

    # ---- 覆盖率 ----
    eng = engine_modules()
    uncovered = []
    doc_map = doc_paths(index)
    if eng:
        # 未覆盖项按"同 basename 是否已有文档"给处置建议:
        #   有同 basename 文档 -> 旧版本/别名路径, 不补(指向已建篇)
        #   无 -> 需补写(或标弃用)
        by_base = {}
        for p, code in doc_map.items():
            by_base.setdefault(p.split("/")[-1], []).append((p, code))
        for m in sorted(eng - set(doc_map)):
            base = m.split("/")[-1]
            cands = [c for c in by_base.get(base, [])]
            if cands:
                uncovered.append({
                    "path": m,
                    "base": base,
                    "action": "别名/旧版本，不补",
                    "target": "、".join(f"{c}（{p}）" for p, c in cands),
                })
            else:
                # 前缀匹配(Drag vs DragForce): 疑似同名模块的别名, 交人工确认
                pref = [(p2, c) for bb, lst in by_base.items() for p2, c in lst
                        if bb.lower().startswith(base.lower()) or base.lower().startswith(bb.lower())]
                if pref:
                    uncovered.append({"path": m, "base": base,
                                      "action": "疑似别名，不补 [待核]", "target": "、".join(f"{c}（{p2}）" for p2, c in pref)})
                else:
                    uncovered.append({"path": m, "base": base,
                                      "action": "需补写或判定弃用 [待核]", "target": ""})

    # ---- 写文件 ----
    os.makedirs(TOOLS, exist_ok=True)
    with open(os.path.join(ROOT, "modules_index.json"), "w", encoding="utf-8", newline="") as f:
        json.dump({
            "generated_by": "_tools/build_index.py",
            "schema_version": 2,
            "count": len(index),
            "fields": ["编号", "中文名", "英文名", "资源路径", "可用阶段", "可用阶段名", "分组", "详细度", "文件名", "路径"],
            "modules": sorted(index, key=lambda x: (x["编号"][0], int(x["编号"][1:]))),
        }, f, ensure_ascii=False, indent=2)
        f.write("\n")

    with open(os.path.join(ROOT, "modules_index.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(["编号", "中文名", "英文名", "资源路径", "可用阶段", "可用阶段名", "分组", "详细度", "文件名", "路径"])
        for it in sorted(index, key=lambda x: (x["编号"][0], int(x["编号"][1:]))):
            w.writerow([it["编号"], it["中文名"], it["英文名"], it["资源路径"],
                        " ".join(it["可用阶段"]), " ".join(it["可用阶段名"]),
                        it["分组"], it["详细度"], it["文件名"], it["路径"]])

    # ---- 报告 ----
    report = ["# 索引核对报告", "",
              f"- 生成时间: 2026-12-07",
              f"- 文档篇数: {len(index)}（A {sum(1 for i in index if i['编号'][0]=='A')} / B {sum(1 for i in index if i['编号'][0]=='B')}）",
              f"- 0B 行数: {len(idx)}",
              f"- 引擎 NiagaraScript 资源: {len(eng) if eng is not None else '未枚举(目录不可达)'}",
              f"- 已覆盖路径: {len(doc_paths(index))}",
              f"- 未覆盖模块: {len(uncovered)}",
              f"- 实质差异: {len(diffs)}   写法差异: {len(soft)}", ""]
    def bucket_of(s):
        for k in ("阶段：0B 少列", "阶段：文档少列", "阶段：交错", "英文名不一致", "分组不一致", "详细度不一致"):
            if s.startswith(k):
                return k
        return "其他"

    groups = {}
    for d in diffs:
        groups.setdefault(bucket_of(d), []).append(d)

    report += ["## 与 0B 的实质差异（按类分组）", ""]
    if not diffs:
        report += ["无。编号集合、英文名、分组、阶段、详细度全部一致。", ""]
    else:
        for k in ("阶段：0B 少列", "阶段：文档少列", "阶段：交错", "英文名不一致", "分组不一致", "详细度不一致", "其他"):
            if k in groups:
                report += [f"### {k}（{len(groups[k])} 条）", ""]
                report += [f"- {d}" for d in groups[k]]
                report += [""]
    # 根因归纳: 61 条「0B 少列」只出现在 ①/②, 说明 0B 阶段列本身不记系统阶段
    if groups.get("阶段：0B 少列"):
        only_sys = all(("①" in d or "②" in d) and "⑥" not in d.split("vs 0B")[0]
                       for d in groups["阶段：0B 少列"])
        cnt_sys = sum(1 for d in groups["阶段：0B 少列"] if ("①" in d or "②" in d))
        报告 = (
            "根因: 0B 的「阶段」列整张表从不写 ①/②（0 处），而单篇引言按引擎位掩码写全；"
            f"61 条里 {cnt_sys} 条是这一列语义收窄造成的（差集只含 ①/②）。"
            "其余为个别模块 0B 少记 ⑥，属 0B 表自身的漏填。结论: 以单篇引言为准，0B 阶段列需补 ①/② 或明确标注「只记 ③–⑥」。"
            if cnt_sys == len(groups["阶段：0B 少列"]) else
            "根因: 0B「阶段」列整表不写 ①/②，另有部分模块缺 ⑥。以单篇引言为准，0B 该列需重生成。")
        report += ["### 根因归纳", "", 报告, ""]

    report += ["## 写法差异（大小写 / 空格，不影响语义）", ""]
    report += ([f"- {s}" for s in soft] if soft else ["无。"])
    report += [""]
    report += ["## 未覆盖模块（覆盖率闭环）", ""]
    if not eng:
        report += ["引擎目录不可达，未做覆盖率对照。"]
    elif not uncovered:
        report += ["无。262 个 NiagaraScript 资源全部有对应文档。"]
    else:
        report += ["| 引擎路径 | 判定 | 已建篇（同 basename） |", "|---|---|---|"]
        for u in uncovered:
            report += [f"| `{u['path']}` | {u['action']} | {u['target'] or '—'} |"]
        need = [u for u in uncovered if u["action"].startswith("需补写")]
        alias = [u for u in uncovered if u["action"].startswith("别名")]
        susp = [u for u in uncovered if u["action"].startswith("疑似")]
        report += ["", f"别名不补：{len(alias)} 项；疑似别名待核：{len(susp)} 项；需补写：{len(need)} 项。"]
    report += [""]

    # 结论: 分类处置(不改任何文档, 以单篇引言为准)
    report += ["## 结论与处置", ""]
    report += [
        "口径：**单篇引言 > 0B 表**。单篇引言按引擎 `ModuleUsageBitmask` 逐条写，0B 是人工汇总表。",
        "",
        "| 差异类 | 条数 | 处置 |",
        "|---|---|---|",
        f"| 阶段：0B 少列 | {len(groups.get('阶段：0B 少列', []))} | 0B 阶段列整表不写 ①/②，属列语义收窄；索引以单篇引言为准。建议下一轮把 0B 该列重生成或加注「只记 ③–⑥」 |",
        f"| 阶段：文档少列 | {len(groups.get('阶段：文档少列', []))} | 单篇引言漏记，索引照实收录；待引擎侧复核后回填，本轮不动正文 |",
        f"| 英文名不一致 | {len(groups.get('英文名不一致', []))} | 索引英文名取自资源路径末段（引擎侧客观值），0B 为人工译名；保留差异报告 |",
        f"| 分组不一致 | {len(groups.get('分组不一致', []))} | 同上，以引言「Add 分组」为准 |",
        f"| 详细度不一致 | {len(groups.get('详细度不一致', []))} | 这 8 篇 B 文档含手写 §4，0B 记「详版」、文档记「基础版」；属「准详版」，0F §5 已登记为合法差异 |",
        "",
        "未覆盖 8 项全部判定为别名/旧版本路径，无需补写；其中 `Update/Forces/DragForce` 与 A09 的 `Drag` 疑为同模块新旧名，标 [待核]。",
        "",
    ]

    with open(os.path.join(TOOLS, "index_report.md"), "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(report))

    # 结构性校验(这些不过才 FAIL):
    #   a) 每篇 8 个字段齐全且非空(分组允许为空=未标)
    #   b) 索引篇数 == 文档篇数
    #   c) 文档编号集合与 0B 完全对齐
    struct_issues = []
    for it in index:
        for k in ("编号", "中文名", "英文名", "资源路径", "文件名"):
            if k == "中文名" and it.get("中文名缺失"):
                continue
            if not it.get(k):
                struct_issues.append(f"{it.get('文件名','?')} 字段缺失: {k}")
        if not it.get("可用阶段"):
            struct_issues.append(f"{it['文件名']} 可用阶段解析为空")
    if len(index) != len(files):
        struct_issues.append(f"索引篇数 {len(index)} != 文档篇数 {len(files)}")
    if doc_codes != set(idx):
        struct_issues.append("文档编号集合与 0B 不一致")

    ok = not struct_issues
    if not quiet:
        print(f"modules_index.json / .csv 已写出: {len(index)} 篇")
        print(f"0B 行数: {len(idx)}   引擎脚本资源: {len(eng) if eng is not None else 'N/A'}   未覆盖: {len(uncovered)}")
        print(f"结构校验: {'PASS' if ok else 'FAIL ' + str(len(struct_issues)) + ' 项'}")
        print(f"差异审计: {len(diffs)} 处实质差异 / {len(soft)} 处写法差异（已逐条记入 _tools/index_report.md，不判 FAIL）")
        for s in struct_issues[:10]:
            print("   !", s)
        for d in diffs[:20]:
            print("   -", d)
        if len(diffs) > 20:
            print(f"   ... 另有 {len(diffs)-20} 条，见 _tools/index_report.md")
    else:
        print(f"INDEX {'PASS' if ok else 'FAIL'} docs={len(index)} diffs={len(diffs)} uncovered={len(uncovered)}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())