#!/usr/bin/env python3
"""Build the search-first calculator library in place.

On every run, synchronize external_calculators.json cards, place Latest directly
below the hero and above quick views, and refresh asset fingerprints and counts.
The initial transformation also installs the category sidebar, search toolbar,
phone/tablet flyout, and About section. Library card markup is the no-JS view.

    python3 tools/calculators/build_calc_index.py
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset
from external_calculators import load_external_calculators
from html import escape
from build_calc_landing import compose

import hashlib
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
G = REPO / "guides"
SRC = OUT = G / "calculators.html"
ASSETS = {"css": REPO / "assets" / "calc-index.css", "js": REPO / "assets" / "calc-index.js"}
MARK = "<!-- CALC-V2-INDEX -->"


def cut(t: str, start: str, end: str, inclusive=True):
    i = t.find(start)
    if i < 0:
        sys.exit(f"anchor not found: {start[:60]}")
    j = t.find(end, i + len(start))
    if j < 0:
        sys.exit(f"end anchor not found: {end[:60]}")
    j += len(end)
    return t[:i] + t[j:], t[i:j]


def fingerprint() -> dict:
    out = {}
    for ext, src in ASSETS.items():
        raw = src.read_bytes()
        url = f"/assets/calc-index.{hashlib.sha1(raw).hexdigest()[:10]}.{ext}"
        dest = REPO / url.lstrip("/")
        if not dest.exists():
            dest.write_bytes(raw)
        for old in (REPO / "assets").glob(f"calc-index.*.{ext}"):
            if old != dest and len(old.name.split(".")) == 3:
                prune_asset(old)
        out[ext] = url
    return out


def refresh(t: str, urls: dict) -> str:
    """Every run: current asset fingerprints and the tool count (the number of distinct calculator cards)."""
    t = re.sub(r'<link rel="stylesheet" href="/assets/calc-index\.[0-9a-f]{10}\.css" id="cv-index-css">', f'<link rel="stylesheet" href="{urls["css"]}" id="cv-index-css">', t)
    t = re.sub(r'<script src="/assets/calc-index\.[0-9a-f]{10}\.js" id="cv-index-js" defer></script>', f'<script src="{urls["js"]}" id="cv-index-js" defer></script>', t)
    i = t.find('<div class="calc-results">')
    n = len(set(re.findall(r'<a class="related-card[^"]*" href="([^"]+)"', t[i:]))) if i >= 0 else 0
    t = re.sub(r'<span id="cv-total">\d+</span>', f'<span id="cv-total">{n}</span>', t)
    return t


def synchronize(t):
    """Refresh registered tools and keep Latest above quick views on every run."""
    t = re.sub(r'<!-- EXTERNAL-CALCULATOR-START -->.*?<!-- EXTERNAL-CALCULATOR-END -->\s*', '', t, flags=re.S)
    for row in load_external_calculators(REPO):
        url = escape(row['url'], quote=True)
        t = re.sub(r'<a class="related-card[^"\n]*" href="' + re.escape(url) + r'"[^>]*>.*?</a>\s*', '', t, flags=re.S)
        card = ('<!-- EXTERNAL-CALCULATOR-START -->\n'
                f'<a class="related-card has-thumb" href="{url}">\n'
                f'<div class="related-card-tag">{escape(row.get("tag", "Clinical tool"))}</div>\n'
                f'<div class="related-card-title">{escape(row["title"])}</div>\n'
                f'<div class="related-card-desc">{escape(row["description"])}</div>\n'
                '<div class="related-card-arrow">Open →</div>\n'
                f'<img class="related-card-thumb" src="{escape(row["thumbnail"], quote=True)}" alt="" loading="lazy" decoding="async">\n</a>\n<!-- EXTERNAL-CALCULATOR-END -->\n')
        pattern = r'(<section class="section" id="' + re.escape(row['category']) + r'".*?<div class="related-cards">\n)'
        t, n = re.subn(pattern, lambda m: m[1] + card, t, count=1, flags=re.S)
        if n != 1:
            raise ValueError(f'Unknown calculator category: {row["category"]}')
    if '<!-- LATEST-CALCS-START -->' in t:
        t, latest = cut(t, '<!-- LATEST-CALCS-START -->', '<!-- LATEST-CALCS-END -->')
        # Normalize only the whitespace at the insertion point for idempotence.
        t = re.sub(r'\s*(<div class="cv-quick")', lambda m: '\n' + latest + '\n' + m[1], t, count=1)
    return t


def main():
    t = SRC.read_text(encoding="utf-8")
    urls = fingerprint()
    if MARK in t:
        new = compose(refresh(synchronize(t), urls))
        if new != t:
            OUT.write_text(new, encoding="utf-8")
        print(f"calculators.html: {'updated' if new != t else 'unchanged'}")
        return

    # head: the layout's stylesheet and the pre-paint class (no layout shift)
    t = t.replace("</head>", MARK + f'\n<link rel="stylesheet" href="{urls["css"]}" id="cv-index-css">\n'
                  "<script>document.documentElement.classList.add('cv-index')</script>\n</head>", 1)

    # hero: pull out the long text, the Calculo button, the Guides link and the video (moved below the library)
    t, sub = cut(t, '<p class="hero-sub">', "</p>")
    t, purpose = cut(t, '<p class="hero-purpose">', "</p>")
    t, cta = cut(t, "<!-- CALC-APP-CTA-START -->", "<!-- CALC-APP-CTA-END -->")
    t, glink = cut(t, '<p style="margin:14px 0 0;font-size:.9rem;"><a href="/guides/" class="hero-xlink">', "</p>")
    t, xpl = cut(t, "<!-- CALCULO-EXPLAINER-START -->", "<!-- CALCULO-EXPLAINER-END -->")
    t, aud = cut(t, "<!-- AUDIENCE-BAR-START -->", "<!-- AUDIENCE-BAR-END -->")
    t, latest = cut(t, "<!-- LATEST-CALCS-START -->", "<!-- LATEST-CALCS-END -->")
    t, search = cut(t, '<div class="cf-search-wrap cf-search-top" role="search">', "</div>")
    search = search.replace('placeholder="Search 220+ calculators, e.g. eGFR, sodium, Kt/V…"',
                            'placeholder="Search calculators, e.g. eGFR, Kt/V, phosphate, ACR"')
    search = search.replace('<div class="cf-search-wrap cf-search-top"', '<div class="cf-search-wrap cf-search-top cv-search"')
    search = search.replace("</div>", '<kbd class="cv-kbd" aria-hidden="true">/</kbd><button type="button" class="cv-clear" aria-label="Clear search" hidden>×</button></div>')

    hero_new = (
        '<p class="cv-purpose">Every clinical calculator in one place: <span id="cv-total">273</span> tools, each with its formula, '
        'evidence and references. Nothing you enter leaves your device.</p>\n'
        + search + "\n"
        '<div class="cv-hero-row"><a class="cv-calculo" href="#calc-app"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="6" y="2" width="12" height="20" rx="2.5"/>'
        '<path d="M12 7v7"/><path d="m9 11 3 3 3-3"/></svg>Get Calculo offline</a>'
        '</div>\n')
    m = re.search(r'(<div class="rcm-share-slot" aria-hidden="true"></div><style id="rcm-share-slot-css">.*?</style>\n)', t, flags=re.S)
    if not m:
        sys.exit("share slot not found")
    t = t[:m.end()] + hero_new + t[m.end():]

    # role chips: the audience bar's own markup (ids kept, so its script and localStorage key keep working)
    a_style = re.search(r"<style>.*?</style>", aud, flags=re.S).group(0)
    a_row = re.search(r'<div class="cab-row" id="cab-row">.*?</div>', aud, flags=re.S).group(0)
    a_cap = re.search(r'<div class="cap-wrap" id="cap-wrap">.*?<div class="cap-row" id="cap-row"></div>\n  </div>', aud, flags=re.S).group(0)
    a_row = a_row.replace("I'm a:", "Highlight for:")

    # sidebar: Favorites moves to the quick chips
    t = re.sub(r'<button class="cf-btn" data-filter="favorites">.*?</button>\n', "", t, count=1)
    t = t.replace('<aside class="calc-filter">', '<aside class="calc-filter" id="cv-sheet-nav" aria-label="Categories">'
                  '<div class="cv-sheet-h"><span>Categories</span><button type="button" class="cv-sheet-x" aria-label="Close categories">×</button></div>', 1)
    t = t.replace('<div class="cf-heading">Categories</div>', '<div class="cf-heading">Browse by category</div>', 1)

    chips = ('<div class="cv-quick" role="tablist" aria-label="Quick views">'
             '<button type="button" class="cv-q active" data-q="all">All</button>'
             '<button type="button" class="cv-q" data-q="favorites">★ Favorites <span id="cv-fav-n">0</span></button>'
             '<button type="button" class="cv-q" data-q="recent">Recently used <span id="cv-rec-n">0</span></button>'
             '<button type="button" class="cv-cats-btn" id="cv-cats-btn" aria-expanded="false" aria-controls="cv-sheet-nav">'
             '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg>Categories</button></div>\n')
    toolbar = (
        '<div class="cv-main">\n<div class="cv-tb"><div class="cv-tb-l"><h2 id="cv-cat-name">All tools</h2><span class="cv-count" id="cv-count" aria-live="polite"></span>'
        '<button type="button" class="cv-rec-clear" id="cv-rec-clear" hidden>Clear</button></div>'
        '<div class="cv-tb-r"><button type="button" class="cv-side-toggle" id="cv-side-toggle" aria-expanded="true" title="Show or hide the categories">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M9 4v16"/></svg><span>Categories</span></button>'
        '<button type="button" class="cv-sort" id="cv-sort" aria-pressed="false" title="Sort A to Z">A–Z</button>'
        '<div class="cv-view" role="group" aria-label="Layout"><button type="button" data-v="grid" aria-pressed="true" title="Cards">'
        '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg><span>Cards</span></button>'
        '<button type="button" data-v="list" aria-pressed="false" title="List"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/></svg><span>List</span></button></div></div>\n'
        f'<div class="cv-roles">{a_row}</div></div>\n{a_cap}\n<div id="cv-grid" class="cv-grid"></div>\n')
    t = t.replace('<div class="calc-layout">', chips + '<div class="calc-layout">', 1)
    t = t.replace('<div class="calc-results">', toolbar + '<div class="calc-results">', 1)
    t = re.sub(r'(<div class="calc-no-results" id="calc-no-results">.*?</div>\n</div>\n)(</div>)', r'\1</div>\n\2', t, count=1, flags=re.S)

    # Latest is placed above quick views by synchronize(); About stays below.
    # same order build_calc_app.py writes (CTA before the Guides link, video right after it), so its re-runs are no-ops
    about = ('\n<div class="cv-below">\n' + latest + '\n<section class="cv-about container">\n<h2>About this library</h2>\n'
             '<div class="cv-about-text">' + sub + "\n" + purpose + "\n" + cta + "\n" + glink + "\n" + xpl + "\n</div>\n</section>\n</div>\n")
    t = t.replace('<div class="disclaimer">', about + '<div class="disclaimer">', 1)
    t = t.replace("</head>", a_style + "\n</head>", 1)

    # old index scripts replaced by assets/calc-index.js (filter/favorites, collapsible categories, group headings)
    t = re.sub(r"<script>\n\(function\(\)\{\n  const FAV_KEY='wgmr-calc-favs';.*?</script>\n", "", t, count=1, flags=re.S)
    t = re.sub(r"<script>\n/\* Collapsible categories \+ live counts.*?</script>\n", "", t, count=1, flags=re.S)
    t = re.sub(r'<script id="calc-groups-js">.*?</script>\n', "", t, count=1, flags=re.S)
    if "FAV_KEY='wgmr-calc-favs'" in t or "calc-groups-js" in t:
        sys.exit("old scripts still present")

    panel = ('<div class="cv-scrim" id="cv-scrim" hidden></div><div class="cv-sheet-scrim" id="cv-sheet-scrim" hidden></div>'
             '<div class="cv-panel" id="cv-panel" role="dialog" aria-modal="true" aria-labelledby="cv-p-title" hidden>'
             '<div class="cv-p-bar"><button type="button" class="cv-p-x" aria-label="Close">×</button>'
             '<span class="cv-p-title" id="cv-p-title"></span><a class="cv-p-open" href="#" target="_top">Full page</a></div>'
             '<div class="cv-p-load" aria-hidden="true"></div><iframe class="cv-p-frame" title="Calculator"></iframe></div>\n')
    i = t.rfind("</body>")
    t = t[:i] + panel + f'<script src="{urls["js"]}" id="cv-index-js" defer></script>\n' + t[i:]
    t = refresh(synchronize(t), urls)
    OUT.write_text(t, encoding="utf-8")
    print(f"transformed {OUT.relative_to(REPO)} ({len(t)//1024} KB)")


if __name__ == "__main__":
    main()
