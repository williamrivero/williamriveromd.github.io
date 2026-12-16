"""Source-rendered RCM landing composition for the Drug Reference.

Counts use the index generator's imported registry and supplement records.
No clinical recommendations or invented patient results appear in the preview.
"""
from html import escape
from pathlib import Path
import hashlib
import json

TASKS = [
    dict(name="Drug monographs", caption="Find a generic, Philippine brand, or registration.", href="#dd-index", action="Search monographs", tile="generics", kicker="LOOK UP A MEDICINE", title="From brand to full label.", rows=["Search a brand or generic", "Compare Philippine product records", "Open prescribing information"], foot="Registration records and label text, together."),
    dict(name="Drug classes", caption="Explore medicines by pharmacologic class.", href="/drugs/category/", action="Browse drug classes", tile="classes", kicker="EXPLORE THE INDEX", title="See the class. Find the medicine.", rows=["Choose a pharmacologic class", "Browse its generic names", "Read the individual monograph"], foot="Class names follow the source records."),
    dict(name="Kidney dosing", caption="Find monographs with reviewed kidney guidance.", href="/drugs/?view=kidney#dd-browse", action="Browse kidney dosing", tile="kidney", kicker="REVIEW KIDNEY GUIDANCE", title="Keep kidney function in view.", rows=["Find reviewed kidney guidance", "Check the stated kidney measure", "Read the dose notes and source"], foot="Follow the measure and limits in each monograph."),
    dict(name="Interaction checker", caption="Review medicine pairs and their source notes.", href="/drugs/interactions", action="Open interaction checker", tile=None, kicker="REVIEW A PRESCRIPTION", title="Look at medicines together.", rows=["Enter the medicines", "Review graded pairs and kidney checks", "Read the supporting evidence"], foot="No interaction result is calculated in this preview."),
    dict(name="Med Scheduler", caption="Build a timetable around meals and dialysis.", href="/drugs/med-scheduler", action="Open Med Scheduler", tile=None, kicker="PLAN THE DAY", title="Make the timing easier to follow.", rows=["Enter medicines and daily routines", "Review timing and spacing rules", "Check the timetable before sharing"], foot="The treating team reviews the final schedule."),
    dict(name="Medicine discounts", caption="Check the senior citizen or PWD price calculation.", href="/drugs/scpwd-calculator", action="Open discount calculator", tile=None, kicker="CHECK A MEDICINE PRICE", title="See how the price is calculated.", rows=["Enter the regular medicine price", "Select the applicable VAT status", "Review the calculation and eligibility"], foot="PWD: person with disability · VAT: value-added tax."),
]

def render(generics, products, classes, kidney, supplements, fsmp, fsdu):
    e = escape
    root = Path(__file__).resolve().parents[2]
    def asset(name):
        digest = hashlib.sha256((root / "assets" / name).read_bytes()).hexdigest()[:10]
        return f'/assets/{name}?v={digest}'
    counts = [("generics",generics,"Generic names","#dd-index"),("products",products,"PH product records","#dd-index"),("classes",classes,"Drug classes","/drugs/category/"),("kidney",kidney,"With kidney guidance","/drugs/?view=kidney#dd-browse"),("supplements",supplements,"Supplement brands","/drugs/supplements/"),("nutrition",fsmp,"Medical-nutrition brands","/drugs/supplements/?cat=fsmp")]
    tiles = ''.join(f'<a class="dl-tile" data-tile="{key}" href="{href}"><span class="dl-number" data-total="{n}">{n:,}</span><span>{label}</span></a>' for key,n,label,href in counts)
    panels = ''.join(f'<article class="dl-preview" data-preview="{i}"{ " hidden" if i else ""}><p class="dl-eyebrow">{t["kicker"]}</p><h2>{t["title"]}</h2><ol>'+''.join(f'<li><span>{j+1:02d}</span>{e(row)}</li>' for j,row in enumerate(t['rows']))+f'</ol><p class="dl-preview-note">{t["foot"]}</p></article>' for i,t in enumerate(TASKS))
    links = ''.join(f'<a href="{t["href"]}">{t["name"]}</a>' for t in TASKS)
    data = json.dumps(TASKS).replace('</', '<\\/')
    # Right panel: imploded view of a sample prescription (tools/drugdb/rx_implode.py), Dec 7 2026.
    # The task preview cards (panels) are no longer shown; the reel on the left still cycles the tasks.
    from tools.drugdb.rx_implode import render as rx_render
    rx_panel = rx_render()
    return f'''<link rel="stylesheet" href="{asset('drugs-landing.css')}">
<script defer src="{asset('drugs-landing.js')}"></script>
<section id="rcm-drugs-landing" aria-label="Explore the Drug Reference">
<div class="dl-hero"><div class="dl-copy"><p class="dl-eyebrow">REVIEW · FOR HEALTH PROFESSIONALS</p>
<h1>Drug Reference.<br><span>Clarity at every step.</span></h1>
<div class="dl-explorer" aria-label="Explore prescribing tasks">
<div class="dl-reel"><span class="dl-reel-label">EXPLORE</span><strong id="dl-task">Drug monographs</strong><span id="dl-position">1 / 6</span></div>
<p id="dl-caption">{TASKS[0]['caption']}</p>
<div class="dl-controls" hidden><button type="button" id="dl-prev" aria-label="Previous task">↑</button><button type="button" id="dl-next" aria-label="Next task">↓</button><span class="dl-progress" aria-hidden="true"><span></span></span><button type="button" id="dl-pause" aria-pressed="false">Pause motion</button></div>
<a id="dl-action" href="#dd-index">Search monographs</a><span class="dd-hidden" id="dl-status" aria-live="polite"></span></div>
<p class="dl-intro">Philippine drug records, prescribing information, and practical tools for your next medication review.</p>
<div class="dl-actions"><a class="dl-primary" href="#dd-index">Search the Drug Reference</a><a href="/watch/drug-index">How it works</a></div>
<a class="dl-app" href="#dd-app" id="dd-app-cta"><strong>Install Dosis</strong> · <small>Download the index for offline use</small></a>
</div>{rx_panel}</div>
<div class="dl-counts"><h2>Inside the index</h2><div class="dl-tiles">{tiles}</div><p class="dl-coverage">Counts reflect the imported dataset, not a live registry check. Kidney-guidance entries are a subset of generic names. Categories are not additive. Medical nutrition: foods for special medical purposes (FSMP). <a href="/drugs/supplements/?cat=fsdu">Also browse {fsdu:,} special dietary food (FSDU) brands.</a></p></div>
<nav class="dl-quick" aria-label="Drug Reference destinations">{links}</nav>
</section>
<script type="application/json" id="dl-data">{data}</script>'''


