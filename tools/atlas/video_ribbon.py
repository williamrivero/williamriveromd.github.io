"""Video ribbon for the Video Lessons hero (Dec 7 2026, Dr. Rivero: "in the right panel of the hero, can you change
that to a video ribbon effect?").

Replaces the hero's right panel (the rotating "Inside the Atlas" preview) on guides/nephrology-atlas-videos.html with
two film-strip rows of video posters that drift slowly in opposite directions and loop. Each poster is a plain
#<case id> link, so atlas-landing.js opens that lesson in the page's own player (the stage beside the teaching
points). Motion: CSS transform only (performance rules); pauses on hover, keyboard focus and with the Pause button;
still and swipeable for reduced motion, Dim/E-paper low-motion and print. The second copy of each row (needed for a
seamless loop) is aria-hidden and out of the tab order.

Called by section_composition.apply(page, "va"); the CSS goes in the head as <style id="va-ribbon-css">.
"""
import html

ITEM_W = 168  # px, desktop poster width (incl. title); gap 12 px
SPEED = 34    # px per second

CSS = r"""
.va-ribbon{display:flex;flex-direction:column}
.va-ribbon .at-visual-top{padding:17px 22px 12px}
.vr-rows{display:grid;gap:14px;padding:4px 0 6px}
.vr-row{position:relative;overflow:hidden;padding:12px 0;
 -webkit-mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent);mask-image:linear-gradient(90deg,transparent,#000 7%,#000 93%,transparent)}
.vr-row::before,.vr-row::after{content:"";position:absolute;left:0;right:0;height:7px;opacity:.5;
 background:repeating-linear-gradient(90deg,transparent 0 9px,#a7d8d3 9px 17px,transparent 17px 26px);-webkit-mask:linear-gradient(#000,#000);border-radius:2px}
.vr-row::before{top:1px}.vr-row::after{bottom:1px}
.vr-track{display:flex;gap:12px;width:max-content;animation:vr-l var(--vr-dur,90s) linear infinite;will-change:transform}
.vr-rev .vr-track{animation-name:vr-r}
@keyframes vr-l{from{transform:translate3d(0,0,0)}to{transform:translate3d(calc(-50% - 6px),0,0)}}
@keyframes vr-r{from{transform:translate3d(calc(-50% - 6px),0,0)}to{transform:translate3d(0,0,0)}}
.va-ribbon:hover .vr-track,.va-ribbon:focus-within .vr-track,.va-ribbon.is-paused .vr-track,.rcm-fx-still .vr-track{animation-play-state:paused}
/* .rcm-fx-still: the hero's own "Pause hero effects" button, or the hero is off screen (rcm-hero-effects.js) */
.vr-item{flex:none;width:168px;color:#e8f3f4;text-decoration:none;border-radius:10px}
.vr-item:hover{text-decoration:none!important}
.vr-thumb{position:relative;display:block;aspect-ratio:16/9;border-radius:9px;overflow:hidden;background:#0b1a26;border:1px solid #a7d8d32e;
 transition:transform .25s ease,border-color .25s ease,box-shadow .25s ease}
.vr-thumb img{display:block;width:100%;height:100%;object-fit:cover}
.vr-item:hover .vr-thumb,.vr-item:focus-visible .vr-thumb{transform:translateY(-3px) scale(1.04);border-color:#f0ca85;box-shadow:0 10px 24px #0006}
.vr-play{position:absolute;left:50%;top:50%;width:34px;height:34px;margin:-17px 0 0 -17px;border-radius:50%;background:#0b1829b8;border:1.5px solid #ffffffc0;
 opacity:.85;transition:opacity .2s ease,background-color .2s ease}
.vr-play::after{content:"";position:absolute;left:13px;top:9.5px;border-style:solid;border-width:7.5px 0 7.5px 11px;border-color:transparent transparent transparent #fff}
.vr-item:hover .vr-play,.vr-item:focus-visible .vr-play{opacity:1;background:#c9a227e0}
.vr-len{position:absolute;right:5px;bottom:5px;padding:2px 6px;border-radius:5px;background:#000000b3;font:700 10.5px/1.3 Inter,system-ui,sans-serif;color:#fff;letter-spacing:.02em}
.vr-title{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;margin-top:7px;font:600 12.5px/1.35 Manrope,Inter,system-ui,sans-serif;color:#dbe9ec;min-height:2.7em}
.vr-foot{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:6px 22px 18px}
.vr-foot .at-visual-note{padding:0;margin:0}
.vr-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:6px 12px;border-radius:999px;border:1px solid #a7d8d366;background:#ffffff10;
 color:#e8f3f4;font:700 12px/1 Inter,system-ui,sans-serif;cursor:pointer}
.vr-pause:hover{background:#ffffff22}
.vr-pause svg{width:12px;height:12px;fill:currentColor}
.vr-pause .vr-i-play,.va-ribbon.is-paused .vr-pause .vr-i-pause{display:none}
.va-ribbon.is-paused .vr-pause .vr-i-play{display:inline}
@media(max-width:760px){.vr-item{width:140px}.vr-title{font-size:12px}.vr-rows{gap:10px}.vr-foot{padding:4px 16px 16px}.va-ribbon .at-visual-top{padding:14px 16px 10px}}
/* still for reduced motion, Dim/E-paper low motion and print: one swipeable row of posters each, no duplicates */
@media(prefers-reduced-motion:reduce){.vr-track{animation:none;width:auto}.vr-row{overflow-x:auto;scroll-snap-type:x proximity;scrollbar-width:thin}.vr-item{scroll-snap-align:start}.vr-dup,.vr-pause{display:none}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .vr-track{animation:none;width:auto}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .vr-row{overflow-x:auto;scroll-snap-type:x proximity}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) :is(.vr-dup,.vr-pause){display:none}
@media print{.vr-track{animation:none;width:auto;flex-wrap:wrap}.vr-dup,.vr-pause,.vr-row::before,.vr-row::after{display:none}.vr-row{-webkit-mask-image:none;mask-image:none}.vr-title{color:#111}}
@media(forced-colors:active){.vr-row{-webkit-mask-image:none;mask-image:none}.vr-thumb{border-color:CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.va-ribbon');if(!r)return;var b=r.querySelector('.vr-pause'),l=b.querySelector('.vr-lbl');
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';});})();</script>"""


