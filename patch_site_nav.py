#!/usr/bin/env python3
"""
patch_site_nav.py: the site navigation bar, site-wide (Nov 26 2026, Dr. Rivero).

1. Link ORDER in every <nav class="header-nav">, following the menu groups (Dr. Rivero, Nov 28 2026:
   HOME · LEARN · BROADEN · ASSESS · EXPLORE):
       (HOME brand) · ACADEMY · PHYSIOLOGY · ATLAS · GUIDES · DRUGS · CALCULATORS · ABOUT
   Each page keeps its own href spelling and its is-current marker; a missing standard link
   is added (root-relative href). Unknown links are kept, after the standard ones.
2. Phone menu: writes assets/site-nav.<hash>.js from the source assets/site-nav.js (prunes old
   copies) and puts ONE synchronous tag right after </nav> inside the header:
       <script src="/assets/site-nav.<hash>.js"></script>
   On screens up to 640 px wide the script swaps the row for a Menu button (top left) with a
   grouped dropdown; wider screens keep the row. Synchronous on purpose: it runs before the
   header paints, so there is no layout shift. If it fails to load, the row stays.

Covers *.html in the repo root, guides/, academy/ and drugs/ (incl. supplements/, category/).
generate_drug_pages.py imports NAV_ORDER / script_tag() from here, so regenerated drug pages
match. The sitemap workflow runs this on every push. Idempotent.

Usage:
    python3 patch_site_nav.py             # write
    python3 patch_site_nav.py --dry-run   # count changes only
    python3 patch_site_nav.py --check     # exit 1 if any page is out of date (no writes)
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[0]))
from tools.asset_retention import prune_asset
import argparse
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from patch_clean_links import clean_url  # noqa: E402
SRC = ROOT / "assets" / "site-nav.js"

# key, label, default href (used only when a page lacks that link). Clean URLs (Dec 7 2026): Cloudflare Pages
# 308-redirects /x.html to /x, so reorder() also strips ".html" from the standard links it keeps.
NAV_ORDER = [
    ("academy", "ACADEMY", "/academy/"),
    ("physiology", "PHYSIOLOGY", "/guides/kidney-physiology"),
    ("atlas", "ATLAS", "/atlas/"),
    ("guides", "GUIDES", "/guides/"),
    ("drugs", "DRUGS", "/drugs/"),
    ("calculators", "CALCULATORS", "/guides/calculators"),
    ("about", "ABOUT", "/about"),
]
RANK = {k: i for i, (k, _, _) in enumerate(NAV_ORDER)}

HEADER_RE = re.compile(r'(<header class="site-header(?: [^"]*)?"[^>]*>)(.*?)(</header>)', re.S)
NAV_RE = re.compile(r'(<nav class="header-nav"[^>]*>)(.*?)(</nav>)', re.S)
A_RE = re.compile(r'<a\b[^>]*>.*?</a>', re.S)
TAG_RE = re.compile(r'\s*<script src="/assets/(?:finder-)?site-nav\.[0-9a-f]+\.js"( defer)?></script>')


AIDS = ROOT / "assets" / "nav-aids.js"


def aids_name() -> str:
    """Navigation aids (Dec 8 2026): site-nav.js loads assets/nav-aids.<hash>.js; its name replaces __NAV_AIDS__."""
    return "nav-aids." + hashlib.sha1(AIDS.read_bytes()).hexdigest()[:10] + ".js"


def asset_bytes() -> bytes:
    return SRC.read_bytes().replace(b"__NAV_AIDS__", aids_name().encode())


def asset_hash() -> str:
    return hashlib.sha1(asset_bytes()).hexdigest()[:10]


def asset_name() -> str:
    return f"site-nav.{asset_hash()}.js"


def script_tag() -> str:
    return f'<script src="/assets/{asset_name()}"></script>'


def finder_script_tag() -> str:
    # Kidney Care Finder pages (Dec 11 2026): the SAME site-nav.<hash>.js as every page, loaded deferred so the
    # Finder's critical type and map layout paint first. The old separate fork (assets/finder-site-nav.js) drifted
    # from site-nav.js and left the map page with a stale menu; it is retired.
    return script_tag().replace('"></script>', '" defer></script>')


def key_of(href: str):
    h = re.sub(r'[#?].*$', '', href)
    h = re.sub(r'^https?://(www\.)?renalcarematters\.com', '', h)
    base = h.rstrip('/').split('/')[-1].replace('.html', '')
    if base.startswith('calc'):  # calculators.html / calc-*.html
        return 'calculators'
    if base == 'kidney-physiology' or base.startswith('normal-kidney-physiology'):
        return 'physiology'
    if base in ('nephrology-atlas', 'nephrology-atlas-3d', 'nephrology-atlas-illustrations') or re.search(r'(^|/)atlas/?$', h):
        return 'atlas'
    if base == 'about':
        return 'about'
    if re.search(r'(^|/)guides/?$', h) or h in ('guides', '/guides/index.html'):
        return 'guides'
    if re.search(r'(^|/)drugs/?$', h) or h.endswith('/drugs/index.html'):
        return 'drugs'
    if re.search(r'(^|/)academy/?$', h) or h.endswith('/academy/index.html'):
        return 'academy'
    return None


def reorder(nav_inner: str) -> str:
    anchors = A_RE.findall(nav_inner)
    known, other, seen = [], [], set()
    for a in anchors:
        m = re.search(r'href="([^"]*)"', a)
        k = key_of(m.group(1)) if m else None
        if k and k not in seen:
            seen.add(k)
            if k == 'atlas':   # the Atlas row link opens the landing page (/atlas/, Nov 30 2026)
                a = re.sub(r'href="[^"]*nephrology-atlas(\.html)?"', 'href="/atlas/"', a)
            a = re.sub(r'href="([^"]*)"', lambda h: 'href="' + clean_url(h.group(1)) + '"', a, count=1)
            known.append((RANK[k], a))
        else:
            other.append(a)
    for k, label, href in NAV_ORDER:
        if k not in seen:
            known.append((RANK[k], f'<a href="{href}">{label}</a>'))
    known.sort(key=lambda t: t[0])
    return "".join(a for _, a in known) + "".join(other)


def patch_text(text: str, tag: str):
    # Standalone printable tools without shared navigation still use the same floating shape.
    floating = '#darkToggle:not(.toggle-btn),#darkToggleF,#darkToggle2,#floatDarkBtn,#dark-toggle,.float-controls .float-btn,.float-controls-left .float-btn,.rcm-lf-main,.print-btn,.dl-fab,.scroll-top-btn,.rcm-srch-fab,.rcn-fab,.rcf-fab,.sc-fab,.atl-theme,.atl-x'
    fallback = '<style id="rcm-floating-shape">html body :is(' + floating + '){border-radius:12px!important}@media(max-width:640px){html body :is(.sch-tab,.pa-tab,.ca-tab,.at-tab,.dd-app-tab,.erd-tab){border-radius:12px!important}}</style>'
    header = HEADER_RE.search(text)
    nav = NAV_RE.search(header.group(2)) if header else None
    shape_re = r'<style id="rcm-floating-shape">.*?</style>'
    if (not nav or 'href=' not in nav.group(2)) and re.search(r'<(?:button|a)\b[^>]*class="[^"]*\b(?:float-btn|print-btn|scroll-top-btn)\b', text):
        # Keep its position: calculator UI generation also inserts a block before </head>.
        if re.search(shape_re, text, flags=re.S):
            text = re.sub(shape_re, lambda m: fallback, text, flags=re.S)
        else:
            text = text.replace('</head>', fallback + '\n</head>', 1)
    else:
        text = re.sub(shape_re + r'\n?', '', text, flags=re.S)
    # Finder typography and layout are critical; its navigation loads after parsing.
    if 'id="lc-critical-type"' in text:
        tag = finder_script_tag()
    # Preserve bespoke navigation layout while refreshing its shared runtime.
    if 'id="why-free"' in text:
        return TAG_RE.sub(lambda m: tag, text)
    m = HEADER_RE.search(text)
    if not m:
        return text
    inner = m.group(2)
    nm = NAV_RE.search(inner)
    if not nm or 'href=' not in nm.group(2):
        return text
    inner = TAG_RE.sub('', inner)
    nm = NAV_RE.search(inner)
    new_nav = nm.group(1) + reorder(nm.group(2)) + nm.group(3) + tag
    inner = inner[:nm.start()] + new_nav + inner[nm.end():]
    return text[:m.start()] + m.group(1) + inner + m.group(3) + text[m.end():]


def pages():
    for pat in ("*.html", "about/*.html", "guides/*.html", "academy/*.html", "drugs/*.html",
                "drugs/supplements/*.html", "drugs/category/*.html", "watch/*.html", "paratus/*.html", "journal-club/*.html", "clinical-reasoning/*.html", "atlas/*.html", "downloads/index.html", "downloads/prepare.html", "handouts/*.html", "kidney-care/**/*.html", "kidney-kitchen/*.html", "my-kidney-journey/*.html", "kidney-pathways/*.html", "tl/*.html", "tl/kidney-kitchen/*.html"):   # tl/ added Dec 20 2026 (22 Tagalog food pages kept a menu without Kidney Kitchen)   # kidney-care/map/ added Dec 11 2026; handouts/ added Dec 12 2026 (its 61 share pages kept a Dec 11 menu script)   # paratus/ added Nov 30 2026 (its copies kept a pruned menu script)
        yield from sorted(ROOT.glob(pat))


def write_asset(dry: bool) -> bool:
    finder_changed = False
    if not dry:   # retired fork: drop its fingerprinted copies once retention allows
        for old in (ROOT / "assets").glob("finder-site-nav.*.js"):
            if re.fullmatch(r"finder-site-nav\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    aname = aids_name()
    adst = ROOT / "assets" / aname
    if not adst.exists():
        finder_changed = True
        if not dry:
            adst.write_bytes(AIDS.read_bytes())
    if not dry:
        for old in (ROOT / "assets").glob("nav-aids.*.js"):
            if old.name != aname and re.fullmatch(r"nav-aids\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
    name = asset_name()
    dst = ROOT / "assets" / name
    changed = not dst.exists() or finder_changed
    if not dry:
        if changed:
            dst.write_bytes(asset_bytes())
        for old in (ROOT / "assets").glob("site-nav.*.js"):
            if old.name != name and re.fullmatch(r"site-nav\.[0-9a-f]{10}\.js", old.name):
                prune_asset(old)
                changed = True
    return changed


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[1])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--page", help="Check or refresh a single repository-relative page")
    args = ap.parse_args()
    dry = args.dry_run or args.check
    tag = script_tag()
    asset_changed = write_asset(dry)
    changed = 0
    for p in ([ROOT / args.page] if args.page else pages()):
        t = p.read_text(encoding="utf-8")
        n = patch_text(t, tag)
        if n != t:
            changed += 1
            if not dry:
                p.write_text(n, encoding="utf-8")
    print(f"site-nav: {asset_name()}{' (new)' if asset_changed else ''}; pages {'to update' if dry else 'updated'}: {changed}")
    if args.check and (changed or asset_changed):
        sys.exit(1)


if __name__ == "__main__":
    main()
