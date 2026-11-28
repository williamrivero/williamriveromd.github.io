#!/usr/bin/env python3
"""Watch pages for the cartoon explainers (Nov 28 2026, Dr. Rivero).

Facebook, Messenger and Viber show a link as a preview card and never play a video hosted on another site, so each
explainer gets a small page, /watch/<name>, whose share card is the video's own frame with a big play button and its
length. Tapping the card opens the page with the video and a button to the tool. The Share button on each embedded
video shares this page.

Writes:
  watch/index.html                     the Videos page, /watch/ (every explainer in groups, played in the video lightbox)
  images/og/watch/index.jpg            its share card
  watch/<name>.html                    the watch page (canonical https://renalcarematters.com/watch/<name>)
  images/og/watch/<name>.jpg           1200 x 630 share card (play button + length), under 300 KB

Run after adding or re-rendering an explainer:
    python3 tools/academy/explainers/build_watch_pages.py
"""
import html
import json
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

REPO = Path(__file__).resolve().parents[3]
SITE = "https://renalcarematters.com"
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"

VIDEOS = [
    {"name": "megacode-shared-monitor", "video": "/videos/academy/megacode-shared-monitor-explainer.mp4",
     "poster": "videos/academy/megacode-shared-monitor-explainer.jpg",
     "title": "The shared monitor display: a 1-minute explainer",
     "desc": "How the Megacode Practice Lab turns a second screen into a bedside monitor: rhythms, capnography, "
             "the defibrillator and rhythm playlists. Free on the Renal Care Academy.",
     "tool": "/academy/resuscitation-lab-practice#explainer", "tool_label": "Open the Megacode Practice Lab",
     "script": "megacode-shared-monitor"},
    {"name": "med-scheduler", "video": "/videos/dosis/med-scheduler-explainer.mp4",
     "poster": "videos/dosis/med-scheduler-explainer.jpg",
     "title": "Med Scheduler: a cartoon explainer",
     "desc": "Turn a long prescription into one clear daily timetable around meals, bedtime and dialysis days. "
             "Free in Dosis, the Drug Index on renalcarematters.com. For clinicians.",
     "tool": "/drugs/med-scheduler", "tool_label": "Open the Med Scheduler", "script": "med-scheduler"},
    {"name": "calculo", "video": "/videos/calculo/calculo-explainer.mp4",
     "poster": "videos/calculo/calculo-explainer.jpg",
     "title": "Meet Calculo: a cartoon explainer",
     "desc": "More than 250 free clinical calculators across every specialty: search, sample data, shared patient inputs, "
             "formulas and sources, and one download for use with no signal.",
     "tool": "/guides/calculators", "tool_label": "Open the calculators", "script": "calculo"},
    {"name": "study-tools", "video": "/videos/academy/study-tools-explainer.mp4",
     "poster": "videos/academy/study-tools-explainer.jpg",
     "title": "Renal Care Academy study tools: a cartoon explainer",
     "desc": "How to move through an Academy module and use every study tool: the section bar and search, Listen, "
             "highlights, notes and bookmarks, glossary lookup, interactive cases, the review deck, preceptor sign-off, "
             "resume, the certificate and the Schola app for offline study.",
     "tool": "/academy/#tools", "tool_label": "Open the Academy", "script": "study-tools"},
    {"name": "disaster-drills", "video": "/videos/academy/disaster-drills-explainer.mp4",
     "poster": "videos/academy/disaster-drills-explainer.jpg",
     "title": "Disaster Drills: a cartoon explainer",
     "desc": "How a dialysis unit runs the Disaster Drills lab: a tabletop simulator, a call-down drill timer and an "
             "evacuation sheet, plus ten branching cases. Free, and nothing leaves your device.",
     "tool": "/academy/disaster-preparedness-practice", "tool_label": "Open Disaster Drills", "script": "disaster-drills"},
    {"name": "paratus", "video": "/videos/paratus/paratus-explainer.mp4",
     "poster": "videos/paratus/paratus-explainer.jpg",
     "title": "Meet Paratus: a cartoon explainer",
     "desc": "Paratus, the emergency readiness app for dialysis teams: 19 emergency quick cards, the Resuscitation Lab "
             "and Disaster Preparedness courses, megacode and disaster drills, all working offline. Free.",
     "tool": "/academy/emergency-readiness", "tool_label": "Open Emergency Readiness", "script": "paratus"},
    {"name": "interaction-checker", "video": "/videos/dosis/interaction-checker-explainer.mp4",
     "poster": "videos/dosis/interaction-checker-explainer.jpg",
     "title": "Interaction Checker: a cartoon explainer",
     "desc": "Add a patient's medicines and see graded interactions, kidney checks and kidney dosing. "
             "Free in Dosis, the Drug Index on renalcarematters.com. For clinicians.",
     "tool": "/drugs/interactions", "tool_label": "Open the Interaction Checker", "script": "interaction-checker"},
    {"name": "drug-index", "video": "/videos/dosis/drug-index-explainer.mp4",
     "poster": "videos/dosis/drug-index-explainer.jpg",
     "title": "Meet the Drug Index and Dosis: a cartoon explainer",
     "desc": "Every FDA Philippines-registered drug product in one free index: official U.S. and EU label text, "
             "kidney dosing, interaction checks and a med scheduler, with one download for use with no signal.",
     "tool": "/drugs/", "tool_label": "Open the Drug Index", "script": "drug-index"},
]


