#!/usr/bin/env bash
# Render the brand-kit application files to PNG (2x) and collect them in logos/one/png.
# Usage: bash logos/render_one.sh      (run build_one.py first)
set -uo pipefail
cd "$(dirname "$0")/.."
mkdir -p exports/one logos/one/png
while read -r name w h; do
  bash render.sh "logos/one/apps/$name.html" "one/$name.png" "$w" "$h" >/dev/null
  cp "exports/one/$name.png" "logos/one/png/$name.png"
done <<LIST
ig-post 540 540
ig-offer 540 540
ig-story 540 960
card-front 525 325
card-back 525 325
sticker 520 520
LIST
cp exports/logos/avatar-loop-1024.png logos/one/png/avatar.png
ls -la logos/one/png
