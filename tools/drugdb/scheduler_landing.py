"""RCM presentation for the existing scheduler; keep clinical UI and data intact."""
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parents[2]

def asset_urls():
    return [f'/assets/{name}?v={hashlib.sha256((ROOT / "assets" / name).read_bytes()).hexdigest()[:10]}'
            for name in ('med-scheduler-landing.css', 'med-scheduler-landing.js')]

def compose(page):
    start = page.index('<section class="hero no-print">')
    end = page.index('<main class="container dd-wide"', start)
    original = page[start:end]
    crumbs = re.search(r'<div class="dd-crumb">.*?</div>', original, re.S).group()
    meta = re.search(r'<div class="hero-meta">.*?</div>', original, re.S).group()
    explainer = original[original.index(meta) + len(meta):original.rindex('</div></div></div></section>')]
    landing = Path(__file__).with_name('med-scheduler-landing.html').read_text()
    context = f'<div class="msl-intro-strip no-print">{crumbs}{meta}</div>\n'
    video = f'<div class="msl-explainer no-print" id="msl-explainer">{explainer}</div>\n'
    # The explainer card sits in the hero, under its links (William, Dec 8 2026); the id keeps "#msl-explainer" working.
    links = re.search(r'<div class="msl-links">.*?</div>\n', landing, re.S)
    landing = landing[:links.end()] + video + landing[links.end():]
    page = page[:start] + landing + context + page[end:]
    css, js = asset_urls()
    page = page.replace('</head>', f'<link rel="stylesheet" href="{css}">\n<script src="{js}" defer></script>\n</head>', 1)
    page = page.replace('content="https://renalcarematters.com/images/og/og-drug-index.jpg"', 'content="https://renalcarematters.com/images/og/med-scheduler-landing.jpg"')
    page = page.replace('Drug Reference · Philippine drug records, with kidney dosing · renalcarematters.com', 'Med Scheduler · One clear daily timetable · Renal Care Matters')
    # Stable in-page destinations without changing any scheduler IDs or handlers.
    page = page.replace('<legend>Dialysis</legend>', '<legend id="msl-dialysis">Dialysis</legend>')
    if 'id="msl-dialysis"' not in page:
        page = page.replace('<div class="dd-ms-hd">', '<div class="dd-ms-hd" id="msl-dialysis">', 1)
    for target in ('dd-ms-r-h', 'dd-ms-m-h', 'ms-details-h', 'msl-dialysis'):
        page = page.replace(f'id="{target}"', f'id="{target}" tabindex="-1"', 1)
    from tools.brand.identity import version_identity_links
    return version_identity_links(page)
