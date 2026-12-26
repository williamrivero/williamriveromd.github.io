#!/usr/bin/env python3
"""Build all-track custom curricula, immutable catalogs, question banks, and shared UI tags.
Reading policy v1: 238 English nonfiction words/minute + 15 s per instructional image,
ceil to a whole minute. 238 wpm: Brysbaert (2019), doi:10.1016/j.jml.2019.104047.
Image allowance is site policy, not a research-derived universal inspection speed.
Keep old catalog/bank versions: existing assignment links must retain their requirements.
Run after apply_certificate, before Schola and search. No clinical content is authored here.
"""
import hashlib, html, json, math, re, sys, subprocess
from urllib.parse import urljoin, urlparse
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from tools.academy.apply_certificate import bundle, fingerprint
import explainer_embed as xe
from tools.academy import shared_tracks as ST
from tools.academy.apply_placement import sub_meta
A=ROOT/'academy'; AS=ROOT/'assets'; D=ROOT/'data/academy-curricula'
def write(p,s):
    if not p.exists() or p.read_text()!=s:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
def dump(v):return json.dumps(v,ensure_ascii=False,separators=(',',':'))
def hashed(name):
    p=AS/name;h=hashlib.sha256(p.read_bytes()).hexdigest()[:10];out=p.with_name(p.stem+'.'+h+p.suffix);write(out,p.read_text());return '/assets/'+out.name

