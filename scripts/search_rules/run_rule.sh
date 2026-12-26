#!/bin/bash
# scripts/search_rules/run_rule.sh


SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SL5NET_AURA_PROJECT_ROOT="${SL5NET_AURA_PROJECT_ROOT:-$(cd "$SCRIPT_DIR/../.." && pwd)}"
PYTHONPATH="$SL5NET_AURA_PROJECT_ROOT${PYTHONPATH:+:$PYTHONPATH}"
REPO_URL="https://github.com/sl5net/SL5-aura-service/blob/master"

export SCRIPT_DIR
export SL5NET_AURA_PROJECT_ROOT
export PYTHONPATH
export REPO_URL

source "$SCRIPT_DIR/func/common/search_helpers.sh"
cd "$SL5NET_AURA_PROJECT_ROOT" || exit 1

FILT=$(echo "${SEARCH_FILES_FILTER:-*}" | sed 's/|/ --glob=/g; s/^/--glob=/')
export FILT

mkdir -p "$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state"

REAL="${REAL:-1}"
M_DIR="${1:-${MAPS_DIR:-config/maps}}"
M_DIR="${M_DIR/#\~/$HOME}"

source "$SCRIPT_DIR/func/linux/get_active_window_title.sh"

H_FILE="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_history"
[ -f "$H_FILE" ] || touch "$H_FILE"
PROOT_STATE_FILE="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_proot"

[ -f "$PROOT_STATE_FILE" ] || echo "$SL5NET_AURA_PROJECT_ROOT/config/maps" > "$PROOT_STATE_FILE"

SINGLE_GUI_STATE_FILE="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_single_gui"
[ -f "$SINGLE_GUI_STATE_FILE" ] || echo "1" > "$SINGLE_GUI_STATE_FILE"

source "$SCRIPT_DIR/func/common/get_one_per_file_flag.sh"
source "$SCRIPT_DIR/func/common/get_language_filter_flag.sh"
source "$SCRIPT_DIR/func/common/get_window_filter_flag.sh"
CURRENT_SEARCH_LANGUAGE=$(python3 "$SL5NET_AURA_PROJECT_ROOT/scripts/py/func/get_current_search_language.py")

source "$SCRIPT_DIR/func/linux/ensure_single_instance.sh" "$@"
source "$SCRIPT_DIR/func/common/get_ignore_flag.sh"


cp "$H_FILE" "$H_FILE.bak"

# Deduplicate
tac "$H_FILE" | awk '!seen[$0]++' | tac > "$H_FILE.tmp" && mv "$H_FILE.tmp" "$H_FILE"

IQ=".py pre # EXAMPLE:"

[ -s "$H_FILE" ] && IQ=$(tail -n 1 "$H_FILE")

