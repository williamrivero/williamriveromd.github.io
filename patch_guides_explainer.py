#!/usr/bin/env python3
"""Guides, Journal Club and Atlas explainers (Dr. Rivero): the "How to use the Guides" cartoon explainer (his avatar in a lab coat,
Ryan's voice; Nov 29 2026) as a thumbnail card in the guides index hero, under the stats row, and "How to use the
Nephrology Visual Atlas" (redone as a full walkthrough Nov 30 2026), now on the Atlas landing page /atlas/.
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
BLOCK = (START + "\n<style id=\"gx-css\">.gx-wrap{display:flex;justify-content:flex-start;margin:22px 0 0}"
         ".gx-wrap .xpl{margin:0}#gl-landing .gx-wrap .xpl-share{font:700 12.5px/1 Inter,system-ui,sans-serif;padding:7px 12px}"
         "#gl-landing .gx-wrap a:hover{text-decoration:none}</style>\n<div class=\"gx-wrap\">\n"
         + explainer_embed.embed("guides", "guides-explainer") + "\n</div>\n" + END)



ATLAS = ROOT / "guides" / "nephrology-atlas-illustrations.html"
A_START, A_END = "<!-- ATLAS-EXPLAINER-START -->", "<!-- ATLAS-EXPLAINER-END -->"
A_BLOCK = (A_START + "\n<style id=\"ax-css\">.ax-wrap{margin:16px 0 0}.ax-wrap .xpl{margin:0}</style>\n<div class=\"ax-wrap\">\n"
           + explainer_embed.embed("atlas", "atlas-explainer") + "\n</div>\n" + A_END)


def atlas():
    """The Atlas explainer moved to the Atlas landing page /atlas/ (Nov 30 2026; tools/atlas/build_atlas_home.py writes
    it there). Remove the old copy from the Illustrations header."""
    t = ATLAS.read_text(encoding="utf-8")
    new = re.sub(r"\n?\s*" + re.escape(A_START) + r".*?" + re.escape(A_END), "", t, flags=re.S)
    if new != t:
        ATLAS.write_text(new, encoding="utf-8")
        print("guides/nephrology-atlas-illustrations.html: explainer card moved to /atlas/")
JC = ROOT / "journal-club" / "index.html"
J_START, J_END = "<!-- JC-EXPLAINER-START -->", "<!-- JC-EXPLAINER-END -->"
J_BLOCK = (J_START + "\n<style id=\"jx-css\">.jx-wrap{margin:18px 0 0}.jx-wrap .xpl{margin:0}</style>\n<div class=\"jx-wrap\">\n"
           + explainer_embed.embed("journal-club", "jc-explainer") + "\n</div>\n" + J_END)


def journal_club():
    """The Journal Club explainer card (Nov 30 2026, Dr. Rivero): in the hero, under the stats row."""
    t = JC.read_text(encoding="utf-8")
    new = re.sub(re.escape(J_START) + r".*?" + re.escape(J_END), lambda m: J_BLOCK, t, flags=re.S)
    if new == t and J_START not in t:
        anchor = t.index('</div></section>', t.index('<div class="w-stats">'))
        new = t[:anchor] + "\n" + J_BLOCK + "\n" + t[anchor:]
    if new != t:
        JC.write_text(new, encoding="utf-8")
        print("journal-club/index.html: explainer card updated")
    else:
        print("journal-club/index.html: already current")


def main():
    t = PAGE.read_text(encoding="utf-8")
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: BLOCK, t, flags=re.S)
    if new == t and START not in t and '<div class="gl-actions">' in t:   # in the hero, under its buttons (Dec 8 2026)
        j = t.index("</div>", t.index('<div class="gl-actions">')) + 6
        new = t[:j] + "\n" + BLOCK + "\n" + t[j:]
    elif new == t and START not in t:
        anchor = re.search(r'(<div class="stats-row">.*?</div>\s*</div>)(\s*</div>\s*</div>\s*\n\s*<!-- CKD LIVE WIDGET -->)', t, re.S)
        assert anchor, "stats row not found"
        new = t[:anchor.end(1)] + "\n    " + BLOCK + t[anchor.end(1):]
    if new != t:
        PAGE.write_text(new, encoding="utf-8")
        print("guides/index.html: explainer card updated")
    else:
        print("guides/index.html: already current")
    atlas()
    journal_club()


if __name__ == "__main__":
    main()
