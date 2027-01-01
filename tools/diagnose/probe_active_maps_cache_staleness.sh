#!/usr/bin/env bash
# ---
# Read-only. Checks whether the interactive-search candidate cache
# (active_maps_cache_*.json) is stale relative to the edited map file,
# and locates what triggers _write_active_maps_cache.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe9_output.txt"
mkdir -p "$OUT_DIR"

CACHE_DIR="data/_privat_no_zip/cache/maps"
MAP_FILE="config/maps/plugins/git/de-DE/FUZZY_MAP_pre.py"
PROC_PY="scripts/py/func/process_text_in_background.py"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe9 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Cache files under $CACHE_DIR (with mtime)"
    if [ -d "$CACHE_DIR" ]; then
        ls -al --time-style=full-iso "$CACHE_DIR"
    else
        echo "directory not found: $CACHE_DIR"
    fi

    section "2) mtime of the edited map file"
    if [ -f "$MAP_FILE" ]; then
        stat --format='%y %n' "$MAP_FILE"
    else
        echo "file not found: $MAP_FILE"
    fi

    section "3) Search for stale text 'geht kommen' inside cache JSON files"
    if [ -d "$CACHE_DIR" ]; then
        grep -l 'geht kommen' "$CACHE_DIR"/*.json 2>/dev/null
        echo "--- context (if found) ---"
        grep -n 'geht kommen' "$CACHE_DIR"/*.json 2>/dev/null
        if ! grep -q 'geht kommen' "$CACHE_DIR"/*.json 2>/dev/null; then
            echo "no match for 'geht kommen' in any cache json"
        fi
    else
        echo "skipped: $CACHE_DIR not found"
    fi

    section "4) Any mention of the current (fixed) regex/comment in cache JSON"
    if [ -d "$CACHE_DIR" ]; then
        grep -ln 'engl' "$CACHE_DIR"/*.json 2>/dev/null
    else
        echo "skipped: $CACHE_DIR not found"
    fi

    section "5) Where _write_active_maps_cache is called / triggered"
    if [ -f "$PROC_PY" ]; then
        grep -n '_write_active_maps_cache' "$PROC_PY"
    else
        echo "file not found: $PROC_PY"
    fi

    section "6) Context around each call site of _write_active_maps_cache"
    if [ -f "$PROC_PY" ]; then
        grep -n '_write_active_maps_cache' "$PROC_PY" | cut -d: -f1 | while read -r ln; do
            echo "--- around line $ln ---"
            start=$((ln > 15 ? ln - 15 : 1))
            end=$((ln + 5))
            sed -n "${start},${end}p" "$PROC_PY"
        done
    else
        echo "file not found: $PROC_PY"
    fi

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