def _item(c, eager, dup):
    clip = c["clips"][0]
    attrs = ' aria-hidden="true" tabindex="-1"' if dup else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    t = html.escape(c["title"])
    return (f'<a class="vr-item{" vr-dup" if dup else ""}" href="#{html.escape(c["id"])}"{attrs}>'
            f'<span class="vr-thumb"><img src="{html.escape(clip["thumbS"])}" width="330" height="186" alt="" decoding="async" {load}>'
            f'<span class="vr-play" aria-hidden="true"></span><span class="vr-len"><span class="at-sr">Length </span>{html.escape(c["len"])}</span></span>'
            f'<span class="vr-title">{t}</span></a>')


def _row(cases, rev):
    first = "".join(_item(c, i < 4 and not rev, False) for i, c in enumerate(cases))
    dup = "".join(_item(c, False, True) for c in cases)
    dur = round(len(cases) * (ITEM_W + 12) / SPEED)
    return f'<div class="vr-row{" vr-rev" if rev else ""}" style="--vr-dur:{dur}s"><div class="vr-track">{first}{dup}</div></div>'


def render(cases):
    """cases: the va-data cases (only those with a video)."""
    cases = [c for c in cases if c.get("clips")]
    n = len(cases)
    rows = _row(cases[0::2], False) + _row(cases[1::2], True)
    return (f'<div class="at-visual va-ribbon" role="region" aria-label="All {n} video lessons">'
            f'<div class="at-visual-top"><span>INSIDE THE LESSONS</span><span>{n} videos</span></div>'
            f'<div class="vr-rows">{rows}</div>'
            '<div class="vr-foot"><p class="at-visual-note">Tap a video to watch it here, beside its teaching points.</p>'
            '<button type="button" class="vr-pause" aria-pressed="false"><svg class="vr-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
            '<svg class="vr-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="vr-lbl">Pause</span></button></div>'
            f'</div>{JS}')
