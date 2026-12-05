#!/usr/bin/env python3
"""Reserve option C's capability-dependent share block before first paint.

An aria-hidden skeleton matches the actual label, native Share (when supported),
Copy link, small app label and wrapping 44 px touch targets. A pre-paint capability
class chooses the correct skeleton. The letter retains its custom anchor and
palette. Finder uses contextual facility sharing instead of a hero block beneath
its fixed map canvas. Covers public pages that load the shared share component.

  python3 patch_share_slot.py [--dry-run | --check] [--guide filename.html]
"""
import argparse
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
MARK = "share-buttons"
# The skeleton has the same flow dimensions as option C, including capability-dependent rows.
DOT = '<i class="rcm-r-dot"></i>'
RESERVE = ('<div class="rcm-r"><i class="rcm-r-label"></i><i class="rcm-r-primary"></i>'
           '<i class="rcm-r-copy"></i><i class="rcm-r-or"></i><div class="rcm-r-row">' + DOT*4 +
           '<i class="rcm-r-dot rcm-r-more"></i><span class="rcm-r-extra">' + DOT*3 +
           '</span></div></div><!-- /RCM-SHARE-RESERVE -->')
SLOT = '<div class="rcm-share-slot" aria-hidden="true">' + RESERVE + '</div>'
CSS = ('<style id="rcm-share-slot-css">'
       '.rcm-share-slot:not(.rcm-share){display:block;margin:12px 0 0}'
       '.rcm-r{display:grid;gap:8px;width:100%}.rcm-r-label{height:14px;margin-bottom:4px}'
       '.rcm-r-primary,.rcm-r-copy{height:44px}.rcm-r-primary,.rcm-r-more{display:none}'
       '.rcm-r-or{height:16px;margin-top:4px}.rcm-r-row{display:flex;flex-wrap:wrap;gap:8px}'
       '.rcm-r-dot{width:44px;height:44px;flex:none}.rcm-r-extra{display:contents}'
       'html.rcm-can-share .rcm-r-primary,html.rcm-can-share .rcm-r-more{display:block}'
       'html.rcm-can-share .rcm-r-extra{display:none}'
       '@media print{.rcm-share-slot,.rcm-r{display:none!important}}</style>')
BOOT = '<script id="rcm-share-capability">document.documentElement.classList.toggle("rcm-can-share",typeof navigator.share==="function");</script>'
OLD_SLOT = re.compile(r'\n?<div class="(?:rcm-share )?rcm-share-slot" aria-hidden="true">(?:.*?<!-- /RCM-SHARE-RESERVE -->)?</div>',re.S)
OLD_CSS = re.compile(r'<style id="rcm-share-slot-css">.*?</style>', re.S)
HERO_META = re.compile(r'<(\w+)\b[^>]*\bclass="[^"]*(?<![\w-])hero-meta(?![\w-])[^"]*"[^>]*>')
H1 = re.compile(r"<h1\b[^>]*>", re.I)
TAGLINE = re.compile(r'\s*(?:<!--.*?-->\s*)*<p\b[^>]*\bclass="[^"]*(?<![\w-])hero-tagline(?![\w-])', re.S)
# Regions the browser does not turn into live elements
DEAD = re.compile(r"<(script|style|template|textarea)\b.*?</\1>|<!--.*?-->", re.S | re.I)


def element_end(text, start, tag):
    """Index just past the closing tag matching the opening tag at start."""
    pat = re.compile(r"<(/?)" + tag + r"\b[^>]*>", re.I)
    depth = 0
    for m in pat.finditer(text, start):
        if m.group(0).endswith("/>"):
            continue
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return m.end()
    return -1


def anchors(text):
    dead = [(m.start(), m.end()) for m in DEAD.finditer(text)]
    live = lambda i: not any(a <= i < b for a, b in dead)
    ends = []
    for m in HERO_META.finditer(text):
        if live(m.start()):
            e = element_end(text, m.start(), m.group(1))
            if e > 0:
                ends.append(e)
    # nested .hero-meta inside another one: keep the outer ends only
    ends = sorted(set(ends))
    if ends:
        return ends
    for m in H1.finditer(text):
        if not live(m.start()):
            continue
        e = element_end(text, m.start(), "h1")
        if e < 0:
            return []
        t = TAGLINE.match(text, e)
        if t:
            p0 = text.find("<p", e)
            e2 = element_end(text, p0, "p")
            if e2 > 0:
                e = e2
        return [e]
    return []


def patch(text):
    if MARK not in text:
        return text, "no-share"
    if 'id="lc-app"' in text:
        new = OLD_SLOT.sub("", OLD_CSS.sub("", text))
        new = re.sub(r'<script id="rcm-share-capability">.*?</script>\n?', "", new, flags=re.S)
        return new, ("unchanged" if new == text else "patched")
    if 'id="why-free"' in text:
        original = text
        # Preserve the letter's ID, anchor, typography and palette; reserve only the shared controls.
        text = re.sub(r'(<div[^>]*id="letter-share"[^>]*>)(?:.*?<!-- /RCM-SHARE-RESERVE -->)?(</div>)(?:<style id="rcm-share-slot-css">.*?</style>)?', lambda m:m[1]+RESERVE+m[2]+CSS,text,count=1,flags=re.S)
        text = re.sub(r'<script id="rcm-share-capability">.*?</script>\n?',"",text,flags=re.S)
        new = text.replace('</head>',BOOT+'\n</head>',1)
        return new, ("unchanged" if new == original else "patched")
    base = OLD_SLOT.sub("", OLD_CSS.sub("", text))
    seen = []
    base = re.sub(r'<script id="rcm-share-capability">.*?</script>\n?', lambda m: "" if seen else (seen.append(1) or BOOT+'\n'),base,flags=re.S)
    if not seen:
        base = base.replace('</head>',BOOT+'\n</head>',1)
    pts = anchors(base)
    if not pts:
        return text, "no-anchor"
    out, prev = [], 0
    for i, e in enumerate(pts):
        out.append(base[prev:e])
        out.append("\n" + SLOT + (CSS if i == 0 else ""))
        prev = e
    out.append(base[prev:])
    new = "".join(out)
    return new, ("unchanged" if new == text else "patched")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--guide")
    a = ap.parse_args()
    files = sorted(p for p in ROOT.rglob("*.html") if p.relative_to(ROOT).parts[0] not in {".git","tools","docs","images","assets","data","brand","videos"})
    if a.guide:
        files = [ROOT / a.guide] if (ROOT / a.guide).is_file() else [f for f in files if f.name == a.guide]
    counts, odd = {}, []
    for f in files:
        text = f.read_text(encoding="utf-8")
        new, st = patch(text)
        counts[st] = counts.get(st, 0) + 1
        if st == "no-anchor":
            odd.append(f.relative_to(ROOT))
        if st == "patched" and not (a.dry_run or a.check):
            f.write_text(new, encoding="utf-8")
    print(", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
    for o in odd:
        print("  no hero anchor:", o)
    if a.check and counts.get("patched"):
        sys.exit(1)


if __name__ == "__main__":
    main()