AWK_SCRIPT='{
    full_path = $1;
    line = $2;
    if (lang_filter == "1") {
        langpos = match(full_path, /\/[a-z][a-z]-[A-Z][A-Z]\//);
        if (langpos > 0) {
            folder_lang = substr(full_path, langpos + 1, 5);
            if (folder_lang != current_lang) next;
        }
    }
    content = substr($0, index($0, ":" line ":") + length(line) + 2);
    gsub(/^[ \t]+/, "", content);
    if (length(content) == 0) next;
    short_path = full_path;

    gsub(proot, "⬟", short_path);

    short_path = apply_lang_flags(short_path);


    gsub(/config\/maps\//, "🗺️", short_path);
    gsub(/plugins\//, "🧩", short_path);
    if (one_per_file == "1") {
        if (full_path == prev_full_path) next;
    }    gsub(/FUZZY_MAP_pre\.py/, "⚙️", short_path);
    gsub(/FUZZY_MAP\.py/, "📄", short_path);
    gsub(/PUNCTUATION_MAP\.py/, "※", short_path);
if (use_ditto == "1") {
        if (full_path == prev_full_path) {
            ditto_count++;
        } else {
            ditto_count = 0;
        }

        if (ditto_count >= 10) {
            display_path = short_path;
            ditto_count = 0;
        } else if (full_path == prev_full_path) {
            display_path = "〃";
        } else {
            display_path = short_path;
        }
        prev_full_path = full_path;
    } else {
        display_path = short_path;
    }

    display = display_path ":" line " | " content;
    print display "\t" full_path "\t" line;
}'

emit_top_window_rules() {
    local py_bin="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3"
    [ -x "$py_bin" ] || py_bin="python3"
    PYTHONUTF8=1 PYTHONPATH="$SL5NET_AURA_PROJECT_ROOT" "$py_bin" "$SCRIPT_DIR/func/common/get_top_window_rules.py" "$1" 2>> "${LOGFILE:-/dev/null}" || true
}

filter_rg_stream_by_window() {
    if [ "$(get_window_filter_flag)" = "1" ]; then
        local py_bin="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3"
        [ -x "$py_bin" ] || py_bin="python3"
        PYTHONUTF8=1 PYTHONPATH="$SL5NET_AURA_PROJECT_ROOT" "$py_bin" "$SCRIPT_DIR/func/common/filter_stream_by_window.py" "$CURRENT_SEARCH_LANGUAGE" "$(get_language_filter_flag)" 2>> "${LOGFILE:-/dev/null}"
    else
        cat
    fi
}

get_scoped_search_input() {
    local scope_dir
    scope_dir=$(cat "$PROOT_STATE_FILE" 2>/dev/null)
    [ -z "$scope_dir" ] || [ ! -d "$scope_dir" ] && scope_dir="$SL5NET_AURA_PROJECT_ROOT/config/maps"
    emit_top_window_rules "$scope_dir"
    rg -nH $(get_ignore_flag) $FILT "^" "$scope_dir" | sort -t: -k1,1 -k2,2n | filter_rg_stream_by_window | awk -F: -v proot="$SL5NET_AURA_PROJECT_ROOT" -v use_ditto="1" -v one_per_file="$(get_one_per_file_flag)" -v lang_filter="$(get_language_filter_flag)" -v current_lang="$CURRENT_SEARCH_LANGUAGE" -f "$SCRIPT_DIR/func/common/lang_flags.awk" -f <(printf '%s' "$AWK_SCRIPT")
}


if [ "${1:-}" = "--load-full" ]; then
    FULL_ROOT=$(cat "$PROOT_STATE_FILE" 2>/dev/null)
    [ -z "$FULL_ROOT" ] || [ ! -d "$FULL_ROOT" ] && FULL_ROOT="$SL5NET_AURA_PROJECT_ROOT/config/maps"
    emit_top_window_rules "$FULL_ROOT"
    rg -nH $(get_ignore_flag) $FILT "^" "$FULL_ROOT" | sort -t: -k1,1 -k2,2n | filter_rg_stream_by_window | awk -F: -v proot="$SL5NET_AURA_PROJECT_ROOT" -v use_ditto="0" -v one_per_file="$(get_one_per_file_flag)" -v lang_filter="$(get_language_filter_flag)"  -v current_lang="$CURRENT_SEARCH_LANGUAGE" -f "$SCRIPT_DIR/func/common/lang_flags.awk" -f <(printf '%s' "$AWK_SCRIPT")
    exit 0
fi


if [ "${1:-}" = "--load-scoped" ]; then
    get_scoped_search_input
    exit 0
fi

ALT_G_STATE_FILE="$SCRIPT_DIR/../../data/_search_rules_state/.search_rules_alt_g_active"
mkdir -p "$(dirname "$ALT_G_STATE_FILE")"


RESTART_MARKER="/tmp/.search_rules_restart_$$"
rm -f "$RESTART_MARKER"
CURRENT_QUERY="$IQ"
while true; do
    ONE_PER_FILE_STATE=$(get_one_per_file_flag)

    if [ "$ONE_PER_FILE_STATE" = "1" ]; then
        ALT_F_ACTION="transform:
            bash \$SCRIPT_DIR/func/common/toggle_one_per_file.sh
            echo restart > $RESTART_MARKER
            echo 'abort'"
    else
        ALT_F_ACTION="transform:
            echo {q} > ${RESTART_MARKER}.saved_query
            echo \"\" > ${RESTART_MARKER}.query
            bash \$SCRIPT_DIR/func/common/toggle_one_per_file.sh
            echo restart > $RESTART_MARKER
            echo 'abort'"
    fi


    if [ -n "$CURRENT_QUERY" ]; then
        INIT_INPUT=$(bash "$SCRIPT_DIR/run_rule.sh" --load-full)
        DITO_STATE="0"
        SORT_OPT=""
    else
        INIT_INPUT=$(get_scoped_search_input)
        DITO_STATE="1"
        SORT_OPT="--no-sort"
    fi
    echo "$DITO_STATE" > "$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_ditto"
    if [ "$DITO_STATE" = "1" ]; then
        ALT_G_ACTION="transform:
            echo restart > $RESTART_MARKER
            echo 'abort'"
    else
        ALT_G_ACTION="transform:
            echo {q} > ${RESTART_MARKER}.saved_query
            echo \"\" > ${RESTART_MARKER}.query
            echo restart > $RESTART_MARKER
            echo 'abort'"
    fi

# scripts/search_rules/run_rule.sh:193
    BUTTONS_STATE=$(cat "$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_buttons_state" 2>/dev/null)
    if [ "$BUTTONS_STATE" = "1" ]; then
        HEADER_TEXT=$(bash "$SCRIPT_DIR/func/common/handle_header_click.sh" --render-header "${AURA_ACTIVE_WINDOW_TITLE:0:3}")
        BUTTON_OPTS=(--bind="click-header:transform:bash \"$SCRIPT_DIR/func/common/handle_header_click.sh\" \"\$FZF_CLICK_HEADER_WORD\" \"$RESTART_MARKER\" \"$DITO_STATE\" \"$ONE_PER_FILE_STATE\" {q} {2} {3}")
    else
        HEADER_TEXT="Caller:${AURA_ACTIVE_WINDOW_TITLE:0:3}… |Enter⇨EXAMPLE / Ctrl+R⇨prompt | Ctrl+N⇨New …E⇨Edit | Alt+G⇨Ditto | Alt+F⇨1/File | Ctrl+L⇨Lang | Alt+W⇨Win | 2xClick: Set | RClick⇨Up | Alt+R⇨Reset | Alt+E⇨+EXAMPLE | F1⇨Legend | Alt+B⇨Btns"
        BUTTON_OPTS=()
    fi


    F_OUT=$(echo "$INIT_INPUT" | \
        fzf --print-query \
            --no-hscroll \
            --layout=reverse \
            $SORT_OPT \
            --delimiter=$'\t' \
            --bind="change:transform:
                q={q}
                if [ -n \"\$q\" ] && [ \"$DITO_STATE\" = \"1\" ]; then
                    echo \"\$q\" > ${RESTART_MARKER}.query
                    echo restart > $RESTART_MARKER
                    echo 'abort'
                elif [ -z \"\$q\" ] && [ \"$DITO_STATE\" = \"0\" ]; then
                    echo \"\" > ${RESTART_MARKER}.query
                    echo restart > $RESTART_MARKER
                    echo 'abort'
                fi" \
            --bind="alt-g:$ALT_G_ACTION" \
            --bind="alt-f:$ALT_F_ACTION" \
            --bind="alt-e:transform-query:
                q={q}
                case \"\$q\" in
                    '# EXAMPLE: '*) printf '%s' \"\${q#'# EXAMPLE: '}\" ;;
                    *) printf '%s' \"# EXAMPLE: \$q\" ;;
                esac" \
            --bind="alt-i:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_gitignore.sh; echo restart > $RESTART_MARKER)+abort" \
            --bind="alt-u:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_single_gui.sh; echo restart > $RESTART_MARKER)+abort" \
            --bind="ctrl-l:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_language_filter.sh; echo restart > $RESTART_MARKER)+abort" \
            --bind="alt-w:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_window_filter.sh; echo restart > $RESTART_MARKER)+abort" \
            --bind="right-click:execute-silent(bash \$SCRIPT_DIR/func/common/proot_control.sh up \$SL5NET_AURA_PROJECT_ROOT/config/maps; echo restart > $RESTART_MARKER)+abort" \
            --bind="double-click:execute-silent(bash \$SCRIPT_DIR/func/common/proot_control.sh set \$SL5NET_AURA_PROJECT_ROOT/config/maps \"\$(dirname \$(dirname \$(cat \$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_last_path)))\"; echo restart > $RESTART_MARKER)+clear-query+abort" \
            --bind="alt-r:execute-silent(bash \$SCRIPT_DIR/func/common/proot_control.sh reset \$SL5NET_AURA_PROJECT_ROOT/config/maps; echo restart > $RESTART_MARKER)+abort" \
            --history="$H_FILE" --query="$CURRENT_QUERY" \
            --with-nth=1 \
            --header="$HEADER_TEXT" \
            "${BUTTON_OPTS[@]}" \
            --bind="alt-b:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_buttons.sh; echo {q} > ${RESTART_MARKER}.query; echo restart > $RESTART_MARKER)+abort" \
            --bind="f1:execute-silent(bash \$SCRIPT_DIR/func/common/toggle_legend.sh)+refresh-preview" \
            --bind="ctrl-z:previous-history" \
            --bind="ctrl-y:next-history" \
            --bind="ctrl-backspace:backward-kill-word" \
            --bind="ctrl-delete:kill-word" \
            --bind="ctrl-left:backward-word" \
            --bind="ctrl-right:forward-word" \
            --bind="ctrl-up:up+up+up+up+up" \
            --bind="ctrl-down:down+down+down+down+down" \
            --bind="home:beginning-of-line" \
            --bind="end:end-of-line" \
            --bind="ctrl-g:execute-silent(f={2}; rel=\${f#\$SL5NET_AURA_PROJECT_ROOT/}; systemd-run --user --collect --quiet xdg-open \"\$REPO_URL/\$rel#L{3}\")" \
            --expect="ctrl-e,ctrl-r,ctrl-n" \
            --preview='python3 '"$SCRIPT_DIR"'/func/common/preview_rule.py {2} {3}' \
    )

