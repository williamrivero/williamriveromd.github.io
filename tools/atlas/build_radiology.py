"""Nephrology Visual Atlas: radiology case viewer (Nov 29 2026). Writes guides/nephrology-atlas-radiology.html.

Cases: tools/atlas/radiology_cases.py. Images: open-licensed originals kept byte-identical in
data/atlas-radiology/originals/ (SHA-256 in manifest.csv); web copies images/atlas-radiology/<id>.webp (max 1600 px)
and <id>-thumb.webp (480 px). Markers are an HTML overlay, never drawn into the picture. Credits and licenses from
data/atlas-radiology/sources-pilot.json. Run after editing the cases; then patch_theme_modes.py and patch_site_nav.py.
    python3 tools/atlas/build_radiology.py [--check]
"""
import html, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
from radiology_cases import CASES, GROUPS  # noqa: E402
from PIL import Image  # noqa: E402

PAGE = ROOT / "guides" / "nephrology-atlas-radiology.html"
SRC3D = ROOT / "guides" / "nephrology-atlas-3d.html"
LIC = {"CC BY 4.0": "https://creativecommons.org/licenses/by/4.0/", "CC BY 3.0": "https://creativecommons.org/licenses/by/3.0/", "CC BY-SA 4.0": "https://creativecommons.org/licenses/by-sa/4.0/",
       "CC BY-SA 3.0": "https://creativecommons.org/licenses/by-sa/3.0/", "CC BY 2.0": "https://creativecommons.org/licenses/by/2.0/",
       "CC BY-SA 2.0": "https://creativecommons.org/licenses/by-sa/2.0/", "CC0": "https://creativecommons.org/publicdomain/zero/1.0/",
       "Public domain": ""}
CHANGES = "Changes: resized for the web; numbered markers are a separate overlay added by renalcarematters.com."


def lic_link(lic):
    u = LIC.get(lic, "")
    return f'<a href="{u}" rel="license noopener" target="_blank">{html.escape(lic)}</a>' if u else html.escape(lic)


def credit_html(s, srcline=""):
    """Credit line under each image (Nov 30 2026). Journal figures from open-access PubMed Central articles are credited
    like the biopsy page's (build_pathology.credit); Wikimedia Commons images keep the original wording."""
    changes = s.get("changes", CHANGES)
    if s.get("pmc"):
        return (f'Figure: {html.escape(s["citation"])} ({html.escape(s["figure"])}). '
                f'<a href="https://doi.org/{s["doi"]}" target="_blank" rel="noopener">doi:{s["doi"]}</a> · '
                f'<a href="{s["page"]}" target="_blank" rel="noopener">PubMed Central</a> · {lic_link(s["license"])}. '
                f"Arrows, arrowheads, calipers, on-screen measurements and panel letters are the authors'. {changes}")
    if srcline and srcline in s["author"]:
        srcline = ""
    return (f'Image: {html.escape(s["author"])}' + (f', {html.escape(srcline)}' if srcline else '') +
            f' · <a href="{s["page"]}" target="_blank" rel="noopener">Wikimedia Commons</a> · {lic_link(s["license"])}. {changes}')


# Tags that later steps add to this page (build_atlas.py: Atlas tools; patch_guide_rail.py / apply_readiness_rail.py: side rail).
# Keep them on rebuild so --check passes in the documented build order (Nov 30 2026).
_LATE_TAGS = [r'<script src="\.\./assets/guide-rail\.[0-9a-f]+\.js" defer></script>', r'<script src="/assets/atlas-tools\.[0-9a-f]+\.js" defer></script>']


def keep_late_tags(out, old):
    for pat in _LATE_TAGS:
        m = re.search(pat, old)
        if m and not re.search(pat, out):
            k = out.rfind("</body>")
            out = out[:k] + m.group(0) + "\n" + out[k:]
    return out


