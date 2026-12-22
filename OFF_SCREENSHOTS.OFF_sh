#!/usr/bin/env bash
out="docs/SCREENSHOTS.md"
echo "# Screenshots" > "$out"
echo "" >> "$out"

# Finde Bilder in docs, schließe Pfade mit '.i18n' ein
find docs -type f \( -iname '*.png' -o -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.gif' \) \
  ! -path '*/.*.i18n/*' \
  | sort \
  | while read -r img; do
    # relative Pfad für GitHub
    rel="${img#./}"
    echo "![Screenshot]($rel)" >> "$out"
    echo "" >> "$out"
done
