"""3D page flythrough for the Guides hero (Dec 7 2026, Dr. Rivero: "Apply 3d page flythrough to the right panel of the
hero of https://renalcarematters.com/guides/").

Replaces the hero's right panel (the "Your next read" book card) with a CSS 3D scene: ten guide previews (each guide's
own share image, cropped by `python3 tools/guides/flythrough.py --cards` into images/guides-flythrough/) hang in depth
along a gentle zig-zag, and the camera glides forward through them. Each card stops in focus with its topic and title,
then slides past the edge of the frame; the run loops. Every card is a plain link to its guide.

Motion: one rAF loop writing transform and opacity only. It holds while the pointer is over the scene or a card has
keyboard focus, and stops with the panel's Pause button, the hero's "Pause hero effects" button (.rcm-fx-still, also
set when the hero is off screen), an off-screen hero (own IntersectionObserver) and a hidden tab. Reduced motion,
Dim/E-paper (low motion), data-motion=off, data saver and print show the same scene as a still layered view (the
current card in front, the next three behind it). Previous/Next buttons and the arrow keys step through the guides in
every mode; only the card in focus is in the tab order.

Run without arguments to write the panel into guides/index.html (between GL-FLY markers, idempotent) and the CSS into
<style id="glfly-css"> right after the guides-landing.css link.
"""
import hashlib
import html
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "index.html"
OUT = ROOT / "images" / "guides-flythrough"
SIZE = (480, 252)  # share-card shape (1.9:1)

# (guide file, topic label, short title, source image)
GUIDES = [
    ("understanding-ckd", "Kidney health", "Understanding chronic kidney disease", "images/og/understanding-ckd-og.jpg"),
    ("first-nephrology-visit-guide", "Kidney health", "Preparing for your first nephrologist visit", "images/og/first-nephrology-visit-hero.jpg"),
    ("living-with-dialysis", "Life on dialysis", "Staying well on dialysis", "images/lwd-hero.webp"),
    ("nutrition-kidney-patients", "Food & nutrition", "Nutrition for kidney patients", "images/og/nutrition-why-diet-matters.jpg"),
    ("medicines-and-your-kidneys", "Medicine safety", "Multiple medicines and your kidneys", "images/og/medicines-and-your-kidneys-og.jpg"),
    ("peritoneal-dialysis-ckd", "Life on dialysis", "Peritoneal dialysis: your complete guide", "images/og/pd-overview-infographic.jpg"),
    ("diabetes-kidneys", "Metabolic health", "Diabetes and your kidneys", "images/dkd-pat-00-hero.webp"),
    ("kidney-transplant", "Transplant", "Understanding kidney transplant", "images/og/kidney-transplant-overview.jpg"),
    ("dengue-aki-kidney", "Infections", "Dengue and your kidneys", "images/og/dengue-aki-hero.jpg"),
    ("managing-kidney-stones", "Kidney health", "Managing kidney stones", "images/og/kidney-stones-infographic.jpg"),
]

