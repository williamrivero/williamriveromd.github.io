"""Shared, catalog-derived landing adapter for all five Atlas section generators."""
import html
import json
import re
from pathlib import Path
from landing_composition import ROOT, asset, render
from atlas_subhero import sibs_nav

SLUGS = {'plates':'illustrations','3d':'3d','px':'pathology','rx':'radiology','va':'videos'}

def catalog(page, kind):
    categories = []
    if kind == 'plates':
        from build_atlas import parse_tabs, DESC
        tabs, labels = parse_tabs(page)
        for key, items in tabs:
            if not items: continue
            c = items[0]
            categories.append(dict(key=key,title=labels[key],count=len(items),href='#'+c['id'],
                image=c['webp'].replace('../','/'),description=DESC[key],sample=c['title'],sampleUrl='#'+c['id']))
    elif kind == '3d':
        from build_atlas_home import models3d
        models = models3d()
        companions = dict(zip(['Kidney anatomy','Microanatomy','Dialysis access and devices','Kidney and the body','Disease and transplant'],
            ['kidney-gross-anatomy-3d','nephron-anatomy-3d','av-fistula-creation-maturation-v2','kidney-functions-cardiorenal-axis','kidney-transplant-surgical-anatomy-hybrid-v2']))
        for group in dict.fromkeys(m['set'] for m in models):
            items = [m for m in models if m['set']==group]; c=items[0]
            preview=next(iter(sorted((ROOT/'images/atlas-thumbs').glob(f'model-{c["id"]}.*.webp'), key=lambda p: p.stat().st_mtime, reverse=True)), None)
            image='/'+str(preview.relative_to(ROOT)) if preview is not None else '/'+str(next((ROOT/'images/atlas-thumbs').glob(companions[group]+'.*.webp')).relative_to(ROOT))
            categories.append(dict(key=c['id'],title=group,count=len(items),href='#'+c['id'],
                image=image,previewNote=('Preview of the 3D model. Open the model to turn it and explore its parts.' if preview is not None else 'Related Atlas illustration of this topic. Open the model for the interactive 3D view.'),description='Turn the model and tap its numbered parts.',sample=c['title'],sampleUrl='#'+c['id']))
    else:
        ident = 'va-data' if kind=='va' else 'rx-data'
        data=json.loads(re.search(r'<script type="application/json" id="'+ident+r'">(.*?)</script>',page,re.S)[1])
        for key,title in data['groups']:
            items=[c for c in data['cases'] if c['g']==key]
            if not items: continue
            c=next((c for c in items if kind!='va' or c['clips']),items[0])
            image=c['clips'][0]['thumbL'] if kind=='va' else c['img']
            categories.append(dict(key=key,title=title,count=len(items),href='#'+c['id'],image=image,
                description=('Watch, pause, and review the teaching points.' if kind=='va' else 'Read the image, then explore its findings and teaching points.'),sample=c['title'],sampleUrl='#'+c['id']))
    return categories

