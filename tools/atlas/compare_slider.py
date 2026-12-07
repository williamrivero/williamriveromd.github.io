"""Before/after comparison slider for the Biopsy (Pathology) hero (Dec 7 2026, Dr. Rivero: "before/after hero to the
right panel of /guides/nephrology-atlas-pathology, may use EM and IF views or better").

Replaces the hero's right panel (the rotating "Inside the Atlas" preview) with a draggable divider that reveals one
image over another. The page has no electron microscopy and immunofluorescence image of the same entity, so the
pairs are light microscopy (LM) against electron microscopy (EM) of the same disease, from the page's own cases:

  1. Minimal change disease (default): one patient, one figure (Gao et al. 2018, Figure 2). LM (PAS) looks normal;
     EM shows diffuse podocyte foot process effacement. This is the classic reason every native biopsy for
     nephrotic syndrome needs EM, so the slider itself teaches the point.
  2. Fabry disease: LM shows dark inclusions in podocytes; EM resolves them into layered "zebra bodies". Two
     biopsies from the same review (Germain 2010), so it is labeled "same disease", not "same biopsy".

Crops (python3 compare_slider.py --images) are 4:3 pieces of the originals in data/atlas-pathology/originals, written
to images/atlas-compare/<name>.<hash>.webp; the scale bars inside the figures are kept and named in the caption.

Controls: drag or tap anywhere on the image (pointer events, touch-action pan-y so the page still scrolls), or focus
the slider and use the arrow keys, Page Up/Down, Home and End (a native range input, so screen readers announce it).
A gentle auto-sweep shows that the divider moves until the reader first touches it; it stops with the panel's Pause
button, the hero's "Pause hero effects" (.rcm-fx-still, also set when the hero is off screen) and a hidden tab.
Reduced motion, Dim/E-paper low motion, data saver and print show the divider still at the middle.

Called by section_composition.apply(page, "px"); the CSS goes in the head as <style id="bax-css">.
"""
import hashlib
import html
import io
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "data" / "atlas-pathology" / "originals"
OUT = ROOT / "images" / "atlas-compare"

# name: (original file, crop box or None for "auto 4:3 centered inside the non-white area", max width)
CROPS = {
    "mcd-lm": ("path-mcd-em.png", (4, 4, 704, 529), 700),
    "mcd-em": ("path-mcd-em.png", (714, 4, 1414, 529), 700),
    "fabry-lm": ("path-fabry.jpg", None, 800),
    "fabry-em": ("path-fabry-em.jpg", None, 800),
}

PAIRS = [
    dict(key="mcd", case="path-mcd-em", chip="Minimal change disease", title="Minimal change disease",
         before="mcd-lm", after="mcd-em",
         lb="Light microscopy · PAS", rb="Electron microscopy",
         alt_b="Light microscopy, periodic acid–Schiff stain: a glomerulus with open capillary loops and no obvious change.",
         alt_a="Electron microscopy of a glomerular capillary wall: the podocyte foot processes are flattened (effaced) along the basement membrane.",
         say="Light microscopy looks normal. Electron microscopy makes the diagnosis: diffuse effacement of the podocyte foot processes.",
         scale="Same patient. Scale bars 50 µm (light) and 2 µm (electron).",
         cred="Gao et al., BMC Nephrology 2018, Figure 2 (cropped), CC BY 4.0"),
    dict(key="fabry", case="path-fabry-em", chip="Fabry disease", title="Fabry disease",
         before="fabry-lm", after="fabry-em",
         lb="Light microscopy", rb="Electron microscopy",
         alt_b="Light microscopy of a glomerulus whose podocytes are packed with dark inclusions.",
         alt_a="Electron microscopy of a podocyte filled with round, layered zebra-body inclusions.",
         say="The dark inclusions in podocytes on light microscopy are layered “zebra bodies” on electron microscopy: stored Gb3 in lysosomes.",
         scale="Same disease, two biopsies, different magnifications.",
         cred="L. Barisoni and M.-C. Gubler, from Germain, Orphanet J Rare Dis 2010 (cropped), CC BY 2.0"),
]

