#!/usr/bin/env bash
# ---
# Read-only. Inspects the smart-cache preview logic, locates cache files,
# and checks whether command_flags are actually applied as re flags.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe7_output.txt"
mkdir -p "$OUT_DIR"

PREVIEW_PY="scripts/search_rules/func/common/preview_rule.py"
PROC_PY="scripts/py/func/process_text_in_background.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe7 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) print_smart_cache_preview() body (lines 67-134)"
    if [ -f "$PREVIEW_PY" ]; then
        sed -n '67,134p' "$PREVIEW_PY"
    else
        echo "file not found: $PREVIEW_PY"
    fi

    section "2) 'cache' references under scripts/search_rules"
    grep -rn 'cache' scripts/search_rules --include=*.sh --include=*.py 2>/dev/null

    section "3) command_flags usage in process_text_in_background.py"
    if [ -f "$PROC_PY" ]; then
        grep -nB2 -A2 'command_flags' "$PROC_PY"
    else
        echo "file not found: $PROC_PY"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