def duration(path: Path) -> str:
    s = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                             capture_output=True, text=True, check=True).stdout.strip())
    s = int(round(s))
    return f"{s // 60}:{s % 60:02d}"


def site_header() -> str:
    """The site header every page carries (HOME + the plain link row, replaced by the menu script). Nov 29 2026,
    Dr. Rivero: "the top nav bar menus of the watch page has to follow the other pages". patch_site_nav.py also
    scans watch/, so later menu changes reach these pages."""
    import sys
    sys.path.insert(0, str(REPO))
    import patch_site_nav as psn
    links = "".join(f'<a href="{href}">{label}</a>' for _, label, href in psn.NAV_ORDER)
    return (f'<header class="site-header">\n  <a href="https://renalcarematters.com" class="brand">HOME</a>\n'
            f'  <nav class="header-nav">{links}</nav>{psn.script_tag()}\n</header>')


HEADER_CSS = """.site-header{background:#1F3864;padding:0 24px;display:flex;align-items:center;justify-content:center;justify-content:safe center;gap:22px;height:56px;position:sticky;top:0;z-index:100;box-shadow:0 2px 8px rgba(0,0,0,.2);border-bottom:1px solid rgba(255,255,255,.08);}
.site-header .brand,.header-nav a{color:rgba(255,255,255,.75);text-decoration:none;font:600 .78rem/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;transition:color .2s;white-space:nowrap;}
.site-header .brand{flex-shrink:0;}
.header-nav{display:flex;gap:22px;align-items:center;min-width:0;overflow-x:auto;scrollbar-width:none;}
.header-nav::-webkit-scrollbar{display:none;}
.site-header .brand:hover,.header-nav a:hover{color:#fff;}
.header-nav a.is-current{color:#d4af4f;pointer-events:none;}
.crumb{display:inline-block;margin:0 0 6px;font:700 14px/1.2 Inter,system-ui,sans-serif;color:#0e4a50;text-decoration:none;}
.crumb:hover{text-decoration:underline;}
@media print{.site-header{display:none!important;}}"""