CSS = r"""
.bax{display:flex;flex-direction:column}
.bax .at-visual-top{padding:17px 22px 8px}
.bax-pairs{display:flex;flex-wrap:wrap;gap:8px;padding:0 22px 12px}
.bax-chip{min-height:34px;padding:6px 13px;border-radius:999px;border:1px solid #a7d8d359;background:#ffffff0d;color:#cfe3e6;font:700 12px/1.2 Inter,system-ui,sans-serif;cursor:pointer}
.bax-chip:hover{background:#ffffff1f}
.bax-chip[aria-pressed=true]{background:#f0ca85;border-color:#f0ca85;color:#13202c}
.bax-chip:focus-visible,.bax-pause:focus-visible{outline:3px solid #f0ca85;outline-offset:2px}
.bax-stage{--bax:50%;position:relative;margin:0 22px;aspect-ratio:4/3;border-radius:12px;overflow:hidden;background:#0d1a26;box-shadow:0 0 0 1px #a7d8d340,0 18px 40px #0007;
 touch-action:pan-y;cursor:ew-resize;-webkit-user-select:none;user-select:none;-webkit-tap-highlight-color:transparent}
.bax-stage img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;pointer-events:none;-webkit-user-drag:none}
.bax-before{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--bax)) 0 0)}
.bax-line{position:absolute;top:0;bottom:0;left:var(--bax);width:2px;margin-left:-1px;background:#fff;box-shadow:0 0 0 1px #0006,0 0 14px #0008;pointer-events:none}
.bax-knob{position:absolute;top:50%;left:var(--bax);width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#fff;color:#13202c;
 display:flex;align-items:center;justify-content:center;box-shadow:0 4px 14px #0009;pointer-events:none;transition:transform .2s}
.bax-knob svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.bax-stage.is-drag .bax-knob{transform:scale(1.1)}
.bax-range{position:absolute;inset:0;width:100%;height:100%;margin:0;opacity:0;pointer-events:none;-webkit-appearance:none;appearance:none}
.bax-range:focus-visible~.bax-knob{box-shadow:0 0 0 3px #f0ca85,0 4px 14px #0009}
.bax-tag{position:absolute;top:10px;max-width:46%;padding:5px 9px;border-radius:999px;background:#0d1d2ae6;border:1px solid #7fd6cf66;color:#eaf6f6;
 font:700 11px/1.2 Inter,system-ui,sans-serif;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;pointer-events:none;transition:opacity .25s}
.bax-tag-l{left:10px}.bax-tag-r{right:10px}
.bax-foot{display:flex;align-items:flex-start;justify-content:space-between;gap:12px;padding:14px 22px 18px}
.bax-foot p{margin:0;font-size:12px;line-height:1.5;color:#b3c8d2;min-width:0}
.bax-foot b{display:block;color:#eaf6f6;font-weight:700;font-size:13px}
.bax-foot a{color:#f0ca85;font-weight:700;text-decoration:none;white-space:nowrap}
.bax-foot a:hover{text-decoration:underline}
.bax-foot small{display:block;margin-top:4px;font-size:10.5px;color:#9fb6c1}
.bax-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:6px 12px;border-radius:999px;border:1px solid #a7d8d366;background:#ffffff10;
 color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.bax-pause:hover{background:#ffffff22}
.bax-pause svg{width:12px;height:12px;fill:currentColor}
.bax-pause .bax-i-play,.bax.is-paused .bax-pause .bax-i-pause{display:none}
.bax.is-paused .bax-pause .bax-i-play{display:inline}
.bax.is-done .bax-pause{display:none}
@media(max-width:760px){.bax .at-visual-top{padding:14px 16px 6px}.bax-pairs{padding:0 16px 10px}.bax-stage{margin:0 16px}.bax-foot{padding:12px 16px 16px;flex-wrap:wrap}
 .bax-tag{font-size:10.5px;top:8px}.bax-tag-l{left:8px}.bax-tag-r{right:8px}}
@media(prefers-reduced-motion:reduce){.bax-knob,.bax-tag{transition:none}.bax-pause{display:none}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .bax-pause{display:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) :is(.bax-knob,.bax-tag){transition:none}
@media print{.bax-pause,.bax-pairs,.bax-knob{display:none}.bax-stage{box-shadow:none}.bax-foot p,.bax-foot b,.bax-foot small{color:#111}.bax-tag{background:#fff;color:#111}}
@media(forced-colors:active){.bax-stage{outline:1px solid CanvasText}.bax-line{background:CanvasText}.bax-knob{border:2px solid CanvasText}.bax-chip[aria-pressed=true]{outline:2px solid Highlight}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.bax');if(!r)return;
var st=r.querySelector('.bax-stage'),rg=r.querySelector('.bax-range'),ib=r.querySelector('.bax-before img'),ia=r.querySelector('.bax-after'),
tl=r.querySelector('.bax-tag-l'),tr=r.querySelector('.bax-tag-r'),cap=r.querySelector('.bax-cap'),say=r.querySelector('.bax-say'),sc=r.querySelector('.bax-scale'),
cr=r.querySelector('.bax-cred'),go=r.querySelector('.bax-go'),b=r.querySelector('.bax-pause'),l=b.querySelector('.bax-lbl'),chips=[].slice.call(r.querySelectorAll('.bax-chip')),
data=JSON.parse(r.querySelector('.bax-data').textContent),hero=r.closest('.at-hero')||r,de=document.documentElement,
rm=matchMedia('(prefers-reduced-motion: reduce)'),printing=false,done=false,over=false,drag=false,v=50,f=0,t0=0,cur=data[0];
function low(){return printing||rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)}
function on(){return !done&&!over&&!drag&&!low()&&!r.classList.contains('is-paused')&&!hero.classList.contains('rcm-fx-still')&&!document.hidden}
function set(x){v=Math.max(0,Math.min(100,x));st.style.setProperty('--bax',v.toFixed(2)+'%');var n=Math.round(v);if(+rg.value!==n)rg.value=n;
 rg.setAttribute('aria-valuetext',n+'% '+cur.lb+' on the left, '+(100-n)+'% '+cur.rb+' on the right');
 tl.style.opacity=v<14?0:1;tr.style.opacity=v>86?0:1;}
function stop(){if(done)return;done=true;r.classList.add('is-done');sync();}
function tick(t){f=0;if(!on())return;if(!t0)t0=t-1500;set(50+Math.sin((t-t0)/1000*0.7)*22);f=requestAnimationFrame(tick);}
function sync(){cancelAnimationFrame(f);f=0;if(on())f=requestAnimationFrame(tick);else if(low()&&!done)set(50);}
function at(e){var bx=st.getBoundingClientRect();return (e.clientX-bx.left)/bx.width*100;}
st.addEventListener('pointerdown',function(e){if(e.button>0)return;stop();drag=true;st.classList.add('is-drag');try{st.setPointerCapture(e.pointerId)}catch(_){}set(at(e));rg.focus({preventScroll:true});});
st.addEventListener('pointermove',function(e){if(drag)set(at(e));});
function up(){if(!drag)return;drag=false;st.classList.remove('is-drag');}
st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);st.addEventListener('lostpointercapture',up);
st.addEventListener('mouseenter',function(){over=true;sync()});st.addEventListener('mouseleave',function(){over=false;sync()});
rg.addEventListener('input',function(){stop();set(+rg.value);});
rg.addEventListener('keydown',function(){stop();});
function pick(i){cur=data[i];chips.forEach(function(c,j){c.setAttribute('aria-pressed',String(j===i))});
 ib.src=cur.b;ib.alt=cur.altb;ia.src=cur.a;ia.alt=cur.alta;tl.textContent=cur.lb;tr.textContent=cur.rb;cap.textContent=cur.title;say.textContent=cur.say;sc.textContent=cur.scale;cr.textContent='Images: '+cur.cred;
 go.href='#'+cur.c;go.setAttribute('aria-label','Open the case: '+cur.title);r.setAttribute('aria-label','Before and after comparison: '+cur.title+', '+cur.lb+' and '+cur.rb);set(done?v:50);}
chips.forEach(function(c,i){c.addEventListener('click',function(){stop();pick(i);});});
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';sync();});
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);
addEventListener('beforeprint',function(){printing=true;sync()});addEventListener('afterprint',function(){printing=false;sync()});
set(50);sync();})();</script>"""


