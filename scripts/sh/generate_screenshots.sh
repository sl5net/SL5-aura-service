#!/usr/bin/env bash
set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
repo_root="$(cd "$script_dir/../.." && pwd)"
cd "$repo_root"

out="docs/SCREENSHOTS.md"
tmp_file="$(mktemp)"
trap 'rm -f "$tmp_file"' EXIT

{
  echo "# Screenshots"
  echo ""
  find docs -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.gif' \) \
    ! -path '*.i18n*' \
    ! -path '*/.*/*' \
    | LC_ALL=C sort \
    | while IFS= read -r img; do
      rel="${img#docs/}"
      name="${img##*/}"
      alt="${name%.*}"
      echo "![${alt}](${rel})"
      echo ""
    done
} > "$tmp_file"

if [ ! -f "$out" ] || ! cmp -s "$tmp_file" "$out"; then
  mv "$tmp_file" "$out"
fi
