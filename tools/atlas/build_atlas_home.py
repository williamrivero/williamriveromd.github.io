#!/usr/bin/env python3
"""The Nephrology Visual Atlas landing page, /atlas/ (Nov 30 2026, Dr. Rivero: "Nephrology Visual Atlas should have its
own landing page: Introduction, then the sections Illustrations, 3D Models, Biopsy Cases, Radiology Cases, Video Lessons").

Called by build_atlas.py (so the sitemap workflow keeps it current); run that, not this file. Writes atlas/index.html:
the shared Atlas hero (atlas_subhero, "Overview" tab current), an introduction, one card per section with a live count,
one search box over all five sections, a "Recently added" strip across sections, the "How to use the Atlas" explainer
and the Imago download.

The old address /guides/nephrology-atlas now redirects here (_redirects, 301). Browsers keep the #fragment through a
redirect, so a shared plate link such as /guides/nephrology-atlas#c25 arrives as /atlas/#c25; a pre-paint script in the
head forwards any #fragment that is not one of this page's own (they all start with "atl-") to the Illustrations page.
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools" / "academy" / "explainers"))

import atlas_subhero  # noqa: E402

SITE = "https://renalcarematters.com"
OUT = ROOT / "atlas" / "index.html"
ILL = "/guides/nephrology-atlas-illustrations"
THUMBS = ROOT / "images" / "atlas-thumbs"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]


def esc(x):
    return html.escape(str(x), quote=True)


def first_commit(path):
    try:
        out = subprocess.run(["git", "log", "--diff-filter=A", "--format=%cs", "--", path], cwd=ROOT,
                             capture_output=True, text=True, timeout=30).stdout.split()
        return out[-1] if out else ""
    except Exception:
        return ""


def section_thumb(src_rel, name):
    """A 480 x 270 WebP card picture made from a section's share card (or a plate), kept in images/atlas-thumbs/."""
    out = THUMBS / f"section-{name}.webp"
    src = ROOT / src_rel
    if not out.exists() and src.exists():
        from PIL import Image
        im = Image.open(src).convert("RGB")
        w, h = im.size
        tw = round(h * 16 / 9)
        if tw <= w:
            im = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, h))
        else:
            th = round(w * 9 / 16)
            im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
        THUMBS.mkdir(parents=True, exist_ok=True)
        im.resize((480, 270), Image.LANCZOS).save(out, "WEBP", quality=80, method=6)
    return f"/images/atlas-thumbs/{out.name}"


def models3d():
    src = (ROOT / "assets" / "atlas-3d.src.js").read_text(encoding="utf-8")
    out = []
    for m in re.finditer(r"id: '([a-z0-9-]+)', set: '([^']*)', title: '((?:[^'\\]|\\.)*)'(.{0,400})", src, re.S):
        if "needsLife: true" in m.group(4).split("\n  id:")[0]:
            continue
        out.append({"id": m.group(1), "set": m.group(2), "title": m.group(3).replace("\\'", "'")})
    return out


