#!/usr/bin/env python3
"""Journal Club pages: mock -> production chrome (Nov 30 2026, Dr. Rivero; docs/journal-club/HANDOFF.md section 3).

Idempotent. For every journal-club/*.html:
  - removes the mock comment, the yellow .mock-bar (markup and CSS) and <meta name="robots" content="noindex">
  - removes the unhashed /assets/site-nav.js tag (patch_site_nav.py then adds the hashed one)
  - landing page: replaces the placeholder hero with the section-style animated hero used by the other section
    landing pages (color wash via patch_hero_wash.py, drifting appraisal words and rising icons, count chips)
  - adds the round Appearance button (Auto/Light/Dim/Dark/E-paper; the bootstrap comes from patch_theme_modes.py)
  - adds the share bar (assets/share-buttons.js) with a pre-sized slot under the hero dek (no layout shift)
  - adds the image lightbox (assets/image-lightbox.js + its overlay CSS) on every appraisal with a figure
  - points og:image at images/og/journal-club-*.jpg (art from docs/journal-club/IMAGE-PROMPTS.md)
Then run: patch_site_nav.py, patch_hero_wash.py, patch_theme_modes.py, generate_sitemap.py.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
JC = ROOT / "journal-club"

FLOAT = ('<div class="float-controls">\n  <button class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change the appearance">'
         '<span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>\n</div>')
REVIEW_CSS = '.box.first{background:var(--lpurple);border-color:rgba(75,50,128,.22);color:var(--text-mid);font-size:15.5px;line-height:1.6;}\n.box.first b{color:var(--text);}\n.chg .st.done{background:#dcfce7;color:#14532d;} html[data-theme~="dark"] .chg .st.done{background:#14532d;color:#dcfce7;}\n'
FLOAT_CSS = REVIEW_CSS + """.float-controls{position:fixed;bottom:24px;right:24px;display:flex;flex-direction:column;gap:10px;z-index:9999;}
.float-btn{width:44px;height:44px;border-radius:50%;border:1px solid rgba(31,56,100,.18);background:#fff;color:#1f3864;display:flex;align-items:center;justify-content:center;cursor:pointer;box-shadow:0 6px 20px rgba(15,30,46,.18);transition:transform .2s,box-shadow .2s;position:relative;}
.float-btn:hover{transform:translateY(-2px);box-shadow:0 10px 28px rgba(15,30,46,.24);}
.float-btn svg{width:20px;height:20px;}
.float-tooltip{position:absolute;right:54px;top:50%;transform:translateY(-50%);white-space:nowrap;background:rgba(20,28,42,.92);color:#fff;font:600 12px/1 Inter,system-ui,sans-serif;padding:7px 10px;border-radius:8px;opacity:0;pointer-events:none;transition:opacity .2s;}
.float-btn:hover .float-tooltip{opacity:1;}
html[data-theme~="dark"] .float-btn{background:#1a2535;color:#e2b95f;border-color:rgba(255,255,255,.18);box-shadow:0 6px 20px rgba(0,0,0,.5);}

@media print{.float-controls,.jc-float,.rcm-share,.rcm-share-slot{display:none!important;}}"""

SHARE_TAG = '<script defer src="/assets/share-buttons.js"></script>'

# ---- image lightbox (Dec 2 2026): appraisal figures open in assets/image-lightbox.js; its overlay CSS lives in the
# guides' MASTER_CSS, which Journal Club pages do not load, so it is copied here (from patch_master_css.py).
LB_TAG = '<script defer src="/assets/image-lightbox.js?v=20261202-calm"></script>'
LB_CSS = """.jc-fig img{cursor:zoom-in;}
.jc-fig.jc-va{max-width:640px;margin-left:auto;margin-right:auto;}
.jc-fig .fig-abbrevs{display:none;}
#img-lb.lb-overlay {
display: none; position: fixed; inset: 0;
background: rgba(0,0,0,.93); z-index: 9500;
flex-direction: column; align-items: center; justify-content: center;
padding: 20px 16px 16px; cursor: pointer; overflow-y: auto;
}
#img-lb.lb-overlay.open { display: flex; }
.lb-body {
display: flex; flex-direction: column; align-items: center;
max-width: min(95vw, 1280px); cursor: default;
}
.lb-img {
max-width: 100%; max-height: 72vh; border-radius: 8px;
object-fit: contain; box-shadow: 0 8px 48px rgba(0,0,0,.7);
cursor: zoom-in; display: block;
}
.lb-caption-panel {
width: 100%; background: rgba(255,255,255,.07);
border: 1px solid rgba(255,255,255,.13); border-top: none;
border-radius: 0 0 8px 8px; padding: 14px 18px;
}
.lb-desc {
color: rgba(255,255,255,.88); font-size: 13px; line-height: 1.6;
margin: 0 0 10px; font-style: italic;
}
.lb-desc:last-child { margin-bottom: 0; }
.lb-abbrevs {
display: grid; grid-template-columns: auto 1fr;
column-gap: 12px; row-gap: 3px; margin: 0;
border-top: 1px solid rgba(255,255,255,.1); padding-top: 10px;
}
.lb-abbrevs dt {
color: rgba(255,255,255,.5); font-size: 11px; font-weight: 700;
font-variant-numeric: tabular-nums; white-space: nowrap;
}
.lb-abbrevs dd {
color: rgba(255,255,255,.72); font-size: 11px; margin: 0;
}
.lb-close {
position: fixed; top: 16px; right: 20px;
color: #fff; font-size: 24px; line-height: 1;
background: rgba(255,255,255,.13); border: 1px solid rgba(255,255,255,.25);
border-radius: 50%; width: 40px; height: 40px;
display: flex; align-items: center; justify-content: center;
cursor: pointer; transition: background .15s; z-index: 9501;
}
.lb-close:hover { background: rgba(255,255,255,.28); }
.lb-hint {
margin-top: 14px; color: rgba(255,255,255,.3); font-size: 11px;
pointer-events: none; text-align: center; letter-spacing: .02em;
}
@media (max-width: 600px) {
.lb-img { max-height: 58vh; }
.lb-hint { white-space: normal; font-size: 10px; }
}
@media print { #img-lb.lb-overlay { display: none !important; } }
#img-lb.lb-overlay{z-index:100050;} .lb-close{z-index:100051;}\n#img-lb.lb-overlay{padding:56px 12px 12px;justify-content:flex-start;} #img-lb .lb-body{max-width:min(98vw,1800px);width:100%;} #img-lb .lb-img{max-height:calc(100svh - 80px);max-width:100%;width:auto;}
#img-lb.lb-overlay{background:rgba(8,12,20,.97);} #img-lb .lb-caption-panel{background:#161d29;} #img-lb .lb-hint{color:rgba(255,255,255,.5);}"""

# ---- landing hero, same family as the Videos / Calculators / Academy heroes ----
HERO_CSS = """.w-hero.jc-anim{position:relative;overflow:hidden;background:linear-gradient(135deg,#efe9fb 0%,#eaf0fb 45%,#e6f4f1 75%,#fdf4ea 100%);border-bottom:1px solid var(--border);}
html[data-theme~="dark"] .w-hero.jc-anim{background:linear-gradient(135deg,#221a3a 0%,#16203a 50%,#10292b 78%,#2a1f14 100%);}
.w-hero.jc-anim .in{position:relative;z-index:2;max-width:1120px;margin:0 auto;padding:44px 20px 36px;}
.w-hero.jc-anim .w-tag{display:inline-block;font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;border:1px solid;border-radius:999px;padding:7px 12px;}
.w-hero.jc-anim .w-stats{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;}
.w-hero.jc-anim .w-stat{font:600 14px/1 Inter,system-ui,sans-serif;color:var(--text-mid);background:rgba(255,255,255,.8);border:1px solid var(--border);border-radius:999px;padding:8px 13px;}
html[data-theme~="dark"] .w-hero.jc-anim .w-stat{background:rgba(23,34,53,.85);}
.w-hero.jc-anim .w-tag{color:var(--purple);background:rgba(75,50,128,.1);border-color:rgba(75,50,128,.24);}
html[data-theme~="dark"] .w-hero.jc-anim .w-tag{color:#d6c8f5;background:rgba(185,163,227,.12);border-color:rgba(185,163,227,.32);}
.w-hero.jc-anim .w-lead{font:400 18px/1.6 "Nunito Sans",Manrope,system-ui,sans-serif;color:var(--text-mid);margin:0;max-width:720px;}
.w-hero.jc-anim .w-stat b{color:var(--purple);} html[data-theme~="dark"] .w-hero.jc-anim .w-stat b{color:#fff;}
.jc-float{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1;}
.jw-w,.jw-i{position:absolute;top:0;left:0;opacity:0;will-change:transform,opacity;}
.jw-w{font:600 16px/1 Inter,system-ui,sans-serif;white-space:nowrap;}
.jw-i svg{display:block;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}
.jw-c0{color:#4B3280;} .jw-c1{color:#1f3864;} .jw-c2{color:#1A6B72;} .jw-c3{color:#b45309;}
html[data-theme~="dark"] .jw-c0{color:#c4b5fd;} html[data-theme~="dark"] .jw-c1{color:#c7d2fe;} html[data-theme~="dark"] .jw-c2{color:#7fd6c4;} html[data-theme~="dark"] .jw-c3{color:#fcd34d;}
@keyframes jw-drift{0%{transform:translate(var(--x0),var(--y0)) rotate(var(--r));opacity:0;}12%,88%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--y1)) rotate(var(--r));opacity:0;}}
@keyframes jw-rise{0%{transform:translate(var(--x0),0) rotate(var(--r));opacity:0;}15%,80%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--rise)) rotate(var(--r2));opacity:0;}}
@media (prefers-reduced-motion:reduce){.jw-w,.jw-i{animation:none!important;opacity:.09;}}
@media (max-width:600px){.w-hero.jc-anim .in{padding:30px 16px 24px;}}"""

HERO_JS = r"""<script id="jc-hero-js">(function(){var wrap=document.querySelector('.jc-float');if(!wrap)return;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
var WORDS=['Randomized','Cohort','PICO','Bias','Confidence interval','Absolute risk','NNT','Certainty','Surrogate','Hazard ratio',
 'Physiology first','Verdict','Open access','Evidence watch','Crossover','Primary outcome','Funding','Kidney International','In plain words','Appraisal'];
var I='<svg viewBox="0 0 24 24" width="SZ" height="SZ">';
var ICONS=['<path d="M4 5.5A1.5 1.5 0 0 1 5.5 4H15l5 5v9.5a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z"/><path d="M15 4v5h5"/>',
 '<circle cx="10.5" cy="10.5" r="6"/><path d="m15 15 5 5"/>','<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
 '<path d="M12 3v18M5 7h14"/><path d="m5 7-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z"/>',
 '<path d="M5 12.5 10 17 19 7"/>','<path d="M4 12h3l2-6 4 12 2-6h5"/>'];
function rnd(a,b){return a+Math.random()*(b-a);}
var small=innerWidth<640,f=document.createDocumentFragment(),i,el,NW=small?8:15,NI=small?6:11;
for(i=0;i<NW;i++){el=document.createElement('span');el.className='jw-w jw-c'+(i%4);el.textContent=WORDS[i%WORDS.length];
 el.style.fontSize=rnd(11,21).toFixed(1)+'px';el.style.top=rnd(-2,96)+'%';var y0=rnd(-10,10);
 el.style.setProperty('--x0',rnd(-14,6)+'vw');el.style.setProperty('--x1',rnd(88,118)+'vw');el.style.setProperty('--y0',y0+'px');
 el.style.setProperty('--y1',(y0+rnd(-30,30))+'px');el.style.setProperty('--r',rnd(-6,6).toFixed(1)+'deg');el.style.setProperty('--op',rnd(.12,.26).toFixed(2));
 var d=rnd(18,36);if(!still)el.style.animation='jw-drift '+d.toFixed(1)+'s '+(-rnd(0,d)).toFixed(1)+'s linear infinite';else el.style.transform='translate('+rnd(0,85)+'vw,0)';f.appendChild(el);}
for(i=0;i<NI;i++){el=document.createElement('span');el.className='jw-i jw-c'+((i+1)%4);var sz=Math.round(rnd(18,40));
 el.innerHTML=I.replace(/SZ/g,sz)+ICONS[i%ICONS.length]+'</svg>';el.style.top='100%';var x=rnd(2,96);
 el.style.setProperty('--x0',x+'vw');el.style.setProperty('--x1',(x+rnd(-6,6))+'vw');el.style.setProperty('--rise',-rnd(320,520)+'px');
 el.style.setProperty('--r',rnd(-14,14).toFixed(0)+'deg');el.style.setProperty('--r2',rnd(-14,14).toFixed(0)+'deg');el.style.setProperty('--op',rnd(.14,.28).toFixed(2));
 var dd=rnd(14,26);if(!still)el.style.animation='jw-rise '+dd.toFixed(1)+'s '+(-rnd(0,dd)).toFixed(1)+'s ease-in-out infinite';else{el.style.top=rnd(10,80)+'%';el.style.transform='translate('+x+'vw,0)';}f.appendChild(el);}
wrap.appendChild(f);
document.addEventListener('visibilitychange',function(){wrap.style.display=document.hidden?'none':'';});})();</script>"""


def landing_hero(n_appraisals: int) -> str:
    return f"""<section class="w-hero jc-anim">
  <div class="jc-float" aria-hidden="true"></div><div class="in">
<span class="w-tag">Broaden · Journal Club</span>
<h1>Journal <em>Club</em></h1>
<p class="w-lead hero-tagline">Careful readings of new kidney research: what each study found, how far to trust it, and what it changes for patients and clinicians in the Philippines. Learn to appraise any study yourself before you use it in practice.</p>
<div class="rcm-share-slot" aria-hidden="true"></div>
<div class="w-stats"><span class="w-stat"><b>{n_appraisals}</b> appraisals</span><span class="w-stat">New entries every month</span><span class="w-stat">Free · physician-written</span></div>
</div></section>"""


def process(p: Path, n_appraisals: int) -> bool:
    s = p.read_text(encoding="utf-8")
    o = s
    s = re.sub(r'<!-- MOCK \(Nov 30 2026\)[^>]*-->\n?', '', s)
    s = re.sub(r'<meta name="robots" content="noindex">\n?', '', s)
    s = re.sub(r'\s*<div class="mock-bar">.*?</div>', '', s, flags=re.S)
    s = re.sub(r'\.mock-bar\{[^}]*\}\n?', '', s)
    s = s.replace(',.mock-bar{display', '{display').replace('.site-header,.mock-bar{', '.site-header{')
    s = re.sub(r'\s*<script src="/assets/site-nav\.js"></script>', '', s)
    s = s.replace('appraisals (mock)', 'appraisals')
    if p.name == "index.html":
        s = re.sub(r'<section class="jc-hero">.*?</section>', landing_hero(n_appraisals), s, count=1, flags=re.S)
        s = re.sub(r'(<span class="w-stat"><b>)\d+(</b> appraisals)', lambda m: m.group(1) + str(n_appraisals) + m.group(2), s, count=1)
        s = re.sub(r'\.jc-hero[^{]*\{[^}]*\}\n?|html\[data-theme~="dark"\] \.jc-hero[^{]*\{[^}]*\}\n?|\.jc-figure[^{]*\{[^}]*\}\n?|html\[data-theme~="dark"\] \.jc-figure\{[^}]*\}\n?|\.jc-tag\{[^}]*\}\n?|\.jc-lead\{[^}]*\}\n?|\.jc-stats\{[^}]*\}\n?|\.jc-stat[^{]*\{[^}]*\}\n?|html\[data-theme~="dark"\] \.jc-stat\{[^}]*\}\n?', '', s)
        s = re.sub(r'<style id="jc-hero-css">.*?</style>\n', '', s, flags=re.S)
        s = s.replace('</head>', f'<style id="jc-hero-css">\n{HERO_CSS}\n</style>\n</head>', 1)
        if 'id="jc-hero-js"' not in s:
            s = s.replace('</body>', HERO_JS + '\n</body>', 1)
    else:
        # share row under the dek: mark the dek as the tagline the share script anchors after, with a pre-sized slot
        s = s.replace('<p class="a-dek">', '<p class="a-dek hero-tagline">', 1)
        if 'rcm-share-slot' not in s:
            s = re.sub(r'(<p class="a-dek hero-tagline">.*?</p>)', r'\1\n<div class="rcm-share-slot" aria-hidden="true"></div>', s, count=1, flags=re.S)
    # Preserve page-specific chrome rules and their position. Only retire the old phone offset.
    def refresh_chrome(match):
        css = match.group(1).replace('@media (max-width:600px){.float-controls{bottom:16px;right:16px;}}', '')
        return '<style id="jc-chrome-css">' + css + '</style>'
    if '<style id="jc-chrome-css">' in s:
        s = re.sub(r'<style id="jc-chrome-css">(.*?)</style>', refresh_chrome, s, flags=re.S)
    else:
        s = s.replace('</head>', f'<style id="jc-chrome-css">\n{FLOAT_CSS}\n</style>\n</head>', 1)
    if 'id="darkToggle"' not in s:
        s = s.replace('</footer>', '</footer>\n' + FLOAT, 1)
    if SHARE_TAG not in s:
        s = s.replace('</body>', SHARE_TAG + '\n</body>', 1)
    if p.name != "index.html" and '<figure' in s:
        s = s.replace('/assets/image-lightbox.js"', '/assets/image-lightbox.js?v=20261202-calm"')
        s = re.sub(r'<style id="jc-lb-css">.*?</style>\n', '', s, flags=re.S)
        s = s.replace('</head>', f'<style id="jc-lb-css">\n{LB_CSS}\n</style>\n</head>', 1)
        if LB_TAG not in s:
            s = s.replace('</body>', LB_TAG + '\n</body>', 1)
    if s != o:
        p.write_text(s, encoding="utf-8")
        return True
    return False


def main():
    pages = sorted(JC.glob("*.html"))
    n = len([q for q in pages if q.name != "index.html"])
    for p in pages:
        print(("updated " if process(p, n) else "same    ") + p.name)


if __name__ == "__main__":
    main()
