"""Mask-transition panel for the Guides hero (Dec 7 2026, Dr. Rivero: "For the guides revise the right panel animation of
the hero to mask transition"). Replaces the 3D page flythrough.

Ten guide previews (each guide's own share or hero image, cropped by `python3 tools/guides/mask_reveal.py --cards` into
images/guides-mask/) fill one framed stage. Every few seconds the next guide is revealed on top of the current one
through an animated mask: an iris (circle with a gold ring), a diagonal wipe, staggered blinds or a diamond, in turn.
The incoming picture also settles from a slight zoom. Each slide is a plain link to its guide.

Motion: the mask is a clip-path animated with the Web Animations API (keyframes sampled from an eased function, so any
shape interpolates cleanly); the zoom and ring use transform only. No loop runs between transitions (a timer waits).
It holds while the pointer is over the stage or a slide has keyboard focus, and stops with the panel's Pause button,
the hero's "Pause hero effects" button (.rcm-fx-still, also set off screen), an off-screen stage and a hidden tab.
Reduced motion, Dim/E-paper, data-motion=off, data saver and print show a still slide; Previous/Next and the arrow
keys still step (instantly). Topic tiles in the hero send `gl-topic` and the panel jumps to a guide of that topic.

Run without arguments to write the panel into guides/index.html (between GL-MASK markers, idempotent; it also replaces
an older GL-FLY block) and the CSS into <style id="glmask-css"> right after the guides-landing.css link.
"""
import hashlib
import html
import io
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "index.html"
OUT = ROOT / "images" / "guides-mask"
SIZE = (720, 450)  # 16:10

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

TOPIC_KEY = {"Kidney health": "nephrology", "Life on dialysis": "dialysis", "Food & nutrition": "nutrition", "Medicine safety": "medicines"}

