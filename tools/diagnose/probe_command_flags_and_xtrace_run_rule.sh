#!/usr/bin/env bash
# ---
# Follow-up diagnostic probe. Read-only except for a bounded, timed-out
# trace run of run_rule.sh (which is how the rule is normally triggered).
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe2_output.txt"
TRACE_FILE="$OUT_DIR/rule_match_probe2_trace.txt"
mkdir -p "$OUT_DIR"

RUN_RULE="scripts/search_rules/run_rule.sh"
DOCS_DIAG="tools/diagnose/diagnose_docs_issue.sh"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe2 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Files under scripts/py containing 'command_flags'"
    CANDIDATES=$(grep -rln 'command_flags' scripts/py 2>/dev/null)
    if [ -n "$CANDIDATES" ]; then
        echo "$CANDIDATES"
    else
        echo "no match for 'command_flags' under scripts/py"
    fi

    section "2) Context around gitGit / commitGit in candidate files"
    if [ -n "$CANDIDATES" ]; then
        while IFS= read -r f; do
            echo "--- $f ---"
            grep -nB2 -A2 'gitGit\|commitGit' "$f"
        done <<< "$CANDIDATES"
    else
        echo "skipped: no candidate files from section 1"
    fi

    section "3) awk / process-substitution usage in run_rule.sh"
    if [ -f "$RUN_RULE" ]; then
        grep -nB2 -A5 'awk\|<(' "$RUN_RULE"
    else
        echo "file not found: $RUN_RULE"
    fi

    section "4) LOGFILE assignments near run_rule.sh"
    grep -rn 'LOGFILE' scripts/search_rules scripts/py/func/common 2>/dev/null

    section "5) Head of diagnose_docs_issue.sh (first 30 lines)"
    if [ -f "$DOCS_DIAG" ]; then
        head -n 30 "$DOCS_DIAG"
    else
        echo "file not found: $DOCS_DIAG"
    fi

    section "6) Alternate function-skeleton patterns for diagnose_docs_issue.sh"
    if [ -f "$DOCS_DIAG" ]; then
        grep -nE '^function |^[a-zA-Z_][a-zA-Z0-9_]*[[:space:]]*\(\)[[:space:]]*\{?' "$DOCS_DIAG"
    else
        echo "file not found: $DOCS_DIAG"
    fi

    section "7) Timed, traced run of run_rule.sh 'com engl' (10s timeout)"
    if [ -f "$RUN_RULE" ]; then
        : > "$TRACE_FILE"
        timeout 10s bash -x "$RUN_RULE" "com engl" > "$TRACE_FILE" 2>&1
        EXIT_CODE=$?
        echo "exit_code: $EXIT_CODE"
        echo "(124 means the 10s timeout was hit)"
        echo "full trace written to: $TRACE_FILE"
        echo "--- last 100 lines of trace ---"
        tail -n 100 "$TRACE_FILE"
    else
        echo "file not found: $RUN_RULE"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "Full trace written to: $TRACE_FILE"
