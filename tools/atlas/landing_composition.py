"""Apply the Atlas landing composition to the generated home page.

Counts, previews and links come from its generated section cards and search data.
Used by build_atlas_home; can also refresh only atlas/index.html in a sparse checkout.
"""
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KINDS = ['Illustration', '3D model', 'Biopsy case', 'Radiology case', 'Video lesson']
DESCRIPTIONS = [
    'See the structure. Follow the mechanism. Check your understanding.',
    'Turn the kidney, explore its parts, and connect anatomy to practice.',
    'Compare real tissue images, identify findings, then test your reasoning.',
    'Look closely at ultrasound, CT, plain films and Doppler findings.',
    'Watch a kidney concept unfold, with prompts and teaching points.'
]
TASKS = [
    ('Patients & care partners', 'Understand the picture', 'Start with a drawing of the kidney.', 'Read the plain-language explanation, then explore the parts in 3D.', 0),
    ('Students & trainees', 'Build your visual vocabulary', 'Compare normal tissue with a biopsy case.', 'Name what you see before opening the findings and checking your answer.', 2),
    ('Clinicians & educators', 'Bring an image to the discussion', 'Use a radiology case to start a teaching conversation.', 'Ask learners to describe the findings, then compare their reasoning with the case.', 3),
]


def asset(name):
    return '/assets/' + name + '?v=' + hashlib.sha256((ROOT/'assets'/name).read_bytes()).hexdigest()[:10]


def render(categories, xpl=""):
    esc = html.escape
    first = categories[0]
    tiles = ''.join(f'<a class="at-count{" is-active" if i == 0 else ""}" href="{c["href"]}" data-index="{i}" aria-label="Explore {c["count"]} {esc(c["title"])}"><strong data-total="{c["count"]}" aria-hidden="true">{c["count"]}</strong><span>{esc(c["title"])}</span><small>Explore →</small></a>' for i,c in enumerate(categories))
    scenarios = ''.join(f'<article><p class="at-eyebrow">{esc(role)}</p><h3>{esc(title)}</h3><p>{esc(situation)}</p><p>{esc(task)}</p><a href="{categories[min(idx, len(categories)-1)]["sampleUrl"]}">Open the example →</a></article>' for role,title,situation,task,idx in TASKS)
    hero = f'''<!-- ATLAS-COMPOSITION -->
<section class="at-hero" aria-labelledby="atl-title"><div class="at-inner">
<div class="at-copy"><p class="at-eyebrow">LEARN · SEE THE KIDNEY CLEARLY</p>
<h1 id="atl-title">Nephrology<br><em>Visual Atlas</em></h1>
<div class="at-selector"><div><span class="at-label">FIVE WAYS TO EXPLORE</span><strong id="at-category">{first['title']}</strong><p id="at-description">{first['description']}</p></div>
<div class="at-controls" hidden><button type="button" id="at-prev" aria-label="Previous Atlas section">↑</button><button type="button" id="at-next" aria-label="Next Atlas section">↓</button><button type="button" id="at-pause" aria-pressed="false">Pause</button><span class="at-progress" aria-hidden="true"><i></i></span></div></div>
<a class="at-selected" id="at-selected" href="{first['href']}">Explore {first['title'].lower()} →</a>
<p class="at-intro">From a drawing to a real clinical image.<br>Explore the kidney, notice the details, and test what you see.</p>
<div class="at-actions"><a class="at-primary" href="#atl-sections">Choose a section</a><a href="#atl-search">Search the Atlas →</a></div>
{xpl}<p class="at-free">Free for patients, students and clinicians · No account needed</p></div>
<div class="at-visual"><div class="at-visual-top"><span>INSIDE THE ATLAS</span><span id="at-visual-category">{first['title']}</span></div>
<div class="at-image-frame"><img id="at-image" src="{first['image']}" width="480" height="270" alt="{esc(first['sample'])}" fetchpriority="high"></div>
<div class="at-preview-copy"><span class="at-label">START WITH AN EXAMPLE</span><h2 id="at-sample">{esc(first['sample'])}</h2><a id="at-sample-link" href="{first['sampleUrl']}">Open this example →</a></div>
<p class="at-visual-note">{esc(first.get("previewNote", "Section preview. Open an item for its labels, teaching points, sources and questions."))}</p></div>
</div><p id="at-status" class="at-sr" aria-live="polite"></p></section>
<section class="at-count-section" aria-labelledby="atl-count-heading"><div class="at-wrap"><div class="at-count-heading"><h2 id="atl-count-heading">One kidney. Five ways to learn.</h2><span>Explore the collection</span></div><div class="at-counts">{tiles}</div><p class="at-count-note">Counts reflect the items in each Atlas section, from the same catalog used by the search below. Sections cover overlapping topics.</p></div></section>
<section class="at-scenarios at-wrap" aria-labelledby="atl-scenarios"><p class="at-eyebrow">START WITH YOUR PURPOSE</p><h2 id="atl-scenarios">Make the picture useful.</h2><div class="at-scenario-grid">{scenarios}</div></section>
<script type="application/json" id="at-categories">{json.dumps(categories, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>
<!-- /ATLAS-COMPOSITION -->'''
    return hero


def apply(page):
    esc = html.escape
    records = json.loads(re.search(r'<script type="application/json" id="atl-data">(.*?)</script>', page, re.S)[1])
    cards = re.findall(r'<a class="atl-sec" .*?</a>', page, re.S)
    assert len(cards) == 5
    categories = []
    for i, card in enumerate(cards):
        key = re.search(r'id="atl-([^"]+)"', card)[1]
        title = html.unescape(re.search(r'</svg>(.*?)</span>', card)[1])
        count = int(re.search(r'class="atl-sec-n"><b>(\d+)</b>', card)[1])
        matching = [r for r in records if r['k'] == KINDS[i]]
        assert count == len(matching), (title, count, len(matching))
        preview = matching[1] if i == 0 else matching[0]
        categories.append(dict(key=key, title=title, count=count,
            href=re.search(r'href="([^"]+)"', card)[1],
            image=re.search(r'<img src="([^"]+)"', card)[1],
            description=DESCRIPTIONS[i], sample=preview['t'], sampleUrl=preview['u']))
    import explainer_embed   # the explainer card sits in the hero (William, Dec 8 2026); ASSETS are in the head
    hero = render(categories, explainer_embed.card("atlas", "atlas-explainer") + "\n")
    if '<!-- ATLAS-COMPOSITION -->' in page:
        page = re.sub(r'<!-- ATLAS-COMPOSITION -->.*?<!-- /ATLAS-COMPOSITION -->', lambda _: hero, page, flags=re.S)
    else:
        page, n = re.subn(r'<section class="ash ash-home".*?</section>', lambda _: hero, page, count=1, flags=re.S)
        assert n == 1
    page = re.sub(r'\n?<link[^>]+href="/assets/atlas-landing.css[^>]+>', '', page)
    page = re.sub(r'\n?<script[^>]+src="/assets/atlas-landing.js[^>]+></script>', '', page)
    page = page.replace('</head>', f'<link rel="stylesheet" href="{asset("atlas-landing.css")}">\n</head>')
    page = page.replace('</body>', f'<script defer src="{asset("atlas-landing.js")}"></script>\n</body>')
    return page


if __name__ == '__main__':
    import sys
    p = ROOT/'atlas/index.html'
    old = p.read_text()
    new = apply(old)
    if '--check' in sys.argv:
        assert old == new, 'Atlas landing composition is stale'
        print('Atlas landing composition and catalog counts verified')
    else:
        p.write_text(new)
        print('Updated Atlas landing composition')
