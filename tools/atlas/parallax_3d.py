"""3D parallax for the 3D Models hero (Dec 7 2026, Dr. Rivero: "Apply 3d parallax" to the right panel of the hero of
/guides/nephrology-atlas-3d).

Replaces the hero's right panel (the rotating "Inside the Atlas" preview) with a small CSS 3D scene: five model
previews (one per category, cropped from images/atlas-thumbs/model-<id>.*.webp by `python3 parallax_3d.py --cards`
into images/atlas-parallax/) float at different depths over a glow and a perspective floor, each with its title
chip a little in front of it. The scene tilts toward the pointer (desktop), with the page scroll on touch screens,
and drifts slowly when idle, so near cards move more than far ones. Each card is a plain #<model id> link, so
atlas-landing.js opens that model in the page's own viewer. Motion: one rAF loop writing two CSS variables
(transform only). It stops with the panel's Pause button, the hero's "Pause hero effects" button (.rcm-fx-still,
also set when the hero is off screen) and a hidden tab. Reduced motion, Dim/E-paper low motion, data saver and print
show the same layered scene, still.

Called by section_composition.apply(page, "3d"); the CSS goes in the head as <style id="px3d-css">.
"""
import hashlib
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "images" / "atlas-parallax"
CROP = (281, 52, 679, 470)  # the viewer canvas inside the 960x540 preview render (drops toolbar and footer)

# (model id, left %, top %, width %, depth px, turn deg); far cards first so near ones paint on top
LAYOUT = [
    ("nephron",           5,  3, 24, -160,  14),
    ("kidney-transplant", 71, 3, 24, -160, -14),
    ("av-fistula",        0, 38, 26,  -30,  10),
    ("heart-kidney",      74, 38, 26,  -30, -10),
    ("kidney-section",    34, 9, 32,   90,   0),
]
SHORT = {"nephron": "Nephron", "kidney-transplant": "Kidney transplant", "av-fistula": "AV fistula",
         "heart-kidney": "Heart and kidney", "kidney-section": "Kidney cut section"}  # chip labels; full titles in the caption