def plate_links(kind):
    """case id -> [[plate id, plate title, plate number]] from tools/atlas/atlas_crosslinks.json (kind 'rx' or 'px')."""
    page = (ROOT / "guides/nephrology-atlas.html").read_text(encoding="utf-8")
    meta = {m.group(1): (m.group(2), m.group(3).replace("\\'", "'")) for m in re.finditer(
        r"\{ id:'([a-z]+\d+)', num:'([^']+)', title:'((?:[^'\\]|\\.)*)'", page)}
    xl = json.loads((ROOT / "tools/atlas/atlas_crosslinks.json").read_text(encoding="utf-8"))["plates"]
    out = {}
    for pid, d in xl.items():
        if pid not in meta:
            sys.exit(f"crosslinks: unknown plate {pid}")
        for cid in d.get(kind, []):
            out.setdefault(cid, []).append([pid, meta[pid][1], meta[pid][0]])
    return out


INDEX = True  # cases checked; Dr. Rivero asked Claude to resolve the review (Nov 29 2026)

CSS = r"""
:root{--navy:#1f3864;--teal:#1a6b72;--plum:#3b1f4a;--text:#1e2a38;--text-mid:#2c3a4a;--text-muted:#4a5568;--bg:#f6f7fa;--white:#fff;--border:#e2e6eb;--accent:#7a3b8f;--ok:#166534;--okbg:#e9f7ee;--no:#b91c1c;--nobg:#fdecec;--mk:#ffd24a}
html[data-theme~="dark"]{--text:#e6ebf2;--text-mid:#d0d7e2;--text-muted:#b3bccb;--bg:#0f1622;--white:#16202f;--border:#2a3547;--accent:#d6a6e6;--ok:#86efac;--okbg:#14301f;--no:#fca5a5;--nobg:#3a1717}
*{box-sizing:border-box;margin:0;padding:0}[hidden]{display:none!important}
body{font-family:'Manrope',system-ui,sans-serif;color:var(--text);background:var(--bg);line-height:1.55;-webkit-font-smoothing:antialiased}
.site-header{display:flex;align-items:center;gap:16px;padding:10px 20px;background:var(--navy);min-height:52px}
.site-header .brand{color:#fff;font:700 13px/1 Inter,sans-serif;letter-spacing:.08em;text-decoration:none}
.header-nav{margin-left:auto;display:flex;gap:16px;flex-wrap:wrap}
.header-nav a{color:rgba(255,255,255,.82);font:600 12px/1 Inter,sans-serif;letter-spacing:.06em;text-decoration:none}.header-nav a.is-current{color:#d4af4f}
.rx-hero{background:linear-gradient(135deg,#0f1b2d 0%,#1f3864 55%,#3b1f4a 100%);color:#fff;padding:22px 20px 20px}
.rx-hero-in{max-width:1280px;margin:0 auto;display:flex;flex-wrap:wrap;align-items:flex-end;gap:10px 24px}
.rx-crumb{font:600 12px/1.4 Inter,sans-serif;letter-spacing:.04em;opacity:.85;width:100%}.rx-crumb a{color:#fff}
.rx-hero h1{font:800 clamp(26px,4vw,38px)/1.1 Inter,sans-serif;letter-spacing:-.01em}.rx-hero p{max-width:760px;opacity:.92;font-size:15.5px}
.rx-back{margin-left:auto;color:#fff;border:1px solid rgba(255,255,255,.45);border-radius:999px;padding:7px 14px;font:600 13px Inter,sans-serif;text-decoration:none;white-space:nowrap}
.rx-modes{max-width:1280px;margin:14px auto 0;padding:0 16px;display:flex;gap:8px;flex-wrap:wrap}
.rx-modes button{font:700 13.5px Inter,sans-serif;border:1px solid var(--border);background:var(--white);color:var(--text);border-radius:999px;padding:8px 16px;cursor:pointer}
.rx-modes button[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
#rx{max-width:1280px;margin:0 auto;padding:14px 16px 24px;display:grid;grid-template-columns:250px minmax(0,1fr) 360px;gap:16px;align-items:start}
.rx-list{position:sticky;top:12px;max-height:calc(100vh - 24px);overflow:auto;display:flex;flex-direction:column;gap:14px}
.rx-set-h{font:700 11px/1.3 Inter,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--text-muted);margin:0 0 6px 2px}
.rx-pick{display:flex;gap:9px;align-items:center;width:100%;text-align:left;border:1px solid var(--border);background:var(--white);color:var(--text);border-radius:12px;padding:6px 8px;margin-bottom:6px;cursor:pointer;font:inherit}
.rx-pick img{width:52px;height:40px;object-fit:cover;border-radius:6px;background:#000;flex:none}
.rx-pick b{display:block;font:700 13px/1.3 Inter,sans-serif}.rx-pick span{display:block;font-size:12px;color:var(--text-muted);line-height:1.3}
.rx-pick:hover{border-color:var(--accent)}.rx-pick.on{border-color:var(--accent);box-shadow:0 0 0 2px color-mix(in srgb,var(--accent) 35%,transparent)}
.rx-mode-flash .rx-pick b,.rx-mode-quiz .rx-pick b,.rx-mode-flash .rx-pick span,.rx-mode-quiz .rx-pick span{filter:blur(4px)}
.rx-stage{position:sticky;top:12px;border-radius:16px;overflow:hidden;background:#000;border:1px solid var(--border)}
.rx-fig{position:relative;margin:0 auto;line-height:0;cursor:zoom-in}.rx-fig img{width:100%;height:auto;display:block;max-height:78vh;object-fit:contain}
.rx-mk{position:absolute;transform:translate(-12px,-50%);display:flex;align-items:center;gap:6px;pointer-events:auto;line-height:1}
.rx-mk i{font:800 12px/1 Inter,sans-serif;font-style:normal;color:#111;background:var(--mk);border:2px solid #111;border-radius:50%;width:24px;height:24px;display:grid;place-items:center;box-shadow:0 0 0 2px rgba(255,210,74,.35)}
.rx-mk span{font:700 12px/1.2 Inter,sans-serif;color:#fff;background:rgba(10,16,28,.82);padding:4px 7px;border-radius:7px;white-space:nowrap}
.rx-mk.l{flex-direction:row-reverse;transform:translate(calc(-100% + 12px),-50%)}.rx-fig.nolab .rx-mk span{display:none}.rx-fig.nomk .rx-mk{display:none}
.rx-tools{display:flex;gap:6px;flex-wrap:wrap;padding:8px;background:#0b111b}
.rx-tools button{font:600 12.5px Inter,sans-serif;color:#e6ebf2;background:#172235;border:1px solid #2a3547;border-radius:999px;padding:6px 12px;cursor:pointer}
.rx-tools button[aria-pressed="true"]{background:#2b3f5e;border-color:#6d87b3}
.rx-credit{font-size:11.5px;line-height:1.45;color:#b3bccb;background:#0b111b;padding:0 10px 9px}.rx-credit a{color:#cdd8ea}
.rx-info{background:var(--white);border:1px solid var(--border);border-radius:16px;padding:16px 18px}
.rx-info h2{font:800 21px/1.2 Inter,sans-serif;margin-bottom:4px}.rx-mod{font:700 11px Inter,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--accent)}
.rx-info h3{font:700 13px Inter,sans-serif;letter-spacing:.04em;text-transform:uppercase;color:var(--text-muted);margin:14px 0 6px}
.rx-info ul{padding-left:18px}.rx-info li{margin:0 0 6px;font-size:14.5px}.rx-info p{font-size:14.5px}
.rx-keys{list-style:none;padding:0!important}.rx-keys li{display:flex;gap:8px;align-items:center}
.rx-keys i{font:800 11px/1 Inter,sans-serif;font-style:normal;background:var(--mk);color:#111;border-radius:50%;width:20px;height:20px;display:grid;place-items:center;flex:none}
.rx-btn{font:700 14px Inter,sans-serif;background:var(--navy);color:#fff;border:0;border-radius:10px;padding:10px 16px;cursor:pointer;margin:10px 8px 0 0}
.rx-btn.ghost{background:transparent;color:var(--text);border:1px solid var(--border)}
.rx-opt{display:block;width:100%;text-align:left;font:600 14.5px Manrope,sans-serif;border:1px solid var(--border);background:var(--white);color:var(--text);border-radius:10px;padding:10px 12px;margin:6px 0;cursor:pointer}
.rx-opt.ok{background:var(--okbg);border-color:var(--ok);color:var(--ok)}.rx-opt.no{background:var(--nobg);border-color:var(--no);color:var(--no)}
.rx-fb{margin-top:8px;font-weight:700}.rx-fb.ok{color:var(--ok)}.rx-fb.no{color:var(--no)}
.rx-tap{position:absolute;width:30px;height:30px;border-radius:50%;border:3px solid #fff;transform:translate(-50%,-50%);pointer-events:none}
.rx-tap.ok{border-color:#4ade80}.rx-tap.no{border-color:#f87171}
.rx-ask{font:700 15px/1.4 Inter,sans-serif;margin:6px 0}
.rx-how{max-width:1280px;margin:0 auto 20px;padding:0 16px}.rx-how details{background:var(--white);border:1px solid var(--border);border-radius:14px;padding:12px 16px}
.rx-how summary{font:700 15px Inter,sans-serif;cursor:pointer}.rx-how ul{padding:8px 0 0 18px}.rx-how li{margin:0 0 6px;font-size:14.5px}
.atlas-footer{max-width:1280px;margin:0 auto;padding:18px 16px 40px;display:flex;justify-content:space-between;gap:12px;font-size:12.5px;color:var(--text-muted)}.atlas-footer a{color:inherit}
#rx-lb{position:fixed;inset:0;z-index:10000;background:rgba(0,0,0,.94);display:flex;align-items:center;justify-content:center}#rx-lb img{max-width:100vw;max-height:100vh;object-fit:contain}
#rx-lb button{position:absolute;top:10px;right:14px;font-size:30px;color:#fff;background:none;border:0;cursor:pointer}
#darkToggle{position:fixed;right:20px;bottom:24px;width:44px;height:44px;border-radius:50%;border:1px solid var(--border);background:var(--white);color:var(--text);display:grid;place-items:center;cursor:pointer;z-index:50;box-shadow:0 4px 14px rgba(0,0,0,.15)}#darkToggle svg{width:20px;height:20px}
@media (max-width:1100px){#rx{grid-template-columns:220px minmax(0,1fr)}.rx-info{grid-column:1/-1}}
@media (max-width:760px){.rx-mk{transform:translate(-10px,-50%)}.rx-mk.l{transform:translate(calc(-100% + 10px),-50%)}#rx{grid-template-columns:1fr}.rx-list{position:static;max-height:none;flex-direction:row;overflow-x:auto;gap:8px}.rx-set{display:flex;gap:6px;align-items:flex-start}
 .rx-set-h{display:none}.rx-pick{width:150px;flex:none;margin:0}.rx-stage{position:static}.rx-mk span{font-size:10.5px;padding:3px 5px}.rx-mk i{width:20px;height:20px;font-size:10.5px}}
@media print{.rx-tools,.rx-modes,#darkToggle,.site-header,.rx-list{display:none}#rx{display:block}}
"""

