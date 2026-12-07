#!/bin/bash
# Kidney Care Finder explainer. Needs piper + Lessac (/tmp/voice/en-us-lessac-medium.onnx), ffmpeg, Playwright + Chrome,
# and the screenshots in img/ (copied to /tmp/kidney-care/img). Usage: ./make.sh [voice|anim|render|final]
set -e
HERE=$(cd "$(dirname "$0")" && pwd); D=/tmp/kidney-care; REPO=$(cd "$HERE/../../../.." && pwd)
VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}; OUT=$REPO/videos/kidney-care/kidney-care-finder-explainer
mkdir -p "$D/img"; cd "$D"; step=${1:-all}
if [ $step = all -o $step = voice ]; then
  cp "$HERE/script.txt" script.txt; cp "$HERE/tl.py" .; rm -f s*.wav; i=0
  while IFS= read -r l; do i=$((i+1)); echo "$l" | piper -m "$VOICE" -f s$i.wav 2>/dev/null; done < script.txt
  python3 tl.py; cp timeline.json "$HERE/"; fi
if [ $step = all -o $step = anim ]; then
  cp -f "$HERE"/img/*.png img/ 2>/dev/null || true
  cat "$HERE"/part_head.js "$HERE"/part_guide.js "$HERE"/part_helpers.js "$HERE"/part_scn.js "$HERE"/part_scenes.js > anim.html; cat "$HERE"/tail.js >> anim.html; fi
if [ $step = all -o $step = render ]; then (cd "$HERE" && python3 render.py); fi
if [ $step = all -o $step = final ]; then
  n=$(python3 -c "import json;print(len(json.load(open('timeline.json'))['scenes']))")
  : > list.txt; for i in $(seq 0 $((n-1))); do echo "file 'scene$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy silent.mp4
  ffmpeg -y -loglevel error -i silent.mp4 -i voice.wav -map 0:v -map 1:a \
    -vf "drawtext=text='© renalcarematters.com':x=w-tw-24:y=20:fontsize=20:fontcolor=white@0.9:box=1:boxcolor=0x1f3864@0.55:boxborderw=8" \
    -c:v libx264 -preset slow -crf 27 -tune stillimage -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart -shortest "$OUT.mp4"
  ffmpeg -y -loglevel error -ss 2.5 -i "$OUT.mp4" -frames:v 1 -q:v 3 "$OUT.jpg"
  python3 "$HERE/captions.py" "$OUT"
  ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT.mp4"; fi
