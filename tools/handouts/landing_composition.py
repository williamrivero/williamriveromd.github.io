"""Data-driven RCM Downloads composition; catalog remains the source of truth."""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def esc(value):
    return html.escape(str(value), quote=True)

def render(pub, cats, slot, xpl=""):
    categories = []
    for key, label, desc in cats:
        rows = sorted((r for r in pub if r['category'] == key), key=lambda r: r['title'].lower())
        if not rows:
            continue
        sample = rows[0]
        categories.append(dict(key=key, label=label, desc=desc, count=len(rows), title=sample['title'],
                               thumb=sample['thumb'], pdf=sample.get('landing') or sample['pdf'] or sample['page'],
                               pages=sample['pages'], fillable=sample['fillable'],
                               covers=[dict(title=r['title'], thumb=r['thumb'], pdf=r.get('landing') or r['pdf'] or r['page'], pages=r['pages'], fillable=r['fillable']) for r in rows]))
    first = categories[0]
    tiles = ''.join(f'''<a class="hl-tile{' active' if i == 0 else ''}" data-category="{c['key']}" href="?cat={c['key']}#browse" aria-label="{c['count']} {esc(c['label'])} handouts"><span class="hl-number" aria-hidden="true" data-total="{c['count']}">{c['count']:02}</span><span>{esc(c['label'])}</span><span class="hl-tile-action">Browse ↗</span></a>''' for i,c in enumerate(categories))
    config = json.dumps(categories, ensure_ascii=False).replace('</','<\\/')
    hero = f'''<section class="w-hero ho-anim"><div id="handout-landing" class="hl">
<div class="hl-hero" data-particles="off"><div class="hl-copy"><p class="hl-eyebrow">EXPLORE · HANDOUTS &amp; BOOKLETS</p>
<h1>Kidney care.<span>To take home.</span></h1>
<div class="hl-selector" role="group" aria-label="Explore handout categories">
<div class="hl-selector-top"><span class="hl-eyebrow">CHOOSE</span><span id="hl-position">01 / {len(categories):02}</span></div>
<div class="hl-selection"><div><h2 id="hl-category">{esc(first['label'])}</h2><p id="hl-description">{esc(first['desc'])}</p></div>
<div class="hl-controls" hidden><button type="button" id="hl-prev" aria-label="Previous handout category">↑</button><button type="button" id="hl-next" aria-label="Next handout category">↓</button></div></div>
<div class="hl-selector-bottom"><a id="hl-category-link" href="?cat={first['key']}#browse">Browse this category ↗</a><button type="button" id="hl-pause" aria-pressed="false" hidden>Pause motion</button></div>
<div class="hl-progress" aria-hidden="true"><span></span></div></div>
<p class="hl-lead hero-tagline">Food guides for Filipino kitchens, records for your next visit, and plans to keep close. Free to print, fill in, and share.</p>
<div class="hl-actions"><a class="hl-primary" href="#browse">Browse all handouts <span aria-hidden="true">↗</span></a><a href="#how">How to use them →</a></div>
<p class="hl-fine">Free · No account required · A4 ready</p>{xpl}</div>
<figure class="hl-preview"><div class="hl-preview-top"><span>FROM THE LIBRARY</span><span id="hl-preview-kind">{esc(first['label'])}</span></div>
<a id="hl-preview-link" href="{esc(first['pdf'])}" aria-label="Open {esc(first['title'])}"><div class="hl-paper"><canvas id="hl-genie" aria-hidden="true"></canvas><img id="hl-cover" src="{esc(first['thumb'])}" width="240" height="339" alt="First page of {esc(first['title'])}" fetchpriority="high"></div></a>
<figcaption><span id="hl-preview-meta">{str(first['pages']) + ' pages' if first['pages'] else 'Printable resource'}{' · Fillable' if first['fillable'] else ''}</span><h2 id="hl-preview-title">{esc(first['title'])}</h2><span class="hl-preview-hint">Open the handout ↗</span></figcaption><button type="button" id="hl-preview-transition" style="position:relative;display:block;margin:18px auto 0;padding:10px 16px;border:1px solid #8edbd066;border-radius:8px;background:#ffffff0a;color:#d7eeea;cursor:pointer">Preview transition ↓</button></figure></div>
<section class="hl-counts" aria-labelledby="hl-count-title"><div class="hl-count-heading"><h2 id="hl-count-title">A handout for your next step.</h2><span>{len(pub)} handouts · {sum(bool(r['fillable']) for r in pub)} fillable</span></div><div class="hl-tiles">{tiles}</div>
<p class="hl-fine">Published library totals. Each handout is counted once, in its listed category. Languages and review dates are shown on each card.</p><div class="hl-sharing"><p class="hero-meta hl-sr">Share this collection</p>{slot}</div></section>
<p id="hl-status" class="hl-sr" role="status"></p></div></section>
<script type="application/json" id="hl-data">{config}</script>'''
    scenarios = '''<section class="hl-scenarios ho-sec" aria-labelledby="hl-scenario-title"><p class="hl-eyebrow">BUILT AROUND YOUR NEXT STEP</p><h2 id="hl-scenario-title">From the visit. Into everyday life.</h2><p class="ho-intro">Choose a starting point, then make the handout useful for the person taking it home.</p>
<div class="hl-scenario-grid">
<article><span class="hl-role">PATIENTS &amp; CARE PARTNERS</span><h3>Bring a clearer picture to your next visit.</h3><ol><li>Choose a log for what your team asks you to track.</li><li>Fill in your readings and questions.</li><li>Bring the record to your next appointment.</li></ol><a href="?cat=logs#browse">Find a log or tracker ↗</a></article>
<article><span class="hl-role">CLINICIANS</span><h3>Turn advice into a take-home plan.</h3><ol><li>Choose a handout that fits the conversation.</li><li>Use Prepare &amp; print to highlight key points and add individual targets.</li><li>Review the plan together before printing.</li></ol><a href="/downloads/prepare">Prepare a handout ↗</a></article>
<article><span class="hl-role">DIALYSIS STAFF</span><h3>Keep useful forms close to the team.</h3><ol><li>Browse the staff and quality collection.</li><li>Check the form and its review date.</li><li>Print the pages that fit your unit’s workflow.</li></ol><a href="?cat=staff#browse">Browse staff resources ↗</a></article>
</div></section>'''
    return hero, scenarios

def css():
    return '<style id="handout-landing-css">' + (ROOT/'assets/handout-landing.css').read_text() + '</style>'

def script():
    return '<script id="handout-landing-js">' + (ROOT/'assets/handout-landing.js').read_text() + '</script>'
