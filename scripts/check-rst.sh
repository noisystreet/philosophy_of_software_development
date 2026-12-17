#!/bin/bash
# RST 语法检查脚本 — 基于 Sphinx dummy builder
# 使用方式:
#   ./scripts/check-rst.sh          # 检查所有 RST 文件

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
SOURCE_DIR="$PROJECT_DIR/source"
LOG_FILE="$PROJECT_DIR/_build/rst-check.log"

cd "$PROJECT_DIR"
mkdir -p "$PROJECT_DIR/_build"

echo "=== Running Sphinx dummy build (RST syntax check) ==="
if python3 -c "import sphinx" 2>/dev/null; then
    if ! python3 -m sphinx -b dummy -W "$SOURCE_DIR" "$PROJECT_DIR/_build/dummy" >"$LOG_FILE" 2>&1; then
        cat "$LOG_FILE"
        echo "Sphinx dummy build failed." >&2
        exit 1
    fi
    grep -v "build succeeded" "$LOG_FILE" || true
    echo "Sphinx build completed."
else
    echo "Warning: Sphinx not installed. Skipping Sphinx build."
fi

# 检查 inline markup 与中文标点的紧邻问题
echo ""
echo "=== Checking inline markup adjacent to Chinese punctuation ==="
WARNINGS=0
while IFS= read -r -d '' file; do
    relpath="${file#$SOURCE_DIR/}"
    lineno=0
    while IFS= read -r line; do
        lineno=$((lineno + 1))
        # 检查 **bold** 后紧跟中文标点
        if echo "$line" | grep -Pq '\*\*[^*]+\*\*[，。！？；：、）]'; then
            echo "[WARNING] $relpath:$lineno bold 后紧跟中文标点: $line"
            WARNINGS=$((WARNINGS + 1))
        fi
        # 检查 `literal` 后紧跟中文标点
        if echo "$line" | grep -Pq '`[^`]+`[，。！？；：、）]'; then
            echo "[WARNING] $relpath:$lineno literal 后紧跟中文标点: $line"
            WARNINGS=$((WARNINGS + 1))
        fi
        # 检查 :role:`xxx` 后紧跟中文标点
        if echo "$line" | grep -Pq ':[a-zA-Z_]+:`[^`]+`[，。！？；：、）]'; then
            echo "[WARNING] $relpath:$lineno role 后紧跟中文标点: $line"
            WARNINGS=$((WARNINGS + 1))
        fi
    done < "$file"
done < <(find "$SOURCE_DIR" -name '*.rst' -print0)

if [[ "$WARNINGS" -gt 0 ]]; then
    echo "Found $WARNINGS warnings."
    exit 2
else
    echo "No issues found."
    exit 0
fi