CSS = r"""
.gl-visual.glfly{display:flex;flex-direction:column;justify-content:center;align-items:stretch}
.glfly-panel{position:relative;width:100%;max-width:560px;margin:0 auto;background:#0d2532e6;border:1px solid #77bdbb55;border-radius:17px;overflow:hidden;box-shadow:0 35px 70px #0005}
.glfly-top{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:15px 20px 6px;font-size:10px;letter-spacing:.14em;color:#a9c8d0}
.glfly-top b{color:#8edbd0;font-weight:700}
.glfly-stage{position:relative;height:400px;perspective:760px;perspective-origin:50% 46%;overflow:hidden;outline:none;touch-action:pan-y}
.glfly-stage:focus-visible{box-shadow:inset 0 0 0 3px #f0ca85}
.glfly-glow,.glfly-lane{position:absolute;pointer-events:none}
.glfly-glow{inset:0;background:radial-gradient(42% 40% at 50% 46%,rgba(26,160,160,.30),transparent 70%),radial-gradient(26% 22% at 80% 18%,rgba(240,202,133,.12),transparent 70%)}
.glfly-lane{left:50%;top:46%;width:2px;height:2px;border-radius:50%;box-shadow:0 0 60px 40px rgba(142,219,208,.10)}
.glfly-card{position:absolute;left:50%;top:48%;width:60%;margin:0;display:block;color:inherit;text-decoration:none!important;border-radius:11px;
 transform:translate3d(-50%,-50%,-2000px);opacity:0;will-change:transform,opacity;backface-visibility:hidden;outline:none}
.glfly-card img{display:block;width:100%;height:auto;aspect-ratio:480/252;object-fit:cover;border-radius:11px;background:#112634;box-shadow:0 18px 40px #000a,0 0 0 1px #a7d8d340}
.glfly-fog{position:absolute;inset:0;border-radius:11px;background:#0b1f2b;opacity:0;pointer-events:none}
.glfly-tag{position:absolute;left:10px;right:10px;bottom:10px;display:flex;flex-direction:column;gap:3px;padding:9px 12px;border-radius:9px;background:#0b1d29eb;border:1px solid #7fd6cf55;
 box-shadow:0 8px 18px #0008;opacity:0;transform:translateY(6px);transition:opacity .35s ease,transform .35s ease;pointer-events:none}
.glfly-tag small{font:700 9.5px/1.2 Inter,system-ui,sans-serif;letter-spacing:.13em;text-transform:uppercase;color:#8edbd0}
.glfly-tag strong{font:700 14.5px/1.25 Inter,system-ui,sans-serif;color:#fff;letter-spacing:-.01em}
.glfly-card.is-on .glfly-tag{opacity:1;transform:none}
.glfly-card.is-on img{box-shadow:0 22px 48px #000b,0 0 0 1px #f0ca8599}
.glfly-card:focus-visible img{box-shadow:0 0 0 3px #f0ca85,0 18px 40px #000a}
.glfly-foot{display:flex;align-items:center;gap:10px;padding:12px 16px 16px;border-top:1px solid #ffffff12}
.glfly-now{flex:1;min-width:0;margin:0;font-size:12px;line-height:1.45;color:#b7cbd3}
.glfly-now a{color:#8edbd0!important;font-weight:700;white-space:nowrap}
.glfly-btn{flex:none;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-width:44px;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid #a7d8d355;
 background:#ffffff0d;color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.glfly-btn:hover{background:#ffffff1f}
.glfly-btn svg{width:13px;height:13px;fill:currentColor}
.glfly-pause .glfly-i-play,.glfly.is-paused .glfly-pause .glfly-i-pause{display:none}
.glfly.is-paused .glfly-pause .glfly-i-play{display:inline}
.glfly.is-still .glfly-pause{display:none}
.glfly .gl-visual-note{text-align:center}
@media(max-width:760px){.glfly-stage{height:min(64vw,300px);perspective:620px}.glfly-card{width:64%}.glfly-tag{left:7px;right:7px;bottom:7px;padding:7px 9px}.glfly-tag strong{font-size:13px}
 .glfly-top{padding:13px 14px 4px}.glfly-foot{padding:10px 12px 12px;gap:8px}.glfly-btn{padding:0 10px}.glfly-hint{display:none}}
@media(max-width:400px){.glfly-tag strong{font-size:12px}.glfly-btn .glfly-lbl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
html[data-shade=epaper] .glfly-glow,html[data-shade=epaper] .glfly-lane{display:none}
@media print{.glfly-panel{box-shadow:none;background:#fff;border-color:#999}.glfly-glow,.glfly-lane,.glfly-btn{display:none!important}.glfly-top,.glfly-now{color:#111}
 .glfly-card img{box-shadow:none}.glfly-tag{background:#fff;border-color:#999}.glfly-tag strong,.glfly-tag small{color:#111}}
.glfly-3d{position:absolute;inset:0;width:100%!important;height:100%!important;display:none;z-index:1}
.glfly.is-3d .glfly-3d{display:block}
.glfly.is-3d .glfly-card{opacity:0!important;pointer-events:none!important}
.glfly.is-3d .glfly-stage:focus-within{box-shadow:inset 0 0 0 3px #f0ca85}
@media print{.glfly-3d{display:none!important}}
@media(forced-colors:active){.glfly-card img{box-shadow:none;outline:1px solid CanvasText}.glfly-tag{border-color:CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.glfly');if(!r)return;
var st=r.querySelector('.glfly-stage'),hero=r.closest('.gl-hero')||r,cards=[].slice.call(r.querySelectorAll('.glfly-card')),N=cards.length,
fogs=cards.map(function(c){return c.querySelector('.glfly-fog')}),pb=r.querySelector('.glfly-pause'),pl=pb.querySelector('.glfly-lbl'),
nowT=r.querySelector('.glfly-title'),nowA=r.querySelector('.glfly-go'),de=document.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)'),
GAP=430,DWELL=2.2,MOVE=1.5,P=0,from=0,to=0,seg=0,phase=0,last=0,f=0,cur=-1,hold=false,kf=false,vis=true,printing=false,paused=false;
function low(){return printing||rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)}
function on(){return !low()&&!paused&&!hold&&!kf&&vis&&!hero.classList.contains('rcm-fx-still')&&!document.hidden}
function ease(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}
function wrap(d){d=((d%N)+N)%N;return d>N-1.2?d-N:d}
function W(){return st.clientWidth||400}
function place(){var w=W(),sx=w*.15,sy=w*.06;
 cards.forEach(function(c,i){var d=wrap(i-P),side=i%2?1:-1,up=(i%3-1),x,y,z,o,fo,rot;
  if(d<0){var k=-d;x=side*k*w*.95;y=up*sy-k*30;z=k*GAP*.9;o=Math.max(0,1-k*2.2);fo=0;rot=side*k*18}
  else{x=side*(w*.40*Math.min(1,d)+w*.07*Math.max(0,d-1));y=up*w*.13*Math.min(1,d)-Math.max(0,d-1)*w*.03;z=-d*GAP;o=d<3?1:Math.max(0,1-(d-3)*1.2);fo=Math.min(.72,d*.26);rot=side*-6*Math.min(1,d)}
  c.style.transform='translate3d(calc(-50% + '+x.toFixed(1)+'px),calc(-50% + '+y.toFixed(1)+'px),'+z.toFixed(1)+'px) rotateY('+rot.toFixed(2)+'deg)';
  c.style.opacity=o.toFixed(3);c.style.zIndex=String(100-Math.round(d*10));fogs[i].style.opacity=fo.toFixed(3);
  c.style.pointerEvents=(o>.35&&d<2.6)?'auto':'none';});if(r._3d)r._3d(P);
 var n=((Math.round(P)%N)+N)%N,focus=Math.abs(P-Math.round(P))<.08;
 cards.forEach(function(c,i){c.classList.toggle('is-on',focus&&i===n)});
 if(n!==cur){cur=n;cards.forEach(function(c,i){c.tabIndex=i===n?0:-1});var c=cards[n];nowT.textContent=c.dataset.title;nowA.href=c.getAttribute('href');}}
function tick(t){f=0;if(!on()){last=0;return}var dt=last?Math.min(.05,(t-last)/1000):0;last=t;phase+=dt;
 if(seg===0){if(phase>=DWELL){seg=1;phase=0;from=P;to=Math.round(P)+1}}
 else{var k=Math.min(1,phase/MOVE);P=from+(to-from)*ease(k);if(k>=1){P=to%N;seg=0;phase=0}}
 place();f=requestAnimationFrame(tick)}
function sync(){r.classList.toggle('is-still',low());if(r._3d){low()?r._3dOff():r._3dOn()}else if(!low())load3d();cancelAnimationFrame(f);f=0;last=0;
 if(seg===1&&!on()){P=Math.round(P);P=((P%N)+N)%N;seg=0;phase=0}
 place();if(on())f=requestAnimationFrame(tick)}
var tried=0;function load3d(){if(tried||!r.dataset.fly3d)return;tried=1;try{var c=document.createElement('canvas');if(!(c.getContext('webgl2')||c.getContext('webgl')))return}catch(e){return}r._3dSync=sync;var s=document.createElement('script');s.src=r.dataset.fly3d;s.async=true;document.head.appendChild(s)}
var anim=0;function go(n){cancelAnimationFrame(anim);seg=0;phase=0;var target=n;
 if(low()){P=((target%N)+N)%N;place();return}
 var s=P,d=wrap(target-s);var t0=performance.now();
 (function step(t){var k=Math.min(1,(t-t0)/450);P=s+d*ease(k);place();if(k<1)anim=requestAnimationFrame(step);else{P=((Math.round(P)%N)+N)%N;place()}})(t0)}
function stepBy(k){var n=Math.round(P)+k,c=cards[((n%N)+N)%N];go(n);if(kf)c.focus({preventScroll:true})}
r.querySelector('.glfly-prev').addEventListener('click',function(){stepBy(-1)});
r.querySelector('.glfly-next').addEventListener('click',function(){stepBy(1)});
st.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();stepBy(1)}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();stepBy(-1)}});
st.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hold=true;sync()}});
st.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'){hold=false;sync()}});
st.addEventListener('focusin',function(e){kf=true;var i=cards.indexOf(e.target);if(i>-1&&i!==((Math.round(P)%N)+N)%N)go(i);sync()});
st.addEventListener('focusout',function(){setTimeout(function(){kf=st.contains(document.activeElement);sync()},0)});
pb.addEventListener('click',function(){paused=!paused;r.classList.toggle('is-paused',paused);pb.setAttribute('aria-pressed',String(paused));pl.textContent=paused?'Play':'Pause';sync()});
document.addEventListener('gl-topic',function(e){var k=e.detail;for(var i=0;i<N;i++){if(cards[i].dataset.glKey===k){go(i);break}}});
if('IntersectionObserver' in window)new IntersectionObserver(function(en){vis=en[0].isIntersecting;sync()},{threshold:.05}).observe(st);
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);
addEventListener('beforeprint',function(){printing=true;P=((Math.round(P)%N)+N)%N;sync()});addEventListener('afterprint',function(){printing=false;sync()});
addEventListener('resize',function(){if(!f)place()});
sync();})();</script>"""