if [ -f "$RESTART_MARKER" ]; then
        rm -f "$RESTART_MARKER"

        if [ -f "${RESTART_MARKER}.query" ]; then
            CURRENT_QUERY=$(cat "${RESTART_MARKER}.query" 2>/dev/null)
            rm -f "${RESTART_MARKER}.query"
        elif [ -s "${RESTART_MARKER}.saved_query" ]; then
            CURRENT_QUERY=$(cat "${RESTART_MARKER}.saved_query")
            rm -f "${RESTART_MARKER}.saved_query"
        fi

        continue
    fi
    break
done
rm -f "$RESTART_MARKER"
ACTION_KEY=""
if [ -f "${RESTART_MARKER}.action" ]; then
    ACTION_KEY=$(cat "${RESTART_MARKER}.action" 2>/dev/null)
    rm -f "${RESTART_MARKER}.action"
fi
[[ -z "$F_OUT" ]] && exit 0
QUERY_TYPED=$(echo "$F_OUT" | sed -n '1p')
KEY=$(echo "$F_OUT" | sed -n '2p')
[[ -z "$KEY" && -n "$ACTION_KEY" ]] && KEY="$ACTION_KEY"

SEL=$(echo "$F_OUT" | sed -n '3p')
if [[ -n "$SEL" ]]; then
    F_PATH="$(echo "$SEL" | cut -f2)"
    L_NUM="$(echo "$SEL" | cut -f3)"
