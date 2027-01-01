#!/usr/bin/env bash
# ---
# Read-only. Confirms whether --extract in preview_rule.py calls
# extract_example() or extract_pattern().
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe6_output.txt"
mkdir -p "$OUT_DIR"

PREVIEW_PY="scripts/search_rules/func/common/preview_rule.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe6 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) main() in preview_rule.py (from line 320 to end of file)"
    if [ -f "$PREVIEW_PY" ]; then
        TOTAL_LINES=$(wc -l < "$PREVIEW_PY")
        sed -n "320,${TOTAL_LINES}p" "$PREVIEW_PY"
    else
        echo "file not found: $PREVIEW_PY"
    fi

    section "2) extract_pattern() body (lines 11-25)"
    if [ -f "$PREVIEW_PY" ]; then
        sed -n '11,25p' "$PREVIEW_PY"
    else
        echo "file not found: $PREVIEW_PY"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