def scenarios():
    return '''<section class="dl-scenarios" aria-labelledby="dl-scenario-heading"><p class="dl-eyebrow">BUILT AROUND YOUR NEXT STEP</p><h2 id="dl-scenario-heading">Different roles. A&nbsp;shared reference.</h2><div class="dl-scenario-grid">
<article><span>CLINICIANS</span><h3>Reviewing a prescription?</h3><p>Find each medicine, read the relevant label and kidney guidance, then review the combination.</p><a href="/drugs/interactions">Review medicine pairs</a></article>
<article><span>PHARMACISTS</span><h3>Checking a Philippine brand?</h3><p>Search the brand or registration number. Compare the product record with the current FDA entry and package insert.</p><a href="#dd-index">Search product records</a></article>
<article><span>NURSES &amp; CARE TEAMS</span><h3>Explaining a daily schedule?</h3><p>Enter the medicines and routine. Review meal, spacing, and dialysis notes with the treating team before sharing.</p><a href="/drugs/med-scheduler">Build a medication timetable</a></article>
</div><p class="dl-boundary">For health professionals. These tools support clinical judgment; verify the current label and patient-specific plan.</p></section>'''


def compose(page, generics, products, classes, kidney, supplements, fsmp, fsdu):
    """Replace only the index hero; keep search markup and original source notes."""
    import re
    start = page.index('<section class="hero">')
    end = page.index('<main class="container dd-wide"', start)
    hero = page[start:end]
    notes = hero[hero.index('<div class="hero-meta">'):]
    notes = notes[:notes.rindex('    </div></div>')]
    context = '<details class="dl-context"><summary>Data coverage, update schedule &amp; introduction</summary>' + notes + '</details>'
    landing = render(generics, products, classes, kidney, supplements, fsmp, fsdu)
    # The explainer card sits in the hero, under its buttons (William, Dec 8 2026); its shared style + script stay in the notes.
    card = re.search(r'<div class="xpl" id="explainer".*?</details></div>', context, re.S)
    if card:
        context = context.replace(card.group(0), '', 1).replace('update schedule &amp; introduction', 'update schedule', 1)
        a = landing.index('</div>', landing.index('<div class="dl-actions">')) + 6
        landing = landing[:a] + '\n' + card.group(0) + landing[a:]
    # Styles belong in the head; the task data stays beside its semantic markup.
    resources = re.match(r'(<link[^>]+>\n<script[^>]+></script>)', landing).group(1)
    landing = landing[len(resources):]
    # Keep the explainer and original discovery experience available on demand.
    intro = """<section class="hero"><div class="container dd-hero-wide">
    <div class="hero-grid"><div class="hero-copy">
    <div class="hero-tag">Dosis · For health professionals</div>
    <h1>Drug reference</h1>
    <p class="hero-sub">Philippine medicines, kidney dosing and dialysis guidance</p>
    </div></div></div></section>"""
    landing = landing.replace('<h1>', '<h2>', 1).replace('</h1>', '</h2>', 1)
    learn = ('<details id="dosis-learn" class="dl-context"><summary>Discover Dosis and watch the introduction</summary>'
             + landing + scenarios() + '</details>' + context)
    page = page[:start] + intro + page[end:].replace('</main>', '</main>' + learn, 1)
    from tools.drugdb.rx_implode import style_tag
    page = page.replace('</head>', resources + '\n' + style_tag() + '\n</head>', 1)
    page = page.replace('content="https://renalcarematters.com/images/og/og-drug-index.jpg"', 'content="https://renalcarematters.com/images/og/drugs-landing.jpg"')
    from tools.brand.identity import version_identity_links
    return version_identity_links(page)


def asset_urls():
    root = Path(__file__).resolve().parents[2]
    return [f'/assets/{name}?v={hashlib.sha256((root / "assets" / name).read_bytes()).hexdigest()[:10]}'
            for name in ('drugs-landing.css', 'drugs-landing.js')]
