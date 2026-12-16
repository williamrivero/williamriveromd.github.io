"""Imploded view for the Drug Reference hero (Dec 7 2026, Dr. Rivero: "right panel hero animation let's use the opposite of
exploded view, imploded view of a medical prescription, as if the prescription is being put together").

Replaces the hero's right panel (the rotating "Task preview" cards) on drugs/index.html with a sample prescription pad.
Its ten parts (prescriber header, patient line, Rx symbol, drug and strength, sig, quantity, refills, kidney-dose note,
signature, "kidney dose checked" stamp) start scattered around the panel, fly in one after another and lock into a
complete prescription, hold, then scatter and assemble again on a loop.

Example: metformin 500 mg in a patient with eGFR 38 (CKD G3b). Kidney note follows the US label and KDIGO 2022 diabetes
in CKD guideline: max 1,000 mg/day at eGFR 30-44; do not use below 30. Prescriber and patient are fictional; license
numbers are zeros and the pad is marked SPECIMEN so it cannot pass as a real prescription.

Motion: CSS transform/opacity only (plus the signature's stroke). The panel's Pause button, the hero's "Pause hero
effects" button and hero-off-screen (.rcm-fx-still from rcm-hero-effects.js), reduced motion, Dim/E-paper/motion-off and
data saver all show the assembled prescription, still. Coming back on screen replays the assembly.

Used by tools/drugdb/landing.py (render() inside .dl-visual, CSS into the head). To patch the built page in place
without a full rebuild:  python3 -m tools.drugdb.rx_implode
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "drugs" / "index.html"

# (key, scatter x px, scatter y px, rotation deg); order = assembly order
PARTS = [
    ("head", -30, -120, -9), ("pt", -170, -40, 8), ("sym", -150, 60, -34), ("drug", 170, -80, 9),
    ("sig", 180, 10, -7), ("qty", -160, 110, 12), ("ref", 160, 120, -12), ("renal", -50, 150, 7),
    ("sign", 140, 150, -14), ("stamp", -130, 160, 28),
]
STEP = 0.2  # s between parts
DUR = 11    # s per loop

CSS = r"""
.rx-implode{display:flex;flex-direction:column;--rx-k:1}
.rx-implode .dl-visual-top{padding:18px 22px}
.rx-state{position:relative;display:inline-grid;font:400 .65rem/1.6 "SFMono-Regular",Consolas,monospace;letter-spacing:.12em;color:#9db4c5;text-transform:uppercase}
.rx-state>span{grid-area:1/1;text-align:right}
.rx-state .rx-s2{opacity:0;color:#9edbd5}
.rx-stage{position:relative;padding:18px 22px 6px}
.rx-paper{position:relative;z-index:0;background:#fbf8f1;color:#1c2838;border-radius:6px;padding:18px 20px 16px;box-shadow:0 18px 40px #0006,inset 0 0 0 1px #00000010;
 font-family:Manrope,Inter,system-ui,sans-serif}
.rx-paper::after{content:"SPECIMEN · NOT FOR DISPENSING";position:absolute;right:12px;top:50%;transform:translateY(-50%) rotate(-90deg);transform-origin:right center;
 font:700 8px/1 Inter,system-ui,sans-serif;letter-spacing:.2em;color:#b4462f66;white-space:nowrap;pointer-events:none}
.rx-part::before{content:"";position:absolute;inset:-5px -7px;z-index:-1;border-radius:4px;background:#fbf8f1;box-shadow:0 8px 20px #0007;opacity:0;
 animation:rx-slip var(--rx-dur,11s) linear infinite both;animation-delay:var(--d);pointer-events:none}
@keyframes rx-slip{0%,12%{opacity:1}19%,73%{opacity:0}78%,100%{opacity:1}}
.rx-in{display:block}
.rx-part{display:block;position:relative;z-index:1;transform:translate3d(calc(var(--x)*var(--rx-k)),calc(var(--y)*var(--rx-k)),0) rotate(var(--r)) scale(.94);opacity:0;
 animation:rx-in var(--rx-dur,11s) linear infinite both;animation-delay:var(--d);will-change:transform,opacity}
@keyframes rx-in{
 0%{transform:translate3d(calc(var(--x)*var(--rx-k)*1.25),calc(var(--y)*var(--rx-k)*1.25),0) rotate(var(--r)) scale(.9);opacity:0;animation-timing-function:ease-out}
 4%,8%{transform:translate3d(calc(var(--x)*var(--rx-k)),calc(var(--y)*var(--rx-k)),0) rotate(var(--r)) scale(.94);opacity:.92;animation-timing-function:cubic-bezier(.17,1.18,.36,1)}
 20%,72%{transform:none;opacity:1;animation-timing-function:cubic-bezier(.3,0,.2,1)}
 81%{transform:translate3d(calc(var(--x)*var(--rx-k)),calc(var(--y)*var(--rx-k)),0) rotate(var(--r)) scale(.94);opacity:.92;animation-timing-function:ease-in}
 88%,100%{transform:translate3d(calc(var(--x)*var(--rx-k)*1.25),calc(var(--y)*var(--rx-k)*1.25),0) rotate(var(--r)) scale(.9);opacity:0}}
.rx-head>.rx-in{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;padding-bottom:9px;border-bottom:3px double #1c283855}
.rx-head b{display:block;font:800 1.02rem/1.15 Manrope,Inter,system-ui,sans-serif;letter-spacing:-.02em;color:#13304a}
.rx-head small,.rx-head .rx-in>span{display:block;font-size:.66rem;line-height:1.45;color:#4b5a6b}
.rx-head .rx-in>span{text-align:right}
.rx-pt{margin:10px 0 4px}.rx-pt>.rx-in{display:grid;grid-template-columns:1fr auto;gap:2px 14px;font-size:.72rem;line-height:1.5;color:#2d3b4c}
.rx-pt i{font-style:normal;color:#6a7787}
.rx-pt em{font-style:normal;font-weight:700;color:#0f6f68}
.rx-body{display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 14px;align-items:start;margin-top:8px}
.rx-sym{grid-row:1/span 4;font:500 3.1rem/1 Georgia,"Times New Roman",serif;color:#13304a;margin-top:-4px}
.rx-drug{font:800 1rem/1.3 Manrope,Inter,system-ui,sans-serif;color:#13304a;letter-spacing:-.01em}
.rx-drug small{display:block;font-weight:600;font-size:.7rem;color:#5b6879;letter-spacing:0}
.rx-sig,.rx-qty,.rx-ref{font-size:.76rem;line-height:1.45;color:#2a3849}
.rx-sig b,.rx-qty b,.rx-ref b{font-weight:800;color:#13304a}
.rx-row{display:flex;gap:18px;flex-wrap:wrap}
.rx-renal{margin:12px 0 0}.rx-renal>.rx-in{display:block;padding:8px 10px;border-left:3px solid #0f8f86;background:#e3f3f0;border-radius:0 6px 6px 0;font-size:.7rem;line-height:1.45;color:#174a46}
.rx-renal b{display:block;font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;color:#0f6f68}
.rx-foot{display:flex;justify-content:space-between;align-items:flex-end;gap:12px;margin-top:10px;min-height:66px}
.rx-stamp{align-self:center}.rx-stamp>.rx-in{display:block;border:2px solid #b4462f;color:#b4462f;border-radius:6px;padding:4px 8px;font:800 .62rem/1.25 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;text-align:center}
.rx-implode .rx-stamp{rotate:-8deg}
.rx-sign{text-align:center;min-width:46%}
.rx-sign svg{display:block;width:100%;max-width:170px;height:34px;margin:0 auto -4px;overflow:visible}
.rx-sign path{fill:none;stroke:#1d3d8f;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:420;stroke-dashoffset:0;
 animation:rx-ink var(--rx-dur,11s) linear infinite both;animation-delay:var(--d)}
@keyframes rx-ink{0%,18%{stroke-dashoffset:420}31%,100%{stroke-dashoffset:0}}
.rx-sign .rx-in>span{display:block;border-top:1px solid #1c283880;padding-top:3px;font-size:.66rem;line-height:1.4;color:#2a3849}
.rx-sign small{display:block;font-size:.58rem;color:#5b6879}
.rx-s1{animation:rx-s1 var(--rx-dur,11s) linear infinite}.rx-s2{animation:rx-s2 var(--rx-dur,11s) linear infinite}
@keyframes rx-s1{0%,36%{opacity:1}40%,72%{opacity:0}76%,100%{opacity:1}}
@keyframes rx-s2{0%,36%{opacity:0}40%,72%{opacity:1}76%,100%{opacity:0}}
.rx-cap{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 22px 18px}
.rx-cap p{margin:0;font-size:.75rem;line-height:1.5;color:#b1bfd1}
#rcm-drugs-landing .rx-cap a{color:#edcb79;font-weight:700;white-space:nowrap}
#rcm-drugs-landing .rx-pause{flex:none;display:inline-flex;align-items:center;gap:6px;min-height:44px;min-width:44px;padding:6px 14px;border-radius:999px;font:700 .75rem/1 Inter,system-ui,sans-serif}
.rx-pause svg{width:12px;height:12px;fill:currentColor}
.rx-pause .rx-i-play,.rx-implode.is-paused .rx-pause .rx-i-pause{display:none}
.rx-implode.is-paused .rx-pause .rx-i-play{display:inline}
/* still = the assembled prescription: panel Pause, hero "Pause hero effects" / off screen (.rcm-fx-still), data saver */
.rx-implode:is(.is-paused,.is-still) :is(.rx-part,.rx-state>span,.rx-sign path),.rcm-fx-still .rx-implode :is(.rx-part,.rx-state>span,.rx-sign path){animation:none}
.rx-implode:is(.is-paused,.is-still) .rx-part::before,.rcm-fx-still .rx-implode .rx-part::before{animation:none;opacity:0}
.rx-implode:is(.is-paused,.is-still) .rx-part,.rcm-fx-still .rx-implode .rx-part{transform:none;opacity:1}
.rx-implode:is(.is-paused,.is-still) .rx-s1,.rcm-fx-still .rx-implode .rx-s1{opacity:0}
.rx-implode:is(.is-paused,.is-still) .rx-s2,.rcm-fx-still .rx-implode .rx-s2{opacity:1}
.rx-implode.is-still .rx-pause{display:none}
@media(max-width:900px){.rx-implode{--rx-k:.7}.rx-stage{padding:16px 16px 4px}.rx-cap{padding:10px 16px 16px}}
@media(max-width:680px){.rx-implode{--rx-k:.5}.rx-paper{padding:14px 14px 12px}.rx-head b{font-size:.92rem}.rx-sym{font-size:2.5rem}.rx-drug{font-size:.9rem}
 .rx-paper{padding-bottom:24px}.rx-paper::after{top:auto;bottom:9px;right:50%;transform:translateX(50%);transform-origin:center}.rx-cap{flex-wrap:wrap}.rx-implode .dl-visual-top img{width:140px}}
@media(max-width:380px){.rx-head .rx-in>span{display:none}.rx-pt>.rx-in{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){.rx-implode :is(.rx-part,.rx-state>span,.rx-sign path){animation:none!important}.rx-implode .rx-part::before{display:none}.rx-implode .rx-part{transform:none;opacity:1}
 .rx-implode .rx-s1{opacity:0}.rx-implode .rx-s2{opacity:1}.rx-pause{display:none!important}}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-implode :is(.rx-part,.rx-state>span,.rx-sign path){animation:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-implode .rx-part{transform:none;opacity:1}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-implode .rx-part::before{display:none}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-implode .rx-s1{opacity:0}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-implode .rx-s2{opacity:1}
html:is([data-shade=epaper],[data-shade=dim],[data-motion=off]) .rx-pause{display:none!important}
html[data-shade=epaper] .rx-paper{background-image:none!important;border:1px solid #555}html[data-shade=epaper] .rx-sign path{stroke:#111}
@media print{.rx-part::before{display:none}.rx-implode :is(.rx-part,.rx-state>span,.rx-sign path){animation:none!important}.rx-implode .rx-part{transform:none!important;opacity:1!important}.rx-pause{display:none}}
@media(forced-colors:active){.rx-paper{border:1px solid CanvasText}.rx-sign path{stroke:CanvasText}}
"""

JS = r"""<script>(function(){var r=document.querySelector('.rx-implode');if(!r)return;var b=r.querySelector('.rx-pause'),l=b.querySelector('.rx-lbl');
if(navigator.connection&&navigator.connection.saveData)r.classList.add('is-still');
b.addEventListener('click',function(){var p=!r.classList.contains('is-paused');r.classList.toggle('is-paused',p);b.setAttribute('aria-pressed',String(p));l.textContent=p?'Play':'Pause';
b.setAttribute('aria-label',p?'Play the prescription animation':'Pause the prescription animation');});})();</script>"""

SIGN = "M4 26c6-14 12-22 15-20 3 3-6 18-3 19 4 1 9-17 13-16 3 1-2 13 1 14 3 0 6-9 9-9 2 0 0 7 3 7 4 0 7-12 11-12 3 0 1 9 4 9 5 0 9-8 14-8 3 0 2 6 5 6 6 0 14-10 22-10M62 30c18-3 50-6 92-5"


def _part(key, inner, tag="div", cls=""):
    i = [p[0] for p in PARTS].index(key)
    _, x, y, rot = PARTS[i]
    return (f'<{tag} class="rx-part rx-{key}{(" " + cls) if cls else ""}" '
            f'style="--x:{x}px;--y:{y}px;--r:{rot}deg;--d:{i * STEP:.1f}s"><span class="rx-in">{inner}</span></{tag}>')


def render():
    paper = (
        _part("head", '<div><b>Maria L. Santos, MD</b><small>Internal Medicine · Nephrology</small></div>'
                      '<span>Sample Kidney Clinic<br>Room 000 · Tel. 000-0000</span>')
        + _part("pt", '<span><i>Patient:</i> Jose R. Reyes</span><span><i>Age/Sex:</i> 68 / M</span>'
                      '<span><i>Kidney function:</i> <em>eGFR 38</em> mL/min/1.73 m² (G3b)</span><span><i>Date:</i> ____</span>')
        + '<div class="rx-body">'
        + _part("sym", "℞", "span")
        + _part("drug", 'Metformin 500 mg tablet<small>Generic name · immediate release</small>')
        + _part("sig", '<b>Sig:</b> 1 tablet by mouth twice daily with meals')
        + '<div class="rx-row">'
        + _part("qty", '<b>Disp:</b> #60 (sixty)', "span")
        + _part("ref", '<b>Refills:</b> 2', "span")
        + '</div></div>'
        + _part("renal", '<b>Kidney dose check</b>eGFR 30–44: max 1,000 mg/day. Do not use if eGFR &lt; 30. Recheck eGFR every 3–6 months.')
        + '<div class="rx-foot">'
        + _part("stamp", '✓ Kidney dose<br>checked')
        + _part("sign", f'<svg viewBox="0 0 160 34" aria-hidden="true"><path d="{SIGN}"/></svg>'
                        '<span>Maria L. Santos, MD</span><small>PRC Lic. 0000000 · PTR 0000000</small>')
        + '</div>'
    )
    label = ("Sample prescription assembling from its parts: prescriber header, patient line with eGFR 38, Rx symbol, "
             "metformin 500 mg tablet, sig one tablet by mouth twice daily with meals, dispense 60, 2 refills, "
             "kidney dose check (eGFR 30 to 44: max 1,000 mg per day; do not use below 30), signature, "
             "and a kidney-dose-checked stamp. Fictional prescriber and patient; specimen only.")
    return (
        '<!--RX-IMPLODE--><div class="dl-visual rx-implode" role="region" aria-label="Imploded view of a sample prescription">'
        '<div class="dl-visual-top"><img src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" alt="Renal Care Matters" width="190" height="50">'
        '<span class="rx-state" aria-hidden="true"><span class="rx-s1">Imploded view · assembling</span><span class="rx-s2">Prescription complete</span></span></div>'
        f'<div class="rx-stage"><div class="rx-paper" role="img" aria-label="{label}" style="--rx-dur:{DUR}s">{paper}</div></div>'
        '<div class="rx-cap"><p>Every part of a safe prescription, put together. <a href="/drugs/?view=kidney#dd-browse">Kidney dosing →</a></p>'
        '<button type="button" class="rx-pause" aria-pressed="false" aria-label="Pause the prescription animation">'
        '<svg class="rx-i-pause" viewBox="0 0 12 12" aria-hidden="true"><rect x="2" y="1.5" width="3" height="9" rx="1"/><rect x="7" y="1.5" width="3" height="9" rx="1"/></svg>'
        '<svg class="rx-i-play" viewBox="0 0 12 12" aria-hidden="true"><path d="M3 1.5v9l7.5-4.5z"/></svg><span class="rx-lbl">Pause</span></button></div>'
        f'</div>{JS}<!--/RX-IMPLODE-->'
    )


def style_tag():
    return f'<style id="rx-implode-css">{CSS}</style>'


def patch(page):
    """Swap the right panel and head CSS in an already-built drugs/index.html (idempotent)."""
    new = render()
    if "<!--RX-IMPLODE-->" in page:
        page = re.sub(r"<!--RX-IMPLODE-->.*?<!--/RX-IMPLODE-->", lambda m: new, page, count=1, flags=re.S)
    else:
        page, n = re.subn(r'<div class="dl-visual">.*?<div class="dl-visual-bottom">.*?</div></div>', lambda m: new, page, count=1, flags=re.S)
        if n != 1:
            raise SystemExit("dl-visual panel not found")
    page = re.sub(r'<style id="rx-implode-css">.*?</style>\n?', "", page, flags=re.S)
    return page.replace("</head>", style_tag() + "\n</head>", 1)


if __name__ == "__main__":
    PAGE.write_text(patch(PAGE.read_text(encoding="utf-8")), encoding="utf-8")
    print("patched", PAGE.relative_to(ROOT))
