#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Niagara 知识库结构校验。

校验项:
  1. links     所有 md 内部链接的目标文件存在(链接目标按 URL 解码后比对)
  2. numbering A/B 编号无未声明缺口(缺口须在 0B「缺号说明」里登记)
  3. footer    每篇单模块文档含 <!-- footer-index --> 锚点
  4. names     文件名不含空格

用法:
  python _tools/validate.py          只检查, 输出 PASS/FAIL
  python _tools/validate.py --fix    先自动修可修项(仅目录内可见问题), 再检查

退出码: 0 全 PASS, 1 有 FAIL
"""
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INDEX = "0B_单模块全量索引.md"
FOOTER_ANCHOR = "<!-- footer-index -->"

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
DOC_RE = re.compile(r"^([AB])(\d{2,3})_")


def md_files():
    return sorted(f for f in os.listdir(ROOT) if f.endswith(".md"))


def check_links(files):
    errs = []
    total = 0
    for f in files:
        text = open(os.path.join(ROOT, f), encoding="utf-8").read()
        for m in LINK_RE.finditer(text):
            dest = m.group(1).strip()
            if dest.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = urllib.parse.unquote(dest.split("#")[0])
            if not target:
                continue
            total += 1
            if not os.path.exists(os.path.join(ROOT, target)):
                line = text[: m.start()].count("\n") + 1
                errs.append(f"{f}:{line} 链接失效 -> {target}")
    return total, errs


def doc_numbers(files):
    nums = {}
    for f in files:
        m = DOC_RE.match(f)
        if m:
            nums.setdefault(m.group(1), set()).add(int(m.group(2)))
    return nums


def declared_gaps():
    """从 0B 的「缺号说明」表格读已登记缺号。"""
    path = os.path.join(ROOT, INDEX)
    gaps = set()
    if not os.path.exists(path):
        return gaps
    text = open(path, encoding="utf-8").read()
    if "缺号说明" not in text:
        return gaps
    tail = text.split("缺号说明", 1)[1]
    for m in re.finditer(r"^\|\s*(B\d{3,4})\s*\|", tail, re.M):
        gaps.add(int(m.group(1)[1:]))
    return gaps


def check_numbering(files):
    nums = doc_numbers(files)
    errs = []
    declared = declared_gaps()
    for prefix in ("A", "B"):
        have = nums.get(prefix, set())
        if not have:
            continue
        missing = set(range(min(have), max(have) + 1)) - have
        for n in sorted(missing):
            if prefix == "B" and n in declared:
                continue
            errs.append(f"{prefix}{n:03d} 号位为空且未在「缺号说明」登记")
    return errs, len(declared)


def check_footer(files):
    errs = []
    for f in files:
        if not DOC_RE.match(f):
            continue
        text = open(os.path.join(ROOT, f), encoding="utf-8").read()
        if FOOTER_ANCHOR not in text:
            errs.append(f"{f} 缺少 {FOOTER_ANCHOR} 锚点")
    return errs


def check_names(files):
    return [f for f in files if " " in f]


def autofix(files):
    """仅做安全修复: 含空格文件名改为下划线, 并同步全库链接。"""
    fixed = []
    for f in list(files):
        if " " not in f:
            continue
        new = f.replace(" ", "_")
        if os.path.exists(os.path.join(ROOT, new)):
            continue
        os.rename(os.path.join(ROOT, f), os.path.join(ROOT, new))
        old_refs = {f, f.replace(" ", "%20")}
        for g in md_files():
            p = os.path.join(ROOT, g)
            t = open(p, encoding="utf-8").read()
            o = t
            for old in old_refs:
                t = t.replace("(" + old + ")", "(" + new + ")")
            if t != o:
                open(p, "w", encoding="utf-8", newline="").write(t)
        fixed.append(f"{f} -> {new}")
    return fixed


def main():
    fix = "--fix" in sys.argv
    if fix:
        for item in autofix(md_files()):
            print(f"[FIX] {item}")
    files = md_files()
    total, link_errs = check_links(files)
    num_errs, gap_n = check_numbering(files)
    foot_errs = check_footer(files)
    name_errs = check_names(files)

    docs = [f for f in files if DOC_RE.match(f)]

    def report(title, errs, detail=""):
        if errs:
            print(f"FAIL  {title}  ({len(errs)} 项){detail}")
            for e in errs[:40]:
                print("      -", e)
            if len(errs) > 40:
                print(f"      ... 另有 {len(errs)-40} 项")
            return False
        print(f"PASS  {title}{detail}")
        return True

    print(f"根目录: {ROOT}")
    print(f"文档: {len(docs)} 篇 (md 总数 {len(files)})，内部链接 {total} 条\n")
    ok = True
    ok &= report("内部链接完整", link_errs)
    ok &= report("编号无未声明缺口", num_errs, f"，已登记缺号 {gap_n} 个")
    ok &= report("footer-index 锚点", foot_errs)
    ok &= report("文件名无空格", name_errs)
    print("\n结果:", "ALL PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())