else
    F_PATH=""
    L_NUM=""
fi

logger_info "DBG typed='$QUERY_TYPED' key='$KEY' sel='$SEL'"

if [[ -z "$KEY" || "$KEY" = "ctrl-r" ]]; then
    logger_info "43: KEY=$KEY"
    QUERY=""
    if [[ -z "$KEY" && -n "$SEL" ]]; then
        logger_info "50: Enter pressed -> use"
        logger_info "$F_PATH:$L_NUM"
        RECENT_RULES_FILE="$SL5NET_AURA_PROJECT_ROOT/data/_search_rules_state/.search_rules_recent_rules"
        mkdir -p "$(dirname "$RECENT_RULES_FILE")"
        { grep -vxF "$F_PATH:$L_NUM" "$RECENT_RULES_FILE" 2>/dev/null || true; printf '%s\n' "$F_PATH:$L_NUM"; } | tail -n 100 > "${RECENT_RULES_FILE}.tmp" && mv "${RECENT_RULES_FILE}.tmp" "$RECENT_RULES_FILE"
        QUERY=$(python3 "$SCRIPT_DIR/func/common/preview_rule.py" --extract "$F_PATH" "$L_NUM")
        logger_info "python3 '$SCRIPT_DIR/func/common/preview_rule.py' --extract '$F_PATH' '$L_NUM'"
        logger_info "56: DBG extract='$QUERY'"
        if [[ -n "$QUERY" ]]; then
            single_q="${QUERY%%$'\n'*}"
            { grep -vxF "$single_q" "$H_FILE" 2>/dev/null || true; printf '%s\n' "$single_q"; } > "${H_FILE}.tmp" && mv "${H_FILE}.tmp" "$H_FILE"
        fi
    fi
    if [[ -z "$QUERY" ]]; then
        logger_info "55: Ctrl+R pressed use typed query (QUERY_TYPED)"
        QUERY="$QUERY_TYPED"
    fi

    logger_info "65: final_query='$QUERY' py_exists=$(test -f "$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3" && echo yes || echo NO)"
    if [[ -n "$QUERY" ]]; then
        logger_info "67: Executing: $QUERY"
        run_palette_path="$SL5NET_AURA_PROJECT_ROOT/scripts/search_rules/run_palette_command.py"
        python3_path="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3"
        nohup "$python3_path" "$run_palette_path" "$QUERY" >> "$LOGFILE" 2>&1 &
        BG_PID=$!
        disown $BG_PID
        logger_info "72: DBG spawned pid=$BG_PID"
        exit 0
    fi
    logger_info "75: no query to execute"
    exit 0
