#!/usr/bin/env bash
: "${TERM:=dumb}"
export TERM

# tools/search.sh
# Repository-wide search tool filtering ignored and deleted files with regex support.
# - MANDATORY SEARCH RULE: Always use the repository search script instead of custom grep commands:
#   tools/search.sh "search_string" [optional_path_prefix] [options]
#   Options available: -i, -E, -w, -a, -e <ext[,ext2]>, --all-ext, -c, -l, -C/-A/-B <N>.

set -euo pipefail


export TERM="${TERM:-dumb}" 

: "${TERM:=xterm-256color}"
export TERM


PROJECT_ROOT="$(git rev-parse --show-toplevel 2>/dev/null)" || {
  echo "Error: tools/search.sh must be run inside a git repository." >&2
  exit 1
}
cd "$PROJECT_ROOT"

# 3) Optional: try clear only if a terminal is attached
if [ -t 1 ]; then
  clear || true
fi


if [[ "$*" == *".github/workflows"* ]]; then
  set -- "$@" -e yml
fi



ORIG_ARGS=("$@")

GREP_FLAGS="-Hn"

MATCH_FLAGS=""
INCLUDE_DOC_SOURCES=false
ignore_comments=true
SEARCH_EXT="py"
ALL_EXT=false
FILES_ONLY=false
CONTEXT_FLAGS=""

show_usage() {
  cat <<'USAGE'
Usage: tools/search.sh PATTERN [PATH_PREFIX] [OPTIONS]
  PATTERN       Search string or regex pattern (required)
  PATH_PREFIX   Limit search to this path (default: '.')
Options:
  -i, --ignore-case          Case-insensitive search
  -E, --extended-regexp      Enable extended regex syntax
  -w, --word-regexp          Match whole words only
  -a, --all                  Include doc_sources directory (excluded by default)
  -e, --ext <ext>            Filter by specific file extension (default: py)
  --all-ext                  Search all file extensions
  -c, --include-comments     Also show matches that only occur in comments
                              (default: comment-only matches, e.g. shebang
lines, are stripped and hidden)
  -l, --files-with-matches   Print only matching filenames
  -C, --context <N>          Print N lines of output context
  -A, --after-context <N>    Print N lines of trailing context
  -B, --before-context <N>   Print N lines of leading context
Examples:
  ./tools/search.sh "def execute" scripts
  ./tools/search.sh "TODO" . -i
  ./tools/search.sh "class \w+Error" . -E
  ./tools/search.sh "bin/bash" scripts -e sh
  ./tools/search.sh "saved to" log -e log
grep "saved to" log/translate_md.log | tail -n 1
  ./tools/search.sh xvfb-run .github/workflows -e yml 
  ./tools/search.sh "pattern" . --all-ext
  ./tools/search.sh "bin/bash" scripts -e sh -c
  ./tools/search.sh "_windows" docs -e md -a
USAGE
}