CSS = """
<style id="atl-home">
:root{--plum:#3b1f4a;--gold:#c9a227}
body{background:var(--bg)}
.atl-main{max-width:1180px;margin:0 auto;padding:30px 20px 56px}
.atl-main h2{font:800 clamp(22px,2.6vw,28px)/1.2 Inter,system-ui,sans-serif;letter-spacing:-.01em;color:var(--navy);margin:0 0 12px}
html[data-theme~="dark"] .atl-main h2{color:#fff}
.atl-intro{display:grid;grid-template-columns:minmax(0,1.4fr) minmax(0,1fr);gap:28px;align-items:start;margin:0 0 34px}
.atl-intro p{margin:0 0 12px;font-size:16.5px;line-height:1.65;color:var(--text-mid)}
.atl-facts{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.atl-facts li{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:12px 14px;font-size:14.5px;line-height:1.5;color:var(--text-mid)}
.atl-facts b{display:block;color:var(--text);font:800 15px/1.3 Inter,system-ui,sans-serif;margin-bottom:2px}
.atl-secs{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:18px;margin:0 0 38px}
.atl-sec{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--border);border-radius:18px;overflow:hidden;
 text-decoration:none;color:inherit;box-shadow:0 2px 10px rgba(15,30,46,.06);transition:transform .18s,box-shadow .18s}
.atl-sec:hover{transform:translateY(-3px);box-shadow:0 12px 28px rgba(15,30,46,.14)}
.atl-sec:focus-visible{outline:3px solid var(--c);outline-offset:3px}
.atl-sec img{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;background:#e9e3ef}
.atl-sec-b{display:flex;flex-direction:column;gap:6px;padding:16px 18px 18px;flex:1}
.atl-sec-k{display:flex;align-items:center;gap:8px;font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--c)}
.atl-sec-k svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.atl-sec-t{font:800 21px/1.2 Inter,system-ui,sans-serif;color:var(--text)}
.atl-sec-d{font-size:15px;line-height:1.55;color:var(--text-mid)}
.atl-sec-f{display:flex;align-items:center;justify-content:space-between;gap:10px;margin-top:auto;padding-top:10px}
.atl-sec-n{font:700 14px/1 Inter,system-ui,sans-serif;color:var(--muted)}
.atl-sec-n b{font:800 20px/1 Inter,system-ui,sans-serif;color:var(--c)}
.atl-sec-go{font:800 14.5px/1 Inter,system-ui,sans-serif;color:var(--c)}
html[data-theme~="dark"] .atl-sec>*{--c:var(--cd)}  /* on the children: the card's own inline --c would win over a rule on the card */
.atl-find{background:var(--card);border:1px solid var(--border);border-radius:18px;padding:20px;margin:0 0 38px}
.atl-find p{margin:0 0 12px;color:var(--text-mid);font-size:15px}
.atl-q{display:flex;align-items:center;gap:10px;border:2px solid var(--border);border-radius:14px;padding:0 14px;background:var(--bg)}
.atl-q{position:sticky;top:66px;z-index:5;box-shadow:0 0 0 10px var(--card)}
@media (max-width:600px){.atl-q{position:static;box-shadow:none}}
@media print{.atl-q{position:static;box-shadow:none}}
.atl-q:focus-within{border-color:#7c3aed}
.atl-q svg{width:20px;height:20px;flex:none;color:var(--muted)}
.atl-q input{flex:1;min-width:0;border:0;background:transparent;font:500 16px/1 Manrope,system-ui,sans-serif;color:var(--text);padding:14px 0;outline:none}
.atl-res{list-style:none;margin:12px 0 0;padding:0;display:grid;gap:6px}
.atl-res a{display:flex;align-items:baseline;gap:10px;padding:10px 12px;border-radius:10px;text-decoration:none;color:var(--text);background:var(--soft)}
.atl-res a:hover,.atl-res a:focus-visible{background:rgba(124,58,237,.1)}
.atl-res .k{flex:none;font:800 11px/1.4 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#7c3aed;min-width:104px}
html[data-theme~="dark"] .atl-res .k{color:#c4b5fd}
.atl-res .t{font:600 15px/1.4 Manrope,system-ui,sans-serif}
.atl-res-n{margin:10px 0 0;font-size:14px;color:var(--muted)}
.atl-recent{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:2px 2px 12px;margin:0 0 34px}
.atl-rc{flex:0 0 220px;scroll-snap-align:start;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--border);border-radius:14px;
 overflow:hidden;text-decoration:none;color:var(--text)}
.atl-rc img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover;background:#e9e3ef}
.atl-rc span{padding:8px 11px 0;font:800 11px/1.3 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;color:#7c3aed}
html[data-theme~="dark"] .atl-rc span{color:#c4b5fd}
.atl-rc b{padding:4px 11px 12px;font:700 14.5px/1.35 Manrope,system-ui,sans-serif}
.atl-sub{display:flex;align-items:baseline;justify-content:space-between;gap:12px;flex-wrap:wrap}
.atl-sub span{font-size:14px;color:var(--muted)}
.atl-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:22px;align-items:start}
.atl-app{background:linear-gradient(135deg,#3b1f4a,#1d2a52);color:#fff;border-radius:18px;padding:22px}
.atl-app h2{color:#fff!important}
.atl-app p{margin:0 0 14px;color:rgba(255,255,255,.88);font-size:15.5px;line-height:1.6}
.atl-btn{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:10px 18px;border-radius:999px;background:#f1c780;color:#2c1536;
 font:800 15px/1 Inter,system-ui,sans-serif;text-decoration:none}
.atl-btn:hover{background:#fff}
.atl-xpl .xpl{margin:0}
@media (max-width:820px){.atl-intro,.atl-two{grid-template-columns:minmax(0,1fr)}}
@media (max-width:600px){.atl-main{padding:22px 16px 44px}.atl-res .k{min-width:0}.atl-res a{flex-direction:column;gap:2px}}
@media print{.atl-find,.atl-app,.atl-xpl{display:none}}
</style>"""

