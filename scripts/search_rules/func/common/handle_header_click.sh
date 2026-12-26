#!/bin/bash
# scripts/search_rules/func/common/handle_header_click.sh
#
# Button layout + dispatch for run_rule.sh's clickable header.
# The (line, col) -> token resolver is shared via resolve_button_token.sh
# so handle_header_click_search.sh (search_rules.sh) can reuse it with
# its own, shorter BUTTON_LINES.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

BUTTON_LINES=(
    "[Alt+B:Hide] [Enter:EX] [Ctrl+R:Run] [Ctrl+N:New] [Ctrl+E:Edit]"
    "[Alt+G:Ditto] [Alt+F:1/File] [Ctrl+L:Lang] [Alt+W:Win] [Alt+I:Ign]"
    "[Alt+U:GUI] [Alt+E:+EX] [2xC:Set] [RC:Up] [Alt+R:Rst] [Ctrl+G:GH] [F1:Leg]"
)

if [ "${1:-}" = "--render-header" ]; then
    caller="${2:-}"
    if [ -n "$caller" ]; then
        printf '%s Caller:%s\n%s\n%s\n' "${BUTTON_LINES[0]}" "$caller" "${BUTTON_LINES[1]}" "${BUTTON_LINES[2]}"
    else
        printf '%s\n%s\n%s\n' "${BUTTON_LINES[0]}" "${BUTTON_LINES[1]}" "${BUTTON_LINES[2]}"
    fi
    exit 0
fi

# resolve_button_token(line, col) now lives in resolve_button_token.sh (shared).
source "$SCRIPT_DIR/resolve_button_token.sh"

WORD="${1:-}"
RESTART_MARKER="${2:-}"
DITO_STATE="${3:-0}"
ONE_PER_FILE_STATE="${4:-0}"
QUERY="${5:-}"
FILE_PATH="${6:-}"
LINE_NUM="${7:-}"





PROJECT_ROOT="${SL5NET_AURA_PROJECT_ROOT:-$(cd "$SCRIPT_DIR/../../.." && pwd)}"
STATE_DIR="$PROJECT_ROOT/data/_search_rules_state"



MAPS_DIR="$PROJECT_ROOT/config/maps"
LOG_FILE="$PROJECT_ROOT/log/handle_header_click.log"
mkdir -p "$(dirname "$LOG_FILE")"
printf '%s line=%s col=%s word=<%s> nth=%s arg1=<%s> q=<%s> dito=%s opf=%s\n' \
    "$(date '+%F %T')" \
    "${FZF_CLICK_HEADER_LINE:-}" \
    "${FZF_CLICK_HEADER_COLUMN:-}" \
    "${FZF_CLICK_HEADER_WORD:-}" \
    "${FZF_CLICK_HEADER_NTH:-}" \
    "$WORD" \
    "$QUERY" \
    "$DITO_STATE" \
    "$ONE_PER_FILE_STATE" >> "$LOG_FILE"
TOKEN=$(resolve_button_token "${FZF_CLICK_HEADER_LINE:-}" "${FZF_CLICK_HEADER_COLUMN:-}")
printf '%s resolved=<%s>\n' "$(date '+%F %T')" "$TOKEN" >> "$LOG_FILE"
    

save_query_and_restart() {
    printf '%s\n' "$1" > "${RESTART_MARKER}.query"
    echo restart > "$RESTART_MARKER"
    echo "abort"
}

toggle_with_restart() {
    local helper="$1"
    shift
    bash "$SCRIPT_DIR/$helper" "$@" >/dev/null 2>&1
    save_query_and_restart "$QUERY"
}

case "$TOKEN" in
    *"[Enter:EX]"*)
        echo "accept"
        ;;
    *"[Ctrl+R:Run]"*)
        echo "ctrl-r" > "${RESTART_MARKER}.action"
        echo "accept"
        ;;
    *"[Ctrl+N:New]"*)
        echo "ctrl-n" > "${RESTART_MARKER}.action"
        echo "accept"
        ;;
    *"[Ctrl+E:Edit]"*)
        echo "ctrl-e" > "${RESTART_MARKER}.action"
        echo "accept"
        ;;
    *"[Alt+G:Ditto]"*)
        if [ "$DITO_STATE" = "1" ]; then
            echo restart > "$RESTART_MARKER"
        else
            printf '%s\n' "$QUERY" > "${RESTART_MARKER}.saved_query"
            echo "" > "${RESTART_MARKER}.query"
            echo restart > "$RESTART_MARKER"
        fi
        echo "abort"
        ;;
    *"[Alt+F:1/File]"*)
        bash "$SCRIPT_DIR/toggle_one_per_file.sh" >/dev/null 2>&1
        if [ "$ONE_PER_FILE_STATE" != "1" ]; then
            printf '%s\n' "$QUERY" > "${RESTART_MARKER}.saved_query"
            echo "" > "${RESTART_MARKER}.query"
        fi
        echo restart > "$RESTART_MARKER"
        echo "abort"
        ;;
    *"[Alt+E:+EX]"*)
        case "$QUERY" in
            "# EXAMPLE: "*) printf 'change-query(%s)\n' "${QUERY#\# EXAMPLE: }" ;;
            *) printf 'change-query(# EXAMPLE: %s)\n' "$QUERY" ;;
        esac
        ;;
    *"[Alt+I:Ign]"*)
        toggle_with_restart "toggle_gitignore.sh"
        ;;
    *"[Alt+U:GUI]"*)
        toggle_with_restart "toggle_single_gui.sh"
        ;;
    *"[Ctrl+L:Lang]"*)
        toggle_with_restart "toggle_language_filter.sh"
        ;;
    *"[Alt+W:Win]"*)
        toggle_with_restart "toggle_window_filter.sh"
        ;;
    *"[2xC:Set]"*)
        last_path=$(cat "$STATE_DIR/.search_rules_last_path" 2>/dev/null)
        if [ -n "$last_path" ]; then
            target_dir=$(dirname "$(dirname "$last_path")")
            bash "$SCRIPT_DIR/proot_control.sh" set "$MAPS_DIR" "$target_dir" >/dev/null 2>&1
            printf '\n' > "${RESTART_MARKER}.query"
            echo restart > "$RESTART_MARKER"
            echo "abort"
        fi
        ;;
    *"[RC:Up]"*)
        toggle_with_restart "proot_control.sh" up "$MAPS_DIR"
        ;;
    *"[Alt+R:Rst]"*)
        toggle_with_restart "proot_control.sh" reset "$MAPS_DIR"
        ;;
    *"[Ctrl+G:GH]"*)
        if [ -n "$FILE_PATH" ] && [ -n "$REPO_URL" ]; then
            rel="${FILE_PATH#$PROJECT_ROOT/}"
            systemd-run --user --collect --quiet xdg-open "$REPO_URL/$rel#L$LINE_NUM"
        fi
        ;;
    *"[F1:Leg]"*)
        bash "$SCRIPT_DIR/toggle_legend.sh" >/dev/null 2>&1
        echo "refresh-preview"
        ;;
    *"[Alt+B:Hide]"*)
        toggle_with_restart "toggle_buttons.sh"
        ;;
esac