def card(v: dict, dur: str, out: Path) -> None:
    im = Image.open(REPO / v["poster"]).convert("RGB")
    w, h = 1200, 630
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    top = (im.height - h) // 2
    im = im.crop((0, top, w, top + h))
    # darken slightly so the play button reads
    shade = Image.new("RGB", (w, h), (8, 16, 30))
    im = Image.blend(im, shade, 0.28)
    d = ImageDraw.Draw(im, "RGBA")
    cx, cy, r = w // 2, h // 2, 92
    halo = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((cx - r - 18, cy - r - 18, cx + r + 18, cy + r + 18), fill=(0, 0, 0, 110))
    im.paste(halo.filter(ImageFilter.GaussianBlur(14)), (0, 0), halo.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im, "RGBA")
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 240))
    t = r * 0.62
    d.polygon([(cx - t * 0.45, cy - t * 0.75), (cx - t * 0.45, cy + t * 0.75), (cx + t * 0.85, cy)], fill=(14, 74, 80, 255))
    f = ImageFont.truetype(FONT, 30)
    label = f"▶ {dur}"
    tw = d.textlength(label, font=f)
    d.rounded_rectangle((w - tw - 56, h - 74, w - 24, h - 24), radius=14, fill=(15, 23, 42, 220))
    d.text((w - tw - 40, h - 68), label, font=f, fill=(255, 255, 255))
    f2 = ImageFont.truetype(FONT, 26)
    d.rounded_rectangle((24, h - 74, 24 + d.textlength("Watch on renalcarematters.com", font=f2) + 32, h - 24), radius=14,
                        fill=(14, 74, 80, 235))
    d.text((40, h - 66), "Watch on renalcarematters.com", font=f2, fill=(255, 255, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    q = 88
    while True:
        im.save(out, "JPEG", quality=q, optimize=True, progressive=True)
        if out.stat().st_size < 300_000 or q <= 60:
            break
        q -= 6


def transcript(v: dict) -> str:
    p = REPO / "tools" / "academy" / "explainers" / v["script"] / "script.txt"
    return html.escape(" ".join(p.read_text(encoding="utf-8").split("\n")).strip()) if p.exists() else ""


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Renal Care Matters</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{title}: a frame from the video with a play button">
<meta property="og:video" content="{vurl}">
<meta property="og:video:secure_url" content="{vurl}">
<meta property="og:video:type" content="video/mp4">
<meta property="og:video:width" content="1280">
<meta property="og:video:height" content="720">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<script type="application/ld+json">{jsonld}</script>
<style>
:root{{--navy:#1f3864;--teal:#1a6b72;--dteal:#0e4a50;--text:#1e2a38;--mid:#475569;--bg:#f4f7f9;}}
*{{box-sizing:border-box;}} body{{margin:0;background:var(--bg);color:var(--text);font-family:Inter,Manrope,system-ui,-apple-system,"Segoe UI",sans-serif;}}
{header_css}
.more{{margin:14px 0 0;font-size:15px;}} .more a{{color:var(--dteal);font-weight:700;}}
main{{max-width:980px;margin:0 auto;padding:26px 18px 40px;}}
h1{{font-size:clamp(24px,4vw,36px);line-height:1.2;margin:4px 0 10px;color:var(--navy);}}
.lead{{font-size:16.5px;line-height:1.6;color:var(--mid);margin:0 0 18px;}}
.player{{border-radius:14px;overflow:hidden;background:#000;box-shadow:0 10px 30px rgba(15,30,46,.18);}}
.player video{{display:block;width:100%;height:auto;}}
.row{{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0 6px;}}
.btn{{display:inline-flex;align-items:center;gap:8px;font:700 16px Inter,system-ui,sans-serif;text-decoration:none;border-radius:999px;padding:12px 20px;border:0;cursor:pointer;}}
.btn-main{{background:var(--dteal);color:#fff;}} .btn-main:hover{{background:var(--teal);}}
.btn-ghost{{background:#fff;color:var(--dteal);border:2px solid rgba(14,74,80,.35);}}
.btn svg{{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}}
details{{margin-top:16px;background:#fff;border:1px solid #dfe6f0;border-radius:12px;padding:10px 14px;}}
summary{{cursor:pointer;font-weight:700;color:var(--mid);}} details p{{line-height:1.6;color:var(--mid);}}
footer{{text-align:center;font-size:13.5px;color:#64748b;padding:18px;}} footer a{{color:inherit;}}
</style>
</head>
<body>
{header}
<main>
<a class="crumb" href="/watch/">&lsaquo; All videos</a>
<h1>{title}</h1>
<p class="lead">{desc}</p>
<div class="player"><video controls playsinline preload="metadata" controlslist="nodownload noplaybackrate" disablepictureinpicture oncontextmenu="return false" poster="/{poster}" width="1280" height="720"><source src="{video}" type="video/mp4"></video></div>
<div class="row">
<a class="btn btn-main" href="{tool}">{tool_label} &rarr;</a>
<button type="button" class="btn btn-ghost" id="share"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg><span>Share</span></button>
</div>
{tr_block}
<p class="more"><a href="/watch/">See all the how-to videos &rarr;</a></p>
</main>
<footer>&copy; 2026 renalcarematters.com &middot; <a href="/terms">Terms of use</a></footer>
<script>(function(){{var b=document.getElementById('share'),l=b.querySelector('span'),u='{url}';
b.addEventListener('click',function(){{if(navigator.share){{navigator.share({{title:document.title,url:u}}).catch(function(){{}});return;}}
function done(m){{l.textContent=m;setTimeout(function(){{l.textContent='Share';}},2200);}}
if(navigator.clipboard)navigator.clipboard.writeText(u).then(function(){{done('Link copied');}},function(){{prompt('Copy this link',u);}});else prompt('Copy this link',u);}});}})();</script>
</body>
</html>
"""


# ---------- the Videos page, /watch/ (Nov 29 2026, Dr. Rivero: "an index or landing page for all the watch pages") ----------
# Groups in page order; a video in VIDEOS but in no group lands in "More videos", so a new explainer is never left out.
GROUPS = [
    ("Renal Care Academy", "How to move through a module and use the study tools.", ["study-tools"]),
    ("Emergency Readiness", "Paratus, the Megacode Practice Lab's monitor display and the Disaster Drills.",
     ["paratus", "megacode-shared-monitor", "disaster-drills"]),
    ("Drug Index and Dosis", "Finding a medicine, checking interactions and building a medicine schedule.",
     ["drug-index", "interaction-checker", "med-scheduler"]),
    ("Calculators and Calculo", "Clinical calculators across every specialty, online or offline.", ["calculo"]),
]

INDEX_CSS = """<style id="vi-css">
:root{--navy:#1f3864;--teal:#1a6b72;--dteal:#0e4a50;--text:#1e2a38;--mid:#475569;--bg:#f4f7f9;}
*{box-sizing:border-box;} body{margin:0;background:var(--bg);color:var(--text);font-family:Inter,Manrope,system-ui,-apple-system,"Segoe UI",sans-serif;}
__HEADER_CSS__
.vi-hero{background:linear-gradient(135deg,#e2f1ee 0%,#eef2fb 55%,#fdf4ea 100%);border-bottom:1px solid #dfe6f0;}
.vi-hero .in{max-width:1120px;margin:0 auto;padding:34px 18px 28px;}
.vi-tag{display:inline-block;font:800 12.5px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;color:var(--dteal);background:rgba(26,107,114,.12);border-radius:999px;padding:7px 12px;}
h1{font-size:clamp(30px,5vw,46px);line-height:1.1;margin:14px 0 10px;color:var(--navy);}
.vi-lead{font-size:17px;line-height:1.6;color:var(--mid);margin:0;max-width:760px;}
.vi-stats{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;}
.vi-stat{font:600 14px/1 Inter,system-ui,sans-serif;color:var(--mid);background:rgba(255,255,255,.8);border:1px solid #d9e1ea;border-radius:999px;padding:8px 13px;}
.vi-stat b{color:var(--navy);}
main{max-width:1120px;margin:0 auto;padding:8px 18px 40px;}
.vi-group{margin:30px 0 0;}
.vi-group h2{font-size:22px;margin:0 0 4px;color:var(--navy);display:flex;align-items:center;gap:10px;}
.vi-group h2:before{content:"";width:5px;height:22px;border-radius:3px;background:var(--teal);}
.vi-group .vi-gd{margin:0 0 14px;color:var(--mid);font-size:15px;line-height:1.5;}
.vi-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(272px,1fr));gap:16px;}
.vi-grid .xpl.vi-card{display:flex;flex-direction:column;max-width:none;margin:0;padding:0;overflow:hidden;align-items:stretch;column-gap:0;}
.vi-card .xpl-thumb{width:100%;border-radius:0;}
.vi-card .xpl-play{width:58px;height:58px;margin:-29px 0 0 -29px;}
.vi-card .xpl-play svg{width:26px;height:26px;}
.vi-card .xpl-dur{font-size:12.5px;right:8px;bottom:8px;padding:4px 7px;}
.vi-body{display:flex;flex-direction:column;gap:8px;padding:14px 16px 16px;flex:1;}
.vi-body h3{margin:0;font:800 17px/1.3 Inter,system-ui,sans-serif;color:var(--xpl-ac);}
.vi-d{margin:0;font-size:14.5px;line-height:1.55;color:var(--mid);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;}
.vi-acts{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:auto;padding-top:4px;}
.vi-acts a{font:700 13.5px/1 Inter,system-ui,sans-serif;text-decoration:none;color:var(--xpl-ac);border:1.5px solid color-mix(in srgb,var(--xpl-ac) 40%,transparent);border-radius:999px;padding:8px 12px;}
.vi-acts a:hover{background:color-mix(in srgb,var(--xpl-ac) 8%,transparent);}
.vi-note{margin:34px 0 0;padding:16px 18px;background:#fff;border:1px solid #dfe6f0;border-radius:12px;color:var(--mid);font-size:15px;line-height:1.6;}
footer{text-align:center;font-size:13.5px;color:#64748b;padding:18px;} footer a{color:inherit;}
@media (max-width:600px){.vi-hero .in{padding:26px 16px 22px;}.vi-grid{grid-template-columns:1fr;}}
</style>"""


def index_card(out: Path) -> None:
    """1200 x 630 share card for /watch/: the video frames in a 4 x 2 grid under a title band."""
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), (15, 34, 60))
    d = ImageDraw.Draw(im, "RGBA")
    fb, f2 = ImageFont.truetype(FONT, 50), ImageFont.truetype(FONT, 25)
    d.text((40, 36), "How-to videos", font=fb, fill=(255, 255, 255))
    d.text((42, 104), "Short cartoon explainers for the tools on renalcarematters.com", font=f2, fill=(178, 222, 226))
    names = [v["name"] for v in VIDEOS if (REPO / v["poster"]).exists()][:8]
    tw, th, gap, x0, y0 = 270, 152, 20, 40, 170
    for i, n in enumerate(names):
        v = next(v for v in VIDEOS if v["name"] == n)
        t = Image.open(REPO / v["poster"]).convert("RGB").resize((tw, th), Image.LANCZOS)
        x, y = x0 + (i % 4) * (tw + gap), y0 + (i // 4) * (th + gap)
        mask = Image.new("L", (tw, th), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, tw, th), 12, fill=255)
        im.paste(t, (x, y), mask)
        cx, cy, r = x + tw // 2, y + th // 2, 22
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 255, 255, 235))
        d.polygon([(cx - 7, cy - 11), (cx - 7, cy + 11), (cx + 12, cy)], fill=(14, 74, 80, 255))
    f3 = ImageFont.truetype(FONT, 24)
    label = "Watch on renalcarematters.com/watch"
    d.rounded_rectangle((40, h - 78, 40 + d.textlength(label, font=f3) + 32, h - 32), radius=14, fill=(26, 107, 114, 255))
    d.text((56, h - 72), label, font=f3, fill=(255, 255, 255))
    out.parent.mkdir(parents=True, exist_ok=True)
    im.save(out, "JPEG", quality=84, optimize=True, progressive=True)


def build_index(durs: dict) -> None:
    import sys
    sys.path.insert(0, str(REPO))
    import explainer_embed as xe
    by = {v["name"]: v for v in VIDEOS if v["name"] in durs}
    groups, seen = [], set()
    for title, gd, names in GROUPS:
        ns = [n for n in names if n in by]
        seen.update(ns)
        if ns:
            groups.append((title, gd, ns))
    rest = [n for n in by if n not in seen]
    if rest:
        groups.append(("More videos", "", rest))
    secs = sum(int(m) * 60 + int(s) for m, s in (durs[n].split(":") for n in by))
    def card(n):
        v = by[n]
        short = xe.VIDEOS[n][1] if n in xe.VIDEOS else v["title"]
        ac, ac_d = (xe.VIDEOS[n][4], xe.VIDEOS[n][5]) if n in xe.VIDEOS else ("#0e4a50", "#8fd3d8")
        return (f'<div class="xpl vi-card" style="--xpl-ac:{ac};--xpl-ac-d:{ac_d}">'
                f'<a class="xpl-thumb" href="/watch/{n}" data-xpl-src="{v["video"]}" data-xpl-title="{html.escape(short)}" '
                f'aria-label="Play the video: {html.escape(short)}, {durs[n]}">'
                f'<img src="/{v["poster"]}" alt="" width="1280" height="720" loading="lazy" decoding="async">'
                f'<span class="xpl-play" aria-hidden="true">{xe.PLAY_SVG}</span><span class="xpl-dur" aria-hidden="true">{durs[n]}</span></a>'
                f'<div class="vi-body"><h3>{html.escape(short)}</h3><p class="vi-d">{html.escape(v["desc"])}</p>'
                f'<div class="vi-acts"><a href="{v["tool"]}">{html.escape(v["tool_label"])} &rarr;</a>'
                f'<a href="/watch/{n}">Video page</a>'
                f'<button type="button" class="xpl-share" aria-label="Share this video">{xe.SHARE_SVG}<span>Share</span></button></div></div></div>')
    body = "\n".join(
        f'<section class="vi-group" aria-labelledby="g{i}"><h2 id="g{i}">{html.escape(t)}</h2>'
        + (f'<p class="vi-gd">{html.escape(gd)}</p>' if gd else "")
        + '<div class="vi-grid">' + "".join(card(n) for n in ns) + "</div></section>"
        for i, (t, gd, ns) in enumerate(groups))
    url, img = f"{SITE}/watch/", f"{SITE}/images/og/watch/index.jpg"
    index_card(REPO / "images" / "og" / "watch" / "index.jpg")
    title = "How-to videos"
    desc = (f"{len(by)} short cartoon explainers for the free tools on renalcarematters.com: the Renal Care Academy, "
            "Emergency Readiness, the Drug Index and the calculators.")
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": desc, "url": url,
                         "mainEntity": {"@type": "ItemList", "itemListElement": [
                             {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/watch/{n}"}
                             for i, n in enumerate(n for _, _, ns in groups for n in ns)]}}).replace("</", "<\\/")
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Renal Care Matters</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="How-to videos: frames from the cartoon explainers">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="icon" type="image/x-icon" href="/favicon.ico">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
<script type="application/ld+json">{jsonld}</script>
{INDEX_CSS.replace("__HEADER_CSS__", HEADER_CSS)}
</head>
<body>
{site_header()}
<div class="vi-hero"><div class="in">
<span class="vi-tag">VIDEOS</span>
<h1>{title}</h1>
<p class="vi-lead">Short cartoon explainers that show how to use the free tools on this site. Tap a video to play it here. Each one also has its own page to share, and a button that opens the tool.</p>
<div class="vi-stats"><span class="vi-stat"><b>{len(by)}</b> videos</span><span class="vi-stat"><b>{round(secs / 60)}</b> minutes in all</span><span class="vi-stat">Each with a transcript</span></div>
</div></div>
<main>
{body}
<p class="vi-note">Sharing a video on Facebook, Messenger or Viber sends its video page, which shows a preview with a play button. Tapping the preview opens the video here.</p>
</main>
<footer>&copy; 2026 renalcarematters.com &middot; <a href="/terms">Terms of use</a></footer>
{xe.ASSETS}
</body>
</html>
"""
    (REPO / "watch" / "index.html").write_text(page, encoding="utf-8")
    print(f"watch/index.html  ({len(by)} videos, {round(secs / 60)} min)")


def main() -> None:
    durs = {}
    for v in VIDEOS:
        mp4 = REPO / v["video"].lstrip("/")
        if not mp4.exists():
            print("skip (no video):", v["name"]); continue
        dur = duration(mp4)
        durs[v["name"]] = dur
        img = REPO / "images" / "og" / "watch" / f"{v['name']}.jpg"
        card(v, dur, img)
        url = f"{SITE}/watch/{v['name']}"
        tr = transcript(v)
        jsonld = json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"],
                             "thumbnailUrl": f"{SITE}/images/og/watch/{v['name']}.jpg", "contentUrl": SITE + v["video"],
                             "duration": f"PT{int(dur.split(':')[0])}M{int(dur.split(':')[1])}S", "uploadDate": "2026-11-28",
                             "url": url, "inLanguage": "en"}).replace("</", "<\\/")
        page = PAGE.format(header=site_header(), header_css=HEADER_CSS, title=html.escape(v["title"]), desc=html.escape(v["desc"]), url=url,
                           img=f"{SITE}/images/og/watch/{v['name']}.jpg", vurl=SITE + v["video"], jsonld=jsonld,
                           poster=v["poster"], video=v["video"], tool=v["tool"], tool_label=html.escape(v["tool_label"]),
                           tr_block=(f'<details><summary>Read the transcript</summary><p>{tr}</p></details>' if tr else ""))
        out = REPO / "watch" / f"{v['name']}.html"
        out.parent.mkdir(exist_ok=True)
        out.write_text(page, encoding="utf-8")
        print(f"watch/{v['name']}.html  ({dur}, card {img.stat().st_size // 1000} KB)")
    build_index(durs)


if __name__ == "__main__":
    main()