JS = r"""
<script>
(function(){
  var D=JSON.parse(document.getElementById('atl-data').textContent),q=document.getElementById('atl-q'),
      out=document.getElementById('atl-res'),n=document.getElementById('atl-res-n');
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');}
  D.forEach(function(r){r.s=norm(r.t+' '+(r.x||'')+' '+r.k);});
  function esc(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
  function run(){
    var v=norm(q.value).trim(); if(!v){out.innerHTML='';n.textContent='';return;}
    var w=v.split(/\s+/),hits=D.filter(function(r){return w.every(function(x){return r.s.indexOf(x)>=0;});});
    out.innerHTML=hits.slice(0,24).map(function(r){return '<li><a href="'+esc(r.u)+'"><span class="k">'+esc(r.k)+'</span><span class="t">'+esc(r.t)+'</span></a></li>';}).join('');
    n.textContent=hits.length?(hits.length>24?'Showing 24 of '+hits.length+' matches. Add a word to narrow it.':hits.length+(hits.length===1?' match':' matches')):'No matches. Try another word, or open a section below.';
  }
  q.addEventListener('input',run);
  var p=new URLSearchParams(location.search).get('q'); if(p){q.value=p;run();}
})();
</script>"""


def build(cnt, dates, items, write, tabs_labels):
    """cnt = (plates, categories, 3D, radiology, biopsy, videos); dates = plate id -> YYYY-MM-DD; items = plate id -> webp."""
    import explainer_embed
    import build_watch_pages as bw
    from radiology_cases import CASES as RX
    from pathology_cases import CASES as PX
    from video_cases import CASES as VA

    total, ntab, n3d, nrx, npx, nva = cnt
    tabs, labels = tabs_labels
    m3 = models3d()
    vids = [c for c in VA if c.get("clips")]

    # one record per searchable item: k = section, t = title, x = extra words, u = link
    data = []
    for key, its in tabs:
        for i in its:
            data.append({"k": "Illustration", "t": i["title"], "x": labels.get(key, key), "u": f"{ILL}#{i['id']}"})
    for m in m3:
        data.append({"k": "3D model", "t": m["title"], "x": m["set"], "u": f"/guides/nephrology-atlas-3d#{m['id']}"})
    for c in PX:
        data.append({"k": "Biopsy case", "t": c["title"], "x": c.get("short", ""), "u": f"/guides/nephrology-atlas-pathology#{c['id']}"})
    for c in RX:
        data.append({"k": "Radiology case", "t": c["title"], "x": c.get("short", ""), "u": f"/guides/nephrology-atlas-radiology#{c['id']}"})
    for c in vids:
        data.append({"k": "Video lesson", "t": c["title"], "x": c.get("short", ""), "u": f"/guides/nephrology-atlas-videos#{c['id']}"})

    # recently added across sections: plate dates, and the date each case's image entered the site
    rec = []
    by_id = {i["id"]: (key, i) for key, its in tabs for i in its}
    for pid, d in dates.items():
        if pid in by_id:
            key, i = by_id[pid]
            th = THUMBS.glob(Path(i["webp"].replace("../", "").split("?")[0]).stem + ".*.webp")
            th = next(th, None)
            rec.append((d, "Illustration", i["title"], f"{ILL}#{pid}", f"/images/atlas-thumbs/{th.name}" if th else ""))
    for kind, cases, folder, page in (("Biopsy case", PX, "atlas-pathology", "nephrology-atlas-pathology"),
                                      ("Radiology case", RX, "atlas-radiology", "nephrology-atlas-radiology")):
        for c in cases:
            img = f"images/{folder}/{c['id']}.webp"
            d = first_commit(img)
            if d:
                rec.append((d, kind, c["title"], f"/guides/{page}#{c['id']}", f"/images/{folder}/{c['id']}-thumb.webp"))
    rec.sort(key=lambda r: r[0], reverse=True)
    newest = rec[0][0] if rec else ""
    recent = "".join(
        f'<a class="atl-rc" href="{esc(u)}"><img src="{esc(th)}" alt="" width="220" height="124" loading="lazy" decoding="async">'
        f'<span>{esc(k)}</span><b>{esc(t)}</b></a>' for d, k, t, u, th in rec[:14] if th)
    month = f"{MONTHS[int(newest[5:7]) - 1]} {newest[:4]}" if newest else ""
    n_month = sum(1 for r in rec if newest and r[0][:7] == newest[:7])

    ill_thumb = next((f"/images/atlas-thumbs/{p.name}" for p in THUMBS.glob("kidney-gross-anatomy-3d.*.webp")), "")
    secs = [
        ("plates", "Illustrations", "nephrology-atlas-illustrations.html", ill_thumb, "#7c3aed", "#c4b5fd",
         f"{total} illustrated plates in {ntab} categories: anatomy, physiology, pathology, the kidney and the body, "
         "algorithms, interventions, landmark trials, emergencies and embryology. Each has teaching points, plain words and a quiz.",
         total, "plates", "Browse the plates"),
        ("3d", "3D Models", "nephrology-atlas-3d.html", section_thumb("images/og/nephrology-atlas-3d-og.jpg", "3d"), "#0f7c84", "#7fd6cf",
         "Lifelike models you can turn and zoom: the kidney, nephron, dialysis access, transplant and more, with numbered parts, "
         "flashcards and a quiz.", n3d, "models", "Open the models"),
        ("px", "Biopsy Cases", "nephrology-atlas-pathology.html", section_thumb("images/og/nephrology-atlas-pathology-og.jpg", "px"),
         "#b4235a", "#f3a6c8",
         "Real kidney biopsy images: light microscopy, immunostains, immunofluorescence and electron microscopy, with markers, "
         "findings and a quiz.", npx, "cases", "Read the slides"),
        ("rx", "Radiology Cases", "nephrology-atlas-radiology.html", section_thumb("images/og/nephrology-atlas-radiology-og.jpg", "rx"),
         "#2563a8", "#8fc8ff",
         "Real kidney images: ultrasound, CT, plain films and Doppler, with markers on the findings, teaching points and a quiz.",
         nrx, "cases", "Read the images"),
        ("va", "Video Lessons", "nephrology-atlas-videos.html", section_thumb("images/og/nephrology-atlas-videos-og.jpg", "va"),
         "#a16207", "#f1c780",
         "Openly licensed kidney videos in a learning path, each with questions to ask while you watch, our teaching points and "
         "what has changed since it was made.", nva, "lessons", "Start watching"),
    ]
    cards = "".join(
        f'<a class="atl-sec" id="atl-{k}" href="/guides/{href.replace(".html", "")}" style="--c:{c};--cd:{cd}">'
        f'<img src="{esc(th)}" alt="" width="480" height="270" loading="lazy" decoding="async">'
        f'<span class="atl-sec-b"><span class="atl-sec-k"><svg viewBox="0 0 24 24" aria-hidden="true">{atlas_subhero.ICON[k]}</svg>{esc(t)}</span>'
        f'<span class="atl-sec-d">{esc(d)}</span>'
        f'<span class="atl-sec-f"><span class="atl-sec-n"><b>{n}</b> {u}</span><span class="atl-sec-go">{esc(go)} ›</span></span></span></a>'
        for k, t, href, th, c, cd, d, n, u, go in secs)

    hero = atlas_subhero.hero(
        "home", "Nephrology <em>Visual Atlas</em>",
        "Illustrated plates, 3D models, real biopsy and radiology cases, and video lessons on the kidney, free for "
        "patients, students and clinicians.",
        [(total, "illustrations"), (n3d, "3D models"), (npx, "biopsy cases"), (nrx, "radiology cases"), (nva, "video lessons")],
        crumb='<a href="/">Renal Care Matters</a> › Learn')
    # the hero's own tab row marks Overview; on this page the tabs link straight to the sections
    main = f"""<main class="atl-main">
  <section class="atl-intro" id="atl-intro" aria-labelledby="atl-intro-h">
    <div>
      <h2 id="atl-intro-h">A picture of the kidney, in five ways</h2>
      <p>The Atlas teaches the kidney through pictures. Start with the <b>illustrations</b>, drawn for this site and checked
      by a nephrologist, then turn the same structures in <b>3D</b>, and see them in real patients on <b>biopsy</b> and
      <b>radiology</b> images. The <b>video lessons</b> put it in motion.</p>
      <p>Every picture comes with what to notice, why it matters and a way to test yourself. Plates link to the matching
      real cases and to the full guides, so you can move from a drawing to a patient to the evidence.</p>
    </div>
    <ul class="atl-facts">
      <li><b>Reviewed</b>The illustrations and their teaching points are reviewed by Dr. William Gregory M. Rivero, MD (Nephrology).</li>
      <li><b>Openly licensed real images</b>Biopsy, radiology and video material comes from Wikimedia Commons and open-access journals, credited on every case.</li>
      <li><b>Free, and works offline</b>No account needed. Imago, the Atlas app, saves it on your phone for use without signal.</li>
    </ul>
  </section>

  <h2 id="atl-sections">Sections</h2>
  <div class="atl-secs">{cards}</div>

  <section class="atl-find" id="atl-search" aria-labelledby="atl-find-h">
    <h2 id="atl-find-h">Search the whole Atlas</h2>
    <p>One search over all five sections: a structure, a disease, a procedure or a test.</p>
    <div class="atl-q" role="search"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.35-4.35"/></svg>
      <input type="search" id="atl-q" placeholder="Try glomerulus, fistula, hydronephrosis, lupus" autocomplete="off" aria-label="Search the whole Atlas"></div>
    <ul class="atl-res" id="atl-res"></ul><p class="atl-res-n" id="atl-res-n" aria-live="polite"></p>
  </section>

  <div class="atl-sub"><h2 id="atl-recent">Recently added</h2><span>{n_month} new in {month}</span></div>
  <div class="atl-recent">{recent}</div>

  <div class="atl-two">
    <section class="atl-xpl" id="atl-how" aria-labelledby="atl-how-h"><h2 id="atl-how-h">How to use the Atlas</h2>
      {explainer_embed.embed("atlas", "atlas-explainer")}</section>
    <section class="atl-app" id="atl-app" aria-labelledby="atl-app-h"><h2 id="atl-app-h">Imago: the Atlas on your phone</h2>
      <p>Imago saves every illustration on your device, so the Atlas works in a ward or a clinic without signal. You can add
      the 3D models and the real cases too. It installs from your browser; no app store needed.</p>
      <a class="atl-btn" href="{ILL}#atlas-app">Get Imago ›</a></section>
  </div>
</main>
<script type="application/json" id="atl-data">{json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")}</script>"""

    url, img = f"{SITE}/atlas/", f"{SITE}/images/og/atlas-og.jpg"
    desc = (f"Nephrology Visual Atlas: {total} illustrated plates, {n3d} 3D models, {npx} kidney biopsy cases, {nrx} radiology "
            f"cases and {nva} video lessons, each with teaching points and a quiz. Free for patients, students and clinicians.")
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Nephrology Visual Atlas", "url": url,
          "description": desc, "isPartOf": {"@type": "WebSite", "name": "Renal Care Matters", "url": SITE + "/"},
          "hasPart": [{"@type": "CollectionPage", "name": t, "url": f"{SITE}/guides/{href.replace('.html', '')}"}
                      for _, t, href, *_ in secs]}
    # forward old plate links (/guides/nephrology-atlas#c25 redirects here as /atlas/#c25) before first paint
    fwd = ('<script>(function(){var h=location.hash;if(h&&h.length>1&&h.indexOf("#atl-")!==0)'
           f'location.replace("{ILL}"+h);}})();</script>')
    meta = f"""{fwd}
<title>Nephrology Visual Atlas · Renal Care Matters</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="Nephrology Visual Atlas">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Nephrology Visual Atlas on renalcarematters.com">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Nephrology Visual Atlas">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False).replace("</", "<" + chr(92) + "/")}</script>"""
    css = atlas_subhero.style_tag() + "\n" + CSS + "\n" + explainer_embed.ASSETS
    page = bw.shell("atlas/index.html", meta, css, hero + "\n" + main, JS)
    from landing_composition import apply
    page = apply(page)
    OUT.parent.mkdir(exist_ok=True)
    write(OUT, page)
