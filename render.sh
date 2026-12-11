#!/usr/bin/env bash
# Render an HTML page to PNG at 2x with headless Edge.
# Usage: bash render.sh <html-file relative to project> <png name in exports/> <css-width> <css-height>
# Edge's launcher returns before the screenshot is written, so wait for the file.
set -uo pipefail
cd "$(dirname "$0")"
EDGE="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
root="$(pwd -W)"
rm -f "exports/$2"
taskkill //F //IM msedge.exe >/dev/null 2>&1
"$EDGE" --headless --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
  --virtual-time-budget=8000 --window-size="$3,$4" \
  "--screenshot=${root}\\exports\\$2" "file:///${root}/$1" >/dev/null 2>&1
for _ in $(seq 1 40); do
  [ -s "exports/$2" ] && break
  read -t 0.5 < /dev/zero 2>/dev/null || ping -n 1 -w 500 127.255.255.255 >/dev/null 2>&1
done
ls -la "exports/$2"
