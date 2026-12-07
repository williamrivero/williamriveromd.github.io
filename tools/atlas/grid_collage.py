"""Grid collage for the Radiology cases hero (Dec 7 2026, Dr. Rivero: "change the right panel hero to grid collage" on
/guides/nephrology-atlas-radiology).

Replaces the hero's right panel (the rotating "Inside the Atlas" preview) with a bento grid of seven tiles at three
sizes (one large, one wide, one tall, four small) showing the page's own radiology images. Every few seconds one tile
cross-fades to another case of a matching shape (portrait films go to the tall tile, panoramic strips to the wide
one), so no case shows twice at once. Tiles fade in one after another on load and zoom gently on hover or focus. Each
tile is a plain #<case id> link, so the page's own hashchange handler opens that case in the viewer below.

Motion: opacity and transform only (performance rules). Swaps stop on hover or keyboard focus inside the panel, with
the panel's Pause button, the hero's "Pause hero effects" button (.rcm-fx-still, also set when the hero is off
screen) and a hidden tab. Reduced motion, Dim/E-paper low motion, data saver (no extra downloads) and print show the
same collage, still. On phones the grid is three columns with six tiles.

Called by section_composition.apply(page, "rx"); the CSS goes in the head as <style id="rx-collage-css">.
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# slot: (grid area, shape pool, first case). Pools are split by thumbnail aspect ratio so a swap never badly crops.
SLOTS = [
    ("a", "sq", "ct-adpkd"),
    ("b", "wide", "us-hydro-doppler"),
    ("c", "tall", "xr-kub-staghorn"),
    ("d", "sq", "us-normal-adult"),
    ("e", "sq", "xr-tdc-position"),
    ("f", "sq", "us-staghorn"),
    ("g", "sq", "ct-renal-infarct"),
]
MOD = {"us": "Ultrasound", "ct": "CT", "xr": "X-ray"}

CSS = r"""
.rxg{display:flex;flex-direction:column}
.rxg .at-visual-top{padding:17px 22px 10px}
.rxg-grid{display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:repeat(3,1fr);grid-template-areas:"a a b b" "a a d c" "e f g c";
 gap:7px;height:330px;padding:0 22px}
.rxg-tile{position:relative;display:block;overflow:hidden;border-radius:10px;background:#0a1621;border:1px solid #a7d8d32e;color:#eaf6f6;text-decoration:none;
 outline:none;animation:rxg-in .55s cubic-bezier(.2,.7,.2,1) both;animation-delay:calc(var(--i)*80ms)}
