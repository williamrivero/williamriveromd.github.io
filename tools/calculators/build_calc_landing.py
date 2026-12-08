"""RCM landing composition. Counts and category links come from library cards."""
import re, json, hashlib
from html import escape
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
START, END = '<!-- CALC-LANDING-START -->', '<!-- CALC-LANDING-END -->'
GROUPS = [('kidney','Kidney & dialysis','From kidney function to dialysis review.','eGFR · risk · adequacy'),('labs','Labs, medicines & nutrition','Find the tool that fits the question.','Electrolytes · dosing · nutrition'),('specialties','Across specialties','Bring the right score to the bedside.','Cardiology · critical care · more'),('ages','Every stage of care','Explore age-specific tools and practical scores.','Pediatrics · screening · patient tools')]
def compose(t):
    t=t.replace('<div class="rcm-share-slot" aria-hidden="true"></div>', "")
    groups=[]
    for key,title,desc,short in GROUPS:
        cats=[]; links=set()
        for m in re.finditer(r'<section class="section" id="([^"]+)" data-grp="'+key+r'"[^>]*>(.*?)</section>',t,re.S):
            body=m[2]; hrefs=re.findall(r'<a class="related-card[^"\n]*" href="([^"]+)"',body)
            links.update(hrefs)
            label=re.search(r'<div class="section-tag">(.*?)</div>',body,re.S)[1]
            cats.append((m[1],label))
        groups.append(dict(key=key,title=title,desc=desc,short=short,count=len(links),cats=cats))
    assert all(g['count'] for g in groups)
    cards=''.join(f'<a class="cl-count" href="#{g["cats"][0][0]}" data-group="{i}"><strong data-total="{g["count"]}">{g["count"]}</strong><span>{escape(g["title"])}</span><small>Explore categories ↗</small></a>' for i,g in enumerate(groups))
    panels=''.join(f'<div class="cl-preview" data-preview="{i}"'+(' hidden' if i else '')+'><p class="cl-eyebrow">CHOOSE YOUR STARTING POINT</p><h2>'+escape(g['title'])+'</h2><div class="cl-category-list">'+''.join(f'<a href="#{id}"><span>{label}</span><span aria-hidden="true">↗</span></a>' for id,label in g['cats'])+'</div><p class="cl-preview-note">Open a tool. Check its indications, inputs, formula and references.</p></div>' for i,g in enumerate(groups))
    scenarios=[('Clinicians','A kidney-function question at the bedside.','Start with kidney-function tools, check the intended population and units, then interpret the result in the clinical context.','function','Explore kidney function'),('Dialysis teams','Review a dialysis session.','Open the dialysis category, select the appropriate adequacy or treatment tool, and check the required measurements.','dialysis','Explore dialysis tools'),('Patients & care partners','Prepare for a conversation about care.','Use the patient and care partner toolkit to organize results and questions to discuss with your care team.','calc-patient-care-partner-toolkit.html','Open the care partner toolkit')]
    scenario_html=''.join(f'<article><p class="cl-eyebrow">{escape(role)}</p><h3>{title}</h3><p>{desc}</p><a href="{href if ".html" in href else "#"+href}">{cta} ↗</a></article>' for role,title,desc,href,cta in scenarios)
    data=json.dumps(groups)
    block=f'''{START}
<section class="cl-landing" aria-labelledby="cl-title">
 <div class="cl-inner">
  <div class="cl-hero">
   <div class="cl-copy"><p class="cl-eyebrow">CALCULO · CLINICAL CALCULATORS & TOOLS</p><h1 id="cl-title">A clearer next step.<br><em>Start with the right tool.</em></h1><div class="rcm-share-slot" aria-hidden="true"></div>
    <div class="cl-reel"><div class="cl-reel-top"><span>EXPLORE</span><span id="cl-position">01 / 04</span></div><h2 id="cl-category">Kidney &amp; dialysis</h2><p id="cl-description">From kidney function to dialysis review.</p><div class="cl-progress"><span></span></div><div class="cl-controls"><button type="button" id="cl-prev" aria-label="Previous category">↑</button><button type="button" id="cl-next" aria-label="Next category">↓</button><button type="button" id="cl-pause" aria-pressed="false">Pause motion</button><a id="cl-action" href="#function">Explore kidney &amp; dialysis ↗</a></div></div>
    <p class="cl-intro">Clinical calculators, scores and decision helpers, with the context behind each result.</p><div class="cl-actions"><a class="cl-primary" href="#calculator-library">Find a calculator ↓</a><a href="#calc-app">Get Calculo offline ↗</a></div><p class="cl-free">Free to use · No account required</p>
   </div><div class="cl-scene"><div class="cl-scene-top"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" alt="Renal Care Matters" width="180" height="40"><span>TOOL DIRECTORY</span></div>{panels}</div>
  </div>
  <div class="cl-counts">{cards}</div><p class="cl-source">Distinct tool links within each library group, counted from this page’s catalog. A toolkit counts as one link; groups may overlap.</p>
 </div>
</section>
<section class="cl-scenarios" aria-labelledby="cl-scenarios-title"><p class="cl-eyebrow">BUILT AROUND YOUR NEXT STEP</p><h2 id="cl-scenarios-title">Different roles. A useful starting point.</h2><div>{scenario_html}</div></section>
<script type="application/json" id="cl-data">{data}</script>
{END}'''
    # keep the Calculo explainer card (build_calc_app.py writes it under the hero buttons) when the hero is rebuilt
    xm=re.search(r'<!-- CALCULO-EXPLAINER-START -->.*?<!-- CALCULO-EXPLAINER-END -->',t,re.S)
    if xm and START in t and t.find(START)<xm.start()<t.find(END):
        j=block.find('</div>',block.find('<div class="cl-actions">'))+6
        block=block[:j]+'\n'+xm[0]+'\n'+block[j:]
    if START in t: t=re.sub(re.escape(START)+'.*?'+re.escape(END),lambda m:block,t,flags=re.S)
    else:
        t=t.replace('<section class="hero">',block+'\n<section class="hero" id="calculator-library">',1)
        t=t.replace('<h1>Clinical Calculators <em>&amp; Tools</em></h1><div class="rcm-share-slot" aria-hidden="true"></div>','<h2>Find your calculator</h2>',1)
        t=t.replace('<div class="hx-wash" aria-hidden="true"></div>','',1).replace('<div class="calc-formulas" aria-hidden="true"></div>','',1)
    for ext in ['css','js']:
        src=ROOT/'assets'/f'calc-landing.{ext}'; digest=hashlib.sha256(src.read_bytes()).hexdigest()[:10]
        url=f'/assets/calc-landing.{ext}?v={digest}'
        tag=f'<link id="cl-css" rel="stylesheet" href="{url}">' if ext=='css' else f'<script id="cl-js" src="{url}" defer></script>'
        pat=r'<link id="cl-css"[^>]*>' if ext=='css' else r'<script id="cl-js"[^>]*></script>'
        if re.search(pat,t): t=re.sub(pat,lambda m:tag,t)
        else: t=t.replace('</head>',tag+'\n</head>',1)
    return t
if __name__=='__main__':
    p=ROOT/'guides/calculators.html'; p.write_text(compose(p.read_text()))
