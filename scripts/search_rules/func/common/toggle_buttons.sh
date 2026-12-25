#!/bin/bash
# scripts/search_rules/func/common/toggle_buttons.sh

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="${SL5NET_AURA_PROJECT_ROOT:-$(cd "$SCRIPT_DIR/../../.." && pwd)}"

STATE_FILE="$PROJECT_ROOT/data/_search_rules_state/.search_rules_buttons_state"
mkdir -p "$(dirname "$STATE_FILE")"

current=$(cat "$STATE_FILE" 2>/dev/null)
if [ "$current" = "1" ]; then
    echo "0" > "$STATE_FILE"
else
    echo "1" > "$STATE_FILE"
fi