def make_cards():
    from PIL import Image
    OUT.mkdir(parents=True, exist_ok=True)
    keep = set()
    for slug, _, _, src in GUIDES:
        im = Image.open(ROOT / src).convert("RGB")
        w, h = im.size
        tw = SIZE[0] / SIZE[1]
        if w / h > tw:
            nw = int(h * tw); box = ((w - nw) // 2, 0, (w - nw) // 2 + nw, h)
        else:
            nh = int(w / tw); box = (0, (h - nh) // 2, w, (h - nh) // 2 + nh)
        im = im.crop(box).resize(SIZE, Image.LANCZOS)
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=80, method=6); data = buf.getvalue()
        name = f"{slug}.{hashlib.sha1(data).hexdigest()[:8]}.webp"
        keep.add(name)
        (OUT / name).write_bytes(data)
        print(name, f"{len(data)/1e3:.0f} kB")
    for old in OUT.glob("*.webp"):
        if old.name not in keep:
            old.unlink()


SRC3D = ROOT / "assets" / "guides-fly3d.src.js"


def fly3d_attr():
    hashed = sorted((ROOT / "assets").glob("guides-fly3d.*.js"))
    hashed = [h for h in hashed if h.name != SRC3D.name]
    return f' data-fly3d="/assets/{hashed[0].name}"' if hashed else ""


def bundle():
    """Bundle the WebGL layer with three.js (THREE_DIR = a folder with node_modules/three and esbuild)."""
    import os, subprocess
    d = Path(os.environ.get("THREE_DIR", "/tmp/fly3d"))
    out = d / "fly3d.bundle.js"
    subprocess.run([str(d / "node_modules/.bin/esbuild"), str(SRC3D), "--bundle", "--minify", "--format=iife",
                    "--legal-comments=none", "--target=es2018", f"--outfile={out}"], check=True, cwd=d, env={**os.environ, "NODE_PATH": str(d / "node_modules")})
    data = out.read_bytes()
    name = f"guides-fly3d.{hashlib.sha1(data).hexdigest()[:10]}.js"
    for old in (ROOT / "assets").glob("guides-fly3d.*.js"):
        if old.name not in (name, SRC3D.name):
            old.unlink()
    (ROOT / "assets" / name).write_bytes(data)
    print(name, f"{len(data)/1e3:.0f} kB")


TOPIC_KEY = {"Kidney health": "nephrology", "Life on dialysis": "dialysis", "Food & nutrition": "nutrition", "Medicine safety": "medicines"}


def render():
    esc = html.escape
    cards = []
    for i, (slug, topic, title, _) in enumerate(GUIDES):
        img = next(OUT.glob(f"{slug}.*.webp"))
        src = "/" + img.relative_to(ROOT).as_posix()
        key = TOPIC_KEY.get(topic, "")
        load = ' fetchpriority="high"' if i == 0 else (' loading="lazy"' if i > 3 else '')
        cards.append(
            f'<a class="glfly-card" href="{slug}.html" data-title="{esc(title)}" data-gl-key="{key}" tabindex="{0 if i == 0 else -1}" '
            f'aria-label="{esc(title)} ({esc(topic)}), open this guide">'
            f'<img src="{src}" width="{SIZE[0]}" height="{SIZE[1]}" alt="" decoding="async"{load}>'
            f'<span class="glfly-fog" aria-hidden="true"></span>'
            f'<span class="glfly-tag" aria-hidden="true"><small>{esc(topic)}</small><strong>{esc(title)}</strong></span></a>')
    first = GUIDES[0]
    return ('<!-- GL-FLY-START -->'
            f'<div class="gl-visual glfly"{fly3d_attr()} role="region" aria-label="3D flythrough of {len(GUIDES)} guide previews" aria-roledescription="carousel">'
            '<div class="gl-orbit" aria-hidden="true"></div><div class="glfly-panel">'
            '<div class="glfly-top"><span><b>INSIDE THE LIBRARY</b> · FLY THROUGH</span><span class="glfly-hint">Tap a guide to open it</span></div>'
            '<div class="glfly-stage" tabindex="-1"><span class="glfly-glow" aria-hidden="true"></span><span class="glfly-lane" aria-hidden="true"></span>'
            + "".join(cards) +
            '</div><div class="glfly-foot">'
            '<button type="button" class="glfly-btn glfly-prev" aria-label="Previous guide"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M8.5 1.5 3 6l5.5 4.5z"/></svg></button>'
            f'<p class="glfly-now"><span class="glfly-title">{esc(first[2])}</span> <a class="glfly-go" href="{first[0]}.html">Read →</a></p>'
            '<button type="button" class="glfly-btn glfly-next" aria-label="Next guide"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 1.5 9 6l-5.5 4.5z"/></svg></button>'
            '<button type="button" class="glfly-btn glfly-pause" aria-pressed="false"><svg class="glfly-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="glfly-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="glfly-lbl">Pause</span></button>'
            '</div></div><p class="gl-visual-note">A starting point for a better conversation.</p></div>'
            + JS + '<!-- GL-FLY-END -->')


def apply():
    text = PAGE.read_text(encoding="utf-8")
    block = render()
    if "<!-- GL-FLY-START -->" in text:
        new = re.sub(r"<!-- GL-FLY-START -->.*?<!-- GL-FLY-END -->", lambda m: block, text, count=1, flags=re.S)
    else:
        m = re.search(r'<div class="gl-visual">.*?</article><p class="gl-visual-note">[^<]*</p></div>', text, re.S)
        if not m:
            sys.exit("gl-visual panel not found")
        new = text[:m.start()] + block + text[m.end():]
    style = f'<style id="glfly-css">{CSS.strip()}</style>'
    if '<style id="glfly-css">' in new:
        new = re.sub(r'<style id="glfly-css">.*?</style>', lambda m: style, new, count=1, flags=re.S)
    else:
        anchor = '<link rel="stylesheet" href="/assets/guides-landing.css">'
        if anchor not in new:
            sys.exit("guides-landing.css link not found")
        new = new.replace(anchor, anchor + "\n" + style, 1)
    if new != text:
        PAGE.write_text(new, encoding="utf-8")
        print("guides/index.html updated")
    else:
        print("guides/index.html already current")


if __name__ == "__main__":
    if "--cards" in sys.argv:
        make_cards()
    if "--bundle" in sys.argv:
        bundle()
    apply()
