#!/usr/bin/env python3
"""Guides explainer (Dr. Rivero, Nov 29 2026): the "How to use the Guides" cartoon explainer (his avatar
in a lab coat, Ryan's voice) as a thumbnail card in the guides index hero, under the stats row. (The Atlas explainer
was removed everywhere at his request the same day; do not add it back.) Tapping it plays the
video full width in the video lightbox (explainer_embed.py); Share shares /watch/guides. Idempotent: the block
between the GUIDES-EXPLAINER markers is rewritten each run.

    python3 patch_guides_explainer.py
"""
import re
from pathlib import Path
import explainer_embed

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / "guides" / "index.html"
START, END = "<!-- GUIDES-EXPLAINER-START -->", "<!-- GUIDES-EXPLAINER-END -->"
BLOCK = (START + "\n<style id=\"gx-css\">.gx-wrap{display:flex;justify-content:center;margin:22px auto 0}"
         ".gx-wrap .xpl{margin:0}</style>\n<div class=\"gx-wrap\">\n"
         + explainer_embed.embed("guides", "guides-explainer") + "\n</div>\n" + END)



def main():
    t = PAGE.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: BLOCK, t, flags=re.S)
    if new == t and START not in t:
        anchor = re.search(r'(<div class="stats-row">.*?</div>\s*</div>)(\s*</div>\s*</div>\s*\n\s*<!-- CKD LIVE WIDGET -->)', t, re.S)
        assert anchor, "stats row not found"
        new = t[:anchor.end(1)] + "\n    " + BLOCK + t[anchor.end(1):]
    if new != t:
        PAGE.write_text(new, encoding="utf-8")
        print("guides/index.html: explainer card updated")
    else:
        print("guides/index.html: already current")


if __name__ == "__main__":
    main()