.rxg-tile:hover{text-decoration:none!important}
@keyframes rxg-in{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
.rxg-tile img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:opacity .9s ease,transform .6s cubic-bezier(.2,.7,.2,1)}
.rxg-tile img.rxg-back{opacity:0}
.rxg-tile.is-swap img.rxg-front{opacity:0}.rxg-tile.is-swap img.rxg-back{opacity:1}
.rxg-tile.rxg-reset img{transition:none!important}
.rxg-tile:hover img,.rxg-tile:focus-visible img{transform:scale(1.06)}
.rxg-tile:focus-visible{box-shadow:0 0 0 3px #f0ca85}
.rxg-tile::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 52%,#06101acc);pointer-events:none}
.rxg-mod{position:absolute;left:7px;top:7px;z-index:1;padding:3px 7px;border-radius:999px;background:#0d1d2ae0;border:1px solid #7fd6cf66;
 font:700 9.5px/1.2 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#cfeeee}
.rxg-t{position:absolute;left:8px;right:8px;bottom:7px;z-index:1;font:700 11.5px/1.25 Inter,system-ui,sans-serif;color:#fff;
 display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;text-shadow:0 1px 3px #000c;transition:opacity .3s}
.rxg-tile:not([data-area=a]):not(:hover):not(:focus-visible) .rxg-t{opacity:0}
.rxg-tile[data-area=a] .rxg-t{font-size:13.5px}
.rxg-tile.is-on{border-color:#f0ca85}
.rxg-foot{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:14px 22px 18px}
.rxg-foot p{margin:0;font-size:11.5px;line-height:1.5;color:#b3c8d2;min-width:0}
.rxg-foot b{color:#eaf6f6;font-weight:700}
.rxg-foot a{color:#f0ca85;font-weight:700;text-decoration:none;white-space:nowrap}
.rxg-foot a:hover{text-decoration:underline}
.rxg-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:6px 12px;border-radius:999px;border:1px solid #a7d8d366;background:#ffffff10;
 color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.rxg-pause:hover{background:#ffffff22}
.rxg-pause svg{width:12px;height:12px;fill:currentColor}
.rxg-pause .rxg-i-play,.rxg.is-paused .rxg-pause .rxg-i-pause{display:none}
.rxg.is-paused .rxg-pause .rxg-i-play{display:inline}
@media(max-width:760px){.rxg-grid{grid-template-columns:repeat(3,1fr);grid-template-areas:"a a b" "a a c" "e f g";height:min(78vw,360px);padding:0 16px;gap:6px}
 .rxg-tile[data-area=d]{display:none}.rxg-tile:not([data-area=a]) .rxg-t{display:none}.rxg-mod{font-size:9px;padding:2px 6px;left:5px;top:5px}
 .rxg .at-visual-top{padding:14px 16px 8px}.rxg-foot{padding:12px 16px 16px;flex-wrap:wrap}}
/* still for reduced motion, Dim/E-paper low motion and print: same collage, no fades or swaps */
@media(prefers-reduced-motion:reduce){.rxg-tile{animation:none}.rxg-tile img{transition:none}.rxg-pause{display:none}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rxg-tile{animation:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rxg-tile img{transition:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rxg-pause{display:none}
@media print{.rxg-tile{animation:none;border-color:#999}.rxg-pause{display:none}.rxg-foot p,.rxg-foot b{color:#111}.rxg-tile::after{display:none}
 .rxg-mod{background:#fff;color:#111}.rxg-t{color:#111;text-shadow:none;opacity:1!important}}
@media(forced-colors:active){.rxg-tile{border-color:CanvasText}.rxg-mod{border-color:CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.rxg');if(!r)return;
var P=JSON.parse(r.querySelector('.rxg-data').textContent),hero=r.closest('.at-hero')||r,b=r.querySelector('.rxg-pause'),l=b.querySelector('.rxg-lbl'),
tiles=[].slice.call(r.querySelectorAll('.rxg-tile')),cap=r.querySelector('.rxg-cap'),go=r.querySelector('.rxg-go'),de=document.documentElement,
rm=matchMedia('(prefers-reduced-motion: reduce)'),phone=matchMedia('(max-width: 760px)'),printing=false,hover=false,focus=false,timer=0,turn=0,busy=false;
function low(){return printing||rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||(navigator.connection&&navigator.connection.saveData)}
function on(){return !low()&&!hover&&!focus&&!r.classList.contains('is-paused')&&!hero.classList.contains('rcm-fx-still')&&!document.hidden}
function shown(){return tiles.map(function(t){return t.getAttribute('href').slice(1)})}
function pick(t){tiles.forEach(function(e){e.classList.toggle('is-on',e===t)});cap.textContent=t.dataset.title;go.href=t.getAttribute('href');}
function swap(){if(busy)return;var vis=tiles.filter(function(t){return getComputedStyle(t).display!=='none'});
 var t=vis[(turn++)%vis.length];if(turn%vis.length===0)turn=0;
 var pool=P[t.dataset.shape].filter(function(c){return shown().indexOf(c.id)<0});if(!pool.length)return;
 var c=pool[Math.floor(Math.random()*pool.length)],src=t.dataset.area==='a'?c.img:c.thumb,im=new Image();busy=true;
 im.onload=function(){var back=t.querySelector('.rxg-back'),front=t.querySelector('.rxg-front');back.src=src;
  requestAnimationFrame(function(){t.href='#'+c.id;t.dataset.title=c.title;t.setAttribute('aria-label','Open the case: '+c.title+' ('+c.mod+')');
   t.querySelector('.rxg-mod').textContent=c.mod;t.querySelector('.rxg-t').textContent=c.title;
   if(t.classList.contains('is-on')){cap.textContent=c.title;go.href='#'+c.id;}
   t.classList.add('is-swap');setTimeout(function(){front.src=src;t.classList.add('rxg-reset');t.classList.remove('is-swap');requestAnimationFrame(function(){requestAnimationFrame(function(){t.classList.remove('rxg-reset')})});
busy=false;},950);});};
 im.onerror=function(){busy=false};im.src=src;}
function loop(){timer=0;if(!on())return;swap();timer=setTimeout(loop,2800);}
function sync(){clearTimeout(timer);timer=0;if(on())timer=setTimeout(loop,2200);}
tiles.forEach(function(t){t.addEventListener('mouseenter',function(){pick(t)});t.addEventListener('focus',function(){pick(t)});});
r.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hover=true;sync();}});
r.addEventListener('pointerleave',function(){hover=false;sync();});
r.addEventListener('focusin',function(){focus=true;sync();});r.addEventListener('focusout',function(e){if(!r.contains(e.relatedTarget)){focus=false;sync();}});
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';sync();});
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);if(phone.addEventListener)phone.addEventListener('change',function(){turn=0});
document.addEventListener('visibilitychange',sync);
addEventListener('beforeprint',function(){printing=true;sync()});addEventListener('afterprint',function(){printing=false;sync()});
sync();})();</script>"""


def shape(c):
    """Pool for a case, from its thumbnail's aspect ratio (w/h recorded at build time)."""
    from PIL import Image
    w, h = Image.open(ROOT / c["thumb"].lstrip("/")).size
    a = w / h
    return "tall" if a < .95 else "wide" if a >= 1.55 else "sq"


def render(cases):
    """cases: the page's own rx-data case list."""
    esc = html.escape
    by = {c["id"]: c for c in cases}
    pools = {"sq": [], "wide": [], "tall": []}
    for c in cases:
        pools[shape(c)].append({"id": c["id"], "title": c["title"], "mod": MOD[c["g"]], "img": c["img"], "thumb": c["thumb"]})
    tiles = []
    for i, (area, pool, cid) in enumerate(SLOTS):
        c = by[cid]
        assert shape(c) == pool, cid
        src = c["img"] if area == "a" else c["thumb"]
        load = ' fetchpriority="high"' if area == "a" else ' loading="lazy"'
        tiles.append(f'<a class="rxg-tile{" is-on" if area == "a" else ""}" href="#{cid}" data-area="{area}" data-shape="{pool}" data-title="{esc(c["title"])}" '
                     f'style="grid-area:{area};--i:{i}" aria-label="Open the case: {esc(c["title"])} ({MOD[c["g"]]})">'
                     f'<img class="rxg-front" src="{src}" alt="" decoding="async"{load}><img class="rxg-back" alt="" decoding="async">'
                     f'<span class="rxg-mod" aria-hidden="true">{MOD[c["g"]]}</span><span class="rxg-t" aria-hidden="true">{esc(c["title"])}</span></a>')
    first = by[SLOTS[0][2]]
    data = json.dumps(pools, separators=(",", ":")).replace("</", "<\\/")
    return (f'<div class="at-visual rxg" role="region" aria-label="Grid collage of {len(cases)} radiology cases">'
            f'<div class="at-visual-top"><span>INSIDE THE ATLAS · COLLAGE</span><span>{len(cases)} cases · Tap an image</span></div>'
            f'<div class="rxg-grid">{"".join(tiles)}</div>'
            f'<div class="rxg-foot"><p><b class="rxg-cap">{esc(first["title"])}</b> <a class="rxg-go" href="#{first["id"]}">Open case →</a></p>'
            '<button type="button" class="rxg-pause" aria-pressed="false"><svg class="rxg-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="rxg-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="rxg-lbl">Pause</span></button></div>'
            f'<script type="application/json" class="rxg-data">{data}</script></div>{JS}')
