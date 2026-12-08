"""Course-home landing composition; also refreshes an already decorated home safely."""
from pathlib import Path
import hashlib, html, re
import course as C
ROOT = Path(__file__).resolve().parents[2]
GROUPS = [
    ('Get oriented', 'Follow the blood. Follow the filtrate.', list(range(4)), 'Start with Module 0', 'kidney-physiology-concept-tile.webp', ['Take the guided tour', 'Build a model of balance', 'Connect clearance and transport']),
    ('Explore the mechanisms', 'See how the kidney keeps balance.', list(range(4, 11)), 'Explore filtration', 'normal-kidney-physiology-04-filtration-and-feedback-concept-tile.webp', ['Filtration and feedback', 'Sodium, water and potassium', 'Acid–base, hormones and wastes']),
    ('Put it together', 'Predict, interpret and teach back.', [11, 12], 'Start with kidney tests', 'normal-kidney-physiology-11-tests-concept-tile.webp', ['Interpret blood and urine tests', 'Work through integrated cases', 'Explain your reasoning'])
]
def asset(name):
    return '/assets/' + name + '?v=' + hashlib.sha1((ROOT/'assets'/name).read_bytes()).hexdigest()[:10]
def hero(metadata=""):
    panels, tiles = [], []
    for i,(name,sub,nums,cta,img,steps) in enumerate(GROUPS):
        module = C.MODULES[nums[0]]
        href = C.file_for(module[0], module[1]).removesuffix('.html')
        label = f'Modules {nums[0]}–{nums[-1]}'
        panels.append(f'''<article class="pl-path" data-path="{i}"{' hidden' if i else ''}>
<p class="pl-label">{label}</p><h2>{name}</h2><p class="pl-description">{sub}</p>
<a class="pl-primary" href="{href}">{cta} <span aria-hidden="true">↗</span></a></article>''')
        tiles.append(f'''<a class="pl-count{' is-active' if not i else ''}" data-count-path="{i}" href="{href}"><span class="pl-number" data-total="{len(nums)}">{len(nums):02d}</span><span>{name}<small>{label} · {sum(C.MODULES[n][5] for n in nums)} min</small></span><span aria-hidden="true">↗</span></a>''')
    scenes=[]
    for i,(name,sub,nums,cta,img,steps) in enumerate(GROUPS):
        scenes.append(f'''<div class="pl-scene" data-scene="{i}"{' hidden' if i else ''}>
<img src="/images/{img}" alt="" width="640" height="360" {'fetchpriority="high"' if not i else 'loading="lazy"'} decoding="async">
<div class="pl-scene-body"><p class="pl-label">Your learning path · {i+1:02d} / 03</p><h3>{name}</h3><ol>{''.join('<li>'+html.escape(s)+'</li>' for s in steps)}</ol></div></div>''')
    return f'''<!-- PHYSIOLOGY-LANDING-START -->
<section class="hero kp-home-hero kph pl-hero" aria-labelledby="pl-title">
<div class="container">
<div class="pl-layout"><div class="pl-copy">
<div class="hero-tag">Free course · {len(C.MODULES)} modules · clinicians &amp; students</div>
<h1 id="pl-title">Normal Kidney<br><em>Physiology</em></h1>
<div class="pl-selector" aria-label="Choose a learning path">
<div class="pl-paths">{''.join(panels)}</div>
<div class="pl-controls" hidden><button type="button" data-prev aria-label="Previous learning path">↑</button><button type="button" data-next aria-label="Next learning path">↓</button><span class="pl-progress" aria-hidden="true">01 / 03</span><button type="button" data-pause aria-pressed="false">Pause paths</button></div>
<span class="pl-sr" role="status" aria-live="polite"></span>
</div>
<p class="pl-intro">{html.escape(C.SUBTITLE)}</p>
<div class="pl-links"><a href="#modules">See all modules <span aria-hidden="true">↓</span></a><a href="calc-kidney-balance-explorer">Balance Explorer <span aria-hidden="true">↗</span></a></div>
</div><div class="pl-visual">{''.join(scenes)}</div></div>
<div class="pl-counts" aria-label="Modules by learning path">{''.join(tiles)}</div>
<p class="pl-note">{len(C.MODULES)} modules · {sum(m[5] for m in C.MODULES)} minutes of estimated reading · Free, with no account required.</p>
<div class="hero-meta pl-metadata">{metadata}</div>
</div></section>
<script src="{asset('physiology-landing.js')}" defer></script>
<!-- PHYSIOLOGY-LANDING-END -->'''
def scenarios():
    return '''<!-- PHYSIOLOGY-PATHWAYS-START -->
<section class="section pl-scenarios" id="learning-paths" aria-labelledby="pl-scenarios-title">
<div class="section-tag">Make it useful</div><h2 id="pl-scenarios-title">Start with the question you have.</h2>
<div class="pl-scenario-grid">
<article><p class="pl-label">Students · first pass</p><h3>Build the whole picture.</h3><p>Begin with the guided tour, then follow balance, blood flow and transport. Use the course map to keep the pieces connected.</p><a href="kidney-physiology">Take the guided tour ↗</a></article>
<article><p class="pl-label">Clinicians · refresher</p><h3>Work back from a result.</h3><p>Review what blood and urine tests measure. Revisit the relevant mechanism, then try the numbers in the Balance Explorer.</p><a href="normal-kidney-physiology-11-tests">Review kidney tests ↗</a></article>
<article><p class="pl-label">Educators · teaching</p><h3>Ask for a prediction.</h3><p>Open the integrated cases. Ask learners to predict the response and explain the mechanism before they check the reasoning.</p><a href="normal-kidney-physiology-12-integrate">Open the integrated module ↗</a></article>
</div></section>
<!-- PHYSIOLOGY-PATHWAYS-END -->'''
def enhance(doc):
    match=re.search(r'<div class="hero-meta(?: pl-metadata)?">(.*?)</div>',doc,re.S)
    metadata=match[1] if match else ""
    doc=doc.replace("/images/og/normal-kidney-physiology-og.jpg", "/images/og/normal-kidney-physiology-landing.jpg")
    css=f'<link id="physiology-landing-css" rel="stylesheet" href="{asset("physiology-landing.css")}">'
    doc=re.sub(r'<link id="physiology-landing-css"[^>]*>\s*','',doc)
    doc=doc.replace('</head>',css+'\n</head>')
    # The explainer card sits in the hero, under its links (William, Dec 8 2026).
    explainer=re.search(r'<!-- KP-EXPLAINER-START -->.*?<!-- KP-EXPLAINER-END -->',doc,re.S)
    block=explainer[0] if explainer else ''
    def hero_x():
        h=hero(metadata)
        if not block: return h
        k='</div>\n'; a=h.index(k,h.index('<div class="pl-links">'))+len(k)
        return h[:a]+block+'\n'+h[a:]
    if '<!-- PHYSIOLOGY-LANDING-START -->' in doc:
        a,b=doc.index('<!-- PHYSIOLOGY-LANDING-START -->'),doc.index('<!-- PHYSIOLOGY-LANDING-END -->')
        if block and block not in doc[a:b]:   # older layout: the card sat before the course map
            doc=doc.replace(block+'\n','',1) if block+'\n' in doc else doc.replace(block,'',1)
        doc=re.sub(r'<!-- PHYSIOLOGY-LANDING-START -->.*?<!-- PHYSIOLOGY-LANDING-END -->',lambda _:hero_x(),doc,flags=re.S)
    else:
        pattern=r'<section class="hero kp-home-hero kph">.*?</section>\s*<script>.*?</script>'
        match=re.search(pattern,doc,re.S)
        if not match: raise ValueError('Course home hero not found')
        doc=doc[:match.start()]+hero_x()+doc[match.end():]
    doc=re.sub(r'<!-- PHYSIOLOGY-PATHWAYS-START -->.*?<!-- PHYSIOLOGY-PATHWAYS-END -->\s*','',doc,flags=re.S)
    doc=doc.replace('<main class="container">','<main class="container">\n'+scenarios(),1)
    return doc
if __name__=='__main__':
    p=ROOT/'guides/normal-kidney-physiology.html'
    p.write_text(enhance(p.read_text()))
    print('Refreshed physiology landing; clinical content and shared chrome preserved.')