CSS = r"""
.px3d{display:flex;flex-direction:column}
.px3d .at-visual-top{padding:17px 22px 6px}
.px3d-stage{position:relative;height:330px;perspective:900px;perspective-origin:50% 42%;overflow:hidden;touch-action:pan-y}
.px3d-scene{position:absolute;inset:0;transform-style:preserve-3d;transform:rotateX(var(--px-rx,0deg)) rotateY(var(--px-ry,0deg));will-change:transform}
.px3d-glow,.px3d-floor{position:absolute;pointer-events:none}
.px3d-glow{inset:-10% -5%;transform:translateZ(-260px) scale(1.3);background:radial-gradient(48% 42% at 50% 46%,rgba(26,160,160,.42),transparent 70%),radial-gradient(30% 26% at 78% 20%,rgba(240,202,133,.16),transparent 70%)}
.px3d-floor{left:-30%;right:-30%;bottom:-6%;height:62%;transform-origin:50% 100%;transform:translateZ(-120px) rotateX(78deg);
 background:repeating-linear-gradient(90deg,#7fd6cf2e 0 1px,transparent 1px 44px),repeating-linear-gradient(0deg,#7fd6cf2e 0 1px,transparent 1px 44px);
 -webkit-mask-image:radial-gradient(60% 80% at 50% 100%,#000,transparent 75%);mask-image:radial-gradient(60% 80% at 50% 100%,#000,transparent 75%)}
.px3d-card{position:absolute;display:block;transform-style:preserve-3d;transform:translateZ(var(--z)) rotateY(var(--t));text-decoration:none;color:inherit;
 transition:transform .35s cubic-bezier(.2,.7,.2,1);border-radius:12px;outline:none}
.px3d-card img{display:block;width:100%;height:auto;border-radius:12px;box-shadow:0 18px 40px #0009,0 0 0 1px #a7d8d340;background:#111b29}
.px3d-card::after{content:"";position:absolute;inset:0;border-radius:12px;background:#0f2230;opacity:var(--fog,0);pointer-events:none;transition:opacity .35s}
.px3d-chip{position:absolute;left:4%;right:4%;bottom:-14px;transform:translateZ(36px);padding:5px 8px;border-radius:999px;background:#0d1d2ae6;border:1px solid #7fd6cf66;
 color:#eaf6f6;font:700 10.5px/1.2 Inter,system-ui,sans-serif;text-align:center;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;box-shadow:0 8px 18px #0008}
.px3d-card:hover,.px3d-card:focus-visible,.px3d-card.is-on{--fog:0!important;transform:translateZ(calc(var(--z) + 60px)) rotateY(var(--t))}
.px3d-card:focus-visible img{box-shadow:0 0 0 3px #f0ca85,0 18px 40px #0009}
.px3d-card:hover .px3d-chip,.px3d-card:focus-visible .px3d-chip,.px3d-card.is-on .px3d-chip{border-color:#f0ca85;color:#fff}
.px3d-foot{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:16px 22px 18px}
.px3d-foot p{margin:0;font-size:11.5px;line-height:1.5;color:#b3c8d2;min-width:0}
.px3d-foot b{color:#eaf6f6;font-weight:700}
.px3d-foot a{color:#f0ca85;font-weight:700;text-decoration:none;white-space:nowrap}
.px3d-foot a:hover{text-decoration:underline}
.px3d-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:6px 12px;border-radius:999px;border:1px solid #a7d8d366;background:#ffffff10;
 color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.px3d-pause:hover{background:#ffffff22}
.px3d-pause svg{width:12px;height:12px;fill:currentColor}
.px3d-pause .px3d-i-play,.px3d.is-paused .px3d-pause .px3d-i-pause{display:none}
.px3d.is-paused .px3d-pause .px3d-i-play{display:inline}
@media(max-width:760px){.px3d-stage{height:min(64vw,330px);perspective:700px}.px3d-chip{font-size:10.5px;padding:5px 8px;bottom:-10px}.px3d-card:not(.is-on) .px3d-chip{display:none}
 .px3d .at-visual-top{padding:14px 16px 4px}.px3d-foot{padding:14px 16px 16px;flex-wrap:wrap}}
@media(max-width:420px){.px3d-chip{font-size:10px}}
/* still for reduced motion, Dim/E-paper low motion and print: same layers, no tilt */
@media(prefers-reduced-motion:reduce){.px3d-scene{transform:none!important}.px3d-card{transition:none}.px3d-pause{display:none}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .px3d-scene{transform:none!important}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .px3d-card{transition:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .px3d-pause{display:none}
html[data-shade=epaper] .px3d-glow{display:none}
@media print{.px3d-scene{transform:none!important}.px3d-pause,.px3d-floor,.px3d-glow{display:none}.px3d-card img{box-shadow:none}.px3d-foot p,.px3d-foot b{color:#111}
 .px3d-chip{background:#fff;color:#111;box-shadow:none}}
@media(forced-colors:active){.px3d-card img{box-shadow:none;outline:1px solid CanvasText}.px3d-chip{border-color:CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.px3d');if(!r)return;
var sc=r.querySelector('.px3d-scene'),st=r.querySelector('.px3d-stage'),hero=r.closest('.at-hero')||r,b=r.querySelector('.px3d-pause'),l=b.querySelector('.px3d-lbl'),
cards=[].slice.call(r.querySelectorAll('.px3d-card')),cap=r.querySelector('.px3d-cap'),go=r.querySelector('.px3d-go'),de=document.documentElement,
rm=matchMedia('(prefers-reduced-motion: reduce)'),coarse=matchMedia('(hover: none)'),printing=false,
cx=0,cy=0,tx=0,ty=0,ptr=false,f=0,t0=0,last=0;
function low(){return printing||rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||(navigator.connection&&navigator.connection.saveData)}
function on(){return !low()&&!r.classList.contains('is-paused')&&!hero.classList.contains('rcm-fx-still')&&!document.hidden}
function pick(c){cards.forEach(function(e){e.classList.toggle('is-on',e===c)});cap.textContent=c.dataset.title;go.href=c.getAttribute('href');}
function set(){sc.style.setProperty('--px-rx',cx.toFixed(2)+'deg');sc.style.setProperty('--px-ry',cy.toFixed(2)+'deg');}
function tick(t){f=0;if(!on())return;if(!t0)t0=t;var s=(t-t0)/1000;
 if(coarse.matches){var bx=st.getBoundingClientRect(),p=((bx.top+bx.height/2)/innerHeight)-.5;tx=-p*14+Math.sin(s*.5)*2;ty=Math.sin(s*.33)*9;}
 else if(!ptr){tx=Math.sin(s*.41)*4;ty=Math.sin(s*.27)*10;}
 cx+=(tx-cx)*.07;cy+=(ty-cy)*.07;set();f=requestAnimationFrame(tick);}
function sync(){cancelAnimationFrame(f);f=0;if(on())f=requestAnimationFrame(tick);else if(low()){cx=cy=0;sc.style.removeProperty('--px-rx');sc.style.removeProperty('--px-ry');}}
hero.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;var bx=st.getBoundingClientRect();ptr=true;
 ty=Math.max(-1,Math.min(1,(e.clientX-(bx.left+bx.width/2))/(bx.width*.9)))*14;tx=-Math.max(-1,Math.min(1,(e.clientY-(bx.top+bx.height/2))/(bx.height*.9)))*10;});
hero.addEventListener('pointerleave',function(){ptr=false;});
cards.forEach(function(c){c.addEventListener('mouseenter',function(){pick(c)});c.addEventListener('focus',function(){pick(c)});});
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';sync();});
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);
addEventListener('beforeprint',function(){printing=true;sync()});addEventListener('afterprint',function(){printing=false;sync()});
sync();})();</script>"""