JS = r"""
(function(){
var D=JSON.parse(document.getElementById('rx-data').textContent), C=D.cases, G=D.groups;
var list=document.querySelector('.rx-list'), fig=document.querySelector('.rx-fig'), img=fig.querySelector('img'),
    info=document.querySelector('.rx-info'), credit=document.querySelector('.rx-credit'), root=document.getElementById('rx');
var mode='explore', cur=null, quiz=null, revealed=false;
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});}
list.innerHTML=G.map(function(g){var items=C.filter(function(c){return c.g===g[0];});return '<div class="rx-set"><div class="rx-set-h">'+g[1]+'</div>'+items.map(function(c){
  return '<button type="button" class="rx-pick" data-id="'+c.id+'"><img src="'+c.thumb+'" alt="" loading="lazy" width="52" height="40"><span><b>'+esc(c.title)+'</b><span>'+esc(c.short)+'</span></span></button>';}).join('')+'</div>';}).join('');
list.addEventListener('click',function(e){var b=e.target.closest('.rx-pick');if(!b)return;if(mode==='quiz')return;show(b.dataset.id,true);});
function marks(c){fig.querySelectorAll('.rx-mk,.rx-tap').forEach(function(n){n.remove();});
  c.markers.forEach(function(m,i){var d=document.createElement('div');var sd=m[3]||(m[0]>=70?'l':m[0]<=30?'r':m[0]<50?'l':'r');d.className='rx-mk'+(sd==='l'?' l':'');d.style.left=m[0]+'%';d.style.top=m[1]+'%';d.innerHTML='<i>'+(i+1)+'</i><span>'+esc(m[2])+'</span>';fig.appendChild(d);});fitMarks();}
// Flip a label to the other side of its dot when it would leave the image (phones; Nov 30 2026).
function fitMarks(){var F=fig.getBoundingClientRect();if(!F.width)return;fig.querySelectorAll('.rx-mk').forEach(function(d){var sp=d.querySelector('span');if(!sp)return;
  var out=function(){var r=sp.getBoundingClientRect();return r.left<F.left-1||r.right>F.right+1;};sp.style.whiteSpace='';sp.style.maxWidth='';if(!out())return;d.classList.toggle('l');if(!out())return;d.classList.toggle('l');
  var x=d.querySelector('i').getBoundingClientRect(),cx=x.left+x.width/2,rr=F.right-cx,rl=cx-F.left;d.classList.toggle('l',rl>rr);
  sp.style.whiteSpace='normal';sp.style.maxWidth=Math.max(60,Math.max(rr,rl)-30)+'px';});}
var fitQ=0;window.addEventListener('resize',function(){if(fitQ)return;fitQ=requestAnimationFrame(function(){fitQ=0;fitMarks();});});
function creditHTML(c){return c.cred;}
function explore(c){var k=c.markers.map(function(m,i){return '<li><i>'+(i+1)+'</i>'+esc(m[2])+'</li>';}).join('');
  info.innerHTML='<div class="rx-mod">'+esc(c.gname)+'</div><h2>'+esc(c.title)+'</h2><ul class="rx-keys">'+k+'</ul><h3>What the image shows</h3><ul>'+c.findings.map(function(f){return '<li>'+esc(f)+'</li>';}).join('')+'</ul><h3>Why it looks this way</h3><p>'+esc(c.why)+'</p><h3>Teaching points</h3><ul>'+c.teach.map(function(f){return '<li>'+esc(f)+'</li>';}).join('')+'</ul>'
    +(c.plates&&c.plates.length?'<h3>In the illustrated Atlas</h3><ul class="rx-pl">'+c.plates.map(function(p){return '<li><a href="nephrology-atlas.html#'+p[0]+'">Plate '+esc(p[2])+' · '+esc(p[1])+'</a></li>';}).join('')+'</ul>':'');}
function flash(c){revealed=false;fig.classList.add('nomk');
  info.innerHTML='<div class="rx-mod">'+esc(c.gname)+' · Flashcard</div><h2>What is this?</h2><p>Read the image yourself first: what is abnormal, and where?</p><button type="button" class="rx-btn" data-x="reveal">Reveal the answer</button><button type="button" class="rx-btn ghost" data-x="next">Next card ›</button><div data-x="ans" hidden></div>';}
function show(id,push){cur=C.find(function(c){return c.id===id;})||C[0];
  img.src=cur.img;img.width=cur.w;img.height=cur.h;img.alt=cur.alt;marks(cur);credit.innerHTML=creditHTML(cur);
  list.querySelectorAll('.rx-pick').forEach(function(b){b.classList.toggle('on',b.dataset.id===cur.id);});
  fig.classList.toggle('nomk',mode==='flash'&&!revealed);
  if(mode==='explore'){fig.classList.remove('nomk');explore(cur);}else if(mode==='flash')flash(cur);
  if(push)try{history.replaceState(null,'','#'+cur.id);}catch(e){}
  document.title=cur.title+' · Radiology · Nephrology Visual Atlas';}
info.addEventListener('click',function(e){var x=e.target.closest('[data-x]');if(!x)return;var a=x.dataset.x;
  if(a==='reveal'){revealed=true;fig.classList.remove('nomk');var ans=info.querySelector('[data-x=ans]');ans.hidden=false;x.hidden=true;
    ans.innerHTML='<h3>Answer</h3><p><b>'+esc(cur.title)+'</b></p><ul>'+cur.findings.map(function(f){return '<li>'+esc(f)+'</li>';}).join('')+'</ul><h3>Teaching points</h3><ul>'+cur.teach.map(function(f){return '<li>'+esc(f)+'</li>';}).join('')+'</ul>';}
  else if(a==='next'){var i=C.indexOf(cur);show(C[(i+1)%C.length].id,true);}
  else if(a==='opt'){answer(+x.dataset.i);}else if(a==='qnext'){ask();}else if(a==='again'){startQuiz();}});
// ----- quiz: alternate "Name it" (pick the diagnosis) and "Find it" (tap the finding) -----
function shuffle(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function startQuiz(){quiz={q:shuffle(C.slice()).slice(0,8),i:0,score:0};ask();}
function ask(){if(quiz.i>=quiz.q.length){info.innerHTML='<div class="rx-mod">Quiz</div><h2>'+quiz.score+' of '+quiz.q.length+'</h2><p>'+(quiz.score>=6?'Well read.':'Review the cases you missed in Explore, then try again.')+'</p><button type="button" class="rx-btn" data-x="again">New round</button>';return;}
  var c=quiz.q[quiz.i];show(c.id,false);fig.classList.add('nomk');quiz.done=false;quiz.kind=(quiz.i%2===0)?'name':'find';
  var head='<div class="rx-mod">Quiz · question '+(quiz.i+1)+' of '+quiz.q.length+'</div>';
  if(quiz.kind==='name'){var pool=C.filter(function(x){return x.g===c.g&&x.id!==c.id;});var opts=shuffle([c].concat(shuffle(pool).slice(0,3)));quiz.opts=opts;
    info.innerHTML=head+'<p class="rx-ask">Name it: what is the diagnosis?</p>'+opts.map(function(o,i){return '<button type="button" class="rx-opt" data-x="opt" data-i="'+i+'">'+esc(o.title)+'</button>';}).join('')+'<div class="rx-fb"></div>';}
  else{info.innerHTML=head+'<p class="rx-ask">Find it: tap the <b>'+esc(c.markers[0][2].toLowerCase())+'</b> on the image.</p><p>Case: '+esc(c.title)+'</p><div class="rx-fb"></div>';}}
function finish(ok,msg){quiz.done=true;if(ok)quiz.score++;fig.classList.remove('nomk');var fb=info.querySelector('.rx-fb');fb.className='rx-fb '+(ok?'ok':'no');fb.textContent=msg;
  fb.insertAdjacentHTML('afterend','<button type="button" class="rx-btn" data-x="qnext">'+(quiz.i+1<quiz.q.length?'Next question ›':'See my score')+'</button>');quiz.i++;}
function answer(i){if(quiz.done)return;var c=quiz.q[quiz.i],o=quiz.opts[i],ok=o===c;
  info.querySelectorAll('.rx-opt').forEach(function(b,k){if(quiz.opts[k]===c)b.classList.add('ok');else if(k===i)b.classList.add('no');});
  finish(ok,ok?'Correct.':'Not quite: this is '+c.title+'.');}
fig.addEventListener('click',function(e){
  if(mode==='quiz'&&quiz&&!quiz.done&&quiz.kind==='find'){var r=img.getBoundingClientRect(),x=(e.clientX-r.left)/r.width*100,y=(e.clientY-r.top)/r.height*100,m=quiz.q[quiz.i].markers[0];
    var dx=(x-m[0])*r.width/100,dy=(y-m[1])*r.height/100,ok=Math.sqrt(dx*dx+dy*dy)<Math.max(36,r.width*0.08);
    var t=document.createElement('div');t.className='rx-tap '+(ok?'ok':'no');t.style.left=x+'%';t.style.top=y+'%';fig.appendChild(t);
    finish(ok,ok?'Found it.':'Not there: the marker shows where it is.');return;}
  if(mode==='explore'){var lb=document.createElement('div');lb.id='rx-lb';lb.innerHTML='<img src="'+cur.full+'" alt="'+esc(cur.alt)+'"><button type="button" aria-label="Close">&times;</button>';
    lb.addEventListener('click',function(){lb.remove();});document.body.appendChild(lb);}});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){var lb=document.getElementById('rx-lb');if(lb)lb.remove();}});
document.querySelectorAll('.rx-modes button').forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.m;
  document.querySelectorAll('.rx-modes button').forEach(function(x){x.setAttribute('aria-pressed',x===b);});
  root.className='rx-mode-'+mode;revealed=false;if(mode==='quiz')startQuiz();else show(cur.id,false);});});
var tl=document.querySelector('[data-t=lab]'),tm=document.querySelector('[data-t=mk]');
tl.addEventListener('click',function(){var on=fig.classList.toggle('nolab');tl.setAttribute('aria-pressed',!on);});
tm.addEventListener('click',function(){var on=fig.classList.toggle('nomk');tm.setAttribute('aria-pressed',!on);});
var h=(location.hash||'').slice(1);show(C.some(function(c){return c.id===h;})?h:C[0].id,false);
window.addEventListener('hashchange',function(){var id=(location.hash||'').slice(1);if(mode!=='quiz'&&C.some(function(c){return c.id===id;}))show(id,false);});
})();
"""