def _auto_box(im):
    """Inside the non-white area, inset 6 px, then the largest centered 4:3 box."""
    import numpy as np
    a = np.asarray(im.convert("L"))
    cols = np.where(a.mean(0) < 245)[0]
    rows = np.where(a.mean(1) < 245)[0]
    x0, x1, y0, y1 = cols[0] + 6, cols[-1] - 6, rows[0] + 6, rows[-1] - 6
    w, h = x1 - x0, y1 - y0
    if w / h > 4 / 3:
        nw = int(h * 4 / 3); x0 += (w - nw) // 2; w = nw
    else:
        nh = int(w * 3 / 4); y0 += (h - nh) // 2; h = nh
    return (int(x0), int(y0), int(x0 + w), int(y0 + h))


def make_images():
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (src, box, maxw) in CROPS.items():
        im = Image.open(SRC / src).convert("RGB")
        im = im.crop(box or _auto_box(im))
        if im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=84, method=6)
        data = buf.getvalue()
        fn = f"{name}.{hashlib.sha1(data).hexdigest()[:8]}.webp"
        for old in OUT.glob(f"{name}.*.webp"):
            if old.name != fn:
                old.unlink()
        (OUT / fn).write_bytes(data)
        print(fn, im.size, f"{len(data)/1e3:.0f} kB")


