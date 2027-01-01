#!/usr/bin/env bash
# ---
# Analyzes the already-generated (large) probe2 output/trace files
# without ever printing their full content. Read-only.
set -u

if command -v git >/dev/null 2>&1 && git rev-parse --show-toplevel >/dev/null 2>&1; then
    REPO_ROOT="$(git rev-parse --show-toplevel)"
else
    REPO_ROOT="$(pwd)"
fi
cd "$REPO_ROOT" || exit 1

OUT_DIR="tools/diagnose"
OUT_FILE="$OUT_DIR/rule_match_probe3_output.txt"
PREV_REPORT="$OUT_DIR/rule_match_probe2_output.txt"
PREV_TRACE="$OUT_DIR/rule_match_probe2_trace.txt"

section() {
    echo ""
    echo "===== $1 ====="
}

{
    echo "rule_match_probe3 report"
    echo "generated: $(date '+%Y-%m-%d %H:%M:%S %z')"
    echo "repo_root: $REPO_ROOT"

    section "1) Sizes and line counts of probe2 artifacts"
    for f in "$PREV_REPORT" "$PREV_TRACE"; do
        if [ -f "$f" ]; then
            echo "$f"
            stat -c '  size_bytes=%s' "$f" 2>/dev/null || wc -c < "$f"
            echo "  line_count=$(wc -l < "$f")"
        else
            echo "$f : not found"
        fi
    done

    section "2) Longest line in the trace file (number + byte length only)"
    if [ -f "$PREV_TRACE" ]; then
        timeout 60s env LC_ALL=C awk '
            { if (length($0) > max) { max = length($0); ln = NR } }
            END { print "longest_line_number=" ln; print "longest_line_length_bytes=" max }
        ' "$PREV_TRACE"
        LN_FOR_SNIPPET=$(timeout 60s env LC_ALL=C awk '
            { if (length($0) > max) { max = length($0); ln = NR } }
            END { print ln }
        ' "$PREV_TRACE")
    else
        echo "trace file not found: $PREV_TRACE"
        LN_FOR_SNIPPET=""
    fi

    section "3) First/last 300 bytes of that longest line"
    if [ -n "${LN_FOR_SNIPPET:-}" ] && [ -f "$PREV_TRACE" ]; then
        echo "--- first 300 bytes of line $LN_FOR_SNIPPET ---"
        sed -n "${LN_FOR_SNIPPET}p" "$PREV_TRACE" | head -c 300
        echo ""
        echo "--- last 300 bytes of line $LN_FOR_SNIPPET ---"
        timeout 60s bash -c "sed -n '${LN_FOR_SNIPPET}p' '$PREV_TRACE' | tail -c 300"
        echo ""
    else
        echo "skipped: no line number available"
    fi

    section "4) First/last 1000 bytes of the trace file"
    if [ -f "$PREV_TRACE" ]; then
        echo "--- head -c 1000 ---"
        head -c 1000 "$PREV_TRACE"
        echo ""
        echo "--- tail -c 1000 ---"
        tail -c 1000 "$PREV_TRACE"
        echo ""
    else
        echo "trace file not found: $PREV_TRACE"
    fi

    section "5) Count of real xtrace statement lines (lines starting with '+ ')"
    if [ -f "$PREV_TRACE" ]; then
        grep -c '^+ ' "$PREV_TRACE"
    else
        echo "trace file not found: $PREV_TRACE"
    fi

    section "6) Whole-file-read patterns in scripts/search_rules (*.sh)"
    grep -rnE '\$\(cat |mapfile|readarray|read -r -d' scripts/search_rules --include=*.sh 2>/dev/null

} > "$OUT_FILE" 2>&1

echo "Report written to: $OUT_FILE"
echo "$(wc -c < "$OUT_FILE") bytes"
