#!/usr/bin/env bash
# ---
# Read-only. Confirms the write-back path of check_example_matches()
# via validate_map_structure.py, and lists every "# EXAMPLE:" line in
# the de-DE git map file in file order to nail down the exact offset.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe13_output.txt"
mkdir -p "$OUT_DIR"

STRUCT_PY="scripts/py/func/validate_map_structure.py"
MAP_FILE="config/maps/plugins/git/de-DE/FUZZY_MAP_pre.py"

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
        echo "--- too long for full dump here, showing skeleton + write-related lines ---"
        grep -nE '^def |^class ' "$f"
        echo "--- lines mentioning check_example_matches / write/open(...'w') ---"
        grep -nE "check_example_matches|open\(.*['\"]w|\.write_text|writelines" "$f"
    fi
}

{
    echo "rule_match_probe13 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Content/skeleton of $STRUCT_PY"
    show_full_or_skeleton "$STRUCT_PY" 250

    section "2) Call sites of validate_map_structure (repo-wide)"
    grep -rn 'validate_map_structure' . --include=*.py --include=*.sh 2>/dev/null | grep -v "^${STRUCT_PY}:"

    section "3) All '# EXAMPLE:' lines in $MAP_FILE, in file order, numbered"
    if [ -f "$MAP_FILE" ]; then
        grep -n '# EXAMPLE:' "$MAP_FILE" | cat -n
    else
        echo "file not found: $MAP_FILE"
    fi

    section "4) All FUZZY_MAP_pre rule-tuple start lines (lines beginning with optional space then a quote) in $MAP_FILE"
    if [ -f "$MAP_FILE" ]; then
        grep -nE "^\s*\('" "$MAP_FILE" | cat -n
    else
        echo "file not found: $MAP_FILE"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
