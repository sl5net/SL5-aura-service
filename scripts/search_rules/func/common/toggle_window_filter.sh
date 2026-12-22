#!/bin/bash
# scripts/search_rules/func/common/toggle_window_filter.sh

WINDOW_FILTER_STATE_FILE="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_window_filter"
mkdir -p "$(dirname "$WINDOW_FILTER_STATE_FILE")"
current=$(cat "$WINDOW_FILTER_STATE_FILE" 2>/dev/null)
if [ "$current" = "0" ]; then
    echo "1" > "$WINDOW_FILTER_STATE_FILE"
else
    echo "0" > "$WINDOW_FILTER_STATE_FILE"
fi
