#!/bin/bash
# scripts/search_rules/func/common/handle_header_click_search.sh
#
# Header-click dispatcher for search_rules.sh's button header.
# Shares resolve_button_token.sh with handle_header_click.sh (run_rule.sh),
# but defines its own, shorter BUTTON_LINES and its own 6-arg signature
# (WORD RESTART_MARKER QUERY FILE_PATH LINE_NUM CONTENT) because
# search_rules.sh only exposes 5 shortcuts (Enter, Ctrl+G, Ctrl+A, Ctrl+X, Alt+B).

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

BUTTON_LINES=(
    "[Alt+B:Hide] [Enter:Edit] [Ctrl+G:GitHub] [Ctrl+A:CopyPrev] [Ctrl+X:CopyLine]"
)

if [ "${1:-}" = "--render-header" ]; then
    # Unlike run_rule.sh (which sources get_active_window_title.sh and
    # passes AURA_ACTIVE_WINDOW_TITLE as $2), search_rules.sh has no
    # reliable caller context, so this header intentionally shows no
    # "Caller:" label. No $2 is read or expected here.
    printf '%s\n' "${BUTTON_LINES[0]}"
    exit 0
fi

# resolve_button_token(line, col): shared with handle_header_click.sh (run_rule.sh).
source "$SCRIPT_DIR/resolve_button_token.sh"

WORD="${1:-}"
RESTART_MARKER="${2:-}"
QUERY="${3:-}"
FILE_PATH="${4:-}"
LINE_NUM="${5:-}"
CONTENT="${6:-}"

PROJECT_ROOT="${SL5NET_AURA_PROJECT_ROOT:-$(cd "$SCRIPT_DIR/../../.." && pwd)}"
LOG_FILE="$PROJECT_ROOT/log/handle_header_click_search.log"
mkdir -p "$(dirname "$LOG_FILE")"
printf '%s line=%s col=%s word=<%s> q=<%s>\n' \
    "$(date '+%F %T')" \
    "${FZF_CLICK_HEADER_LINE:-}" \
    "${FZF_CLICK_HEADER_COLUMN:-}" \
    "$WORD" \
    "$QUERY" >> "$LOG_FILE"

TOKEN=$(resolve_button_token "${FZF_CLICK_HEADER_LINE:-}" "${FZF_CLICK_HEADER_COLUMN:-}")
printf '%s resolved=<%s>\n' "$(date '+%F %T')" "$TOKEN" >> "$LOG_FILE"

case "$TOKEN" in
    *"[Enter:Edit]"*)
        echo "accept"
        ;;
    *"[Ctrl+G:GitHub]"*)
        if [ -n "$FILE_PATH" ] && [ -n "$REPO_URL" ]; then
            rel="${FILE_PATH#$PROJECT_ROOT/}"
            systemd-run --user --collect --quiet xdg-open "$REPO_URL/$rel#L$LINE_NUM" >/dev/null 2>&1
        fi
        ;;
    *"[Ctrl+A:CopyPrev]"*)
        if [ -n "$FILE_PATH" ]; then
            awk -v t="$LINE_NUM" 'BEGIN {t=t+0} NR>t-5 && NR<t+5 {print $0}' "$FILE_PATH" | xclip -selection clipboard >/dev/null 2>&1
        fi
        ;;
    *"[Ctrl+X:CopyLine]"*)
        printf '%s' "$CONTENT" | xclip -selection clipboard >/dev/null 2>&1
        ;;
    *"[Alt+B:Hide]"*)
        bash "$SCRIPT_DIR/toggle_buttons.sh" >/dev/null 2>&1
        printf '%s\n' "$QUERY" > "${RESTART_MARKER}.query"
        echo restart > "$RESTART_MARKER"
        echo "abort"
        ;;
esac
