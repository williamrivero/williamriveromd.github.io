#!/bin/bash
# lines.txt = id|text per scene (anim.js SCN ids); script.txt (plain, read by explainer_embed.py + build_watch_pages.py transcripts) is made from it.
# Med Scheduler explainer + Reel (re-cut Dec 13 2026). Needs piper + Lessac at $VOICE (rhasspy/piper v0.0.2 release), ffmpeg,
# Playwright + Chrome, pdftoppm, and the site served at http://localhost:8765 for capture. Work folder /tmp/msx.
# Usage: ./make.sh [capture|voice|anim|render|final|reel]   (no argument = all but reel)
set -e
HERE=$(cd "$(dirname "$0")" && pwd); D=/tmp/msx; REPO=$(cd "$HERE/../../../.." && pwd); OUT=${OUT:-$D/med-scheduler-explainer}
mkdir -p "$D/img" "$D/reel"; cd "$D"; step=${1:-all}
if [ $step = all -o $step = capture ]; then python3 "$HERE/capture.py" "$D/img"; fi
if [ $step = all -o $step = voice ]; then "$HERE/voice.sh" "$HERE/lines.txt" "$D"; cut -d"|" -f2- "$HERE/lines.txt" > "$HERE/script.txt"; cp timeline.json "$HERE/"; "$HERE/voice.sh" "$HERE/reel.txt" "$D/reel"; cp reel/timeline.json "$HERE/timeline-reel.json"; fi
if [ $step = all -o $step = anim -o $step = reel ]; then
  cp "$REPO/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" img/logo.svg; cp "$REPO/brand/care-loop-v2/apps/dosis-icon.svg" img/
  mk() { echo "<!DOCTYPE html><html><head><meta charset=\"utf-8\"><style>html,body{margin:0;background:#000}canvas{display:block;width:$1px;height:$2px}</style></head><body><canvas id=\"c\" width=\"$1\" height=\"$2\"></canvas><script>";
    echo "var META = $(cat img/meta.json);"; cat "$HERE/anim.js"; [ -n "$3" ] && cat "$HERE/$3"; echo '</script></body></html>'; }
  mk 1920 1080 > anim.html; mk 1080 1920 reel.js > anim-reel.html; fi
if [ $step = all -o $step = render ]; then python3 "$HERE/render.py" anim.html timeline.json 1920 1080 scene; fi
if [ $step = all -o $step = final ]; then (cd "$D" && "$HERE/final.sh" "$D" timeline.json voice.wav scene "$OUT" -16); fi
if [ $step = reel ]; then python3 "$HERE/render.py" anim-reel.html reel/timeline.json 1080 1920 reel/scene; "$HERE/final.sh" "$D" reel/timeline.json reel/voice.wav reel/scene "$D/med-scheduler-reel" -14; fi