def make_cards():
    """Crop the viewer canvas out of each model preview into images/atlas-parallax/<id>.<hash>.webp."""
    from PIL import Image
    import io
    OUT.mkdir(parents=True, exist_ok=True)
    for mid, *_ in LAYOUT:
        src = max((ROOT / "images/atlas-thumbs").glob(f"model-{mid}.*.webp"), key=lambda p: p.stat().st_mtime)
        im = Image.open(src).convert("RGB").crop(CROP)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=82, method=6)
        data = buf.getvalue()
        name = f"{mid}.{hashlib.sha1(data).hexdigest()[:8]}.webp"
        for old in OUT.glob(f"{mid}.*.webp"):
            if old.name != name:
                old.unlink()
        (OUT / name).write_bytes(data)
        print(name, im.size, f"{len(data)/1e3:.0f} kB")


def render(titles):
    """titles: {model id: title} from the page's own model catalog."""
    esc = html.escape
    w, h = CROP[2] - CROP[0], CROP[3] - CROP[1]
    cards = []
    for i, (mid, x, y, wd, z, turn) in enumerate(LAYOUT):
        src = "/" + str(next(OUT.glob(f"{mid}.*.webp")).relative_to(ROOT))
        fog = round(max(0, -z) / 150 * .38, 2)
        cards.append(f'<a class="px3d-card{" is-on" if i == len(LAYOUT) - 1 else ""}" href="#{mid}" data-title="{esc(titles[mid])}" '
                     f'style="left:{x}%;top:{y}%;width:{wd}%;--z:{z}px;--t:{turn}deg;--fog:{fog}" aria-label="Open the 3D model: {esc(titles[mid])}">'
                     f'<img src="{src}" width="{w}" height="{h}" alt="" decoding="async"{" fetchpriority=" + chr(34) + "high" + chr(34) if i == len(LAYOUT) - 1 else " loading=" + chr(34) + "lazy" + chr(34)}>'
                     f'<span class="px3d-chip" aria-hidden="true">{esc(SHORT[mid])}</span></a>')
    first_id = LAYOUT[-1][0]
    return (f'<div class="at-visual px3d" role="region" aria-label="3D parallax preview of {len(LAYOUT)} Atlas models">'
            '<div class="at-visual-top"><span>INSIDE THE ATLAS · IN DEPTH</span><span>Move to tilt · Tap a model</span></div>'
            f'<div class="px3d-stage"><div class="px3d-scene"><span class="px3d-glow" aria-hidden="true"></span><span class="px3d-floor" aria-hidden="true"></span>{"".join(cards)}</div></div>'
            f'<div class="px3d-foot"><p><b class="px3d-cap">{esc(titles[first_id])}</b> <a class="px3d-go" href="#{first_id}">Open model →</a></p>'
            '<button type="button" class="px3d-pause" aria-pressed="false"><svg class="px3d-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="px3d-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="px3d-lbl">Pause</span></button></div>'
            f'</div>{JS}')


if __name__ == "__main__":
    import sys
    if "--cards" in sys.argv:
        make_cards()
