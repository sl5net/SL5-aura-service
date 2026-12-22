#!/bin/bash
# scripts/search_rules/func/common/get_window_filter_flag.sh

get_window_filter_flag() {
    local state_file="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_window_filter"
    local val
    val=$(cat "$state_file" 2>/dev/null)
    if [ "$val" = "0" ]; then
        echo "0"
    else
        echo "1"
    fi
}