# Options and positional args (PATTERN, PATH_PREFIX) may appear in any order,
# e.g. both `search.sh -i "TODO" .` and `search.sh "TODO" . -i` must work.
# We scan every argument instead of stopping at the first non-flag token,
# collecting positionals separately from flags.
POSITIONAL=()
while [[ $# -gt 0 ]]; do
  case "$1" in
    -i|--ignore-case) GREP_FLAGS="$GREP_FLAGS -i"; MATCH_FLAGS="$MATCH_FLAGS -i" ;;
    -E|--extended-regexp) GREP_FLAGS="$GREP_FLAGS -E"; MATCH_FLAGS="$MATCH_FLAGS -E" ;;
    -w|--word-regexp) GREP_FLAGS="$GREP_FLAGS -w"; MATCH_FLAGS="$MATCH_FLAGS -w" ;;
    -a|--all|--include-doc-sources) INCLUDE_DOC_SOURCES=true ;;
    -e|--ext) SEARCH_EXT="${2:?Provide extension for -e/--ext}"; shift ;;
    -e=*|--ext=*|ext=*) SEARCH_EXT="${1#*=}" ;;
    --all-ext|all_ext=true) ALL_EXT=true ;;
    -c|--include-comments) ignore_comments=false ;;
    -l|--files-with-matches) FILES_ONLY=true ;;
    -C|--context)
      val="${2:?Provide line count for -C/--context}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -C $val"; shift ;;
    -C=*|--context=*)
      val="${1#*=}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -C $val" ;;
    -A|--after-context)
      val="${2:?Provide line count for -A/--after-context}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -A $val"; shift ;;
    -A=*|--after-context=*)
      val="${1#*=}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -A $val" ;;
    -B|--before-context)
      val="${2:?Provide line count for -B/--before-context}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -B $val"; shift ;;
    -B=*|--before-context=*)
      val="${1#*=}"
      [[ "$val" =~ ^[0-9]+$ ]] || { echo "Invalid context count: $val" >&2; exit 1; }
      CONTEXT_FLAGS="$CONTEXT_FLAGS -B $val" ;;
    -[CAB][0-9]*) CONTEXT_FLAGS="$CONTEXT_FLAGS $1" ;;
    -h|--help) show_usage; exit 0 ;;
    --) shift
        while [[ $# -gt 0 ]]; do POSITIONAL+=("$1"); shift; done
        break
        ;;
    -[iEwacl][iEwacl]*)
      _flags="${1#-}"
      if [[ "$_flags" =~ ^[iEwacl]{2,}$ ]]; then
        shift
        for (( _flag_idx=${#_flags}-1; _flag_idx>=0; _flag_idx-- )); do
          set -- "-${_flags:_flag_idx:1}" "$@"
        done
        continue
      fi
      echo "Unknown option: $1" >&2; exit 1
      ;;
    -*) echo "Unknown option: $1" >&2; exit 1 ;;
    *) POSITIONAL+=("$1") ;;
  esac
  shift
done

PATTERN="${POSITIONAL[0]:?Provide search pattern or regex. Use -h for help.}"

# Replace a literal "\b8081\b" in the PATTERN variable with "8082"
PATTERN="${PATTERN//\\b8081\\b/8082}"

PREFIX="${POSITIONAL[1]:-.}"

clear
echo "$0 $(printf '%q ' "${ORIG_ARGS[@]}")" >&2
echo "→ pattern='$PATTERN' prefix='$PREFIX' flags='$GREP_FLAGS' ext='$SEARCH_EXT' all_ext='$ALL_EXT' comments='$([ "$ignore_comments" = "true" ] && echo ignored || echo included)' include_doc_sources='$INCLUDE_DOC_SOURCES' [help: -h]" >&2

#echo "→ pattern='$PATTERN' prefix='$PREFIX' flags='$GREP_FLAGS' ext='$SEARCH_EXT' all_ext='$ALL_EXT' ignore_comments='$ignore_comments' include_doc_sources='$INCLUDE_DOC_SOURCES' [help: -h]" >&2

#EXCLUDE_PAT="\.i18n|/__pycache__/|/\.venv/|/venv/"

EXCLUDE_PAT="\.i18n|/__pycache__/|/\.venv/|/venv/|\.idea"

if [ "$INCLUDE_DOC_SOURCES" = "false" ]; then
  EXCLUDE_PAT="$EXCLUDE_PAT|doc_sources"
fi

EXCLUDE_FILE_PAT='[^/]*(backup|BACKUP|draft)'

get_matched_files() {
  local target_prefix="$1"
  local exclude_opt="--exclude-standard"
  if [[ "$target_prefix" =~ ^(\./)?log ]]; then
    exclude_opt=""
  fi
  (git ls-files "$target_prefix" && git ls-files --others $exclude_opt -- "$target_prefix") | \
    grep -Ev "$EXCLUDE_PAT" || true
}

ALL_FILES=$(get_matched_files "$PREFIX")

if [ -z "$ALL_FILES" ] && [ ! -e "$PREFIX" ] && [[ "$PREFIX" != *"*"* ]]; then
  ALL_FILES=$(get_matched_files "$PREFIX*")
fi

if [ -z "$ALL_FILES" ]; then
  echo "Hint: No files matched path prefix '$PREFIX'. Ensure it is a valid directory or pattern (e.g. '$PREFIX*')." >&2
fi

EXCLUDED_COUNT=0
if [ -n "$ALL_FILES" ]; then
  EXCLUDED_COUNT=$(printf '%s\n' "$ALL_FILES" | grep -iE "$EXCLUDE_FILE_PAT" -c || true)
fi

if [ "$EXCLUDED_COUNT" -gt 0 ]; then
  echo "Excluded $EXCLUDED_COUNT backup/draft file(s) from search." >&2
fi

#TARGET_FILES=$( [ -n "$ALL_FILES" ] && printf '%s\n' "$ALL_FILES" | grep -viE "$EXCLUDE_FILE_PAT" || true )
#EXT_REGEX="${SEARCH_EXT//,/|}"
#  TARGET_FILES=$(printf '%s\n' "$TARGET_FILES" | grep -E "\.(${EXT_REGEX})$" || true)
#if [ "$ALL_EXT" = "false" ] && [ -n "$TARGET_FILES" ]; then
#  TARGET_FILES=$(printf '%s\n' "$TARGET_FILES" | grep -E "\.${SEARCH_EXT}$" || true)
#fi

TARGET_FILES=$( [ -n "$ALL_FILES" ] && printf '%s\n' "$ALL_FILES" | grep -viE "$EXCLUDE_FILE_PAT" || true )
if [ "$ALL_EXT" = "false" ] && [ -n "$TARGET_FILES" ]; then
  EXT_REGEX="${SEARCH_EXT//,/|}"
  TARGET_FILES=$(printf '%s\n' "$TARGET_FILES" | grep -E "\.(${EXT_REGEX})$" || true)
fi



# Runs "grep -E"; if the pattern is not valid extended regex (grep exit code 2),
# warns once per script run and retries with "grep -F" (fixed string) instead.
# Usage: grep_fallback "<grep_flags>" "<pattern>" ["<file>"]
# Without <file>, reads the search input from stdin.
GREP_FALLBACK_WARNED=false
grep_fallback() {
  local flags="$1" pat="$2" file="${3:-}"
  local input out status
  if [ -n "$file" ]; then
    out=$(grep $flags -E -- "$pat" "$file" 2>/dev/null)
  else
    input=$(cat)
    out=$(printf '%s\n' "$input" | grep $flags -E -- "$pat" 2>/dev/null)
  fi
  status=$?
  if [ "$status" -eq 2 ]; then
    if [ "$GREP_FALLBACK_WARNED" = "false" ]; then
      echo "Warning: pattern '$pat' is not valid extended regex (-E). Falling back to fixed-string search (-F)." >&2
      GREP_FALLBACK_WARNED=true
    fi
    if [ -n "$file" ]; then
      grep $flags -F -- "$pat" "$file" 2>/dev/null
    else
      printf '%s\n' "$input" | grep $flags -F -- "$pat" 2>/dev/null
    fi
    return 0
  fi
  [ "$status" -eq 0 ] && printf '%s\n' "$out"
  return 0
}
do_search() {
  local cur_pat="$1"
  printf '%s\n' "$TARGET_FILES" | \
    while IFS= read -r f; do
      [ -n "$f" ] && [ -f "$f" ] && grep_fallback "$GREP_FLAGS" "$cur_pat" "$f"
    done
}

FINAL_PATTERN="$PATTERN"
if [ "$FILES_ONLY" = "true" ]; then
  if [ "$ignore_comments" = "true" ]; then
    matches=$(do_search "$PATTERN" \
    | sed 's/[[:space:]]*#.*$//' \
    | grep_fallback "$MATCH_FLAGS" "$PATTERN" \
    | sed -E 's/:[0-9]+:.*$//' \
    | awk '!seen[$0]++' \
    | { head -n 201; } || true )
  else
    matches=$(do_search "$PATTERN" \
    | sed -E 's/:[0-9]+:.*$//' \
    | awk '!seen[$0]++' \
    | { head -n 201; } || true )
  fi
elif [ "$ignore_comments" = "true" ]; then
  matches=$(do_search "$PATTERN" \
  | sed 's/[[:space:]]*#.*$//' \
  | grep_fallback "$MATCH_FLAGS" "$PATTERN" \
  | { head -n 201; } || true )
else
  matches=$( { do_search "$PATTERN" | head -n 201; } || true )
fi

count=$(echo -n "$matches" | grep -c '^' || true)

if [ "$count" -eq 0 ]; then
  echo "nothing found" >&2
  exit 0
fi

if [ "$FILES_ONLY" = "false" ] && [ "$count" -gt 29 ] && [[ "$GREP_FLAGS" != *"-w"* && "$PATTERN" != *"\\b"* ]]; then
  
#  REFINED_PATTERN="\\b${PATTERN}\\b"
#
#  refined_matches=$( { do_search "$REFINED_PATTERN" | head -n 201; } || true )

  REFINED_PATTERN="\\b(${PATTERN})\\b"

  if [ "$ignore_comments" = "true" ]; then
    refined_matches=$(do_search "$REFINED_PATTERN" | sed 's/[[:space:]]*#.*$//' | grep_fallback "$MATCH_FLAGS" "$REFINED_PATTERN" | { head -n 201; } || true)
  else
    refined_matches=$( { do_search "$REFINED_PATTERN" | head -n 201; } || true )
  fi
  
  refined_count=$(echo -n "$refined_matches" | grep -c '^' || true)

  echo "⚠️⚠️Results exceeded 29 lines. Automatically refining pattern with word boundaries: '$REFINED_PATTERN'..." >&2

  if [ "$refined_count" -gt 0 ]; then
    matches="$refined_matches"
    count="$refined_count"
    FINAL_PATTERN="$REFINED_PATTERN"
  fi
fi

#if [ "$count" -gt 29 ]; then
#  echo "Results still exceed 29 lines. Truncating output to top 29 matches:" >&2
#  echo "$matches" | head -n 29
#else
#  echo "count = $count"
#  echo "$matches"
#  if [ "$count" -eq 1 ]; then
#    match_file=$(echo "$matches" | cut -d: -f1)
#    echo "grep -n -C 5 \"$PATTERN\" '$match_file'"
#  fi
#fi

if [ "$FILES_ONLY" = "false" ] && [ -n "$CONTEXT_FLAGS" ] && [ "$count" -le 29 ]; then
  context_matches=$(printf '%s\n' "$matches" | sed -E 's/:[0-9]+:.*$//' | awk '!seen[$0]++' | \
    while IFS= read -r f; do
      [ -n "$f" ] && [ -f "$f" ] && grep_fallback "$GREP_FLAGS $CONTEXT_FLAGS" "$FINAL_PATTERN" "$f"
    done)
  formatted_matches=$(printf '%s\n' "$context_matches" | sed -E 's/^([^:]+:[0-9]+):/\1 /')
else
  formatted_matches=$(echo "$matches" | sed -E 's/^([^:]+:[0-9]+):/\1 /')
fi

if [ "$count" -gt 29 ]; then
  echo "Results still exceed 29 lines. Truncating output to top 29 matches:" >&2
  echo "$formatted_matches" | head -n 29
else
  echo "count = $count"
  echo "$formatted_matches"
  if [ "$count" -eq 1 ] && [ "$FILES_ONLY" = "false" ] && [ -z "$CONTEXT_FLAGS" ]; then
    match_file=$(echo "$matches" | cut -d: -f1)
    echo "grep -n -C 5 \"$PATTERN\" '$match_file'"
  fi
fi


echo '___________________________________________'
