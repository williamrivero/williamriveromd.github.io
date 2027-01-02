#!/usr/bin/env python3
"""English subtitles (.vtt) -> tools/academy/explainers/<name>/script.txt, one sentence per line, for the transcripts of the
Taglish injection videos (Jan 2 2027). Usage: python3 tools/watch/vtt_script.py <file.vtt> <name>"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
t = Path(sys.argv[1]).read_text(encoding="utf-8")
lines = [l.strip() for l in t.splitlines() if l.strip() and "-->" not in l and l.strip() != "WEBVTT" and not l.strip().isdigit()]
s = re.sub(r"\s+", " ", " ".join(lines))
out = R / "tools/academy/explainers" / sys.argv[2] / "script.txt"
out.parent.mkdir(exist_ok=True)
sents = re.split(r"(?<=[.?!])\s+(?=[A-Z“])", s)
out.write_text("\n".join(sents) + "\n", encoding="utf-8")
print(out, len(sents), "sentences")
