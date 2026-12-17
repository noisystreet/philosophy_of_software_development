#!/usr/bin/env python3
"""
CJK 间距检查与自动修复脚本。

检查 RST 文件中 inline markup（**bold**、`literal`、:role:`xxx`）
与 CJK 字符之间的空格是否正确，并提供 --fix 模式自动修复。

用法:
    python3 scripts/check-cjk-spacing.py                     # 检查所有 RST 文件
    python3 scripts/check-cjk-spacing.py --fix               # 自动修复空格问题
    python3 scripts/check-cjk-spacing.py --file foo.rst      # 检查指定文件
"""

import argparse
import os
import re
import sys

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff\u3000-\u303f]")
MARKUP_RE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`|:[a-zA-Z_]+:`[^`]+`)")


def check_line(line, filepath, lineno, fix=False):
    """检查单行并返回问题列表和修复后的行。"""
    issues = []
    fixed_line = line

    # 找到所有 inline markup 的位置
    for match in MARKUP_RE.finditer(line):
        start, end = match.start(), match.end()
        markup = match.group(1)

        # 检查 markup 前是否需要空格
        if start > 0:
            prev_char = line[start - 1]
            if CJK_RE.match(prev_char) and not markup.startswith(("**", "`")):
                # CJK 字符紧挨 markup 开始标记
                pass
            elif CJK_RE.match(prev_char):
                # CJK + markup: 需要空格
                if line[start - 1 : start + 1] != " ":
                    issues.append((lineno, start, f"CJK 前缺少空格: ...{prev_char}{markup[:20]}..."))
                    if fix:
                        fixed_line = fixed_line[:start] + " " + fixed_line[start:]

        # 检查 markup 后是否需要空格
        if end < len(line):
            next_char = line[end]
            if CJK_RE.match(next_char):
                issues.append((lineno, end, f"CJK 后缺少空格: ...{markup[:20]}{next_char}..."))
                if fix:
                    fixed_line = fixed_line[: end + 1] + " " + fixed_line[end + 1 :]

    # 修复后重新扫描，避免偏移量失效
    if fix and issues:
        return check_line(fixed_line, filepath, lineno, fix=False)

    return issues, fixed_line


def main():
    parser = argparse.ArgumentParser(description="检查 RST 文件中 CJK 与 inline markup 的间距")
    parser.add_argument("--fix", action="store_true", help="自动修复间距问题")
    parser.add_argument("--file", type=str, help="仅检查指定文件")
    args = parser.parse_args()

    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    source_dir = os.path.join(root_dir, "source")

    if args.file:
        files = [args.file]
    else:
        files = []
        for dirpath, _, filenames in os.walk(source_dir):
            for f in filenames:
                if f.endswith(".rst"):
                    files.append(os.path.join(dirpath, f))

    total_issues = 0
    for filepath in sorted(files):
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        modified = False
        new_lines = []
        for lineno, line in enumerate(lines, 1):
            issues, fixed = check_line(line.rstrip("\n"), filepath, lineno, fix=args.fix)
            if issues:
                total_issues += len(issues)
                for lineno, col, msg in issues:
                    relpath = os.path.relpath(filepath, root_dir)
                    print(f"  {relpath}:{lineno}:{col} {msg}")
            if args.fix and fixed != line.rstrip("\n"):
                modified = True
                new_lines.append(fixed + "\n")
            else:
                new_lines.append(line)

        if modified:
            with open(filepath, "w", encoding="utf-8") as f:
                f.writelines(new_lines)
            relpath = os.path.relpath(filepath, root_dir)
            print(f"  [FIXED] {relpath}")

    if total_issues == 0:
        print("No CJK spacing issues found.")
    else:
        print(f"\nTotal: {total_issues} issue(s)")
        if not args.fix:
            print("Run with --fix to auto-correct.")

    return 0 if total_issues == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
