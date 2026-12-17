#!/usr/bin/env python3
"""
术语表覆盖率检查脚本。

检查正文中使用的术语是否在 glossary.rst 中有定义，
以及 glossary.rst 中的定义是否在正文中被引用。

用法:
    python3 scripts/validate-glossary.py
"""

import os
import re
import sys

GLOSSARY_RELPATH = "source/glossary.rst"
SOURCE_RELPATH = "source"


def extract_glossary_terms(root_dir):
    """从 glossary.rst 提取所有术语。"""
    glossary_path = os.path.join(root_dir, GLOSSARY_RELPATH)
    if not os.path.exists(glossary_path):
        print(f"Error: {GLOSSARY_RELPATH} not found.")
        return set()

    terms = set()
    in_glossary = False
    entry_indent = None

    with open(glossary_path, "r", encoding="utf-8") as f:
        for line in f.read().splitlines():
            if not line.strip():
                continue
            stripped = line.lstrip(" ")
            indent = len(line) - len(stripped)
            if stripped.startswith(".. glossary::"):
                in_glossary = True
                entry_indent = None
                continue
            if not in_glossary:
                continue
            if indent == 0:
                in_glossary = False
                continue
            if entry_indent is None:
                entry_indent = indent
            if indent == entry_indent:
                terms.add(stripped.strip().rstrip(":"))

    return terms


def extract_terms_from_chapters(root_dir):
    """从正文 RST 文件中提取加粗的术语。"""
    source_dir = os.path.join(root_dir, SOURCE_RELPATH)
    glossary_path = os.path.abspath(os.path.join(root_dir, GLOSSARY_RELPATH))
    if not os.path.exists(source_dir):
        print(f"Warning: {SOURCE_RELPATH} not found.")
        return set()

    bold_term_re = re.compile(r"\*\*([^*]+)\*\*")
    used_terms = set()

    for dirpath, _, filenames in os.walk(source_dir):
        for f in filenames:
            if not f.endswith(".rst"):
                continue
            filepath = os.path.join(dirpath, f)
            if os.path.abspath(filepath) == glossary_path:
                continue
            with open(filepath, "r", encoding="utf-8") as fh:
                content = fh.read()
            for match in bold_term_re.finditer(content):
                term = match.group(1).strip()
                # 去掉英文注释部分以匹配纯中文术语
                term_clean = re.sub(r"[（(][^)）]*[)）]", "", term).strip()
                used_terms.add(term_clean)

    return used_terms


def main():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    glossary_terms = extract_glossary_terms(root_dir)
    used_terms = extract_terms_from_chapters(root_dir)

    # 检查：术语在正文中被使用但 glossary 中没有定义
    undefined_terms = set()
    for term in used_terms:
        found = False
        for gt in glossary_terms:
            if term.lower() in gt.lower() or gt.lower() in term.lower():
                found = True
                break
        if not found:
            undefined_terms.add(term)

    # 检查：glossary 中的定义在正文中未被引用
    unreferenced_terms = set()
    for gt in glossary_terms:
        found = False
        for ut in used_terms:
            if gt.lower().split("（")[0] in ut.lower() or ut.lower() in gt.lower():
                found = True
                break
        if not found:
            unreferenced_terms.add(gt)

    issues = 0
    if undefined_terms:
        print("=== 正文中使用但 glossary 未定义的术语 ===")
        for t in sorted(undefined_terms):
            print(f"  - {t}")
        issues += len(undefined_terms)

    if unreferenced_terms:
        print("=== glossary 中定义但正文未引用的术语 ===")
        for t in sorted(unreferenced_terms):
            print(f"  - {t}")
        issues += len(unreferenced_terms)

    if issues == 0:
        print("术语覆盖率检查通过：所有正文术语均在 glossary 中有定义，且所有 glossary 条目均被正文引用。")
    else:
        print(f"\n共发现 {issues} 个问题。")

    return 0 if issues == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
