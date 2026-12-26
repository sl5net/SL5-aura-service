#!/bin/bash
# scripts/search_rules/func/common/resolve_button_token.sh
#
# Shared (line, col) -> button-token resolver for fzf header-click handling.
#
# Used by both:
#   - handle_header_click.sh (run_rule.sh)
#   - handle_header_click_search.sh (search_rules.sh)
#
# Contract: the sourcing script MUST define a global BUTTON_LINES array
# (one string per rendered header line, tokens wrapped in "[...]") before
# calling resolve_button_token. This lets each tool keep its own button
# layout while sharing one click-resolution implementation.
#
# Usage:
#   TOKEN=$(resolve_button_token "$FZF_CLICK_HEADER_LINE" "$FZF_CLICK_HEADER_COLUMN")

resolve_button_token() {
    local line_num="$1"
    local col_num="$2"
    [[ "$line_num" =~ ^[0-9]+$ && "$col_num" =~ ^[0-9]+$ ]] || return 0
    local idx=$((line_num - 1))
    (( idx >= 0 && idx < ${#BUTTON_LINES[@]} )) || return 0
    local row="${BUTTON_LINES[$idx]}"
    local col0=$((col_num - 1))
    local pos=0 len=${#row}
    while (( pos < len )); do
        if [[ "${row:pos:1}" = "[" ]]; then
            local rest="${row:pos}"
            local inside="${rest%%]*}"
            local tok_len=$(( ${#inside} + 1 ))
            local end=$(( pos + tok_len - 1 ))
            if (( col0 >= pos && col0 <= end )); then
                printf '%s' "${inside}]"
                return 0
            fi
            pos=$(( end + 1 ))
        else
            pos=$(( pos + 1 ))
        fi
    done
}
