#!/usr/bin/env bash
# ---
# Read-only (preview_rule.py only prints; it does not write, except
# touching its own small state files like last-selected-path).
# Dumps the current, post-edit content of the rule file and runs
# preview_rule.py directly (no fzf/TTY needed) to see what extract_example()
# returns right now and whether its own built-in mismatch warning fires.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe10_output.txt"
mkdir -p "$OUT_DIR"

MAP_FILE="config/maps/plugins/git/de-DE/FUZZY_MAP_pre.py"
PREVIEW_PY="scripts/search_rules/func/common/preview_rule.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe10 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Current content of $MAP_FILE lines 70-90"
    if [ -f "$MAP_FILE" ]; then
        sed -n '70,90p' "$MAP_FILE"
    else
        echo "file not found: $MAP_FILE"
    fi

    section "2) Exact current line number of the rule (grep for engl\\w+\$ fragment)"
    RULE_LINE=""
    if [ -f "$MAP_FILE" ]; then
        grep -nF 'engl\w+$' "$MAP_FILE"
        RULE_LINE=$(grep -nF 'engl\w+$' "$MAP_FILE" | head -n1 | cut -d: -f1)
        echo "resolved RULE_LINE=$RULE_LINE"
    else
        echo "file not found: $MAP_FILE"
    fi

    section "3) Direct call: preview_rule.py <file> <line>  (normal preview, incl. built-in mismatch check)"
    if [ -n "$RULE_LINE" ] && [ -f "$PREVIEW_PY" ]; then
        python3 "$PREVIEW_PY" "$MAP_FILE" "$RULE_LINE" 2>&1
    else
        echo "skipped: RULE_LINE or preview_rule.py not available"
    fi

    section "4) Direct call: preview_rule.py --extract <file> <line>"
    if [ -n "$RULE_LINE" ] && [ -f "$PREVIEW_PY" ]; then
        python3 "$PREVIEW_PY" --extract "$MAP_FILE" "$RULE_LINE" 2>&1
    else
        echo "skipped: RULE_LINE or preview_rule.py not available"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