CSS = r"""
.gl-visual.glm{display:flex;flex-direction:column;justify-content:center;align-items:stretch}
.glm-panel{position:relative;width:100%;max-width:560px;margin:0 auto;background:#0d2532e6;border:1px solid #77bdbb55;border-radius:17px;overflow:hidden;box-shadow:0 35px 70px #0005}
.glm-top{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:15px 20px 12px;font-size:10px;letter-spacing:.14em;color:#a9c8d0}
.glm-top b{color:#8edbd0;font-weight:700}
.glm-stage{position:relative;margin:0 16px;aspect-ratio:16/10;border-radius:12px;overflow:hidden;background:#0b1f2b;isolation:isolate;outline:none;box-shadow:0 0 0 1px #a7d8d340}
.glm-stage:focus-within{box-shadow:0 0 0 3px #f0ca85}
.glm-slide{position:absolute;inset:0;display:block;color:inherit;text-decoration:none!important;visibility:hidden;z-index:0;outline:none}
.glm-slide.is-on{visibility:visible;z-index:1}
.glm-slide.is-in{visibility:visible;z-index:2}
.glm-slide img{display:block;width:100%;height:100%;object-fit:cover;will-change:transform}
.glm-slide::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,#071722cc 100%);pointer-events:none}
.glm-slide.is-out .glm-tag{opacity:0;transition:opacity .2s}
.glm-tag{position:absolute;left:14px;right:14px;bottom:13px;z-index:1;display:flex;flex-direction:column;gap:4px;text-shadow:0 1px 8px #000a}
.glm-tag small{font:700 10px/1.2 Inter,system-ui,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#8edbd0}
.glm-tag strong{font:800 19px/1.2 Inter,system-ui,sans-serif;color:#fff;letter-spacing:-.015em}
.glm-ring{position:absolute;z-index:3;left:0;top:0;border-radius:50%;border:2px solid #f0ca85;box-shadow:0 0 0 6px #f0ca8522,0 0 30px #f0ca8555;pointer-events:none;opacity:0;transform:scale(0)}
.glm-dots{display:flex;justify-content:center;gap:6px;padding:12px 0 0}
.glm-dots span{width:6px;height:6px;border-radius:50%;background:#ffffff33;transition:background .3s,transform .3s}
.glm-dots span.is-on{background:#f0ca85;transform:scale(1.35)}
.glm-foot{display:flex;align-items:center;gap:10px;padding:10px 16px 16px}
.glm-now{flex:1;min-width:0;margin:0;font-size:12px;line-height:1.45;color:#b7cbd3}
.glm-now a{color:#8edbd0!important;font-weight:700;white-space:nowrap}
.glm-btn{flex:none;display:inline-flex;align-items:center;justify-content:center;gap:6px;min-width:44px;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid #a7d8d355;
 background:#ffffff0d;color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.glm-btn:hover{background:#ffffff1f}
.glm-btn svg{width:13px;height:13px;fill:currentColor}
.glm-pause .glm-i-play,.glm.is-paused .glm-pause .glm-i-pause{display:none}
.glm.is-paused .glm-pause .glm-i-play{display:inline}
.glm.is-still .glm-pause{display:none}
.glm .gl-visual-note{text-align:center}
@media(max-width:760px){.glm-stage{margin:0 12px}.glm-tag strong{font-size:16px}.glm-top{padding:13px 14px 10px}.glm-foot{padding:8px 12px 12px;gap:8px}.glm-btn{padding:0 10px}.glm-hint{display:none}}
@media(max-width:400px){.glm-tag strong{font-size:14px}.glm-btn .glm-lbl{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
@media print{.glm-panel{box-shadow:none;background:#fff;border-color:#999}.glm-btn,.glm-ring,.glm-dots{display:none!important}.glm-top,.glm-now{color:#111}.glm-slide.is-in{visibility:hidden}}
@media(forced-colors:active){.glm-stage{outline:1px solid CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.glm');if(!r)return;
var st=r.querySelector('.glm-stage'),hero=r.closest('.gl-hero')||r,sl=[].slice.call(r.querySelectorAll('.glm-slide')),N=sl.length,
ring=r.querySelector('.glm-ring'),dots=[].slice.call(r.querySelectorAll('.glm-dots span')),pb=r.querySelector('.glm-pause'),pl=pb.querySelector('.glm-lbl'),
nowT=r.querySelector('.glm-title'),nowA=r.querySelector('.glm-go'),live=r.querySelector('.glm-live'),de=document.documentElement,rm=matchMedia('(prefers-reduced-motion: reduce)'),
DWELL=2800,DUR=1150,cur=0,kind=0,tm=0,run=null,hold=false,kf=false,vis=true,printing=false,paused=false;
function low(){return printing||rm.matches||de.dataset.shade==='dim'||de.dataset.shade==='epaper'||de.dataset.motion==='off'||!!(navigator.connection&&navigator.connection.saveData)||!st.animate}
function on(){return !low()&&!paused&&!hold&&!kf&&vis&&!hero.classList.contains('rcm-fx-still')&&!document.hidden}
function ease(t){return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2}
function P(a){return a.map(function(p){return p[0].toFixed(2)+'% '+p[1].toFixed(2)+'%'}).join(',')}
var cx=50,cy=50;
var MASKS=[
 function(t){return 'circle('+(t*76).toFixed(2)+'% at '+cx+'% '+cy+'%)'},
 function(t){var x=-45+t*190;return 'polygon('+P([[-45,0],[x,0],[x-45,100],[-45,100]])+')'},
 function(t){var n=7,w=100/n,a=[];for(var i=0;i<n;i++){var k=Math.max(0,Math.min(1,(t*1.6-i*.6/(n-1)))),h=ease(k)*(w/2+.6),c=w*i+w/2;a.push([c-h,100],[c-h,0],[c+h,0],[c+h,100])}return 'polygon('+P(a)+')'},
 function(t){var R=t*120;return 'polygon('+P([[cx,cy-R*1.6],[cx+R,cy],[cx,cy+R*1.6],[cx-R,cy]])+')'}];
function frames(fn,lin){var f=[];for(var i=0;i<=24;i++){var t=i/24;f.push({clipPath:fn(lin?t:ease(t))})}return f}
function settle(){if(run){var o=run;run=null;o.forEach(function(x){x.cancel()})}sl.forEach(function(s,i){s.classList.toggle('is-on',i===cur);s.classList.remove('is-in','is-out')})}
function show(n,anim){n=((n%N)+N)%N;settle();if(n===cur)return;var a=sl[cur],b=sl[n];
 dots.forEach(function(d,i){d.classList.toggle('is-on',i===n)});
 nowT.textContent=b.dataset.title;nowA.href=b.getAttribute('href');live.textContent=b.dataset.title;
 sl.forEach(function(s,i){s.tabIndex=i===n?0:-1});
 if(!anim){cur=n;settle();return}
 var k=kind%MASKS.length;kind++;cx=25+Math.round(Math.random()*50);cy=30+Math.round(Math.random()*40);
 var d=anim==='fast'?650:DUR,lin=k===2;a.classList.add('is-out');b.classList.add('is-in');var img=b.querySelector('img');
 run=[b.animate(frames(MASKS[k],lin),{duration:d,easing:lin?'cubic-bezier(.4,0,.2,1)':'linear',fill:'both'}),
  img.animate([{transform:'scale(1.12)'},{transform:'scale(1)'}],{duration:d*1.6,easing:'cubic-bezier(.2,.7,.2,1)'}),
  b.querySelector('.glm-tag').animate([{opacity:0,transform:'translateY(8px)'},{opacity:1,transform:'none'}],{duration:400,delay:d*.6,easing:'ease-out',fill:'backwards'})];
 if(k===0){var w=st.clientWidth,h=st.clientHeight,R=.76*Math.sqrt((w*w+h*h)/2);ring.style.width=ring.style.height=2*R+'px';
  ring.style.left=(cx/100*w-R)+'px';ring.style.top=(cy/100*h-R)+'px';
  var rf=[];for(var i=0;i<=24;i++){var t=ease(i/24);rf.push({transform:'scale('+t.toFixed(4)+')',opacity:i===24?0:(i<2?0:1)})}
  run.push(ring.animate(rf,{duration:d,easing:'linear',fill:'both'}))}
 cur=n;var me=run;run[0].onfinish=function(){if(run!==me)return;settle();schedule()}}
function schedule(){clearTimeout(tm);tm=0;if(on()&&!run)tm=setTimeout(function(){tm=0;if(on())show(cur+1,true)},DWELL)}
function sync(){r.classList.toggle('is-still',low());if(low()&&run)settle();schedule()}
function stepBy(k){show(cur+k,low()?false:'fast');if(kf)sl[cur].focus({preventScroll:true});schedule()}
r.querySelector('.glm-prev').addEventListener('click',function(){stepBy(-1)});
r.querySelector('.glm-next').addEventListener('click',function(){stepBy(1)});
st.addEventListener('keydown',function(e){if(e.key==='ArrowRight'||e.key==='ArrowDown'){e.preventDefault();stepBy(1)}else if(e.key==='ArrowLeft'||e.key==='ArrowUp'){e.preventDefault();stepBy(-1)}});
st.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse'){hold=true;sync()}});
st.addEventListener('pointerleave',function(e){if(e.pointerType==='mouse'){hold=false;sync()}});
st.addEventListener('focusin',function(){kf=true;sync()});
st.addEventListener('focusout',function(){setTimeout(function(){kf=st.contains(document.activeElement);sync()},0)});
pb.addEventListener('click',function(){paused=!paused;r.classList.toggle('is-paused',paused);pb.setAttribute('aria-pressed',String(paused));pl.textContent=paused?'Play':'Pause';sync()});
document.addEventListener('gl-topic',function(e){for(var i=0;i<N;i++){if(sl[i].dataset.glKey===e.detail){if(i!==cur)show(i,low()?false:'fast');schedule();break}}});
if('IntersectionObserver' in window)new IntersectionObserver(function(en){vis=en[0].isIntersecting;sync()},{threshold:.05}).observe(st);
new MutationObserver(sync).observe(hero,{attributes:true,attributeFilter:['class']});
new MutationObserver(sync).observe(de,{attributes:true,attributeFilter:['data-shade','data-motion']});
if(rm.addEventListener)rm.addEventListener('change',sync);document.addEventListener('visibilitychange',sync);
addEventListener('beforeprint',function(){printing=true;sync()});addEventListener('afterprint',function(){printing=false;sync()});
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
        buf = io.BytesIO(); im.save(buf, "WEBP", quality=74, method=6); data = buf.getvalue()
        name = f"{slug}.{hashlib.sha1(data).hexdigest()[:8]}.webp"
        keep.add(name)
        (OUT / name).write_bytes(data)
        print(name, f"{len(data)/1e3:.0f} kB")
    for old in OUT.glob("*.webp"):
        if old.name not in keep:
            old.unlink()


def render():
    esc = html.escape
    slides, dots = [], []
    for i, (slug, topic, title, _) in enumerate(GUIDES):
        img = next(OUT.glob(f"{slug}.*.webp"))
        src = "/" + img.relative_to(ROOT).as_posix()
        load = ' fetchpriority="high"' if i == 0 else ''
        slides.append(
            f'<a class="glm-slide{" is-on" if i == 0 else ""}" href="{slug}.html" data-title="{esc(title)}" data-gl-key="{TOPIC_KEY.get(topic, "")}" '
            f'tabindex="{0 if i == 0 else -1}" aria-label="{esc(title)} ({esc(topic)}), open this guide">'
            f'<img src="{src}" width="{SIZE[0]}" height="{SIZE[1]}" alt="" decoding="async"{load}>'
            f'<span class="glm-tag" aria-hidden="true"><small>{esc(topic)}</small><strong>{esc(title)}</strong></span></a>')
        dots.append(f'<span{" class=\"is-on\"" if i == 0 else ""}></span>')
    first = GUIDES[0]
    return ('<!-- GL-MASK-START -->'
            f'<div class="gl-visual glm" role="region" aria-label="Guide previews, {len(GUIDES)} guides" aria-roledescription="carousel">'
            '<div class="gl-orbit" aria-hidden="true"></div><div class="glm-panel">'
            '<div class="glm-top"><span><b>INSIDE THE LIBRARY</b> · NEXT READ</span><span class="glm-hint">Tap a guide to open it</span></div>'
            '<div class="glm-stage">' + "".join(slides) + '<span class="glm-ring" aria-hidden="true"></span></div>'
            '<div class="glm-dots" aria-hidden="true">' + "".join(dots) + '</div>'
            '<div class="glm-foot">'
            '<button type="button" class="glm-btn glm-prev" aria-label="Previous guide"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M8.5 1.5 3 6l5.5 4.5z"/></svg></button>'
            f'<p class="glm-now"><span class="glm-title">{esc(first[2])}</span> <a class="glm-go" href="{first[0]}.html">Read →</a></p>'
            '<button type="button" class="glm-btn glm-next" aria-label="Next guide"><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M3.5 1.5 9 6l-5.5 4.5z"/></svg></button>'
            '<button type="button" class="glm-btn glm-pause" aria-pressed="false"><svg class="glm-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="glm-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="glm-lbl">Pause</span></button>'
            '</div><span class="glm-live" aria-live="polite" style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)"></span></div>'
            '<p class="gl-visual-note">A starting point for a better conversation.</p></div>'
            + JS + '<!-- GL-MASK-END -->')


def apply():
    text = PAGE.read_text(encoding="utf-8")
    block = render()
    new = text
    if "<!-- GL-MASK-START -->" in new:
        new = re.sub(r"<!-- GL-MASK-START -->.*?<!-- GL-MASK-END -->", lambda m: block, new, count=1, flags=re.S)
    elif "<!-- GL-FLY-START -->" in new:
        new = re.sub(r"<!-- GL-FLY-START -->.*?<!-- GL-FLY-END -->", lambda m: block, new, count=1, flags=re.S)
    else:
        sys.exit("hero panel markers not found")
    new = re.sub(r'\n?<style id="glfly-css">.*?</style>', "", new, count=1, flags=re.S)
    style = f'<style id="glmask-css">{CSS.strip()}</style>'
    if '<style id="glmask-css">' in new:
        new = re.sub(r'<style id="glmask-css">.*?</style>', lambda m: style, new, count=1, flags=re.S)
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
    apply()