def parse_module(p):
    doc=BeautifulSoup(p.read_text(),'html.parser'); form=doc.find(id='nc-quiz')
    if not form:return None
    pass_mark=int(form.get("data-pass",0))
    qs=[]
    for fs in form.select('fieldset.nc-q'):
        legend=fs.find('legend')
        if not legend:continue
        for mark in legend.select('.nc-qn'):mark.decompose()
        opts=fs.select('.nc-opt');labels=[];correct=[]
        for op in opts:
            label=op.find('label');inp=op.find('input',attrs={'data-correct':True})
            if label and inp:
                labels.append(label.get_text(' ',strip=True));correct.append(inp.get('data-correct')=='1')
        if len(labels)<2 or sum(correct)!=1:raise ValueError(f'Malformed assessment: {p.name}')
        qs.append({'id':str(len(qs)+1),'stem':legend.get_text(' ',strip=True),'options':labels,'correct':correct.index(True),'critical':form.has_attr('data-critical-pass') and fs.get('data-critical')=='1'})
    if not qs:return None
    h1=doc.find('h1');title=h1.get_text(' ',strip=True) if h1 else p.stem
    title=re.sub(r':\s*[^:]*Module \d+$','',title)
    # Learning body only, including tables/checklists/captions, excluding UI and assessment answers.
    body=doc.find('main')
    if not body:return None
    for x in list(body.select('script,style,nav,form,button,.nc-nextprev,.related-guides,.ref-section,#references,#sources,#reading,#quiz,#assessment,#pretest,#study-record,.glossary-section,[data-lang]:not([data-lang="en"]),.pcp-l[data-lang="tl"]')):
        if x.parent:x.decompose()
    images=set()
    for im in body.find_all('img'):
        src=im.get('src','')
        if not src or re.search(r'(qr|avatar|icon|thumb|logo|badge|card\.)',src,re.I):continue
        images.add(re.sub(r'\.(png|jpe?g|webp)$','',src))
    words=len(re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b",body.get_text(' ',strip=True)))
    minutes=max(1,math.ceil(words/238+len(images)*15/60))
    if minutes>480:raise ValueError(f'Unexpected module size: {p.name}')
    return {'id':re.search(r'-(\d\d)-',p.name).group(1),'title':title,'href':p.name,'pass':pass_mark,'words':words,'images':len(images),'minutes':minutes,'questions':qs}

def module_media(doc, hub, mods, inventory):
    def known(path):
        path=urlparse(urljoin('/academy/', path)).path
        return path if path.lstrip('/') in inventory else ''
    hero=next((known(x) for x in ('/images/academy/landing/'+hub.stem+'.webp', '/images/'+hub.stem+'-vignette-hero.webp', '/images/'+hub.stem+'-card.webp') if known(x)), '/images/academy/landing/academy-team-teaching.webp')
    out={}
    for m in mods:
        anchors=[a for a in doc.find_all('a', href=True) if a['href'].split('?')[0].split('/')[-1] in (m['href'], m['href'][:-5]) and a.find('img')]
        card=anchors[0] if anchors else None
        image=known(card.find('img').get('src','')) if card else ''
        if not image:
            image=next((known('/images/'+m['href'][:-5]+suffix) for suffix in ('-card.webp','-rg-thumb.webp','-vignette-hero.webp') if known('/images/'+m['href'][:-5]+suffix)), hero)
        desc=card.select_one('.nc-mod-desc,.tc-mod-desc,.course-desc') if card else None
        out[m['id']]={'image':image,'description':desc.get_text(' ',strip=True) if desc else ''}
    return {'image':hero,'modules':out}

def main():
    D.mkdir(parents=True,exist_ok=True)
    inventory=set(subprocess.check_output(['git','ls-tree','-r','--name-only','HEAD','images'],cwd=ROOT,text=True).splitlines())
    media={'tracks':{}}
    history_path=D/'catalog.json'
    old=json.loads(history_path.read_text()) if history_path.exists() else {'tracks':{},'versions':{}}
    for meta in old['versions'].values():
        old_bank=ROOT/meta['bank'].lstrip('/')
        public_bank='/assets/academy-curricula/'+old_bank.name
        write(ROOT/public_bank.lstrip('/'),old_bank.read_text())
        meta['bank']=public_bank
    catalog={'tracks':{},'versions':old['versions']};banks={}; hubs=[];modules=[]
    for hub in sorted(A.glob('*.html')):
        if re.search(r' \d+\.html$',hub.name):continue
        pages=sorted(p for p in A.glob(hub.stem+'-[0-9][0-9]-*.html') if not re.search(r' \d+\.html$',p.name))
        if not pages:continue
        raw=hub.read_text();doc=BeautifulSoup(raw,'html.parser');name=doc.select_one('.nc-cur') or doc.find('h1')
        name=name.get_text(' ',strip=True) if name else hub.stem.replace('-',' ').title()
        ms=[parse_module(p) for p in pages]
        if any(m is None for m in ms):raise ValueError(f'{hub.stem}: every module needs a quiz and learning body')
        media['tracks'][hub.stem]=module_media(doc,hub,ms,inventory)
        payload={'id':hub.stem,'name':name,'policy':'reading-v1-238wpm-15sec-image','modules':ms}
        if hub.stem==ST.STORE:      # one custom-curriculum list for the two tracks that share page addresses (assigned links and saved progress keep working)
            payload['name']=name='Nephrology Nursing: Core and Hemodialysis'
            for m in ms:m['no']={'nephrology-nursing-core':'Core ','hemodialysis-nursing':'Hemodialysis '}[ST.track_slug(m['href'])]+ST.label(m['id'])
        version=hashlib.sha256(dump(payload).encode()).hexdigest()[:20]
        bank_url='/assets/academy-curricula/bank.'+version+'.json'
        write(ROOT/bank_url.lstrip('/'),dump(payload)+'\n')
        catalog['tracks'][hub.stem]=version
        catalog['versions'][version]={'id':hub.stem,'name':name,'policy':payload['policy'],'bank':bank_url,'modules':[{k:v for k,v in m.items() if k!='questions'} for m in ms]}
        hubs.append(hub);modules+=pages
    media_text=dump(media)+'\n'
    media_url='/assets/academy-curricula/media.'+hashlib.sha256(media_text.encode()).hexdigest()[:12]+'.json'
    write(ROOT/media_url.lstrip('/'),media_text)
    write(history_path,dump(catalog)+'\n')
    write(AS/'academy-curricula/catalog.json',dump(catalog)+'\n')
    for ver,t in catalog['versions'].items():banks[ver]=json.loads((ROOT/t['bank'].lstrip('/')).read_text())
    write(ROOT/'functions-lib/curriculum-catalog.js','// Generated by tools/academy/apply_curriculum.py. Retain old versions.\nexport const catalog = '+dump(catalog)+';\nexport const banks = '+dump(banks)+';\n')
    cert='/assets/'+bundle(False);prog='/assets/'+fingerprint('academy-progress',False)
    # Bundle vendored QR library once for the sharing UI.
    share=(AS/'vendor/qrcode-generator.js').read_text()+'\n;\n'+(AS/'academy-curriculum-core.js').read_text()+'\n;\n'+(AS/'academy-curriculum-exam.js').read_text()+'\n;\n'+(AS/'academy-curriculum.js').read_text()
    ui='/assets/academy-curriculum.'+hashlib.sha256(share.encode()).hexdigest()[:10]+'.js';write(ROOT/ui.lstrip('/'),share)
    css=hashed('academy-curriculum.css')
    source=(A/'index.html').read_text();head=source[:source.index('</head>')+7]
    head=sub_meta(head,'Custom Academy Curriculum | Renal Care Academy','Create and share a custom Academy curriculum with automatic reading requirements, module quizzes, a custom final test and a certificate.','https://renalcarematters.com/academy/custom-curriculum')
    og_path=ROOT/'images/og/academy/custom-curriculum.jpg'
    og_hash=hashlib.sha256(og_path.read_bytes()).hexdigest()[:10]
    og_url='https://renalcarematters.com/images/og/academy/custom-curriculum.'+og_hash+'.jpg'
    og_copy=og_path.with_name('custom-curriculum.'+og_hash+'.jpg')
    if not og_copy.exists():og_copy.write_bytes(og_path.read_bytes())
    head=re.sub(r'(<meta (?:property="og:image"|name="twitter:image") content=")[^"]*(">)',lambda m:m[1]+og_url+m[2],head)
    head=re.sub(r'(<meta property="og:image:alt" content=")[^"]*(">)',r'\g<1>Custom Curriculum Builder — Renal Care Academy\g<2>',head)
    head=head.replace('</head>','<meta name="twitter:image:alt" content="Custom Curriculum Builder — Renal Care Academy">\n</head>')
    header=re.search(r'<header\b.*?</header>',source,re.S).group(0)
    # Reuse the Academy's house Appearance trigger; theme.js supplies its shared panel.
    appearance=re.search(r'<div class="float-controls no-print">.*?</div>',source,re.S).group(0)
    tail=f'<link rel="stylesheet" href="{css}">\n'
    head=head.replace('</head>',tail+'</head>')
    page=head+'\n<body>'+header+appearance+xe.ASSETS+'<template id="cc-explainer-template">'+xe.card('custom-curriculum')+'</template>'+'<main id="main" class="cc-wrap"><div id="cc-app"><p>Loading custom curriculum…</p><noscript>Enable JavaScript to create or complete a curriculum.</noscript></div></main><footer class="guide-footer"><p>© 2026 renalcarematters.com · <a href="/academy/">Academy</a> · <a href="/terms">Terms of use</a></p></footer>'+f'<span hidden id="cc-catalog" data-src="/assets/academy-curricula/catalog.json"></span><span hidden id="cc-media" data-src="{media_url}"></span><span hidden id="cc-certificate" data-src="{cert}"></span><script src="{ui}" defer></script></body></html>\n'
    # Write the page as the later steps leave it, so no step rewrites another's output on every run (Dec 5 2026 drift
    # fix): apply_search.py's script tag (it tags every Academy page), then the page's own Dim ids (the <head> and its
    # theme bootstrap come from the landing page, whose ids differ).
    from tools.academy import apply_search
    page=apply_search.tag_page(page,f'<script src="../assets/{apply_search.bundle(True)}" defer></script>')
    from build_theme_dim import refresh_dimg
    page=refresh_dimg(A/'custom-curriculum.html',page)
    write(A/'custom-curriculum.html',page)
    sec_re=re.compile(r'\n*<!-- CUSTOM-CURRICULUM-START -->.*?<!-- CUSTOM-CURRICULUM-END -->\n*',re.S)
    for hub in [A/'index.html']+hubs+[A/(s+'.html') for s in ST.BY_SLUG]:
        s=sec_re.sub('',hub.read_text());s=re.sub(r'\n?<a class="nav-pill cc-entry"[^>]*>.*?</a>', '', s);url='/academy/custom-curriculum'+('' if hub.name=='index.html' else '?track='+ST.store_of(hub.stem))
        section='''
<!-- CUSTOM-CURRICULUM-START --><section class="section" id="custom-curriculum"><style>
#custom-curriculum .cc-discover{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.5fr);gap:0;align-items:center;padding:0;overflow:hidden;border:1px solid var(--border);border-radius:14px;background:var(--white);text-decoration:none;color:var(--text)}#custom-curriculum .cc-discover img{display:block;width:100%;height:100%;min-height:220px;object-fit:cover}#custom-curriculum .cc-discover-body{display:block;padding:24px 28px}#custom-curriculum .cc-discover strong{display:block;font:700 clamp(22px,3vw,30px)/1.2 Inter,system-ui,sans-serif;margin:8px 0 12px;color:var(--text)}#custom-curriculum .cc-discover .cc-discover-note{display:block;font-size:16px;line-height:1.65;color:var(--text-mid)}#custom-curriculum .cc-discover .cc-discover-cta{display:inline-block;margin-top:18px;color:var(--teal);font-size:16px;font-weight:800}#custom-curriculum .cc-discover:hover{border-color:var(--teal)}@media(max-width:620px){#custom-curriculum .cc-discover{grid-template-columns:minmax(0,1fr)}#custom-curriculum .cc-discover img{aspect-ratio:16/8;min-height:0}#custom-curriculum .cc-discover-body{padding:22px}}
</style><div class="section-tag">For clinical heads and educators</div><h2>Custom curriculum</h2><a class="cc-discover" href="__URL__"><img src="/images/academy/landing/academy-team-teaching.webp" width="640" height="360" loading="lazy" decoding="async" alt=""><span class="cc-discover-body"><span class="section-tag">A learning path for your team</span><strong>Choose the modules. Share the curriculum.</strong><span class="cc-discover-note">Build a focused learning plan from any Academy track. Add an optional completion date, then share one link or QR code with your learners.</span><span class="cc-discover-cta">Create custom curriculum</span></span></a></section><!-- CUSTOM-CURRICULUM-END -->
'''.replace('__URL__',url)
        s=s.replace('<div class="nav-pills">','<div class="nav-pills">\n<a class="nav-pill cc-entry" href="'+url+'">Custom curriculum</a>',1)
        if hub.name=='index.html' and '<!-- CROSS-ROLE-START -->' in s:
            section=section.replace('academy-team-teaching.webp','dialysis-head-nurse.webp')   # the team photo is the picture chooser above
            s=s.replace('<!-- CROSS-ROLE-START -->',section+'<!-- CROSS-ROLE-START -->',1)
        else:
            s=s.replace('</main>',section+'</main>',1)
        write(hub,s)
    tag_re=re.compile(r'\n?<script src="[^"]*/assets/academy-curriculum\.[0-9a-f]{10}\.js"[^>]*></script>')
    css_re=re.compile(r'\n?<link rel="stylesheet" href="/assets/academy-curriculum\.[0-9a-f]{10}\.css">')
    prog_re=re.compile(r'\n?<script src="[^"]*assets/academy-progress\.[0-9a-f]{10}\.js"[^>]*></script>')
    css_tag=f'<link rel="stylesheet" href="{css}">';tail_tags=f'<script src="{prog}" defer></script>\n<script src="{ui}" defer></script>\n'
    for p in modules:
        s=p.read_text()
        # Current tags already present once each: leave them where they are. Re-appending them on every run made this
        # script, apply_search.py and patch_vignette_trim.py move each other's tags on ~550 pages (Dec 5 2026 drift fix).
        if s.count(css_tag)==1 and len(css_re.findall(s))==1 and s.count(tail_tags)==1 and len(tag_re.findall(s))==1 and len(prog_re.findall(s))==1:continue
        s=prog_re.sub('',css_re.sub('',tag_re.sub('',s)))
        s=s.replace('</head>',f'<link rel="stylesheet" href="{css}">\n</head>')
        write(p,s.replace('</body>',f'<script src="{prog}" defer></script>\n<script src="{ui}" defer></script>\n</body>'))
    print(f'Custom curricula: {len(hubs)} tracks, {len(modules)} modules; {len(catalog["versions"])} retained versions.')
if __name__=='__main__':main()
