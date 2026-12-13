#!/bin/bash
# voice.sh <script.txt> <work dir>: Piper Lessac each line (length_scale 0.92) -> s1..sN.wav, then tl.py -> timeline.json + voice.wav
set -e; HERE=$(cd "$(dirname "$0")" && pwd); S=$(realpath "$1"); D=$2; VOICE=${VOICE:-/tmp/voice/en-us-lessac-medium.onnx}
mkdir -p "$D"; cd "$D"; rm -f s*.wav; i=0
while IFS='|' read -r id l; do i=$((i+1)); echo "$l" | piper -m "$VOICE" --length_scale 0.92 -f s$i.wav 2>/dev/null; done < "$S"
python3 "$HERE/tl.py" "$S"
