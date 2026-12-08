#!/usr/bin/env python3
"""One search bar for every Atlas page (Dec 8 2026, Dr. Rivero: "The illustrations atlas has a search bar sticky on its
hero. Move that before the plates then apply same search bar and parameters to all atlases").

Placement (his answers, Dec 8 2026):
  Illustrations          full width directly above the plate grid (replaces the hero search and the sidebar search)
  Video Lessons          above the "Show videos for" chips (replaces the lesson-list search)
  3D Models              above the model viewer (replaces the model-list search)
  Biopsy / Radiology     above the Explore / Flashcards / Quiz me tabs (replaces the case-list search)
  Atlas home             keeps its place in "Search the whole Atlas", restyled to match
Each section bar has a scope switch: this section (filters the page's own list) or the whole Atlas (instant results
from atlas/search.json, written by build_atlas_home.py; Imago saves it). The choice is kept in localStorage
`rcm-atlas-scope`. "Try" chips sit under the bar. Sticky under the top bar above 600 px (top 0 on the four section pages,
whose header scrolls away), static on phones, like every sitewide sticky search.

The old per-page search fields stay in the DOM, hidden: the bar drives them (the Illustrations sidebar field feeds
renderCards and atlas-app.js; the list fields feed atlSearch() from build_radiology.py), so filtering, Enter-to-open
and the list counts keep working exactly as before.

apply(page, kind) is idempotent; section_composition.apply() calls it last for the five section pages and
build_atlas_home.py for /atlas/. `python3 tools/atlas/atlas_searchbar.py [--check]` patches the pages in place.
Dark rules use [data-theme~="dark"] (Dim follows them).
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# kind -> (section name for the scope switch, list noun, placeholder, aria label, chips [(label, query)], anchor regex,
#          top: sticky offset)
KINDS = {
    "plates": ("Illustrations", "illustrations", "Search {n} illustrations: a structure, disease, drug or trial",
               "Search the illustrations",
               [("Glomerulus", "glomerulus"), ("Hyperkalemia", "hyperkalemia"), ("AV fistula", "fistula"),
                ("SGLT2 inhibitors", "SGLT2"), ("For patients", "patients")],
               r"<!-- ═══ BODY ═══ -->", "56px"),
    "va": ("Video Lessons", "lessons", "Search the video lessons: a disease, test or procedure",
           "Search the video lessons",
           [("Acute kidney injury", "acute kidney injury"), ("Glomerular disease", "glomerul"), ("Potassium", "kalemia"),
            ("Dialysis", "dialysis"), ("Ultrasound", "ultrasound"), ("Kidney stones", "stones")],
           r'<div class="va-chips"', "0px"),
    "3d": ("3D Models", "models", "Search the 3D models: a structure or procedure", "Search the 3D models",
           [("Nephron", "nephron"), ("AV fistula", "fistula"), ("Catheter", "catheter"), ("Transplant", "transplant"),
            ("Polycystic kidney", "polycystic")],
           r'<div id="m3">', "0px"),
    "px": ("Biopsy Cases", "cases", "Search the biopsy cases: a disease, stain or finding", "Search the biopsy cases",
           [("Lupus nephritis", "lupus"), ("Membranous", "membranous"), ("IgA", "IgA"), ("Diabetic", "diabetic"),
            ("Amyloidosis", "amyloid"), ("Rejection", "rejection")],
           r'<div class="rx-modes"', "0px"),
    "rx": ("Radiology Cases", "cases", "Search the radiology cases: a finding, test or device", "Search the radiology cases",
           [("Hydronephrosis", "hydronephrosis"), ("Kidney stones", "stone"), ("Polycystic kidney", "polycystic"),
            ("Doppler", "doppler"), ("Dialysis access", "dialysis"), ("Transplant", "transplant")],
           r'<div class="rx-modes"', "0px"),
    "home": ("", "", "Try glomerulus, fistula, hydronephrosis, lupus", "Search the whole Atlas",
             [("Glomerulus", "glomerulus"), ("AV fistula", "fistula"), ("Hydronephrosis", "hydronephrosis"),
              ("Lupus", "lupus"), ("Transplant", "transplant"), ("Dialysis catheter", "catheter")],
             None, "56px"),
}

ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" '
        'aria-hidden="true"><circle cx="11" cy="11" r="7.5"/><path d="m20.5 20.5-4.2-4.2"/></svg>')

CSS = r"""
.asb{position:sticky;top:var(--asb-top,56px);z-index:60;box-sizing:border-box;height:68px;padding:10px 0;background:var(--bg,#f6f7fa);
 border-bottom:1px solid var(--border,#dfe3ea)}
.asb *{box-sizing:border-box}
.asb-in,.asb-chips{width:100%;max-width:calc(var(--asb-w,1248px) + 2 * var(--asb-pad,42px));margin:0 auto;padding:0 var(--asb-pad,42px)}
.asb-row{position:relative;display:flex;align-items:center;gap:10px;height:48px}
.asb-q{flex:1;min-width:0;height:48px;display:flex;align-items:center;gap:8px;border:2px solid var(--border,#d5dae3);border-radius:14px;
 padding:0 6px 0 14px;background:var(--white,#fff);cursor:text}
.asb-q:focus-within{border-color:#7c3aed}
.asb-q>svg{width:19px;height:19px;flex:none;color:var(--text-muted,#5b6475)}
.asb-q input{flex:1;min-width:110px;border:0;background:transparent;font:500 16px/1.2 Manrope,system-ui,sans-serif;color:var(--text,#1e2a38);
 padding:12px 0;outline:none;-webkit-appearance:none;appearance:none}
.asb-q input::placeholder{color:var(--text-muted,#5b6475);opacity:1}
.asb-q input::-webkit-search-cancel-button,.asb-q input::-webkit-search-decoration{-webkit-appearance:none;appearance:none;display:none}
.asb-n{flex:0 1 auto;max-width:48%;overflow:hidden;text-overflow:ellipsis;font:600 12.5px/1.2 Inter,system-ui,sans-serif;color:var(--text-muted,#5b6475);white-space:nowrap}
.asb-n:empty{display:none}
button.asb-n{border:0;background:transparent;cursor:pointer;padding:8px 6px;border-radius:8px;color:#6d28d9;text-decoration:underline}
.asb-x{flex:none;width:34px;height:34px;border:0;border-radius:10px;background:transparent;color:var(--text-muted,#5b6475);
 font:400 22px/1 system-ui,sans-serif;cursor:pointer;display:grid;place-items:center}
.asb-x:hover{background:color-mix(in srgb,var(--text,#1e2a38) 9%,transparent)}
.asb-x[hidden],.asb-res[hidden]{display:none!important}
.asb-scope{flex:none;display:flex;height:48px;padding:3px;border:2px solid var(--border,#d5dae3);border-radius:14px;background:var(--white,#fff)}
.asb-scope button{border:0;border-radius:10px;padding:0 14px;background:transparent;color:var(--text-mid,#3b4656);
 font:700 13.5px/1 Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap}
.asb-scope button[aria-checked="true"]{background:#7c3aed;color:#fff}
.asb-q input:focus-visible{outline:none}
.asb-x:focus-visible,.asb-scope button:focus-visible,.asb-chips button:focus-visible,button.asb-n:focus-visible{outline:3px solid #7c3aed;outline-offset:1px}
.asb-res{position:absolute;left:0;right:0;top:calc(100% + 8px);max-height:min(62vh,520px);overflow:auto;background:var(--white,#fff);
 border:1px solid var(--border,#d5dae3);border-radius:14px;box-shadow:0 14px 34px rgba(15,21,32,.18);padding:8px}
.asb-res ul{list-style:none;margin:0;padding:0;display:grid;gap:4px}
.asb-res a{display:flex;align-items:baseline;gap:10px;padding:10px 12px;border-radius:10px;text-decoration:none;color:var(--text,#1e2a38)}
.asb-res a:hover,.asb-res a:focus-visible,.asb-res a.asb-on{background:rgba(124,58,237,.1);outline:none}
.asb-res .k{flex:none;min-width:112px;font:800 11px/1.4 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#6d28d9}
.asb-res .t{font:600 15px/1.4 Manrope,system-ui,sans-serif}
.asb-res p{margin:6px 10px 4px;font-size:13.5px;line-height:1.45;color:var(--text-muted,#5b6475)}
.asb-res p a{display:inline;padding:0;color:#6d28d9;font-weight:700;text-decoration:underline}
.asb-chips{display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin:12px auto 16px}
.asb-chips span{font:700 11.5px/1 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:var(--text-muted,#5b6475)}
.asb-chips button{min-height:36px;padding:7px 14px;border-radius:999px;border:1px solid var(--border,#d5dae3);background:var(--white,#fff);
 color:var(--text,#1e2a38);font:600 13.5px/1.2 Manrope,system-ui,sans-serif;cursor:pointer}
.asb-chips button:hover{border-color:#7c3aed;color:#6d28d9}
.asb-chips button[aria-pressed="true"]{background:#7c3aed;border-color:#7c3aed;color:#fff}
html[data-theme~="dark"] .asb{background:var(--bg,#0f1520);border-bottom-color:var(--border,#2a3548)}
html[data-theme~="dark"] .asb-q,html[data-theme~="dark"] .asb-scope,html[data-theme~="dark"] .asb-res,html[data-theme~="dark"] .asb-chips button{
 background:var(--white,#16202f);border-color:#3a4659}
html[data-theme~="dark"] .asb-q:focus-within{border-color:#a78bfa}
html[data-theme~="dark"] .asb-scope button{color:#c9d2e0}
html[data-theme~="dark"] .asb-scope button[aria-checked="true"],html[data-theme~="dark"] .asb-chips button[aria-pressed="true"]{background:#a78bfa;color:#1b1030}
html[data-theme~="dark"] .asb-res .k,html[data-theme~="dark"] .asb-res p a,html[data-theme~="dark"] button.asb-n,
html[data-theme~="dark"] .asb-chips button:hover{color:#c4b5fd}
html[data-theme~="dark"] .asb-res a{color:#e8eaf0}
html[data-theme~="dark"] .asb-res a:hover,html[data-theme~="dark"] .asb-res a:focus-visible,html[data-theme~="dark"] .asb-res a.asb-on{background:rgba(167,139,250,.16)}
/* the old fields stay in the page for the bar to drive, out of sight */
.atlas-sidebar-search,.atl-ls{display:none!important}
/* things that stick below the bar */
@media (min-width:601px){
 .atlas-sidebar{top:calc(var(--asb-top,56px) + 84px)!important;max-height:calc(100vh - var(--asb-top,56px) - 104px)!important}
 .rx-list,.va-list,.m3-list{top:calc(var(--asb-top,0px) + 80px)!important;max-height:calc(100vh - var(--asb-top,0px) - 92px)!important}
 .rx-stage,.va-stage,.m3-stage{top:calc(var(--asb-top,0px) + 80px)!important}
 .atl-drw.rx-list,.atl-drw.va-list,.atl-drw.m3-list,.atl-drw.atlas-sidebar{top:0!important;max-height:none!important}
}
@media (min-width:601px) and (max-width:900px){.atlas-sidebar{top:calc(var(--asb-top,56px) + 68px)!important}}
@media (max-width:600px){
 .asb{position:static;height:auto;padding:12px 0 4px;border-bottom:0}
 .asb-in,.asb-chips{padding:0 16px}
 .asb-row{flex-wrap:wrap;height:auto;gap:8px}
 .asb-q{flex:1 1 100%}
 .asb-scope{flex:1 1 100%;height:44px}.asb-scope button{flex:1}
 .asb-res{top:calc(100% + 6px)}
 .asb-res .k{min-width:0}.asb-res a{flex-direction:column;gap:2px}
 .asb-chips{flex-wrap:nowrap;overflow-x:auto;margin:10px auto 14px;padding-bottom:4px;scrollbar-width:none}
 .asb-chips::-webkit-scrollbar{display:none}
 .asb-chips button{flex:none}
}
/* the Atlas home keeps its card: the bar sits inside it */
.asb-home{position:sticky;top:56px;height:auto;padding:0;border:0;background:var(--card,#fff);box-shadow:0 0 0 10px var(--card,#fff)}
html[data-theme~="dark"] .asb-home{background:var(--card,#172235);box-shadow:0 0 0 10px var(--card,#172235)}
.asb-home .asb-in,.asb-home~.asb-chips{max-width:none;padding:0}
.asb-home~.asb-chips{margin:14px 0 4px}
@media (max-width:600px){.asb-home{position:static;box-shadow:none;padding:0}.asb-home .asb-in{padding:0}}
@media print{.asb,.asb-chips{display:none!important}}
"""

JS = r"""
(function(){
var bar=document.querySelector('.asb');if(!bar)return;
var kind=bar.getAttribute('data-kind'),q=bar.querySelector('input'),x=bar.querySelector('.asb-x'),n=bar.querySelector('.asb-n'),
    res=bar.querySelector('.asb-res'),sc=[].slice.call(bar.querySelectorAll('.asb-scope button')),
    chips=[].slice.call(document.querySelectorAll('.asb-chips button')),KEY='rcm-atlas-scope',scope='here',D=null,loading=null,hits=[],pick=-1;
if(kind==='home')return;  /* the Atlas home keeps its own results list (build_atlas_home.py) */
try{if(localStorage.getItem(KEY)==='all')scope='all';}catch(e){}
function norm(s){return String(s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function setText(el,t){if(el.textContent!==t)el.textContent=t;}
function target(){return kind==='plates'?document.getElementById('search-input'):document.querySelector('.atl-ls input');}
function fire(el){el.dispatchEvent(new Event('input',{bubbles:true}));}
/* Biopsy and Radiology: the case list exists only in Explore */
function toExplore(){var b=document.querySelector('.rx-modes [data-m="explore"]');if(b&&b.getAttribute('aria-pressed')!=='true')b.click();}
function drawerTab(){var t=document.querySelector('.atl-tab-l.atl-show');if(t)return t;var p=document.querySelector('.atl-pill.atl-show button');return p&&p.offsetParent?p:null;}
function local(){
  var t=target();if(!t)return;var v=q.value;
  if(v.trim())toExplore();
  if(t.value!==v){t.value=v;fire(t);}
  var msg='';
  if(v.trim()){
    if(kind==='plates'){var c=document.getElementById('count-lbl'),k=c&&/\d+/.exec(c.textContent);msg=k?(k[0]==='0'?'No match':k[0]+(k[0]==='1'?' illustration':' illustrations')):'';}
    else{var m=document.querySelector('.atl-ls-n'),e=document.querySelector('.atl-ls-e');msg=e&&!e.hidden?'No match':(m?m.textContent:'');}
  }
  var tab=kind!=='plates'&&v.trim()&&drawerTab();
  if(tab&&msg&&msg!=='No match'){
    if(n.tagName!=='BUTTON'){var b=document.createElement('button');b.type='button';b.className='asb-n';b.setAttribute('aria-live','polite');n.replaceWith(b);n=b;n.addEventListener('click',function(){var d=drawerTab();if(d)d.click();});}
    setText(n,msg+' · Show');n.setAttribute('aria-label',msg+'. Show the list');
  }else{
    if(n.tagName==='BUTTON'){var s=document.createElement('span');s.className='asb-n';s.setAttribute('aria-live','polite');n.replaceWith(s);n=s;}
    setText(n,msg);
  }
  if(v.trim()&&msg==='No match'){showRes('<p>Nothing in this section matches. <a href="#" data-all="1">Search the whole Atlas instead</a></p>');}
  else hideRes();
}
function load(){
  if(D)return Promise.resolve(D);
  if(!loading)loading=fetch('/atlas/search.json').then(function(r){if(!r.ok)throw 0;return r.json();}).then(function(d){
    d.forEach(function(r){r.s=norm(r.t+' '+(r.x||'')+' '+r.k);});D=d;return d;});
  return loading;
}
function showRes(h){res.innerHTML=h;if(res.hidden)res.hidden=false;}
function hideRes(){if(!res.hidden){res.hidden=true;res.innerHTML='';}pick=-1;}
function whole(){
  var v=norm(q.value).trim();
  if(!v){hideRes();setText(n,'');return;}
  load().then(function(d){
    if(norm(q.value).trim()!==v||scope!=='all')return;
    var w=v.split(/\s+/);hits=d.filter(function(r){return w.every(function(k){return r.s.indexOf(k)>=0;});});pick=-1;
    setText(n,hits.length?hits.length+(hits.length===1?' match':' matches'):'No match');
    var more='/atlas/?q='+encodeURIComponent(q.value.trim())+'#atl-search';
    showRes(hits.length?'<ul>'+hits.slice(0,24).map(function(r){return '<li><a href="'+esc(r.u)+'"><span class="k">'+esc(r.k)+'</span><span class="t">'+esc(r.t)+'</span></a></li>';}).join('')+'</ul>'
      +(hits.length>24?'<p>Showing 24 of '+hits.length+'. Add a word to narrow it, or <a href="'+more+'">see them all on the Atlas home</a>.</p>':'')
      :'<p>Nothing in the Atlas matches. Try another word.</p>');
  },function(){showRes('<p>The whole-Atlas search needs a connection. <a href="/atlas/">Open the Atlas home</a></p>');});
}
function run(){
  if(x.hidden!==!q.value)x.hidden=!q.value;
  chips.forEach(function(c){var on=norm(c.getAttribute('data-q'))===norm(q.value).trim();if((c.getAttribute('aria-pressed')==='true')!==on)c.setAttribute('aria-pressed',on?'true':'false');});
  if(scope==='all')whole();else local();
}
function setScope(s,keep){
  scope=s;try{localStorage.setItem(KEY,s);}catch(e){}
  sc.forEach(function(b){b.setAttribute('aria-checked',b.getAttribute('data-scope')===s?'true':'false');});
  q.setAttribute('aria-label',s==='all'?'Search the whole Atlas':bar.getAttribute('data-label'));
  if(s==='all'){var t=target();if(t&&t.value){t.value='';fire(t);}}
  hideRes();run();if(!keep)q.focus();
}
function toList(){
  var el=document.querySelector(kind==='plates'?'.atlas-body':kind==='va'?'#va':kind==='3d'?'#m3':'#rx');if(!el)return;
  var top=parseFloat(getComputedStyle(bar).top)||0,st=getComputedStyle(bar).position==='sticky';
  var y=el.getBoundingClientRect().top+pageYOffset-(st?top+bar.offsetHeight+12:12);
  if(y>pageYOffset+4||y<pageYOffset-4)scrollTo({top:y,behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth'});
}
q.addEventListener('input',run);
q.addEventListener('keydown',function(e){
  if(e.key==='Escape'){if(!res.hidden){e.preventDefault();hideRes();return;}if(q.value){e.preventDefault();q.value='';run();}return;}
  if(scope==='all'&&!res.hidden&&(e.key==='ArrowDown'||e.key==='ArrowUp')){
    var a=[].slice.call(res.querySelectorAll('li a'));if(!a.length)return;e.preventDefault();
    pick=Math.max(0,Math.min(a.length-1,pick+(e.key==='ArrowDown'?1:-1)));a.forEach(function(l,i){l.classList.toggle('asb-on',i===pick);});
    a[pick].scrollIntoView({block:'nearest'});return;}
  if(e.key!=='Enter')return;e.preventDefault();
  if(!q.value.trim())return;
  if(scope==='all'){var l=res.querySelectorAll('li a')[pick>0?pick:0];if(l)location.href=l.href;return;}
  q.blur();
  if(kind==='plates'){toList();return;}
  var t=target();if(t)t.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true}));
  toList();
});
x.addEventListener('click',function(){q.value='';run();q.focus();});
sc.forEach(function(b){b.addEventListener('click',function(){setScope(b.getAttribute('data-scope'));});});
chips.forEach(function(c){c.addEventListener('click',function(){q.value=c.getAttribute('data-q');run();if(scope==='here')toList();});});
res.addEventListener('click',function(e){var a=e.target.closest('a[data-all]');if(a){e.preventDefault();setScope('all');}});
document.addEventListener('pointerdown',function(e){if(!res.hidden&&!bar.contains(e.target))hideRes();});
q.addEventListener('focus',function(){if(scope==='all'&&q.value.trim()&&res.hidden)whole();});
/* the old Illustrations hero field is gone, but a search typed in the sidebar field before (or a restored page) shows here */
var t0=target();if(t0&&t0.value&&!q.value)q.value=t0.value;
setScope(scope,true);
})();
"""


def bar_html(kind, count=None):
    name, noun, ph, label, chips, _anchor, top = KINDS[kind]
    ph = ph.replace("{n}", str(count) if count else "all")
    if kind == "home":
        scope = ""
        res = ""
        inp = (f'<input type="search" id="atl-q" placeholder="{html.escape(ph)}" autocomplete="off" aria-label="{html.escape(label)}" '
               'autocapitalize="off" spellcheck="false" enterkeyhint="search">')
        cls, extra = "asb asb-home", ""
    else:
        scope = ('<div class="asb-scope" role="radiogroup" aria-label="Search in">'
                 f'<button type="button" role="radio" aria-checked="true" data-scope="here">{html.escape(name)}</button>'
                 '<button type="button" role="radio" aria-checked="false" data-scope="all">Whole Atlas</button></div>')
        res = '<div class="asb-res" hidden></div>'
        inp = (f'<input type="search" id="asb-q" placeholder="{html.escape(ph)}" autocomplete="off" aria-label="{html.escape(label)}" '
               'autocapitalize="off" spellcheck="false" enterkeyhint="search">')
        w, pad = ("1304px", "48px") if kind == "plates" else ("1248px", "42px")   # the width of the content below (measured)
        cls, extra = "asb", f' id="atl-search" style="--asb-top:{top};--asb-w:{w};--asb-pad:{pad}"'
    chip_style = "" if kind == "home" else (' style="--asb-w:1304px;--asb-pad:48px"' if kind == "plates" else "")
    chip_html = "".join(f'<button type="button" data-q="{html.escape(qv)}" aria-pressed="false">{html.escape(lab)}</button>'
                        for lab, qv in chips)
    return (f'<!-- ATLAS-SEARCHBAR (tools/atlas/atlas_searchbar.py) --><div class="{cls}" data-kind="{kind}" data-label="{html.escape(label)}"'
            f'{extra} role="search"><div class="asb-in"><div class="asb-row">'
            f'<label class="asb-q">{ICON}{inp}<span class="asb-n" aria-live="polite"></span>'
            '<button type="button" class="asb-x" aria-label="Clear the search" hidden>&times;</button></label>'
            f'{scope}{res}</div></div></div>'
            f'<div class="asb-chips" role="group" aria-label="Popular searches"{chip_style}><span>Try</span>{chip_html}</div>'
            '<!-- /ATLAS-SEARCHBAR -->\n')


def style_tag():
    return '<style id="asb-css">' + CSS + '</style>'


def script_tag():
    return '<script id="asb-js">' + JS + '</script>'


def plate_count(page):
    m = re.search(r'<div class="stat-num">(\d+)</div><div class="stat-label">Illustrations', page)
    return int(m.group(1)) if m else None


def apply(page, kind):
    """Insert or refresh the bar, its CSS and its script. Idempotent."""
    page = re.sub(r"<!-- ATLAS-SEARCHBAR .*?<!-- /ATLAS-SEARCHBAR -->\n?", "", page, flags=re.S)
    page = re.sub(r'\n?<style id="asb-css">.*?</style>', "", page, flags=re.S)
    page = re.sub(r'\n?<script id="asb-js">.*?</script>', "", page, flags=re.S)
    if kind != "home":
        anchor = KINDS[kind][5]
        m = re.search(anchor, page)
        assert m, f"atlas_searchbar: no anchor {anchor!r} on the {kind} page"
        page = page[:m.start()] + bar_html(kind, plate_count(page) if kind == "plates" else None) + page[m.start():]
    page = page.replace("</head>", style_tag() + "\n</head>", 1)
    if kind != "home":
        i = page.rindex("</body>")
        page = page[:i] + script_tag() + "\n" + page[i:]
    return page


PAGES = {"plates": "guides/nephrology-atlas-illustrations.html", "va": "guides/nephrology-atlas-videos.html",
         "3d": "guides/nephrology-atlas-3d.html", "px": "guides/nephrology-atlas-pathology.html",
         "rx": "guides/nephrology-atlas-radiology.html"}


def main():
    check = "--check" in sys.argv
    stale = []
    for kind, rel in PAGES.items():
        p = ROOT / rel
        old = p.read_text(encoding="utf-8")
        new = apply(old, kind)
        if new != old:
            stale.append(rel)
            if not check:
                p.write_text(new, encoding="utf-8")
    print(("stale: " if check else "updated: ") + (", ".join(stale) or "none"))
    if check and stale:
        sys.exit(1)


if __name__ == "__main__":
    main()
