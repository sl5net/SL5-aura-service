#!/usr/bin/env bash
# ---
# Read-only. Locates the actual commit-message rule inside the FUZZY_MAP
# files, and inspects the post-fzf action-handling logic in run_rule.sh.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe4_output.txt"
mkdir -p "$OUT_DIR"

RUN_RULE="scripts/search_rules/run_rule.sh"
PREVIEW_PY="scripts/search_rules/func/common/preview_rule.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe4 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Files under config/maps containing gitGit / commitGit"
    CANDIDATES=$(grep -rln 'commitGit\|gitGit' config/maps --include=*.py 2>/dev/null)
    if [ -n "$CANDIDATES" ]; then
        echo "$CANDIDATES"
    else
        echo "no match under config/maps"
    fi

    section "2) Context (+-5 lines) around that rule in each candidate file"
    if [ -n "$CANDIDATES" ]; then
        while IFS= read -r f; do
            echo "--- $f ---"
            grep -nB5 -A5 'commitGit\|gitGit' "$f"
        done <<< "$CANDIDATES"
    else
        echo "skipped: no candidate files from section 1"
    fi

    section "3) ACTION_KEY handling in run_rule.sh"
    if [ -f "$RUN_RULE" ]; then
        grep -nB2 -A8 'ACTION_KEY' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "4) --expect / fzf key-binding call in run_rule.sh"
    if [ -f "$RUN_RULE" ]; then
        grep -nB2 -A2 -- '--expect' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "5) ctrl-e / ctrl-r / ctrl-n references in run_rule.sh"
    if [ -f "$RUN_RULE" ]; then
        grep -nB1 -A3 'ctrl-e\|ctrl-r\|ctrl-n' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "6) Function skeleton of preview_rule.py"
    if [ -f "$PREVIEW_PY" ]; then
        grep -nE '^def |^class ' "$PREVIEW_PY"
    else
        echo "file not found: $PREVIEW_PY"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
