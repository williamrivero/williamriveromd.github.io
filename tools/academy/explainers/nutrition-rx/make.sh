#!/bin/bash
# CKD Nutrition Calculator & Meal Planner explainer + Reel (Dec 13 2026). Needs piper + Lessac (en-us-lessac-medium.onnx from the
# rhasspy/piper v0.0.2 GitHub release) at $VOICE, ffmpeg, pdftoppm, Playwright + Chrome, the site at http://localhost:8765 for capture.
# Usage: ./make.sh [capture|voice|anim|render|final|reel]   (no argument = all, 16:9 + Reel)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); D=/tmp/nutrition-rx; REPO=$(cd "$HERE/../../../.." && pwd)
VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}; OUT=$REPO/videos/tools/nutrition-rx-explainer; ROUT=$REPO/videos/tools/nutrition-rx-reel
mkdir -p "$D/img" "$REPO/videos/tools"; cd "$D"; step=${1:-all}
if [ $step = all -o $step = capture ]; then python3 "$HERE/capture.py" "$D/img"
  for f in logo:rcm-primary-color logo-h:rcm-horizontal-reverse; do s="$REPO/brand/care-loop-v2/master/${f#*:}.svg"; vb=$(grep -o 'viewBox="0 0 [0-9.]* [0-9.]*"' "$s" | head -1 | tr -d '"' | cut -d' ' -f3,4)
    sed "0,/<svg /s//<svg width=\"${vb% *}\" height=\"${vb#* }\" /" "$s" > "img/${f%%:*}.svg"; done; fi
if [ $step = all -o $step = voice ]; then
  cp "$HERE/script.txt" "$HERE/tl.py" .; rm -f s*.wav; i=0
  while IFS= read -r l; do i=$((i+1)); echo "$l" | piper -m "$VOICE" --length_scale 0.92 -f s$i.wav 2>/dev/null; done < script.txt
  python3 tl.py; cp timeline.json "$HERE/"; fi
if [ $step = all -o $step = anim ]; then
  { cat "$HERE"/part_head.js; echo "var META = $(cat img/meta.json);"; cat "$HERE"/part_guide.js "$HERE"/part_caption.js "$HERE"/part_helpers.js "$HERE"/part_shots.js "$HERE"/part_scenes.js "$HERE"/tail.js; } > anim.html; fi
if [ $step = all -o $step = render ]; then (cd "$HERE" && python3 render.py); fi
mux() { # $1 = prefix (scene|reel), $2 = out base, $3 = font size
  n=$(python3 -c "import json;print(len(json.load(open('timeline.json'))['scenes']))")
  : > list.txt; for i in $(seq 0 $((n-1))); do echo "file '$1$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent-$1.mp4
  ffmpeg -y -loglevel error -i silent-$1.mp4 -i voice.wav -map 0:v -map 1:a \
    -vf "drawtext=text='© renalcarematters.com':x=w-tw-30:y=10:fontsize=$3:fontcolor=white@0.9:box=1:boxcolor=0x1f3864@0.55:boxborderw=8" \
    -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 128k -af loudnorm=I=-16:TP=-1.5 -movflags +faststart -shortest "$2.mp4"
  ffmpeg -y -loglevel error -ss 2.5 -i "$2.mp4" -frames:v 1 -q:v 3 "$2.jpg"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$2.mp4"; }
if [ $step = all -o $step = final ]; then mux scene "$OUT" 26; fi
if [ $step = all -o $step = reel ]; then (cd "$HERE" && python3 render.py reel); mux reel "$ROUT" 28; fi
