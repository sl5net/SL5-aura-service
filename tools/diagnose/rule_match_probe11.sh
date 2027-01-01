#!/usr/bin/env bash
# ---
# Read-only. Inspects commit 59b9e016 (the suspected culprit, per the
# version-diff screenshot) and searches for code that writes back into
# the "# EXAMPLE:" comment lines of FUZZY_MAP_pre.py files.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe11_output.txt"
mkdir -p "$OUT_DIR"

COMMIT="59b9e016"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe11 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) git log -1 for $COMMIT"
    git log -1 "$COMMIT" 2>&1

    section "2) git show --stat for $COMMIT"
    git show --stat "$COMMIT" 2>&1

    section "3) git show for $COMMIT, limited to scripts/search_rules (capped at 200000 bytes)"
    git show "$COMMIT" -- scripts/search_rules 2>&1 | head -c 200000

    section "4a) Files under scripts/search_rules mentioning EXAMPLE (*.py), with context"
    EX_FILES=$(grep -rl 'EXAMPLE' scripts/search_rules --include=*.py 2>/dev/null)
    if [ -n "$EX_FILES" ]; then
        while IFS= read -r f; do
            echo "--- $f ---"
            grep -nB2 -A2 'EXAMPLE' "$f"
        done <<< "$EX_FILES"
    else
        echo "no match"
    fi

    section "4b) Write-mode file opens in those same files"
    if [ -n "$EX_FILES" ]; then
        while IFS= read -r f; do
            echo "--- $f ---"
            grep -n 'open(' "$f"
        done <<< "$EX_FILES"
    else
        echo "no match"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