def main():
    check = "--check" in sys.argv
    _s = json.loads((ROOT / "data/atlas-radiology/sources-pilot.json").read_text()); _s = _s["items"] if isinstance(_s, dict) else _s
    src = {i["id"]: i for i in _s}
    gname = dict(GROUPS)
    PL = plate_links("rx")
    bad = set(PL) - {c["id"] for c in CASES}
    if bad:
        sys.exit(f"crosslinks: unknown radiology case(s) {sorted(bad)}")
    data = []
    for c in CASES:
        s = src[c["id"]]
        w, h = Image.open(ROOT / f"images/atlas-radiology/{c['id']}.webp").size
        srcline = s.get("source", "")
        if srcline.startswith(("Own work", "Wikimedia Commons")):
            srcline = ""
        data.append(dict(id=c["id"], g=c["id"].split("-")[0], gname=gname[c["id"].split("-")[0]], title=c["title"], short=c["short"],
                         findings=c["findings"], why=c["why"], teach=c["teach"], markers=c["markers"],
                         img=f"/images/atlas-radiology/{c['id']}.webp", thumb=f"/images/atlas-radiology/{c['id']}-thumb.webp",
                         full=f"/images/atlas-radiology/{c['id']}.webp", w=w, h=h, alt=f"{gname[c['id'].split('-')[0]]}: {c['title']}",
                         author=s["author"], src=srcline, page=s["page"], lic=s["license"], licUrl=LIC.get(s["license"], ""),
                         cred=credit_html(s, srcline), plates=PL.get(c["id"], [])))
    t3 = SRC3D.read_text(encoding="utf-8")
    head = t3[t3.index("<head>") + 6:t3.index("<style>")]
    head = re.sub(r"<title>.*?</title>", "<title>Radiology · Nephrology Visual Atlas</title>", head)
    desc = ("Real kidney ultrasound, CT and plain-film cases from open-licensed sources: chronic kidney disease, hydronephrosis, "
            "stones, cysts, pyelonephritis, renal artery stenosis, transplant Doppler, dialysis access and catheters, fluid overload "
            "and VExUS, vascular calcification and bone disease, emphysematous pyelonephritis. Read each image, then reveal the findings.")
    head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(desc)}">', head)
    head = re.sub(r'<meta name="robots" content="[^"]*">', '<meta name="robots" content="' + ("index, follow" if INDEX else "noindex, follow") + '">', head)
    head = head.replace("nephrology-atlas-3d", "nephrology-atlas-radiology")
    head = re.sub(r'(og:title|twitter:title)" content="[^"]*"', r'\1" content="Radiology · Nephrology Visual Atlas"', head)
    head = re.sub(r'og:description" content="[^"]*"', 'og:description" content="Real kidney ultrasound, CT and X-ray cases. Read the image, reveal the findings, then quiz yourself."', head)
    head = re.sub(r'og:image:alt" content="[^"]*"', 'og:image:alt" content="Kidney ultrasound with numbered markers"', head)
    head = re.sub(r"<script type=\"application/ld\+json\">.*?</script>\n?", "", head, flags=re.S)
    hdr = t3[t3.index('<header class="site-header">'):t3.index("</header>") + 9]
    n = len(data)
    body = f"""<body>

{hdr}

<section class="rx-hero">
  <div class="rx-hero-in">
    <div class="rx-crumb"><a href="nephrology-atlas.html">Nephrology Visual Atlas</a> › Radiology</div>
    <div>
      <h1>Radiology cases</h1>
      <p>{n} real kidney images from open-licensed sources: ultrasound, CT and plain films. Read each one yourself, then turn on the markers and the findings.</p>
    </div>
    <a class="rx-back" href="nephrology-atlas.html">‹ Back to the illustrated plates</a>
  </div>
</section>

<div class="rx-modes" role="group" aria-label="Study mode"><button type="button" data-m="explore" aria-pressed="true">Explore</button><button type="button" data-m="flash" aria-pressed="false">Flashcards</button><button type="button" data-m="quiz" aria-pressed="false">Quiz me</button></div>

<div id="rx" class="rx-mode-explore">
  <nav class="rx-list" aria-label="Cases"></nav>
  <div class="rx-stage">
    <div class="rx-fig"><img src="{data[0]['img']}" width="{data[0]['w']}" height="{data[0]['h']}" alt="{html.escape(data[0]['alt'])}"></div>
    <div class="rx-tools"><button type="button" data-t="mk" aria-pressed="true">Markers</button><button type="button" data-t="lab" aria-pressed="true">Names</button></div>
    <div class="rx-credit"></div>
  </div>
  <aside class="rx-info" aria-live="polite"></aside>
</div>

<section class="rx-how">
  <details>
    <summary>How to study the radiology cases</summary>
    <ul>
      <li><b>Explore:</b> pick a case, read the image first, then use the numbered markers, the findings and the teaching points. Tap the image to see it full screen.</li>
      <li><b>Flashcards:</b> the markers and names hide. Decide what is abnormal and where, then reveal the answer.</li>
      <li><b>Quiz me:</b> eight questions per round, alternating "Name it" (pick the diagnosis) and "Find it" (tap the finding).</li>
      <li>Every image is a real study shared under an open license, from Wikimedia Commons or from open-access journal articles in PubMed Central; the credit line under each image names the author or article, the source and the license. The findings describe only what each image shows. This page teaches image reading; it does not replace a radiologist's report.</li>
    </ul>
  </details>
</section>

<footer class="atlas-footer">
  <div>Nephrology Visual Atlas · Radiology cases<br>Images remain under their own licenses (credited on each case)</div>
  <div style="text-align:right">© 2026 renalcarematters.com<br><a href="/terms">Terms of use</a></div>
</footer>

<button id="darkToggle" type="button" aria-label="Appearance"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button>
<script type="application/json" id="rx-data">{json.dumps(dict(groups=GROUPS, cases=data), ensure_ascii=False).replace("</", "<\\/")}</script>
<script>{JS}</script>
</body>
</html>
"""
    out = "<!DOCTYPE html>\n<html lang=\"en\">\n<head>" + head + "<style>" + CSS + "</style>\n</head>\n" + body
    old = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""
    # keep theme bootstrap blocks that patch_theme_modes.py wrote, if the page already has them
    m = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", old, re.S)
    if m:
        out = re.sub(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", lambda _: m.group(0), out, flags=re.S)
    out = keep_late_tags(out, old)
    if check:
        sys.exit(0 if out == old else 1)
    if out != old:
        PAGE.write_text(out, encoding="utf-8")
    print(f"radiology: {n} cases -> {PAGE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
