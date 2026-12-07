"""Exploded view for the Illustrations hero (Dec 7 2026, Dr. Rivero: "can we use exploded view animation for the right
panel ... choose one of the illustrations there").

Replaces the hero's right panel (the rotating "Inside the Atlas" preview) on guides/nephrology-atlas-illustrations.html
with plate A7, "Filtration Barrier — Trilaminar Cross-Section", cut into its four bands (make_exploded_layers.py):
podocyte foot processes, glomerular basement membrane, fenestrated endothelium and capillary blood, ordered the way
filtrate crosses (Bowman's space on top). The bands sit together as one barrier, separate with labels, hold, and
close again, on a loop. Motion: CSS transform/opacity only (performance rules). Pauses on hover, keyboard focus, the
panel's Pause button and the hero's "Pause hero effects" button (.rcm-fx-still, also set when the hero is off screen).
Reduced motion, Dim/E-paper low motion and print show the labeled exploded view, still. Labels come from the plate's
own description (no new clinical claims).

Called by section_composition.apply(page, "plates"); the CSS goes in the head as <style id="gx-explode-css">.
"""
import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLATE = "a7"
GAP = 18  # px between bands when exploded (desktop)

LAYERS = [  # (key, label, detail) in filtrate order, Bowman's space first
    ("foot", "Podocyte foot processes", "Slit diaphragm (nephrin, podocin) bridges 30–40 nm slits"),
    ("gbm", "Glomerular basement membrane", "Type IV collagen, laminin and heparan sulfate"),
    ("endo", "Fenestrated endothelium", "70–100 nm pores; negatively charged glycocalyx"),
    ("blood", "Capillary blood", "Water and small solutes pass; albumin is held back"),
]

CSS = r"""
.gx-explode{display:flex;flex-direction:column}
.gx-explode .at-visual-top{padding:17px 22px 10px}
.gx-state{position:relative;display:inline-grid}
.gx-state>span{grid-area:1/1;transition:none}
.gx-state .gx-s2{opacity:0}
.gx-stage{padding:4px 22px 6px}
.gx-end{display:flex;justify-content:space-between;gap:10px;font:700 9.5px/1.2 Inter,system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:#8fb5b9;padding:4px 0}
.gx-stack{position:relative;margin:0;list-style:none;display:grid;gap:%(gap)spx;padding:6px 0}
.gx-layer{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);align-items:center;gap:0}
.gx-band{position:relative;display:block;border-radius:3px;box-shadow:0 10px 22px #0007,0 0 0 1px #ffffff1c;transform:translate3d(0,var(--gx-c),0);
 animation:gx-move var(--gx-dur,10s) cubic-bezier(.65,0,.35,1) infinite;will-change:transform}
.gx-band img{display:block;width:100%%;height:auto;border-radius:3px}
.gx-tag{position:relative;display:block;padding-left:26px;min-width:0;opacity:0;transform:translate3d(-10px,0,0);animation:gx-tag var(--gx-dur,10s) ease infinite}
.gx-tag::before{content:"";position:absolute;left:0;top:50%%;width:20px;height:1.5px;background:#f0ca85;transform-origin:left center}
.gx-tag::after{content:"";position:absolute;left:-3px;top:calc(50%% - 2.25px);width:6px;height:6px;border-radius:50%%;background:#f0ca85}
.gx-tag b{display:block;font:700 13px/1.25 Inter,system-ui,sans-serif;color:#f3f8f9;letter-spacing:-.005em}
.gx-tag small{display:block;margin-top:2px;font:500 11.5px/1.35 Manrope,Inter,system-ui,sans-serif;color:#b9d0d6}
.gx-s1{animation:gx-s1 var(--gx-dur,10s) ease infinite}
.gx-s2{animation:gx-s2 var(--gx-dur,10s) ease infinite}
@keyframes gx-move{0%%,12%%{transform:translate3d(0,var(--gx-c),0)}34%%,74%%{transform:translate3d(0,0,0)}94%%,100%%{transform:translate3d(0,var(--gx-c),0)}}
@keyframes gx-tag{0%%,24%%{opacity:0;transform:translate3d(-10px,0,0)}38%%,72%%{opacity:1;transform:translate3d(0,0,0)}84%%,100%%{opacity:0;transform:translate3d(-10px,0,0)}}
@keyframes gx-s1{0%%,20%%{opacity:1}28%%,80%%{opacity:0}88%%,100%%{opacity:1}}
@keyframes gx-s2{0%%,20%%{opacity:0}28%%,80%%{opacity:1}88%%,100%%{opacity:0}}
.gx-layer:nth-child(2) .gx-tag{animation-delay:.12s}.gx-layer:nth-child(3) .gx-tag{animation-delay:.24s}.gx-layer:nth-child(4) .gx-tag{animation-delay:.36s}
.gx-explode:hover :is(.gx-band,.gx-tag,.gx-state>span),.gx-explode:focus-within :is(.gx-band,.gx-tag,.gx-state>span),
.gx-explode.is-paused :is(.gx-band,.gx-tag,.gx-state>span),.rcm-fx-still .gx-explode :is(.gx-band,.gx-tag,.gx-state>span){animation-play-state:paused}
/* .rcm-fx-still: the hero's own "Pause hero effects" button, or the hero is off screen (rcm-hero-effects.js) */
.gx-foot{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px 22px 18px}
.gx-foot p{margin:0;font-size:11.5px;line-height:1.5;color:#b3c8d2}
.gx-foot a{color:#f0ca85;font-weight:700;text-decoration:none;white-space:nowrap}
.gx-foot a:hover{text-decoration:underline}
.gx-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:6px 12px;border-radius:999px;border:1px solid #a7d8d366;background:#ffffff10;
 color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.gx-pause:hover{background:#ffffff22}
.gx-pause svg{width:12px;height:12px;fill:currentColor}
.gx-pause .gx-i-play,.gx-explode.is-paused .gx-pause .gx-i-pause{display:none}
.gx-explode.is-paused .gx-pause .gx-i-play{display:inline}
@media(max-width:760px){.gx-stage{padding:2px 14px 4px}.gx-stack{gap:12px}.gx-layer{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
 .gx-tag{padding-left:18px}.gx-tag::before{width:13px}.gx-tag b{font-size:12px}.gx-tag small{font-size:10.5px}
 .gx-explode .at-visual-top{padding:14px 16px 8px}.gx-foot{padding:6px 16px 16px;flex-wrap:wrap}}
@media(max-width:400px){.gx-tag small{display:none}}
/* still and fully labeled for reduced motion, Dim/E-paper low motion and print */
@media(prefers-reduced-motion:reduce){.gx-band,.gx-tag,.gx-state>span{animation:none}.gx-band,.gx-tag{transform:none}.gx-tag{opacity:1}.gx-state .gx-s1{opacity:0}.gx-state .gx-s2{opacity:1}.gx-pause{display:none}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) :is(.gx-band,.gx-tag,.gx-state>span){animation:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) :is(.gx-band,.gx-tag){transform:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .gx-tag{opacity:1}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .gx-state .gx-s1{opacity:0}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) :is(.gx-state .gx-s2){opacity:1}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .gx-pause{display:none}
@media print{.gx-band,.gx-tag,.gx-state>span{animation:none!important;transform:none!important}.gx-tag{opacity:1!important}.gx-state .gx-s1{display:none}.gx-state .gx-s2{opacity:1!important}
 .gx-pause{display:none}.gx-band{box-shadow:none}.gx-tag b,.gx-tag small,.gx-foot p,.gx-end{color:#111}}
@media(forced-colors:active){.gx-tag::before,.gx-tag::after{background:CanvasText}.gx-band{box-shadow:none;outline:1px solid CanvasText}}
""" % {"gap": GAP}

