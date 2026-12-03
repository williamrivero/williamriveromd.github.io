#!/usr/bin/env python3
"""Build all-track custom curricula, immutable catalogs, question banks, and shared UI tags.
Reading policy v1: 238 English nonfiction words/minute + 15 s per instructional image,
ceil to a whole minute. 238 wpm: Brysbaert (2019), doi:10.1016/j.jml.2019.104047.
Image allowance is site policy, not a research-derived universal inspection speed.
Keep old catalog/bank versions: existing assignment links must retain their requirements.
Run after apply_certificate, before Schola and search. No clinical content is authored here.
"""
import hashlib, html, json, math, re, sys
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from tools.academy.apply_certificate import bundle, fingerprint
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

def main():
    D.mkdir(parents=True,exist_ok=True)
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
        payload={'id':hub.stem,'name':name,'policy':'reading-v1-238wpm-15sec-image','modules':ms}
        version=hashlib.sha256(dump(payload).encode()).hexdigest()[:20]
        bank_url='/assets/academy-curricula/bank.'+version+'.json'
        write(ROOT/bank_url.lstrip('/'),dump(payload)+'\n')
        catalog['tracks'][hub.stem]=version
        catalog['versions'][version]={'id':hub.stem,'name':name,'policy':payload['policy'],'bank':bank_url,'modules':[{k:v for k,v in m.items() if k!='questions'} for m in ms]}
        hubs.append(hub);modules+=pages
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
    header=re.search(r'<header\b.*?</header>',source,re.S).group(0)
    # Reuse the Academy's house Appearance trigger; theme.js supplies its shared panel.
    appearance=re.search(r'<div class="float-controls no-print">.*?</div>',source,re.S).group(0)
    tail=f'<link rel="stylesheet" href="{css}">\n'
    head=head.replace('</head>',tail+'</head>')
    page=head+'\n<body>'+header+appearance+'<main id="main" class="cc-wrap"><div id="cc-app"><p>Loading custom curriculum…</p><noscript>Enable JavaScript to create or complete a curriculum.</noscript></div></main><footer class="guide-footer"><p>© 2026 renalcarematters.com · <a href="/academy/">Academy</a> · <a href="/terms">Terms of use</a></p></footer>'+f'<span hidden id="cc-catalog" data-src="/assets/academy-curricula/catalog.json"></span><span hidden id="cc-certificate" data-src="{cert}"></span><script src="{ui}" defer></script></body></html>\n'
    write(A/'custom-curriculum.html',page)
    sec_re=re.compile(r'\n*<!-- CUSTOM-CURRICULUM-START -->.*?<!-- CUSTOM-CURRICULUM-END -->\n*',re.S)
    for hub in [A/'index.html']+hubs:
        s=sec_re.sub('',hub.read_text());s=re.sub(r'\n?<a class="nav-pill cc-entry"[^>]*>.*?</a>', '', s);url='/academy/custom-curriculum'+('' if hub.name=='index.html' else '?track='+hub.stem)
        section='\n<!-- CUSTOM-CURRICULUM-START --><section class="section" id="custom-curriculum"><div class="section-tag">Assigned learning</div><h2>Custom curriculum</h2><p>Clinical heads and educators can select modules, share a curriculum by link or QR code, and require automatic reading time, module quiz passes and a custom final test before a certificate of completion.</p><p><a class="nav-pill" href="'+url+'">Create custom curriculum</a></p></section><!-- CUSTOM-CURRICULUM-END -->\n'
        s=s.replace('<div class="nav-pills">','<div class="nav-pills">\n<a class="nav-pill cc-entry" href="'+url+'">Custom curriculum</a>',1)
        write(hub,s.replace('</main>',section+'</main>',1))
    tag_re=re.compile(r'\n?<script src="[^"]*/assets/academy-curriculum\.[0-9a-f]{10}\.js"[^>]*></script>')
    css_re=re.compile(r'\n?<link rel="stylesheet" href="/assets/academy-curriculum\.[0-9a-f]{10}\.css">')
    prog_re=re.compile(r'\n?<script src="[^"]*assets/academy-progress\.[0-9a-f]{10}\.js"[^>]*></script>')
    for p in modules:
        s=prog_re.sub('',css_re.sub('',tag_re.sub('',p.read_text())))
        s=s.replace('</head>',f'<link rel="stylesheet" href="{css}">\n</head>')
        write(p,s.replace('</body>',f'<script src="{prog}" defer></script>\n<script src="{ui}" defer></script>\n</body>'))
    print(f'Custom curricula: {len(hubs)} tracks, {len(modules)} modules; {len(catalog["versions"])} retained versions.')
if __name__=='__main__':main()
