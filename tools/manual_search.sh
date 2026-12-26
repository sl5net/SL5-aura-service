#!/usr/bin/env bash
set -euo pipefail

PATTERN="${1:-}"
shift || true

if [ -z "$PATTERN" ]; then
    echo "Usage: tools/manual_search.sh PATTERN FILE [FILE...]" >&2
    exit 1
fi

if [ "$#" -eq 0 ]; then
    echo "No files given." >&2
    exit 1
fi

LOG_DIR="log"
LOG_FILE="$LOG_DIR/manual_search.log"
mkdir -p "$LOG_DIR"

TIMESTAMP="$(date '+%Y-%m-%d %H:%M:%S')"
echo "[$TIMESTAMP] pattern=$PATTERN files=$*" >> "$LOG_FILE"

for FILE in "$@"; do
    echo "=== FILE: $FILE ==="
    if [ ! -f "$FILE" ]; then
        echo "  (not found)"
        continue
    fi
    if ! grep -nE "$PATTERN" "$FILE"; then
        echo "  (no matches)"
    fi
    echo ""
done