JS = r"""<script>(function(){var r=document.querySelector('.gx-explode');if(!r)return;var b=r.querySelector('.gx-pause'),l=b.querySelector('.gx-lbl');
/* close the bands exactly: rows can be taller than their band (two-line labels), so measure (offsetTop ignores transforms) */
var s=r.querySelector('.gx-stack'),bs=[].slice.call(s.querySelectorAll('.gx-band'));
function fit(){var t=bs.map(function(e){return e.offsetTop}),h=bs.map(function(e){return e.offsetHeight}),n=bs.length;if(!h[0])return;
var H=h.reduce(function(a,c){return a+c},0),y=(t[0]+t[n-1]+h[n-1])/2-H/2;
bs.forEach(function(e,i){var c=Math.round(y-t[i]);if(e.style.getPropertyValue('--gx-c')!==c+'px')e.style.setProperty('--gx-c',c+'px');y+=h[i];});}
fit();if(window.ResizeObserver)new ResizeObserver(function(){requestAnimationFrame(fit)}).observe(s);else addEventListener('resize',fit);
window.addEventListener('load',fit);
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';});})();</script>"""


def _images():
    out = {}
    for key, *_ in LAYERS:
        p = next((ROOT / "images/atlas-exploded").glob(f"gfb-{key}.*.webp"))
        from PIL import Image
        w, h = Image.open(p).size
        out[key] = ("/" + str(p.relative_to(ROOT)), w, h)
    return out


def render(title, num):
    """title / num: plate A7's title and number from the page's own catalog."""
    esc = html.escape
    imgs = _images()
    mid = (len(LAYERS) - 1) / 2
    rows = []
    for i, (key, label, detail) in enumerate(LAYERS):
        src, w, h = imgs[key]
        c = round((mid - i) * GAP)
        rows.append(f'<li class="gx-layer" style="--gx-c:{c}px"><span class="gx-band"><img src="{src}" width="{w}" height="{h}" alt="" decoding="async"{" fetchpriority=" + chr(34) + "high" + chr(34) if i == 0 else ""}></span>'
                    f'<span class="gx-tag"><b>{esc(label)}</b><small>{esc(detail)}</small></span></li>')
    return (f'<div class="at-visual gx-explode" role="region" aria-label="Exploded view of plate {esc(num)}: {esc(title)}">'
            f'<div class="at-visual-top"><span>EXPLODED VIEW · PLATE {esc(num)}</span><span class="gx-state" aria-hidden="true"><span class="gx-s1">Assembled</span><span class="gx-s2">Layer by layer</span></span></div>'
            f'<div class="gx-stage"><div class="gx-end"><span>Bowman’s space (urine side)</span></div>'
            f'<ol class="gx-stack" aria-label="The glomerular filtration barrier, from the urine side to the blood">{"".join(rows)}</ol>'
            '</div>'
            f'<div class="gx-foot"><p>The filtration barrier, taken apart. <a href="#{PLATE}">Open the full plate →</a></p>'
            '<button type="button" class="gx-pause" aria-pressed="false"><svg class="gx-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="gx-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="gx-lbl">Pause</span></button></div>'
            f'</div>{JS}')
