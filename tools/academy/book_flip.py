#!/usr/bin/env python3
"""Book flip for the Academy hero (Dec 7 2026, Dr. Rivero: "Apply book flip to the right panel hero animation for the
learning tracks" on /academy/).

Replaces the hero's right panel (the "Your learning path" preview card) with a small 3D book: one two-page spread per
learning track (Nursing, Physicians, Technicians, Ancillary staff, Administrative staff, Patients & care partners).
The left page carries the track's picture, name and course count; the right page its title, blurb, first courses and
"Open track". Both pages of a spread are links to that track in the Tracks section.

The book is a stack of leaves (CSS 3D, transform only): leaf j has the right page of track j on its front and the left
page of track j+1 on its back, so turning a leaf turns one real page. academy-landing.js turns it from the hero's role
reel (one timer, 7 s a track), so the reel, the count tiles and the book always show the same track. Panel controls:
previous / next, Pause, arrow keys, swipe on touch screens. Pages not showing are `inert`.

Still (open book, no auto-turn, page changes without the turn): reduced motion, Dim, E-paper, data saver, the hero's
"Pause hero effects" button, a hidden tab or the hero off screen; print shows the open spread flat.

Data comes from the page's own #rca-data JSON (built from the course directory), so counts never drift.
Run from the repository root (idempotent):  python3 tools/academy/book_flip.py   (--check exits 1 when stale)
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "academy/index.html"
START, END = "<!-- BOOKFLIP-START -->", "<!-- BOOKFLIP-END -->"

# Track picture (24-unit line icons from the course directory) and page accent, per family.
ART = {
    "nursing": ("#1a7f78", '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/><path d="M12 9v5"/><path d="M9.5 11.5h5"/>'),
    "physicians": ("#2a4a86", '<path d="M6 3v6a6 6 0 0 0 12 0V3"/><path d="M12 15v2a4 4 0 0 0 8 0v-3"/><circle cx="20" cy="12" r="2"/>'),
    "technicians": ("#b4541a", '<circle cx="12" cy="12" r="3"/><path d="M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1"/>'),
    "ancillary": ("#2e6b3e", '<circle cx="7" cy="6" r="2.5"/><circle cx="17" cy="6" r="2.5"/><path d="M3 20v-4a4 4 0 0 1 4-4M21 20v-4a4 4 0 0 0-4-4"/><path d="M9 15h6M12 12v6"/>'),
    "administrative": ("#6b46c1", '<path d="M3 21h18"/><path d="M4 10h16"/><path d="M12 3l8 5H4z"/><path d="M6 10v9M10 10v9M14 10v9M18 10v9"/>'),
    "patients": ("#a3315f", '<circle cx="8" cy="7" r="2.5"/><circle cx="16" cy="7" r="2.5"/><path d="M3 20v-2a5 5 0 0 1 5-5h1"/><path d="M21 20v-2a5 5 0 0 0-5-5h-1"/><path d="M12 20s-3-1.8-3-4a1.6 1.6 0 0 1 3-.9 1.6 1.6 0 0 1 3 .9c0 2.2-3 4-3 4z"/>'),
}
SHOWN = 4  # courses listed on a right page (phones show 3)


def left_page(d, i, n):
    e = html.escape
    color, icon = ART[d["key"]]
    unit = "course" if d["count"] == 1 else "courses"
    return (f'<a class="bkf-page bkf-l" href="#{e(d["anchor"])}" style="--bk:{color}" tabindex="-1" aria-hidden="true">'
            f'<span class="bkf-no">Track {i + 1:02d} / {n:02d}</span>'
            f'<span class="bkf-art"><svg viewBox="0 0 24 24">{icon}</svg></span>'
            f'<span class="bkf-name">{e(d["label"])}</span>'
            f'<span class="bkf-count"><b>{d["count"]}</b> {unit}</span></a>')


def right_page(d, i, n):
    e = html.escape
    color, _ = ART[d["key"]]
    names = [x["name"] for x in d["links"]]
    items = "".join(f"<li>{e(x)}</li>" for x in names[:SHOWN])
    # Phones list three courses, wider screens four: the "+ N more" line carries both counts.
    wide, narrow = len(names) - SHOWN, len(names) - (SHOWN - 1)
    more = (f'<li class="bkf-more{"" if wide > 0 else " bkf-nw"}"><span class="bkf-mw">+ {wide} more</span>'
            f'<span class="bkf-mn">+ {narrow} more</span></li>') if narrow > 0 else ""
    return (f'<a class="bkf-page bkf-r" href="#{e(d["anchor"])}" style="--bk:{color}" '
            f'aria-label="Track {i + 1} of {n}: {e(d["label"])}, {d["count"]} {"course" if d["count"] == 1 else "courses"}. Open this track">'
            f'<span class="bkf-kick">{e(d["label"])}</span><span class="bkf-title">{e(d["title"])}</span>'
            f'<span class="bkf-desc">{e(d["desc"])}</span><ul class="bkf-list">{items}{more}</ul>'
            f'<span class="bkf-open">Open track →</span><span class="bkf-folio">{2 * i + 2}</span></a>')


def render(data):
    n = len(data)
    leaves = []
    for j in range(n - 1):
        leaves.append(f'<div class="bkf-leaf" data-leaf="{j}" style="--j:{j}">'
                      f'<div class="bkf-face bkf-front">{right_page(data[j], j, n)}</div>'
                      f'<div class="bkf-face bkf-back">{left_page(data[j + 1], j + 1, n)}</div></div>')
    first = data[0]
    return (f'{START}<div><div class="rca-visual bkf" role="region" aria-roledescription="carousel" '
            f'aria-label="Book of learning tracks, {n} tracks" data-tracks="{n}">'
            '<div class="rca-visual-head"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" width="136" height="40" alt="Renal Care Matters">'
            '<span>THE BOOK OF TRACKS</span></div>'
            '<div class="bkf-stage"><div class="bkf-book">'
            f'<div class="bkf-base bkf-base-l">{left_page(first, 0, n)}</div>'
            f'<div class="bkf-base bkf-base-r">{right_page(data[-1], n - 1, n)}</div>'
            f'{"".join(leaves)}<span class="bkf-spine" aria-hidden="true"></span></div></div>'
            '<div class="bkf-foot"><button type="button" class="bkf-btn bkf-prev" aria-label="Previous track">←</button>'
            f'<span class="bkf-pos" aria-hidden="true"><span class="bkf-at">01</span> / {n:02d}</span>'
            '<button type="button" class="bkf-btn bkf-next" aria-label="Next track">→</button>'
            '<button type="button" class="bkf-pause" aria-pressed="false" hidden><svg class="bkf-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="bkf-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="bkf-lbl">Pause</span></button>'
            '<i class="bkf-timer" aria-hidden="true"></i></div></div>'
            f'<p class="rca-caption">{n} tracks, one book. Turn the page to find your role, then open its track.</p></div>{END}')


def patch(s):
    data = json.loads(re.search(r'<script type="application/json" id="rca-data">(.*?)</script>', s, re.S).group(1))
    block = render(data)
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, count=1, flags=re.S)
    else:
        s, k = re.subn(r'<div><div class="rca-visual">.*?<p class="rca-caption">.*?</p></div>', lambda _: block, s, count=1, flags=re.S)
        assert k == 1, "Academy hero right panel not found"
    # Version the landing assets by content (same scheme as build_landing.py).
    for ext in ("css", "js"):
        v = hashlib.sha256((ROOT / f"assets/academy-landing.{ext}").read_bytes()).hexdigest()[:10]
        s = re.sub(r'(/assets/academy-landing\.' + ext + r')\?v=[0-9a-f]+', r'\1?v=' + v, s)
    return s


if __name__ == "__main__":
    old = PAGE.read_text()
    new = patch(old)
    if "--check" in sys.argv:
        sys.exit(1 if new != old else 0)
    if new != old:
        PAGE.write_text(new)
    print("Academy book flip:", "updated" if new != old else "current")
