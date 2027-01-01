#!/usr/bin/env bash
# ---
# Diagnostic probe for the "com engl" rule-matching issue.
# Read-only: makes no changes to the repo. Collects skeletons and
# raw command output into a single timestamped report file.
set -u

# Resolve repo root so the script works regardless of the current directory.
if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe_output.txt"
mkdir -p "$OUT_DIR"

RUN_RULE="scripts/search_rules/run_rule.sh"
PROC_PY="scripts/py/func/process_text_in_background.py"
DOCS_DIAG="tools/diagnose/diagnose_docs_issue.sh"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Skeleton of existing diagnose_docs_issue.sh"
    if [ -f "$DOCS_DIAG" ]; then
        grep -nE '^[a-zA-Z_][a-zA-Z0-9_]*\(\)' "$DOCS_DIAG"
    else
        echo "file not found: $DOCS_DIAG"
    fi

    section "2) Argument handling in run_rule.sh"
    if [ -f "$RUN_RULE" ]; then
        grep -nE '\$1|\$@|\$\*|read |getopts|source ' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "3) File type / encoding of process_text_in_background.py"
    if [ -f "$PROC_PY" ]; then
        if command -v file >/dev/null 2>&1; then
            file "$PROC_PY"
        else
            echo "'file' command not available on this system"
        fi
    else
        echo "file not found: $PROC_PY"
    fi

    section "4) Line count of process_text_in_background.py"
    if [ -f "$PROC_PY" ]; then
        wc -l "$PROC_PY"
    else
        echo "file not found: $PROC_PY"
    fi

    section "5) Function/class skeleton of process_text_in_background.py (broad pattern)"
    if [ -f "$PROC_PY" ]; then
        grep -nE '^[[:space:]]*(async[[:space:]]+)?def[[:space:]]|^[[:space:]]*class[[:space:]]' "$PROC_PY"
    else
        echo "file not found: $PROC_PY"
    fi

    section "6) Context around the 'com engl' rule definition"
    if [ -f "$PROC_PY" ]; then
        grep -nB2 -A2 'please short Raw Commit-Message' "$PROC_PY"
    else
        echo "file not found: $PROC_PY"
    fi

    section "7) Attempts to invoke run_rule.sh with 'com engl'"
    if [ -f "$RUN_RULE" ]; then
        echo "--- as argument ---"
        bash "$RUN_RULE" "com engl" 2>&1
        echo "--- via stdin (echo | script) ---"
        echo "com engl" | bash "$RUN_RULE" 2>&1
        echo "--- via herestring ---"
        bash "$RUN_RULE" <<< "com engl" 2>&1
    else
        echo "file not found: $RUN_RULE"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
