#!/bin/bash
# 外部链接有效性检查脚本
# 基于 Sphinx linkcheck builder

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
PROJECT_DIR="$(dirname "$SCRIPT_DIR")"
SOURCE_DIR="$PROJECT_DIR/source"
BUILD_DIR="$PROJECT_DIR/_build/linkcheck"

cd "$PROJECT_DIR"

echo "=== Running Sphinx linkcheck ==="
if python3 -c "import sphinx" 2>/dev/null; then
    mkdir -p "$BUILD_DIR"
    python3 -m sphinx -b linkcheck "$SOURCE_DIR" "$BUILD_DIR" 2>&1 | tee "$BUILD_DIR/linkcheck.log"

    # 解析结果，提取死链
    if [ -f "$BUILD_DIR/output.txt" ]; then
        echo ""
        echo "=== Dead Link Report ==="
        grep -E "failed|broken" "$BUILD_DIR/output.txt" || echo "No dead links found."
    else
        echo "Link check completed (no detailed report available)."
    fi
else
    echo "Warning: Sphinx not installed. Skipping link check."
fi