def apply(page,kind):
    esc=html.escape
    cats=catalog(page,kind)
    # The old header is retained in the generated source for its clinical copy,
    # search controls and idempotent refresh by the existing generators.
    pattern = r'<header class="atlas-header">.*?</header>' if kind=='plates' else r'<section class="ash ash-'+kind+r'".*?</section>'
    old=re.search(pattern,page,re.S)
    assert old, kind
    old=old[0]
    title=re.search(r'<h1[^>]*>(.*?)</h1>',old,re.S)[1]
    subtitle=re.search(r'<p class="(?:header-sub|ash-sub)">(.*?)</p>',old,re.S)[1]
    search=''
    if kind == 'plates':
        # Dec 8 2026 (Dr. Rivero): the search moved out of the hero to the bar above the plates (atlas_searchbar.py)
        search=''
    note=re.search(r'<div class="ash-note".*?</div>',old,re.S)
    chips=re.search(r'<ul class="ash-chips".*?</ul>',old,re.S)
    content=render(cats)
    content=content.replace('Previous Atlas section','Previous category').replace('Next Atlas section','Next category')
    content=content.replace('Nephrology<br><em>Visual Atlas</em>',title).replace('FIVE WAYS TO EXPLORE',f'{len(cats)} CATEGORIES TO EXPLORE')
    content=content.replace('From a drawing to a real clinical image.<br>Explore the kidney, notice the details, and test what you see.',subtitle)
    content=content.replace('<div class="at-actions"><a class="at-primary" href="#atl-sections">Choose a section</a><a href="#atl-search">Search the Atlas →</a></div>',search+(chips[0] if chips else ''))
    content=content.replace('</div><p id="at-status"',f'</div><div class="at-wrap at-section-footer">{note[0] if note else ""}{sibs_nav(kind)}</div><p id="at-status"')
    content=content.replace('One kidney. Five ways to learn.',f'{sum(c["count"] for c in cats)} '+{'plates':'illustrations','3d':'models','px':'biopsy images','rx':'radiology cases','va':'video lessons'}[kind]+' · '+str(len(cats))+' categories')
    content=content.replace('Counts reflect the items in each Atlas section, from the same catalog used by the search below. Sections cover overlapping topics.','Counts come from this page’s catalog, grouped exactly as in the collection below.')
    tasks=[('Patients & care partners','Start with one example','Open the example and read its explanation. Bring questions to your care team.',0),('Students, nurses & technicians','Describe what you see','Study the example, then use the collection’s teaching points to check your understanding.',min(1,len(cats)-1)),('Physicians','Teach from an example','Open an example for discussion and review its context before applying it in practice.',min(2,len(cats)-1))]
    cards=''.join(f'<article><p class="at-eyebrow">{esc(role)}</p><h3>{heading}</h3><p>{text}</p><a href="{cats[i]["sampleUrl"]}">{esc(cats[i]["sample"])} →</a></article>' for role,heading,text,i in tasks)
    content=re.sub(r'<div class="at-scenario-grid">.*?</div></section>',lambda _: '<div class="at-scenario-grid">'+cards+'</div></section>',content,flags=re.S)
    if kind=='va':
        # Video ribbon in the hero's right panel (Dec 7 2026, Dr. Rivero); see video_ribbon.py
        from video_ribbon import render as ribbon, CSS as RIBBON_CSS
        vdata=json.loads(re.search(r'<script type="application/json" id="va-data">(.*?)</script>',page,re.S)[1])
        content,nr=re.subn(r'<div class="at-visual">.*?<p class="at-visual-note">.*?</p></div>',lambda _: ribbon(vdata['cases']),content,count=1,flags=re.S)
        assert nr==1
    if kind=='plates':
        # Exploded view of plate A7 in the hero's right panel (Dec 7 2026, Dr. Rivero); see exploded_view.py
        from exploded_view import render as exploded, PLATE
        p7=next(c for _,items in __import__('build_atlas').parse_tabs(page)[0] for c in items if c['id']==PLATE)
        content,nr=re.subn(r'<div class="at-visual">.*?<p class="at-visual-note">.*?</p></div>',lambda _: exploded(p7['title'],p7['num']),content,count=1,flags=re.S)
        assert nr==1
    if kind=='3d':
        # 3D parallax of five model previews in the hero's right panel (Dec 7 2026, Dr. Rivero); see parallax_3d.py
        from parallax_3d import render as parallax
        from build_atlas_home import models3d
        content,nr=re.subn(r'<div class="at-visual">.*?<p class="at-visual-note">.*?</p></div>',lambda _: parallax({m['id']:m['title'] for m in models3d()}),content,count=1,flags=re.S)
        assert nr==1
    if kind=='rx':
        # Grid collage of the page's radiology images in the hero's right panel (Dec 7 2026, Dr. Rivero); see grid_collage.py
        from grid_collage import render as collage
        rdata=json.loads(re.search(r'<script type="application/json" id="rx-data">(.*?)</script>',page,re.S)[1])
        content,nr=re.subn(r'<div class="at-visual">.*?<p class="at-visual-note">.*?</p></div>',lambda _: collage(rdata['cases']),content,count=1,flags=re.S)
        assert nr==1
    if kind=='px':
        # Before/after slider (light vs electron microscopy) in the hero's right panel (Dec 7 2026, Dr. Rivero); see compare_slider.py
        from compare_slider import render as compare
        content,nr=re.subn(r'<div class="at-visual">.*?<p class="at-visual-note">.*?</p></div>',lambda _: compare(),content,count=1,flags=re.S)
        assert nr==1
    page=re.sub(r'\n?<style id="bax-css">.*?</style>','',page,flags=re.S)
    if kind=='px':
        from compare_slider import CSS as BAX_CSS
        page=page.replace('</head>','<style id="bax-css">'+BAX_CSS+'</style>\n</head>',1)
    page=re.sub(r'\n?<style id="rx-collage-css">.*?</style>','',page,flags=re.S)
    if kind=='rx':
        from grid_collage import CSS as RXG_CSS
        page=page.replace('</head>','<style id="rx-collage-css">'+RXG_CSS+'</style>\n</head>',1)
    page=re.sub(r'\n?<style id="px3d-css">.*?</style>','',page,flags=re.S)
    if kind=='3d':
        from parallax_3d import CSS as PX_CSS
        page=page.replace('</head>','<style id="px3d-css">'+PX_CSS+'</style>\n</head>',1)
    page=re.sub(r'\n?<style id="gx-explode-css">.*?</style>','',page,flags=re.S)
    if kind=='plates':
        from exploded_view import CSS as GX_CSS
        page=page.replace('</head>','<style id="gx-explode-css">'+GX_CSS+'</style>\n</head>',1)
    page=re.sub(r'\n?<style id="va-ribbon-css">.*?</style>','',page,flags=re.S)
    if kind=='va':
        page=page.replace('</head>','<style id="va-ribbon-css">'+RIBBON_CSS+'</style>\n</head>',1)
    page=re.sub(r'\n?<!-- ATLAS-COMPOSITION -->.*?<!-- /ATLAS-COMPOSITION -->','',page,flags=re.S)
    # Keep the source header inert: only the new composition is exposed to readers.
    page=page.replace('<template id="at-source-header">','').replace('<!-- /AT-SOURCE --></template>','')
    page=page.replace(old,'<template id="at-source-header">'+old+'<!-- /AT-SOURCE --></template>\n'+content)
    for name in ('css','js'):
        page=re.sub(r'\n?<(?:link|script)[^>]+(?:href|src)="/assets/atlas-landing\.'+name+r'[^>]+>(?:</script>)?','',page)
    page=page.replace('</head>',f'<link rel="stylesheet" href="{asset("atlas-landing.css")}">\n</head>')
    page=page.replace('</body>',f'<script defer src="{asset("atlas-landing.js")}"></script>\n</body>')
    # one search bar on every Atlas page (Dec 8 2026); last, so it survives every generator above
    from atlas_searchbar import apply as apply_bar
    return apply_bar(page,kind)

if __name__=='__main__':
    import sys
    for kind,slug in SLUGS.items():
        p=ROOT/f'guides/nephrology-atlas-{slug}.html'; old=p.read_text(); new=apply(old,kind)
        if '--check' in sys.argv: assert old==new,slug+' landing is stale'
        else: p.write_text(new)
        print(slug,[(c['title'],c['count']) for c in catalog(new,kind)])
