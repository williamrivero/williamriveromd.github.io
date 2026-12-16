"""Presentation-only landing for the existing interaction analyzer."""
from html import escape
from pathlib import Path
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[2]
TASKS = [
    dict(name='Medicine pairs', caption='Review the medicines together, then read the graded source notes.', href='#dd-ix', action='Add medicines', tile='rows', kicker='REVIEW THE COMBINATION', title='See the list. Check the pairs.', rows=['Add Philippine brands or generics', 'Review each interaction and its grade', 'Read the source and monitoring notes'], foot='Workflow preview — no patient result is shown here.'),
    dict(name='Kidney guidance', caption='Select kidney function and review the guidance for each medicine.', href='#dd-ix-kf', action='Set kidney function', tile='owners', kicker='KEEP KIDNEY FUNCTION IN VIEW', title='Put the medicine in context.', rows=['Choose the patient’s kidney-function range', 'Review kidney dosing and injury flags', 'Check the measure and limits in the label'], foot='Use the kidney-function measure specified by each drug’s source.'),
    dict(name='Prescription review', caption='Paste a medication list or import a typewritten prescription.', href='#dd-ix-ta', action='Import a medication list', tile=None, kicker='START WITH THE PRESCRIPTION', title='Bring the list into focus.', rows=['Paste text or choose an image or PDF', 'Review every recognized medicine', 'Add the confirmed list to the checker'], foot='Typewritten prescriptions only. Review the imported text before use.'),
]

def asset(name):
    return '/assets/' + name + '?v=' + hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()[:10]

def compose(page, owners, rows):
    panels=''.join(f'<article class="dl-preview" data-preview="{i}"'+(' hidden' if i else '')+f'><p class="dl-eyebrow">{t["kicker"]}</p><h2>{t["title"]}</h2><ol>'+''.join(f'<li><span>{j+1:02}</span>{escape(row)}</li>' for j,row in enumerate(t['rows']))+f'</ol><p class="dl-preview-note">{t["foot"]}</p></article>' for i,t in enumerate(TASKS))
    tiles=''.join(f'<a class="dl-tile" data-tile="{key}" href="#dd-ix-about-h"><span class="dl-number" data-total="{n}">{n:,}</span><span>{label}</span></a>' for key,n,label in [('owners',owners,'Reviewed drug lists'),('rows',rows,'Source interaction rows')])
    start=page.index('<section class="hero">')
    end=page.index('<main class="container dd-wide"',start)
    original=page[start:end]
    meta=original[original.index('<div class="hero-meta">'):].rsplit('</div></div></div></section>',1)[0]
    data = json.dumps(TASKS).replace('</', '<' + chr(92) + '/')
    # The explainer card sits in the hero, under its buttons (William, Dec 8 2026); its shared style + script stay in the notes.
    card = re.search(r'<div class="xpl" id="explainer".*?</details></div>', meta, re.S)
    card = card.group(0) if card else ''
    if card:
        meta = meta.replace(card, '', 1)
    landing=f'''<section id="rcm-drugs-landing" class="ix-landing" aria-label="Interaction checker introduction">
<div class="dl-hero"><div class="dl-copy"><p class="dl-eyebrow">REVIEW · FOR HEALTH PROFESSIONALS</p>
<h1>Medicines together.<br><span>Kidneys in view.</span></h1>
<div class="dl-explorer" aria-label="Explore interaction checker tasks"><div class="dl-reel"><span class="dl-reel-label">CHECK</span><strong id="dl-task">Medicine pairs</strong><span id="dl-position">1 / 3</span></div>
<p id="dl-caption">{TASKS[0]['caption']}</p><div class="dl-controls" hidden><button type="button" id="dl-prev" aria-label="Previous task">↑</button><button type="button" id="dl-next" aria-label="Next task">↓</button><span class="dl-progress" aria-hidden="true"><span></span></span><button type="button" id="dl-pause" aria-pressed="false">Pause motion</button></div><a id="dl-action" href="#dd-ix">Add medicines</a><span class="dd-hidden" id="dl-status" aria-live="polite"></span></div>
<p class="dl-intro">The RCM Interaction checker brings graded medicine pairs, kidney risks, and kidney dosing into one medication review.</p><div class="dl-actions"><a class="dl-primary" href="#dd-ix">Check medicines</a><a href="#dd-ix-about-h">How results are graded</a></div>{card}<p class="ix-context">Your kidney-function selection stays in the checker below.</p></div>
<div class="dl-visual"><div class="dl-visual-top"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" alt="Renal Care Matters" width="190" height="50"><span>WORKFLOW PREVIEW</span></div>{panels}<div class="dl-visual-bottom"><span>Add</span><span>Review</span><span>Verify</span></div></div></div>
<div class="dl-counts"><h2>Inside the checker</h2><div class="dl-tiles">{tiles}</div><p class="dl-coverage">Counts come from the checker’s reviewed dataset. Source rows are not unique drug pairs. <strong>No result does not mean no interaction.</strong> Check the full prescribing information.</p></div>
<nav class="dl-quick" aria-label="Medication review tools"><a href="/drugs/">Drug Reference</a><a href="#dd-ix-ta">Import a prescription</a><a href="/drugs/med-scheduler">Med Scheduler</a><a href="/drugs/scpwd-calculator">SC/PWD discount</a></nav></section>
<script type="application/json" id="dl-data">{data}</script>
<details class="dl-context"><summary>Last updated</summary>{meta}</details>'''
    page=page[:start]+landing+page[end:]
    scenarios='''<section class="dl-scenarios" aria-labelledby="ix-scenarios"><p class="dl-eyebrow">BUILT AROUND YOUR NEXT STEP</p><h2 id="ix-scenarios">One list. A clearer review.</h2><div class="dl-scenario-grid">
<article><span>CLINICIANS</span><h3>Reviewing a new combination?</h3><p>Add the current medicines and the proposed addition. Read each graded pair and verify the plan against the source.</p><a href="#dd-ix">Review medicine pairs</a></article>
<article><span>PHARMACISTS</span><h3>Checking a prescription?</h3><p>Import a typewritten list, confirm every recognized medicine, then review the interactions and source notes.</p><a href="#dd-ix-ta">Import the list</a></article>
<article><span>NURSES &amp; CARE TEAMS</span><h3>Preparing a medication review?</h3><p>Confirm the medicine list and kidney-function setting. Bring flagged combinations and dosing notes to the treating team.</p><a href="#dd-ix-kf">Review kidney guidance</a></article></div></section>'''
    page=page.replace('</main>',scenarios+'\n</main>',1)
    resources=f'<link rel="stylesheet" href="{asset("drugs-landing.css")}">\n<link rel="stylesheet" href="{asset("interactions-landing.css")}">\n<script defer src="{asset("interactions-landing.js")}"></script>'
    page=page.replace('</head>',resources+'\n</head>',1)
    page=page.replace('content="https://renalcarematters.com/images/og/og-drug-index.jpg"', 'content="https://renalcarematters.com/images/og/interactions-landing.jpg"')
    from tools.brand.identity import version_identity_links
    return version_identity_links(page)
