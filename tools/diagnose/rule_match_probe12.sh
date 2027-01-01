#!/usr/bin/env bash
# ---
# Read-only. Inspects validate_example_matches.py and map_reloader.py
# (both touched by commit 59b9e016) plus their call sites.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe12_output.txt"
mkdir -p "$OUT_DIR"

COMMIT="59b9e016"
VALIDATE_PY="scripts/py/func/checks/validate_example_matches.py"
RELOADER_PY="scripts/py/func/map_reloader.py"

section() {
    echo ""
    echo "===== $1 ====="
}

show_full_or_skeleton() {
    local f="$1"
    local max_lines="$2"
    if [ ! -f "$f" ]; then
        echo "file not found: $f"
        return
    fi
    local n
    n=$(wc -l < "$f")
    echo "line_count=$n"
    if [ "$n" -le "$max_lines" ]; then
        echo "--- full content ---"
        cat -n "$f"
    else
        echo "--- too long for full dump here, showing skeleton instead ---"
        grep -nE '^def |^class ' "$f"
    fi
}

{
    echo "rule_match_probe12 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Current content of $VALIDATE_PY"
    show_full_or_skeleton "$VALIDATE_PY" 200

    section "2) git show $COMMIT -- $VALIDATE_PY"
    git show "$COMMIT" -- "$VALIDATE_PY" 2>&1

    section "3) Call sites of validate_example_matches (repo-wide)"
    grep -rn 'validate_example_matches' . --include=*.py --include=*.sh 2>/dev/null | grep -v "^${VALIDATE_PY}:"

    section "4) Current content of $RELOADER_PY"
    show_full_or_skeleton "$RELOADER_PY" 200

    section "5) Call sites of map_reloader / auto_reload_modified_maps (under scripts/py)"
    grep -rn 'map_reloader\|auto_reload_modified_maps' scripts/py --include=*.py 2>/dev/null

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
