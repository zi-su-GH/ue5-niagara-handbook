#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 A/B 单模块文档的每个小节重新包进 <details>（不限嵌套层数）。

规则（与备份 niagara_backup_20261207_1430 的原形态一致）：
  标题留在外层，`<details>` 紧接标题，`<summary>展开：<去编号标题></summary>`，内容与子节都折进去。

用法: python _tools/refold.py [--dry]
只动 A/B 文档；引言块（第一个 --- 之前）与 footer 之后不折。
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEAD_RE = re.compile(r"^(#{2,6}) (.+)$")


def strip_details(lines):
    """剥掉已有 details/summary 包裹，保留内容。"""
    out = []
    for l in lines:
        s = l.strip()
        if s.startswith("<details") or s == "</details>" or s.startswith("<summary"):
            continue
        out.append(l)
    # 压缩连续空行
    res = []
    for l in out:
        if not l.strip() and res and not res[-1].strip():
            continue
        res.append(l)
    return res


def parse_blocks(lines):
    """返回 (前言行, [节点...])，节点 = {level,title,body,children}"""
    root = {"level": 1, "title": "", "body": [], "children": []}
    stack = [root]
    in_code = False
    for l in lines:
        if l.strip().startswith("```"):
            in_code = not in_code
            stack[-1]["body"].append(l)
            continue
        m = HEAD_RE.match(l) if not in_code else None
        if m:
            lvl = len(m.group(1))
            node = {"level": lvl, "title": m.group(2).strip(), "body": [], "children": []}
            while stack and stack[-1]["level"] >= lvl:
                stack.pop()
            stack[-1]["children"].append(node)
            stack.append(node)
        else:
            stack[-1]["body"].append(l)
    return root["body"], root["children"]


def trim(lines):
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def strip_num(t):
    return re.sub(r"^(?:\d+(?:\.\d+)*\.?\s*|[一二三四五六七八九十]+、)", "", t).strip()


# 默认展开的小节：标题以这些词开头时用 <details open>
# A/B 篇：用途、官方说明。C 篇（参数手册）：一页速览与导读，其余是查阅用的，默认收起。
OPEN_BY_DEFAULT = ("1. 用途", "2. 官方说明",
                   "0. 一页速览", "1. 什么是「固有」", "1. 怎么用这份文档")


def render(node):
    out = []
    hashes = "#" * node["level"]
    title = node["title"]
    open_attr = " open" if any(title.startswith(w) for w in OPEN_BY_DEFAULT) else ""
    body = trim(node["body"])
    kids = node["children"]

    if not body and not kids:
        # 空小节: 不折, 只留标题
        return [f"{hashes} {title}", ""]

    summary = f"展开：{strip_num(title)}"
    out.append(f"{hashes} {title}")
    out.append("")
    out.append(f"<details{open_attr}>")
    out.append(f"<summary>{summary}</summary>")
    out.append("")
    out.extend(body)
    if body and kids:
        out.append("")
    for i, k in enumerate(kids):
        out.extend(render(k))
    while out and not out[-1].strip():
        out.pop()
    out.extend(["", "</details>", ""])
    return out


def process(path):
    text = open(path, encoding="utf-8").read()
    lines = text.split("\n")

    # footer 之后保持原样
    try:
        fi = lines.index("<!-- footer-index -->")
    except ValueError:
        fi = len(lines)
    head, footer = lines[:fi], lines[fi:]

    h1 = head[0] if head and head[0].startswith("# ") else ""
    rest = head[1:] if h1 else head

    # 引言块 = 第一个独占 --- 之前
    cut = next((i for i, l in enumerate(rest) if l.strip() == "---"), None)
    if cut is None:
        intro, content = rest, []
    else:
        intro, content = rest[:cut], rest[cut + 1:]

    content = strip_details(content)
    pre, nodes = parse_blocks(content)

    out = [h1, ""] + trim(list(intro)) + ["", "---", ""]
    pre = trim(pre)
    if pre:
        out.extend(pre + [""])
    for n in nodes:
        out.extend(render(n))
    out = trim(out) + [""]
    return "\n".join(out) + "\n" + "\n".join(footer)


def main():
    dry = "--dry" in sys.argv
    changed = []
    targets = []
    for d, pat in (("A_详版", r"[AB]\d+_"), ("B_基础版", r"[AB]\d+_"), ("C_参数", r"C\d+_")):
        dp = os.path.join(ROOT, d)
        if os.path.isdir(dp):
            targets += [(d, f) for f in sorted(os.listdir(dp))
                        if f.endswith(".md") and re.match(pat, f)]
    for d, f in targets:
        p = os.path.join(ROOT, d, f)
        new = process(p)
        old = open(p, encoding="utf-8").read()
        if new != old:
            changed.append(f"{d}/{f}")
            if not dry:
                open(p, "w", encoding="utf-8", newline="").write(new)
    print(("DRY " if dry else "") + f"refold {len(changed)} 篇")
    for f in changed[:6]:
        print("  ", f)


if __name__ == "__main__":
    main()