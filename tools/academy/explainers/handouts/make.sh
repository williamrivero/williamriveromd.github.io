#!/bin/bash
# Build this explainer end to end (Dec 8 2026). Needs piper + the Lessac model (en-us-lessac-medium.onnx, rhasspy/piper v0.0.2
# release) at $VOICE, ffmpeg, Playwright + Chrome, and the site served at http://localhost:8765 for capture.
# Usage: ./make.sh [capture|voice|anim|render|final]   (no argument = all)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); NAME=$(basename "$HERE"); D=/tmp/$NAME; REPO=$(cd "$HERE/../../../.." && pwd)
VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}; SEC=${SEC:-handouts}; OUT=$REPO/videos/$SEC/$NAME-explainer
mkdir -p "$D/img" "$REPO/videos/$SEC"; cd "$D"; step=${1:-all}
if [ $step = all -o $step = capture ]; then python3 "$HERE/capture.py" "$D/img"; fi
if [ $step = all -o $step = voice ]; then
  cp "$HERE/script.txt" "$HERE/tl.py" .; rm -f s*.wav; i=0
  while IFS= read -r l; do i=$((i+1)); echo "$l" | sed 's/Renal Care Matters dot com/Renal Care Matters dot com/' | piper -m "$VOICE" -f s$i.wav 2>/dev/null; done < script.txt
  python3 tl.py; cp timeline.json "$HERE/"; fi
if [ $step = all -o $step = anim ]; then
  { cat "$HERE"/part_head.js; echo "var META = $(cat img/meta.json);"; cat "$HERE"/part_guide.js "$HERE"/part_caption.js "$HERE"/part_helpers.js "$HERE"/part_shots.js "$HERE"/part_scenes.js "$HERE"/tail.js; } > anim.html; fi
if [ $step = all -o $step = render ]; then (cd "$HERE" && python3 render.py); fi
if [ $step = all -o $step = final ]; then
  n=$(python3 -c "import json;print(len(json.load(open('timeline.json'))['scenes']))")
  : > list.txt; for i in $(seq 0 $((n-1))); do echo "file 'scene$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
  ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -map 0:v -map 1:a \
    -vf "drawtext=text='© renalcarematters.com':x=w-tw-24:y=6:fontsize=18:fontcolor=white@0.9:box=1:boxcolor=0x1f3864@0.55:boxborderw=6" \
    -c:v libx264 -preset medium -crf 22 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart -shortest "$OUT.mp4"
  ffmpeg -y -loglevel error -ss 2.5 -i "$OUT.mp4" -frames:v 1 -q:v 3 "$OUT.jpg"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT.mp4"; fi
