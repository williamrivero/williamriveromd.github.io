#!/usr/bin/env python3
"""Shared hero for the Atlas subsection pages (Nov 30 2026, Dr. Rivero: "Modify the style and design of the
heroes of the Atlas subsection for 3D, Radiology Cases, Kidney Biopsy Cases and Video Lessons").

One family look, taken from the Atlas landing hero: a plum-to-navy wash, a gold letter-spaced eyebrow, a title with
an accent word and a short gold bar, the subtitle, count chips and a row of links to the sibling sections (the
current one marked). Each page has its own accent color and a faint line motif on the right (3D wireframe,
ultrasound fan, tissue cells, film strip) that drifts slowly by transform only; still for reduced motion and E-paper,
hidden in print. Dark rules use [data-theme~="dark"] so the generated Dim CSS is not touched.

Used by build_radiology.py, build_pathology.py and build_videos.py (hero() + CSS), and by build_atlas.py through
apply_3d(), which writes the hero into the hand-written 3D page between ATLAS-SUBHERO markers.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# Section tabs (Nov 30 2026, Dr. Rivero: an Atlas landing page at /atlas/ with five sections, in this order)
SIBS = [("home", "Overview", "/atlas/"),
        ("plates", "Illustrations", "/guides/nephrology-atlas-illustrations"),
        ("3d", "3D Models", "/guides/nephrology-atlas-3d"),
        ("px", "Biopsy Cases", "/guides/nephrology-atlas-pathology"),
        ("rx", "Radiology Cases", "/guides/nephrology-atlas-radiology"),
        ("va", "Video Lessons", "/guides/nephrology-atlas-videos")]

# accent (light text on the dark hero), glow color, eyebrow label
KIND = {
    "home": ("#f1c780", "rgba(214,170,80,.30)", "Overview"),
    "3d": ("#7fd6cf", "rgba(26,160,160,.34)", "3D Models"),
    "rx": ("#8fc8ff", "rgba(60,140,220,.32)", "Radiology Cases"),
    "px": ("#f3a6c8", "rgba(214,90,150,.30)", "Biopsy Cases"),
    "va": ("#f1c780", "rgba(214,170,80,.30)", "Video Lessons"),
}

ICON = {  # small glyphs for the sibling pills, stroke currentColor
    "home": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "plates": '<path d="M4 5h16v14H4z"/><path d="m4 15 5-5 4 4 3-3 4 4"/>',
    "3d": '<path d="M12 3 4 7.5v9L12 21l8-4.5v-9z"/><path d="M4 7.5 12 12l8-4.5M12 12v9"/>',
    "rx": '<path d="M12 20 4.5 8.5a10 10 0 0 1 15 0z"/><path d="M12 20 9 9.5M12 20l3-10.5"/>',
    "px": '<circle cx="8" cy="9" r="3.2"/><circle cx="16" cy="8" r="2.6"/><circle cx="14" cy="16" r="3.4"/><circle cx="8" cy="9" r=".9"/><circle cx="14" cy="16" r="1"/>',
    "va": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m10 9 5 3-5 3z"/>',
}

# the wire kidney of the Atlas landing hero: outline, then the mesh clipped to it
KIDNEY = ("M252 42C176 42 122 76 108 116c-7 19 22 23 22 34 0 11-29 15-22 34 14 40 68 74 144 74 "
          "70 0 104-46 104-108S322 42 252 42Z")
KLAT = "".join(f'<path d="M112 {y}q110 {d} 254 0"/>' for y, d in ((82, -14), (116, -8), (150, 0), (184, 8), (218, 14)))
KLON = "".join(f'<path d="M{x} 46q{b} 104 0 208"/>' for x, b in ((178, -20), (226, -8), (274, 4), (320, 14)))

# faint motifs drawn on the right of the hero (viewBox 0 0 400 300)
MOTIF = {
    # the Atlas itself: the kidney as a wire mesh with a slow scan line crossing it
    # (Nov 30 2026, Dr. Rivero: the nine empty boxes said nothing about the page)
    "home": ('<defs><clipPath id="ash-k"><path d="' + KIDNEY + '"/></clipPath></defs>'
             '<g class="ash-drift">'
             f'<path d="{KIDNEY}"/>'
             f'<g clip-path="url(#ash-k)" opacity=".62">{KLAT}{KLON}</g>'
             '<path d="M130 150q-20 10-28 30-8 20-6 48"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" class="ash-dot"/>'
                       for x, y, r in ((226, 116, 2.2), (274, 184, 1.8), (178, 184, 1.6)))
             + '<g clip-path="url(#ash-k)"><g class="ash-scan"><path d="M150 24v252"/></g></g>'
             '</g><path class="ash-dash" d="M86 272h268"/>'),
    "3d": ('<g class="ash-spin">'
           + "".join(f'<ellipse cx="200" cy="150" rx="{rx}" ry="120"/>' for rx in (120, 92, 58, 22))
           + "".join(f'<ellipse cx="200" cy="150" rx="120" ry="{ry}"/>' for ry in (94, 60, 26))
           + '</g><path class="ash-dash" d="M40 270 360 30"/>'),
    "rx": ('<path d="M200 40 70 250a170 170 0 0 0 260 0z"/>'
           + "".join(f'<path d="M{200-0.765*r:.0f} {40+r:.0f}A{r} {r} 0 0 0 {200+0.765*r:.0f} {40+r:.0f}"/>' for r in (60, 110, 160))
           + '<g class="ash-sweep"><path d="M200 40 200 252"/></g>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{s}" class="ash-dot"/>' for x, y, s in
                     ((170, 150, 2), (215, 175, 1.6), (240, 205, 2.2), (150, 215, 1.4), (200, 120, 1.5), (185, 230, 1.8), (232, 140, 1.3)))),
    "px": ('<g class="ash-drift">'
           + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x+r*0.2:.0f}" cy="{y-r*0.15:.0f}" r="{max(r*0.32,4):.0f}" class="ash-nuc"/>'
                     for x, y, r in ((110, 90, 34), (190, 70, 26), (260, 120, 38), (150, 175, 30), (230, 215, 32), (320, 190, 24), (90, 230, 22), (300, 60, 20)))
           + '</g><path class="ash-dash" d="M60 150q70-60 140 0t140 0"/>'),
    "va": ('<g class="ash-drift"><rect x="70" y="80" width="260" height="150" rx="16"/>'
           + "".join(f'<rect x="{x}" y="62" width="14" height="10" rx="2"/><rect x="{x}" y="238" width="14" height="10" rx="2"/>' for x in range(82, 330, 30))
           + '<path d="M180 120v70l60-35z"/></g><path class="ash-dash" d="M40 270h320"/>'),
}

CSS = r"""
.ash{position:relative;overflow:hidden;isolation:isolate;color:#fff;padding:30px 20px 0;
 background:radial-gradient(ellipse 60% 90% at 88% 40%,var(--ash-glow) 0%,transparent 70%),
 radial-gradient(ellipse 45% 80% at 4% 80%,rgba(166,118,200,.22) 0%,transparent 65%),
 linear-gradient(135deg,#2c1536 0%,#3e1c4f 42%,#1d2a52 100%)}
.ash-in{position:relative;z-index:2;max-width:1280px;margin:0 auto}
.ash-crumb{margin:0 0 10px;font:700 11px/1.5 Inter,system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#e6b97a}
.ash-crumb a{color:#e6b97a;text-decoration:none;border-bottom:1px solid rgba(230,185,122,.45)}.ash-crumb a:hover{color:#fff;border-color:#fff}
.ash h1{margin:0;font:800 clamp(30px,4.2vw,46px)/1.06 Inter,system-ui,sans-serif;letter-spacing:-.03em;color:#fff}
.ash h1 em{font-style:normal;color:var(--ash-acc)}
.ash h1::after{content:"";display:block;width:64px;height:5px;margin-top:14px;border-radius:5px;background:linear-gradient(90deg,#c9a227,var(--ash-acc))}
.ash-sub{margin:14px 0 0;max-width:720px;font:500 16px/1.55 Manrope,Inter,system-ui,sans-serif;color:rgba(255,255,255,.9)}
.ash-chips{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0;list-style:none}
.ash-chips li{display:inline-flex;align-items:baseline;gap:6px;padding:6px 12px;border-radius:999px;background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.18);font:600 12.5px/1.2 Inter,system-ui,sans-serif;color:rgba(255,255,255,.88)}
.ash-chips b{font:800 15px/1 Inter,system-ui,sans-serif;color:var(--ash-acc)}
.ash-note{margin:16px 0 0;max-width:760px;padding:10px 14px;border-radius:12px;background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.2);
 -webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px);font:500 14px/1.5 Manrope,Inter,system-ui,sans-serif;color:rgba(255,255,255,.92)}
.ash-note p{margin:0}.ash-note p+p{margin-top:6px}.ash-note b{color:#ffd780}.ash-note a{color:#fff;text-underline-offset:2px}
.ash-sibs{display:flex;gap:6px;margin:22px 0 0;padding:0;overflow-x:auto;scrollbar-width:none;border-top:1px solid rgba(255,255,255,.14)}
.ash-sibs::-webkit-scrollbar{display:none}
/* fade the edge that has more tabs behind it, so a cut-off tab reads as "scroll for more" (phones) */
.ash-sibs.ash-mr{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 36px),transparent)}
.ash-sibs.ash-ml{-webkit-mask-image:linear-gradient(90deg,transparent,#000 36px);mask-image:linear-gradient(90deg,transparent,#000 36px)}
.ash-sibs.ash-ml.ash-mr{-webkit-mask-image:linear-gradient(90deg,transparent,#000 36px,#000 calc(100% - 36px),transparent);mask-image:linear-gradient(90deg,transparent,#000 36px,#000 calc(100% - 36px),transparent)}
.ash-sibs a{flex:none;display:inline-flex;align-items:center;gap:7px;padding:13px 12px 12px;border-bottom:3px solid transparent;
 font:700 13px/1 Inter,system-ui,sans-serif;color:rgba(255,255,255,.8);text-decoration:none;white-space:nowrap}
.ash-sibs a:hover{color:#fff}
.ash-sibs a[aria-current="page"]{color:#fff;border-bottom-color:var(--ash-acc)}
.ash-sibs svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.ash-art{position:absolute;z-index:1;right:max(-60px,calc((100vw - 1280px)/2 - 40px));top:50%;width:min(46vw,520px);height:auto;transform:translateY(-54%);
 pointer-events:none;fill:none;stroke:var(--ash-acc);stroke-width:1.4;opacity:.3}
.ash-art .ash-nuc,.ash-art .ash-dot{fill:var(--ash-acc);stroke:none;opacity:.7}
.ash-art .ash-dash{stroke-dasharray:3 7;opacity:.6}
.ash-art.ash-home{width:min(36vw,430px);right:max(-20px,calc((100vw - 1280px)/2 - 10px));transform:translateY(-50%)}
.ash-spin{transform-origin:200px 150px;transform-box:view-box;animation:ash-spin 40s linear infinite}
.ash-sweep{transform-origin:200px 40px;transform-box:view-box;animation:ash-sweep 7s ease-in-out infinite alternate}
.ash-drift{animation:ash-drift 18s ease-in-out infinite alternate}
.ash-scan{animation:ash-scan 9s ease-in-out infinite alternate}
@keyframes ash-spin{to{transform:rotate(360deg)}}
@keyframes ash-sweep{from{transform:rotate(-34deg)}to{transform:rotate(34deg)}}
@keyframes ash-drift{from{transform:translate3d(0,0,0)}to{transform:translate3d(-14px,10px,0)}}
@keyframes ash-scan{from{transform:translate3d(0,0,0)}to{transform:translate3d(196px,0,0)}}
@media (prefers-reduced-motion:reduce){.ash-spin,.ash-sweep,.ash-drift,.ash-scan{animation:none}}
html[data-shade=epaper] .ash-spin,html[data-shade=epaper] .ash-sweep,html[data-shade=epaper] .ash-drift,html[data-shade=epaper] .ash-scan{animation:none}
html[data-theme~="dark"] .ash{background:radial-gradient(ellipse 60% 90% at 88% 40%,var(--ash-glow) 0%,transparent 70%),linear-gradient(135deg,#1e0f26 0%,#2a1338 42%,#121c3a 100%)}
@media (max-width:760px){.ash{padding:22px 16px 0}.ash-art{width:300px;right:-90px;opacity:.18}.ash-sub{font-size:15px}}
@media print{.ash{background:none;color:#111;padding:0 0 8px}.ash h1,.ash-sub,.ash-crumb a{color:#111}.ash h1::after,.ash-art,.ash-sibs,.ash-note,.ash-chips{display:none}}
"""


def hero(kind, title_html, sub, chips, note="", crumb=None):
    """kind: 3d|rx|px|va. title_html may hold one <em>accent</em>. chips: [(number or "", label)]."""
    acc, glow, label = KIND[kind]
    chip = "".join(f"<li>{'<b>' + html.escape(str(n)) + '</b>' if n != '' else ''}{html.escape(l)}</li>" for n, l in chips)
    cur = ' aria-current="page"'
    sibs = "".join(
        f'<a href="{href}"{cur if k == kind else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>{t}</a>'
        for k, t, href in SIBS)
    note_html = f'\n    <div class="ash-note" role="note">{note}</div>' if note else ""
    return f"""<section class="ash ash-{kind}" style="--ash-acc:{acc};--ash-glow:{glow}">
  <svg class="ash-art ash-{kind}" viewBox="0 0 400 300" aria-hidden="true" focusable="false">{MOTIF[kind]}</svg>
  <div class="ash-in">
    <div class="ash-crumb">{crumb or ('<a href="/atlas/">Nephrology Visual Atlas</a> › ' + label)}</div>
    <h1>{title_html}</h1>
    <p class="ash-sub">{sub}</p>
    <ul class="ash-chips">{chip}</ul>{note_html}
    <nav class="ash-sibs" aria-label="Atlas sections">{sibs}</nav>
    <script>(function(){{var n=document.currentScript.previousElementSibling,c=n.querySelector('[aria-current]');if(c&&c.offsetLeft+c.offsetWidth>n.clientWidth)n.scrollLeft=c.offsetLeft-16;var f=function(){{var m=n.scrollWidth-n.clientWidth;n.classList.toggle('ash-ml',m>2&&n.scrollLeft>2);n.classList.toggle('ash-mr',m>2&&n.scrollLeft<m-2);}};f();n.addEventListener('scroll',f,{{passive:true}});addEventListener('resize',f);}})();</script>
  </div>
</section>"""


def sibs_nav(kind):
    """The section tab row on its own (used by the illustrations page header and the /atlas/ landing)."""
    cur = ' aria-current="page"'
    return ('<nav class="ash-sibs" aria-label="Atlas sections">' + "".join(
        f'<a href="{href}"{cur if k == kind else ""}><svg viewBox="0 0 24 24" aria-hidden="true">{ICON[k]}</svg>{t}</a>'
        for k, t, href in SIBS) + '</nav>')


def style_tag():
    return '<style id="ash-css">' + CSS + "</style>"


def n_models():
    src = ROOT / "assets" / "atlas-3d.src.js"
    return len(re.findall(r"^\s*id: '[a-z0-9-]+', set:", src.read_text(encoding="utf-8"), re.M)) if src.exists() else 0


THREE_D_NOTE = (
    '<p><b>Large files:</b> each 3D model is 1 to 6 MB (they are detailed, for better teaching), much bigger than a picture, '
    'so it takes longer to load. Use Wi-Fi rather than mobile data if you can. To keep the models for use without signal, '
    '<a href="nephrology-atlas-illustrations.html#atlas-app">download Imago on Wi-Fi</a> and tick <i>Include the 3D models</i>.</p>'
    '<p><b>New:</b> eight more models: a kidney transplant in the pelvis, an obstructed kidney (hydronephrosis) and a '
    'polycystic kidney each beside a normal one, the peritoneal dialysis catheter and an arteriovenous graft in place, an '
    'ultrasound-guided kidney biopsy, the vasa recta, and the whole hemodialysis circuit. The tunneled dialysis catheter is '
    'now shown in place inside the chest. Every model has numbered parts you can tap, flashcards and a quiz.</p>')


def hero_3d():
    n = n_models()
    return hero("3d", "3D <em>Models</em>",
                "Turn, zoom and tap the parts. Then switch to Flashcards or Quiz me to test yourself.",
                [(n, "models"), ("", "Tap the numbered parts"), ("", "Flashcards and quiz")], THREE_D_NOTE)


def apply_3d(write=True):
    """Put the shared hero into guides/nephrology-atlas-3d.html (hand-written page). Returns True if it changed."""
    p = ROOT / "guides" / "nephrology-atlas-3d.html"
    t = p.read_text(encoding="utf-8")
    block = "<!-- ATLAS-SUBHERO -->\n" + hero_3d() + "\n<!-- /ATLAS-SUBHERO -->"
    if "<!-- ATLAS-SUBHERO -->" in t:
        t2 = re.sub(r"<!-- ATLAS-SUBHERO -->.*?<!-- /ATLAS-SUBHERO -->", lambda _: block, t, flags=re.S)
    else:
        t2 = re.sub(r'<section class="m3-hero">.*?</section>', lambda _: block, t, count=1, flags=re.S)
    if '<style id="ash-css">' in t2:
        t2 = re.sub(r'<style id="ash-css">.*?</style>', lambda _: style_tag(), t2, flags=re.S)
    else:
        t2 = t2.replace("</head>", style_tag() + "\n</head>", 1)
    from section_composition import apply as apply_section
    t2 = apply_section(t2, "3d")
    if t2 != t and write:
        p.write_text(t2, encoding="utf-8")
    return t2 != t
