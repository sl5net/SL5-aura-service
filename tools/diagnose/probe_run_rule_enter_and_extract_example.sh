#!/usr/bin/env bash
# ---
# Read-only. Inspects the ctrl-r/Enter default-action block in run_rule.sh,
# the extract_example() helper, and where the real matching pipeline is
# actually invoked from the search_rules tooling.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe5_output.txt"
mkdir -p "$OUT_DIR"

RUN_RULE="scripts/search_rules/run_rule.sh"
PREVIEW_PY="scripts/search_rules/func/common/preview_rule.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe5 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) run_rule.sh lines 283-333 (default/ctrl-r action block)"
    if [ -f "$RUN_RULE" ]; then
        sed -n '283,333p' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "2) References to extract_example under scripts/search_rules"
    grep -rn 'extract_example' scripts/search_rules 2>/dev/null

    section "3) Full body of extract_example() in preview_rule.py (lines 36-50)"
    if [ -f "$PREVIEW_PY" ]; then
        sed -n '36,50p' "$PREVIEW_PY"
    else
        echo "file not found: $PREVIEW_PY"
    fi

    section "4) Real pipeline invocations under scripts/search_rules"
    grep -rn 'apply_all_rules_until_stable\|process_text_in_background\|run_pipeline_callback\|FUZZY_MAP_pre' scripts/search_rules --include=*.sh --include=*.py 2>/dev/null

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
