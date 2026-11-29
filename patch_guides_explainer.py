#!/usr/bin/env python3
"""Guides and Atlas explainers (Dr. Rivero): the "How to use the Guides" cartoon explainer (his avatar in a lab coat,
Ryan's voice; Nov 29 2026) as a thumbnail card in the guides index hero, under the stats row, and "How to use the
Nephrology Visual Atlas" (redone as a full walkthrough Nov 30 2026) in the Atlas header, under the search chips.
Tapping either plays the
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



ATLAS = ROOT / "guides" / "nephrology-atlas.html"
A_START, A_END = "<!-- ATLAS-EXPLAINER-START -->", "<!-- ATLAS-EXPLAINER-END -->"
A_BLOCK = (A_START + "\n<style id=\"ax-css\">.ax-wrap{margin:16px 0 0}.ax-wrap .xpl{margin:0}</style>\n<div class=\"ax-wrap\">\n"
           + explainer_embed.embed("atlas", "atlas-explainer") + "\n</div>\n" + A_END)


def atlas():
    t = ATLAS.read_text(encoding="utf-8")
    new = re.sub(re.escape(A_START) + r".*?" + re.escape(A_END), lambda m: A_BLOCK, t, flags=re.S)
    if new == t and A_START not in t:
        m = re.search(r'(<div class="al-chips"[^>]*>.*?</div>)(\s*</div>\s*<!-- ATLAS-HERO-STATS -->)', t, re.S)
        assert m, "atlas hero chips not found"
        new = t[:m.end(1)] + "\n      " + A_BLOCK + t[m.end(1):]
    if new != t:
        ATLAS.write_text(new, encoding="utf-8")
        print("guides/nephrology-atlas.html: explainer card updated")
    else:
        print("guides/nephrology-atlas.html: already current")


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
    atlas()


if __name__ == "__main__":
    main()