def _src(name):
    return "/" + str(next(OUT.glob(f"{name}.*.webp")).relative_to(ROOT))


def render():
    import json
    esc = html.escape
    p = PAIRS[0]
    data = [dict(c=x["case"], title=x["title"], b=_src(x["before"]), a=_src(x["after"]), lb=x["lb"], rb=x["rb"],
                 altb=x["alt_b"], alta=x["alt_a"], say=x["say"], scale=x["scale"], cred=x["cred"]) for x in PAIRS]
    chips = "".join(f'<button type="button" class="bax-chip" aria-pressed="{str(i == 0).lower()}">{esc(x["chip"])}</button>'
                    for i, x in enumerate(PAIRS))
    knob = ('<span class="bax-knob" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M9 6l-6 6 6 6M15 6l6 6-6 6"/></svg></span>')
    return (f'<div class="at-visual bax" role="region" aria-label="Before and after comparison: {esc(p["title"])}, {esc(p["lb"])} and {esc(p["rb"])}">'
            '<div class="at-visual-top"><span>INSIDE THE ATLAS · TWO LENSES</span><span>Drag to compare</span></div>'
            f'<div class="bax-pairs" role="group" aria-label="Choose a comparison">{chips}</div>'
            '<div class="bax-stage">'
            f'<img class="bax-after" src="{_src(p["after"])}" width="700" height="525" alt="{esc(p["alt_a"])}" decoding="async" fetchpriority="high">'
            f'<div class="bax-before"><img src="{_src(p["before"])}" width="700" height="525" alt="{esc(p["alt_b"])}" decoding="async" fetchpriority="high"></div>'
            f'<span class="bax-tag bax-tag-l" aria-hidden="true">{esc(p["lb"])}</span><span class="bax-tag bax-tag-r" aria-hidden="true">{esc(p["rb"])}</span>'
            '<span class="bax-line" aria-hidden="true"></span>'
            '<input class="bax-range" type="range" min="0" max="100" step="1" value="50" '
            f'aria-label="Comparison divider: {esc(p["lb"])} on the left, {esc(p["rb"])} on the right">'
            f'{knob}</div>'
            f'<div class="bax-foot"><p><b class="bax-cap">{esc(p["title"])}</b><span class="bax-say">{esc(p["say"])}</span> '
            f'<a class="bax-go" href="#{p["case"]}" aria-label="Open the case: {esc(p["title"])}">Open case →</a>'
            f'<small><span class="bax-scale">{esc(p["scale"])}</span> <span class="bax-cred">Images: {esc(p["cred"])}</span></small></p>'
            '<button type="button" class="bax-pause" aria-pressed="false"><svg class="bax-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="bax-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="bax-lbl">Pause</span></button></div>'
            f'<script type="application/json" class="bax-data">{json.dumps(data, ensure_ascii=False)}</script>'
            f'</div>{JS}')


if __name__ == "__main__":
    import sys
    if "--images" in sys.argv:
        make_images()
