#!/usr/bin/env bash
# Render instagram/html/*.html to exports/instagram/*.png (2x) and copy them to instagram/img/.
set -e
cd "$(dirname "$0")/.."
mkdir -p exports/instagram instagram/img
for f in instagram/html/*.html; do
  n=$(basename "$f" .html)
  if [[ $n == s* ]]; then h=960; else h=675; fi
  bash render.sh "$f" "instagram/$n.png" 540 $h >/dev/null
  cp "exports/instagram/$n.png" "instagram/img/$n.png"
done
ls exports/instagram | wc -l
