#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"
cd "$repo_root"

out="docs/SCREENSHOTS.md"
tmp_file="$(mktemp)"
trap 'rm -f "$tmp_file"' EXIT

mapfile -t doc_files < <(
  find docs README.md -type f -name '*.md' \
    ! -path 'docs/SCREENSHOTS.md' \
    ! -path '*.i18n*' \
    ! -path '*/.*/*' \
    ! -path 'docs/archive/*' \
    ! -path 'docs/drafts/*' \
    2>/dev/null | LC_ALL=C sort || true
)

{
  echo "# Screenshots"
  echo ""
  echo "_Click any screenshot to view it full size._"
  echo ""
  find docs -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.gif' \) \
    ! -path '*.i18n*' \
    ! -path '*/.*/*' \
    | LC_ALL=C sort \
    | while IFS= read -r img; do
      rel="${img#docs/}"
      name="${img##*/}"
      alt="${name%.*}"
      label="${alt//_/ }"
      echo "### ${label}"
      echo ""
      echo "![${label}](${rel})"
      echo ""

      links=()
      for doc in "${doc_files[@]}"; do
        if grep -qF -- "$name" "$doc"; then
          if [[ "$doc" == docs/* ]]; then
            doc_rel="${doc#docs/}"
          else
            doc_rel="../${doc}"
          fi
          title="$(grep -m1 '^#[[:space:]]' "$doc" | sed -E 's/^#[[:space:]]+//' | tr -d '\r' || true)"
          if [ -z "$title" ]; then
            doc_base="${doc##*/}"
            title="${doc_base%.md}"
            title="${title//_/ }"
          fi
          links+=("[${title}](${doc_rel})")
        fi
      done

      if [ "${#links[@]}" -gt 0 ]; then
        joined="$(printf '%s, ' "${links[@]}")"
        echo "Used in: ${joined%, }"
        echo ""
      fi
    done
} > "$tmp_file"

if [ ! -f "$out" ] || ! cmp -s "$tmp_file" "$out"; then
  mv "$tmp_file" "$out"
fi