fi


if [[ "$KEY" = "ctrl-n" ]]; then
    py_bin="$SL5NET_AURA_PROJECT_ROOT/.venv/bin/python3"
    [ -x "$py_bin" ] || py_bin="python3"
    BP_OUT=$("$py_bin" "$SCRIPT_DIR/func/common/create_blueprint_rule.py" "$QUERY_TYPED" "$CURRENT_SEARCH_LANGUAGE" "${AURA_ACTIVE_WINDOW_TITLE:-}" 2>> "$LOGFILE" || true)
    IFS=$'\t' read -r F_PATH L_NUM <<< "$BP_OUT"
fi

if [[ ( "$KEY" = "ctrl-e" && -n "$SEL" ) || ( "$KEY" = "ctrl-n" && -n "$F_PATH" ) ]]; then
    logger_info "178: ctrl-e entered editor='$PREFERRED_EDITOR' path='$F_PATH' line='$L_NUM'"
    if [[ "$PREFERRED_EDITOR" = "cudatext" ]]; then
      nohup "$PREFERRED_EDITOR" "$F_PATH@$L_NUM" >> "$LOGFILE" 2>&1 &
    elif [[ "$PREFERRED_EDITOR" = "xed" || "$PREFERRED_EDITOR" = "gedit" ]]; then
      nohup "$PREFERRED_EDITOR" "$F_PATH" "+$L_NUM" >> "$LOGFILE" 2>&1 &
    elif [[ "$PREFERRED_EDITOR" = "code" ]]; then
      nohup "$PREFERRED_EDITOR" -g "$F_PATH:$L_NUM" >> "$LOGFILE" 2>&1 &
    else
      nohup "$PREFERRED_EDITOR" "$F_PATH" --line="$L_NUM" >> "$LOGFILE" 2>&1 &
    fi
    
    logger_info "185: spawned pid=$!"
fi
