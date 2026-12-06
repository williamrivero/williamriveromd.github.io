"""Render the Journal Club hero from the same tiles as the appraisal library."""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START = '<!-- JC-COMPOSITION-START -->'
END = '<!-- JC-COMPOSITION-END -->'

def render(s, tiles, topics):
    esc = lambda value: html.escape(str(value), quote=True)
    plain = lambda value: html.unescape(re.sub('<[^>]+>', '', value)).strip()
    data = []
    for key, label, _ in topics:
        group = [t for t in tiles if t['topic'] == key]
        if not group:
            continue
        t = group[0]
        data.append(dict(key=key, label=label, count=len(group), title=plain(t['title']),
                         meta=plain(t['date']) + ' · ' + plain(t['design']), href=t['href']))
    t = data[0]
    search = re.search(r'<!-- JC-SEARCH-HERO-START -->.*?<!-- JC-SEARCH-HERO-END -->', s, re.S)
    explainer = re.search(r'<!-- JC-EXPLAINER-START -->.*?<!-- JC-EXPLAINER-END -->', s, re.S)
    if not search or not explainer:
        raise ValueError('The existing search and explainer must be preserved')
    payload = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    block = f'''{START}
<section class="jl-hero" aria-labelledby="jl-title">
 <div class="jl-grid">
  <div class="jl-copy">
   <p class="jl-eyebrow">Broaden · Journal Club</p>
   <h1 id="jl-title">Read the evidence.<br><em>Make your own judgment.</em></h1>
   <div class="jl-reel">
    <div class="jl-reel-top"><span>Explore <span id="jl-position">01 / {len(data):02}</span></span>
     <div class="jl-controls" hidden><button id="jl-prev" aria-label="Previous topic">‹</button><button id="jl-pause" aria-label="Pause topic rotation" aria-pressed="false">Ⅱ</button><button id="jl-next" aria-label="Next topic">›</button></div>
    </div>
    <h2 id="jl-topic">{esc(t['label'])}</h2>
    <a class="jl-topic-link" id="jl-topic-link" href="#latest" data-jl-topic="{t['key']}">Browse {esc(t['label'])} →</a>
   </div>
   <p class="jl-desc hero-tagline">What did the study find? How far can we trust it? Read kidney research closely, then consider what it means for care in the Philippines.</p>
   <div class="jl-actions"><a class="jl-button jl-primary" href="#latest" data-jl-topic="">Browse all appraisals</a><a class="jl-button" href="#appraise">Appraise it yourself</a></div>
   <p class="jl-free hero-meta">Free · Physician-written · Read, question, discuss</p>
   <span id="jl-status" class="jcl-vh" role="status"></span>
  </div>
  <aside class="jl-visual" aria-label="A starting point for your reading">
   <div class="jl-paper-top"><span>On the reading desk</span><span id="jl-paper-topic">{esc(t['label'])}</span></div>
   <h2 id="jl-paper-title">{esc(t['title'])}</h2>
   <p class="jl-preview-meta" id="jl-paper-meta">{esc(t['meta'])}</p>
   <div class="jl-reading"><span>01</span><span><b>Read the paper</b>Start with the question and study design.</span></div>
   <div class="jl-reading"><span>02</span><span><b>Make your own call</b>Consider the results, limitations, and certainty.</span></div>
   <div class="jl-reading"><span>03</span><span><b>Compare and discuss</b>Then read our appraisal and its Philippine context.</span></div>
   <a class="jl-button" id="jl-paper-link" href="{esc(t['href'])}">Open this appraisal →</a>
  </aside>
 </div>
</section>
<section class="jl-section" aria-label="Explore the appraisal collection">
 <div class="jl-counts">
  <a class="jl-count" href="#latest" data-jl-topic="" aria-label="{len(tiles)} appraisals in the library"><strong aria-hidden="true">{len(tiles)}</strong><span>Appraisals</span><small>Browse the full library →</small></a>
  <a class="jl-count is-active" id="jl-topic-count" href="#latest" data-jl-topic="{t['key']}" aria-label="{t['count']} appraisals: {esc(t['label'])}"><strong aria-hidden="true">{t['count']}</strong><span>{esc(t['label'])}</span><small>Explore this topic →</small></a>
  <a class="jl-count" href="#verdicts" aria-label="5 verdict labels explained"><strong aria-hidden="true">5</strong><span>Verdict labels</span><small>Understand our judgments →</small></a>
 </div>
 <p class="jl-source">Appraisal totals are counted from the library below. The selected topic is part of the total; verdict labels describe our judgments, not the number of studies.</p>
</section>
<section class="jl-section" aria-labelledby="jl-scenarios-title">
 <p class="jl-eyebrow">Start with a question</p><h2 id="jl-scenarios-title">A closer reading. A better discussion.</h2>
 <div class="jl-scenarios">
  <article class="jl-scenario"><h3>Preparing to present?</h3><p>Choose a paper, work through the appraisal checklist, and form a verdict before comparing it with ours.</p><a href="#appraise">Use the appraisal checklist →</a></article>
  <article class="jl-scenario"><h3>Considering a change in practice?</h3><p>Find the topic, examine the outcomes and limitations, then read what the appraisal means for Philippine care.</p><a href="#latest" data-jl-topic="">Find a relevant appraisal →</a></article>
  <article class="jl-scenario"><h3>Reading as a patient or care partner?</h3><p>Start with “In plain words.” Bring questions about the findings and your own care to your clinical team.</p><a href="#patients">Read the patient introduction →</a></article>
 </div>
</section>
<div class="jl-section jl-support"><div><h2>Find a paper or a phrase</h2>{search.group(0)}</div><div>{explainer.group(0)}</div></div>
<script type="application/json" id="jl-data">{payload}</script>
{END}'''
    if START in s:
        s = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda _: block, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<section class="w-hero jc-anim">.*?</section>', lambda _: block, s, count=1, flags=re.S)
        if n != 1:
            raise ValueError('Original Journal Club hero not found')
    tags = []
    for ext in ('css', 'js'):
        path = ROOT / 'assets' / f'journal-landing.{ext}'
        version = hashlib.sha256(path.read_bytes()).hexdigest()[:10]
        url = f'/assets/journal-landing.{ext}?v={version}'
        tags.append(f'<link rel="stylesheet" href="{url}">' if ext == 'css' else f'<script defer src="{url}"></script>')
    # Version only this new page's renderer URL; existing landing pages keep their pinned renderer.
    version = hashlib.sha256((ROOT / 'assets/rcm-hero-effects.js').read_bytes()).hexdigest()[:10]
    tags.append(f'<script defer src="/assets/rcm-hero-effects.js?v={version}"></script>')
    asset_block = '<!-- JC-COMPOSITION-ASSETS -->\n' + '\n'.join(tags) + '\n<!-- /JC-COMPOSITION-ASSETS -->'
    if '<!-- JC-COMPOSITION-ASSETS -->' in s:
        s = re.sub(r'<!-- JC-COMPOSITION-ASSETS -->.*?<!-- /JC-COMPOSITION-ASSETS -->', lambda _: asset_block, s, flags=re.S)
    else:
        s = s.replace('</head>', asset_block + '\n</head>')
    sys.path.insert(0, str(ROOT))
    from patch_share_slot import patch
    return patch(s)[0]
