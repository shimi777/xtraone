#!/usr/bin/env bash
# Cut the web clips and stills for the "מהמגרש" section from the raw phone files in Photos-1-001/.
# Output (4:5, 576x720): field_play.mp4/.jpg, field_game.mp4/.jpg, field_talk.jpg
set -euo pipefail
cd "$(dirname "$0")"
SRC=Photos-1-001
V="-an -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 27 -preset slow -movflags +faststart"
FIT="scale=576:720:force_original_aspect_ratio=increase,crop=576:720"

# Ran dribbling alongside the kids (portrait source)
ffmpeg -loglevel error -y -ss 2 -t 6 -i $SRC/20261128_155156.mp4 -vf "$FIT,fps=30" $V field_play.mp4
# The kids' game, Ran feeding the ball (landscape source, crop around him and the kids)
ffmpeg -loglevel error -y -ss 0 -t 6 -i $SRC/20261128_154948.mp4 -vf "crop=ih*0.8:ih:iw*0.2:0,$FIT,fps=30" $V field_game.mp4
# Talk circle at the end of training (photo)
ffmpeg -loglevel error -y -i $SRC/20261128_155248.jpg -vf "$FIT" -q:v 4 field_talk.jpg
# Posters: the frame each clip opens on in the page before it plays
ffmpeg -loglevel error -y -ss 1 -i field_play.mp4 -frames:v 1 -q:v 4 field_play.jpg
ffmpeg -loglevel error -y -ss 0.2 -i field_game.mp4 -frames:v 1 -q:v 4 field_game.jpg
ls -la field_*
