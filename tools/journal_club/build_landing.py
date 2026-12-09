#!/usr/bin/env python3
"""Journal Club landing page, "Option B" layout (Dec 2 2026, Dr. Rivero).

Reads every <a class="jc-item"> tile in the #latest section of journal-club/index.html (the tiles are the
source of truth: add a new jc-item for each new appraisal anywhere between the JC-LANDING markers, or in
the old list), sorts them newest first by date (ties keep their current order), assigns each a broad
topic (data-topic), and rewrites the block between <!-- JC-LANDING-START --> / <!-- JC-LANDING-END -->:
a left sidebar (instant filter, Topics, What the labels mean, Appraise it yourself first) and the reading
list (the newest appraisal as a featured card, the rest as compact rows under month headings).
All markup is server-rendered; the inline script only filters. CSS lives in <style id="jc-landing-css">.

Idempotent: a second run changes nothing.  Usage: python3 tools/journal_club/build_landing.py [--check]
"""
from __future__ import annotations

import html
import re
import sys
from datetime import date
from pathlib import Path
from landing_composition import render as render_composition

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "journal-club" / "index.html"
START, END = "<!-- JC-LANDING-START -->", "<!-- JC-LANDING-END -->"

# Broad topic groups, in sidebar order. Keys are the tile's .jc-cat text (unescaped).
TOPICS = [
    ("dialysis", "Dialysis", ["Dialysis", "Potassium & dialysis", "Dialysis access & policy", "Pediatric dialysis"]),
    ("glomerular", "Glomerular disease", ["Glomerular disease", "IgA nephropathy", "ANCA vasculitis",
                                           "Lupus nephritis", "Complement therapy"]),
    ("ckd", "CKD & diabetes", ["Diabetic kidney disease", "CKD progression", "Uremic toxins", "Heart and kidney"]),
    ("bp", "Blood pressure", ["Hypertension", "Hypertension & CKD"]),
    ("aki", "AKI & critical care", ["Critical care nephrology", "Contrast and the kidney"]),
    ("sodium", "Sodium & water", ["Hyponatremia", "Water balance"]),
    ("tests", "Kidney function tests", ["Kidney function", "Kidney function testing"]),
    ("transplant", "Transplantation", ["Transplantation"]),
    ("genetics", "Genetics", ["Congenital kidney disease"]),
]
OTHER = ("other", "Other")
CAT2TOPIC = {c.lower(): k for k, _, cats in TOPICS for c in cats}
VERDICT_ORDER = ["chg", "inf", "pro", "hyp", "ew"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
MONTH_NAMES = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
               "October", "November", "December"]

SEARCH_SVG = ('<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" '
              'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/>'
              '<path d="m20 20-3.5-3.5"/></svg>')


def text(s: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def parse_date(s: str) -> date:
    m = re.match(r"([A-Za-z]{3})[a-z]*\.?\s+(\d{1,2}),\s*(\d{4})", s.strip())
    if not m:
        raise SystemExit(f"build_landing: cannot read the date {s!r}")
    return date(int(m.group(3)), MONTHS.index(m.group(1).title()) + 1, int(m.group(2)))


def parse_tile(a: str) -> dict:
    """Read one tile, in the original hand-written form or the form this script writes."""
    def one(rx, what, flags=re.S):
        m = re.search(rx, a, flags)
        if not m:
            raise SystemExit(f"build_landing: tile without {what}:\n{a[:300]}")
        return m
    t = {}
    cls = one(r'<a class="([^"]*)"', "class").group(1).split()
    t["extra"] = [c for c in cls if c not in ("jc-item", "jcl-feat")]
    t["href"] = one(r'\shref="([^"]*)"', "href").group(1)
    img = one(r"<img\b[^>]*>", "thumbnail").group(0)
    t["src"] = re.search(r'\ssrc="([^"]*)"', img).group(1)
    alt = re.search(r'\salt="([^"]*)"', img)
    t["alt"] = alt.group(1) if alt else ""
    m = one(r'<span class="vd (\w+)">(.*?)</span>', "verdict badge")
    t["vd"], t["vdtext"] = m.group(1), m.group(2)
    m = re.search(r'<span class="jcl-date">(.*?)</span>.*?<span class="jcl-design">(.*?)</span>', a, re.S)
    if not m:  # original form: <div class="jc-meta"><span class="vd">..</span><span>date</span><span>design</span>
        m = one(r'<span class="vd \w+">.*?</span>\s*<span>(.*?)</span>\s*<span>(.*?)</span>', "date and design")
    t["date"], t["design"] = m.group(1), m.group(2)
    t["cat"] = re.sub(r'<span class="jcl-new">.*?</span>', "", one(r'<div class="jc-cat">(.*?)</div>', "category").group(1))
    t["title"] = one(r"<h[23]\b[^>]*>(.*?)</h[23]>", "title").group(1)
    m = re.search(r"<p\b[^>]*>(.*?)</p>", a, re.S)
    t["summary"] = m.group(1) if m else ""
    t["d"] = parse_date(text(t["date"]))
    t["topic"] = CAT2TOPIC.get(text(t["cat"]).lower(), OTHER[0])
    return t


def tile_html(t: dict, feat: bool) -> str:
    cls = " ".join(["jc-item"] + (["jcl-feat"] if feat else []) + t["extra"])
    h = "h2" if feat else "h3"
    new = '<span class="jcl-new">Newest · </span>' if feat else ""
    return (f'      <a class="{cls}" href="{t["href"]}" data-topic="{t["topic"]}" data-vd="{t["vd"]}">\n'
            f'        <img class="thumb" src="{t["src"]}" alt="{t["alt"]}" width="120" height="120" loading="lazy" decoding="async">\n'
            f'        <div class="jcl-body">\n'
            f'          <span class="vd {t["vd"]}">{t["vdtext"]}</span>\n'
            f'          <div class="jc-cat">{new}{t["cat"]}</div>\n'
            f'          <{h} class="jcl-title">{t["title"]}</{h}>\n'
            f'          <p class="jcl-sum">{t["summary"]}</p>\n'
            f'          <div class="jcl-when"><span class="jcl-date">{t["date"]}</span> · <span class="jcl-design">{t["design"]}</span></div>\n'
            f'        </div>\n'
            f'      </a>')


def verdict_meanings(s: str) -> dict:
    sec = re.search(r'<section class="jc-sec" id="verdicts">(.*?)</section>', s, re.S)
    if not sec:
        raise SystemExit("build_landing: #verdicts section not found")
    out = {}
    for m in re.finditer(r'<span class="vd (\w+)">(.*?)</span>\s*<p>(.*?)</p>', sec.group(1), re.S):
        body = m.group(3).strip()
        first = re.match(r"(.+?\.)(\s|$)", body, re.S)
        out[m.group(1)] = (m.group(2), first.group(1) if first else body)
    missing = [v for v in VERDICT_ORDER if v not in out]
    if missing:
        raise SystemExit(f"build_landing: #verdicts lacks {missing}")
    return out


def checklist_questions(s: str) -> list[str]:
    sec = re.search(r'<section class="jc-sec" id="appraise">(.*?)</section>', s, re.S)
    qs = re.findall(r"<h3>\d+\s*·\s*(.*?)</h3>", sec.group(1)) if sec else []
    if len(qs) < 4:
        raise SystemExit("build_landing: could not read the four checklist questions in #appraise")
    return qs


def build_block(tiles: list[dict], s: str) -> str:
    n = len(tiles)
    meanings = verdict_meanings(s)
    qs = checklist_questions(s)
    counts = {}
    for t in tiles:
        counts[t["topic"]] = counts.get(t["topic"], 0) + 1
    vcounts = {}
    for t in tiles:
        vcounts[t["vd"]] = vcounts.get(t["vd"], 0) + 1

    topics = [("", "All topics", n)] + [(k, lab, counts.get(k, 0)) for k, lab, _ in TOPICS]
    if counts.get(OTHER[0]):
        topics.append((OTHER[0], OTHER[1], counts[OTHER[0]]))
    tbtn = "\n".join(
        f'        <li><button type="button" class="jcl-tbtn" data-topic="{k}" aria-pressed="{"true" if not k else "false"}">'
        f'<span>{lab}</span><span class="jcl-n" data-n="{k or "*"}">{c}</span></button></li>'
        for k, lab, c in topics)
    vbtn = "\n".join(
        f'        <li><button type="button" class="jcl-vbtn" data-vd="{v}" aria-pressed="false">'
        f'<span class="vd {v}">{meanings[v][0]}</span><span class="jcl-n" data-vn="{v}">{vcounts.get(v, 0)}</span>'
        f'<span class="jcl-mean">{meanings[v][1]}</span></button></li>'
        for v in VERDICT_ORDER)

    groups, order = {}, []
    for t in tiles:
        key = (t["d"].year, t["d"].month)
        if key not in groups:
            groups[key] = []
            order.append(key)
        groups[key].append(t)
    parts = []
    first = True
    for key in order:
        g = groups[key]
        only_feat = ' data-only-feat="1"' if first and len(g) == 1 else ""
        label = f"{MONTH_NAMES[key[1] - 1]} {key[0]}"
        rows = []
        for t in g:
            rows.append(tile_html(t, first))
            first = False
        parts.append(f'    <section class="jcl-month" aria-label="{label}"{only_feat}>\n'
                     f'      <h3 class="jcl-mh">{label}</h3>\n' + "\n".join(rows) + "\n    </section>")

    q = " · ".join(qs)
    return f"""{START}
<div class="jcl" id="jcl">
  <aside class="jcl-side" aria-label="Find an appraisal">
    <div class="jcl-filter">
      <label class="jcl-vh" for="jcl-q">Filter appraisals</label>
      {SEARCH_SVG}
      <input type="search" id="jcl-q" placeholder="Filter appraisals" autocomplete="off" spellcheck="false">
    </div>
    <div class="jcl-box jcl-tbox">
      <h3 class="jcl-bh" id="jcl-topics-h">Topics</h3>
      <ul class="jcl-topics" aria-labelledby="jcl-topics-h">
{tbtn}
      </ul>
    </div>
    <div class="jcl-box jcl-vbox">
      <h3 class="jcl-bh" id="jcl-vd-h">What the labels mean</h3>
      <ul class="jcl-vds" aria-labelledby="jcl-vd-h">
{vbtn}
      </ul>
    </div>
    <div class="jcl-box jcl-appraise">
      <h3 class="jcl-bh">Appraise it yourself first</h3>
      <p>{q}</p>
      <a class="jcl-pill" href="#appraise">Open the checklist</a>
      <a class="jcl-link" href="#method">How we appraise, in eight steps</a>
    </div>
  </aside>
  <div class="jcl-main">
    <p class="jcl-count" role="status" aria-live="polite">{n} appraisals</p>
    <div class="jcl-empty" hidden><p>No appraisal matches these filters.</p><button type="button" class="jcl-clear">Clear filters</button></div>
    <div class="jcl-list">
{chr(10).join(parts)}
    </div>
  </div>
</div>
{JS}
{END}"""


CSS = r"""<style id="jc-landing-css">
.jcl{display:flex;flex-wrap:wrap;gap:28px;align-items:flex-start;margin-top:22px}
.jcl-side{flex:1 1 280px;max-width:320px;display:flex;flex-direction:column;gap:16px;min-width:0}
.jcl-main{flex:999 1 560px;min-width:0}
.jcl-vh{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.jcl-filter{position:sticky;top:56px;z-index:5;background:var(--bg);padding:10px 0;margin:-10px 0}
.jcl-side{align-self:stretch}
.jcl-filter svg{position:absolute;left:14px;top:14px;color:var(--muted);pointer-events:none}
.jcl-filter input{width:100%;box-sizing:border-box;height:48px;padding:0 14px 0 44px;border:1px solid #cfd6e1;border-radius:14px;background:var(--card);color:var(--text);font:500 16px/1 Manrope,system-ui,sans-serif}
.jcl-filter input::placeholder{color:var(--muted);opacity:1}
.jcl-filter input:focus{outline:3px solid rgba(75,50,128,.35);outline-offset:1px;border-color:var(--purple)}
.jcl-box{background:var(--card);border:1px solid #e5e7eb;border-radius:16px;padding:14px}
.jcl-bh{font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--purple);margin:2px 4px 10px}
.jcl-topics,.jcl-vds{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:4px}
.jcl-tbtn,.jcl-vbtn{width:100%;min-height:44px;display:flex;align-items:center;justify-content:space-between;gap:10px;text-align:left;border:1px solid transparent;border-radius:12px;background:transparent;color:var(--text);font:700 15px/1.25 Manrope,system-ui,sans-serif;padding:8px 10px;cursor:pointer}
.jcl-tbtn:hover,.jcl-vbtn:hover{background:var(--soft)}
.jcl-tbtn:focus-visible,.jcl-vbtn:focus-visible,.jcl-clear:focus-visible,.jcl-pill:focus-visible{outline:3px solid var(--purple);outline-offset:2px}
.jcl-tbtn[aria-pressed="true"]{background:var(--purple);color:#fff}
.jcl-n{font:800 12.5px/1 Inter,system-ui,sans-serif;min-width:28px;text-align:center;padding:5px 7px;border-radius:999px;background:var(--soft);color:var(--text-mid)}
.jcl-tbtn[aria-pressed="true"] .jcl-n{background:rgba(255,255,255,.2);color:#fff}
.jcl-vbtn{flex-wrap:wrap;align-items:center;padding:10px}
.jcl-vbtn .vd{font-size:11px;padding:6px 10px}
.jcl-mean{flex:1 0 100%;font:500 13.5px/1.45 Manrope,system-ui,sans-serif;color:var(--text-mid)}
.jcl-vbtn[aria-pressed="true"]{border-color:var(--purple);background:var(--lpurple);box-shadow:inset 3px 0 0 var(--purple)}
.jcl-appraise{background:var(--lpurple);border-color:rgba(75,50,128,.25)}
.jcl-appraise p{margin:0 4px 12px;color:var(--text-mid);font:600 14.5px/1.5 Manrope,system-ui,sans-serif}
.jcl-pill{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:var(--purple);color:#fff;font:800 14px/1 Inter,system-ui,sans-serif;text-decoration:none;margin:0 4px}
.jcl-link{display:inline-flex;align-items:center;min-height:44px;margin:4px 4px 0;color:var(--purple);font:700 14px/1.3 Inter,system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px}
.jcl-count{margin:0 0 12px;font:700 14px/1.3 Inter,system-ui,sans-serif;color:var(--muted)}
.jcl-empty{border:1px dashed #cfd6e1;border-radius:16px;padding:22px;text-align:center;background:var(--card);margin:0 0 14px}
.jcl-empty p{margin:0 0 12px;color:var(--text-mid);font-size:16px}
.jcl-empty[hidden]{display:none}
.jcl-clear{min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--purple);background:transparent;color:var(--purple);font:800 14px/1 Inter,system-ui,sans-serif;cursor:pointer}
.jcl-month{display:flex;flex-direction:column;gap:10px;margin:0 0 22px}
.jcl-mh{order:1;font:800 13px/1 Inter,system-ui,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);margin:4px 2px 2px;padding-bottom:8px;border-bottom:1px solid #e5e7eb}
.jcl .jc-item{order:2;display:grid;grid-template-columns:84px minmax(0,1fr)!important;gap:14px;align-items:start;background:var(--card);border:1px solid #e5e7eb;border-radius:14px;padding:12px;text-decoration:none;color:inherit;transition:box-shadow .15s,transform .15s}
.jcl .jc-item:hover{box-shadow:0 8px 22px rgba(15,30,46,.10);transform:translateY(-1px)}
.jcl .jc-item:focus-visible{outline:3px solid var(--purple);outline-offset:2px}
.jcl .jc-item img.thumb{width:84px;height:84px;border-radius:12px;object-fit:cover;display:block;padding:0;min-height:0;border:1px solid #e5e7eb;background:#efe9fb}
.jcl-body{min-width:0;display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px}
.jcl-body>*{flex:0 0 100%;order:5}
.jcl-body>.vd{flex:0 0 auto;order:1;font-size:11px;padding:5px 9px}
.jcl .jc-cat{flex:1 1 auto;order:2;min-width:0;margin:0;font:800 11.5px/1.3 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--purple)}
.jcl-new{display:none}
.jcl .jcl-title{order:3;font:800 16.5px/1.32 Inter,system-ui,sans-serif;color:var(--navy);margin:2px 0 0;letter-spacing:-.005em}
.jcl-sum{display:none}
.jcl-when{order:4;font:600 13px/1.4 Manrope,system-ui,sans-serif;color:var(--muted)}
/* Featured: the newest appraisal, while no filter is active */
.jcl:not(.is-filt) .jcl-feat{order:0;grid-template-columns:280px minmax(0,1fr)!important;gap:22px;padding:16px;border-radius:18px;border-color:rgba(75,50,128,.3);box-shadow:0 6px 20px rgba(75,50,128,.08);margin-bottom:8px}
.jcl:not(.is-filt) .jcl-feat img.thumb{width:280px;height:280px;border-radius:14px}
.jcl:not(.is-filt) .jcl-feat .jcl-body{gap:10px 12px;align-self:center}
.jcl:not(.is-filt) .jcl-feat .jcl-new{display:inline}
.jcl:not(.is-filt) .jcl-feat .jc-cat{flex:0 0 100%;order:1;font-size:12.5px}
.jcl:not(.is-filt) .jcl-feat .jcl-title{order:2;font-size:clamp(21px,2.4vw,26px);line-height:1.22;margin:0}
.jcl:not(.is-filt) .jcl-feat .jcl-sum{display:block;order:3;margin:0 0 4px;color:var(--text-mid);font-size:16px;line-height:1.55}
.jcl:not(.is-filt) .jcl-feat .vd{order:4}
.jcl:not(.is-filt) .jcl-feat .jcl-when{flex:1 1 auto;order:5}
.jcl:not(.is-filt) .jcl-month[data-only-feat] .jcl-mh{display:none}
@media screen{.jcl .is-out{display:none!important}}
html[data-theme~="dark"] .jcl-box,html[data-theme~="dark"] .jcl .jc-item,html[data-theme~="dark"] .jcl-mh,html[data-theme~="dark"] .jcl .jc-item img.thumb{border-color:var(--border)}
@media (max-width:600px){.jcl-filter{position:relative;margin:0;padding:0}}
@media print{.jcl-filter{position:static}}
html[data-theme~="dark"] .jcl-filter input,html[data-theme~="dark"] .jcl-empty{border-color:#40506b}
html[data-theme~="dark"] .jcl .jcl-title{color:#fff}
html[data-theme~="dark"] .jcl .jc-cat,html[data-theme~="dark"] .jcl-bh{color:#c9b6f2}
html[data-theme~="dark"] .jcl-tbtn[aria-pressed="true"],html[data-theme~="dark"] .jcl-pill{background:#b9a3e3;color:#1d1932}
html[data-theme~="dark"] .jcl-tbtn[aria-pressed="true"] .jcl-n{background:rgba(29,25,50,.18);color:#1d1932}
html[data-theme~="dark"] .jcl-link,html[data-theme~="dark"] .jcl-clear{color:#d6c8f5}
html[data-theme~="dark"] .jcl-appraise{border-color:rgba(185,163,227,.3)}
html[data-theme~="dark"] .jcl:not(.is-filt) .jcl-feat{border-color:rgba(185,163,227,.35);box-shadow:none}
@media (max-width:900px){
 .jcl{gap:16px}
 .jcl-side{max-width:none;flex-basis:100%;gap:12px;display:contents}
 .jcl-side>*,.jcl-main{flex:1 1 100%;min-width:0}
 .jcl-filter{order:1}.jcl-tbox{order:2}.jcl-main{order:3}.jcl-vbox{order:4}.jcl-appraise{order:5}
 .jcl-box{padding:12px}
 .jcl-topics{flex-direction:row;overflow-x:auto;gap:8px;padding:2px 2px 6px;margin:0 -2px;scroll-snap-type:x proximity;-webkit-overflow-scrolling:touch}
 .jcl-topics li{flex:0 0 auto;scroll-snap-align:start}
 .jcl-tbtn{width:auto;white-space:nowrap;border:1px solid #cfd6e1;border-radius:999px;padding:6px 8px 6px 14px}
 html[data-theme~="dark"] .jcl-tbtn{border-color:#40506b}
 .jcl-tbtn[aria-pressed="true"]{border-color:transparent}
 .jcl-vds{flex-direction:row;overflow-x:auto;gap:8px;padding:2px 2px 6px;margin:0 -2px;scroll-snap-type:x proximity}
 .jcl-vds li{flex:0 0 262px;scroll-snap-align:start;display:flex}
 .jcl-vbtn{border:1px solid #e5e7eb;align-content:flex-start}
 html[data-theme~="dark"] .jcl-vbtn{border-color:var(--border)}
 .jcl-mean{font-size:13px}
}
@media (max-width:640px){
 .jcl:not(.is-filt) .jcl-feat{grid-template-columns:1fr!important;gap:14px}
 .jcl:not(.is-filt) .jcl-feat img.thumb{width:100%;height:auto;max-height:240px;aspect-ratio:16/10}
 .jcl .jc-item{grid-template-columns:72px minmax(0,1fr)!important;gap:12px}
 .jcl .jc-item img.thumb{width:72px;height:72px}
}
@media (min-width:641px) and (max-width:900px){.jcl:not(.is-filt) .jcl-feat{grid-template-columns:220px minmax(0,1fr)!important}.jcl:not(.is-filt) .jcl-feat img.thumb{width:220px;height:220px}}
@media print{.jcl-side,.jcl-empty,.jcl-count{display:none!important}.jcl-main{flex-basis:100%}.jcl .jc-item{break-inside:avoid}}
</style>"""

JS = r"""<script id="jc-landing-js">(function(){var root=document.getElementById('jcl');if(!root)return;
var q=root.querySelector('#jcl-q'),items=[].slice.call(root.querySelectorAll('.jc-item')),months=[].slice.call(root.querySelectorAll('.jcl-month')),
tb=[].slice.call(root.querySelectorAll('.jcl-tbtn')),vb=[].slice.call(root.querySelectorAll('.jcl-vbtn')),
cnt=root.querySelector('.jcl-count'),empty=root.querySelector('.jcl-empty'),N=items.length,topic='',vd='';
var hay=items.map(function(a){return a.textContent.replace(/\s+/g,' ').toLowerCase();});
function words(){return (q.value||'').toLowerCase().trim().split(/\s+/).filter(Boolean);}
function hit(i,w,t,v){if(t&&items[i].getAttribute('data-topic')!==t)return false;if(v&&items[i].getAttribute('data-vd')!==v)return false;
 for(var k=0;k<w.length;k++)if(hay[i].indexOf(w[k])<0)return false;return true;}
function run(){var w=words(),shown=0,filt=!!(w.length||topic||vd);
 items.forEach(function(a,i){var ok=hit(i,w,topic,vd);if(ok)shown++;if(a.classList.contains('is-out')===ok)a.classList.toggle('is-out',!ok);});
 months.forEach(function(m){var any=m.querySelector('.jc-item:not(.is-out)');m.classList.toggle('is-out',!any);});
 root.classList.toggle('is-filt',filt);
 cnt.textContent=filt?(shown+' of '+N+' match'):(N+' appraisals');empty.hidden=shown>0;
 tb.forEach(function(b){var t=b.getAttribute('data-topic'),c=0;items.forEach(function(a,i){if(hit(i,w,t,vd))c++;});var n=b.querySelector('.jcl-n');if(n.textContent!==String(c))n.textContent=c;});
 vb.forEach(function(b){var v=b.getAttribute('data-vd'),c=0;items.forEach(function(a,i){if(hit(i,w,topic,v))c++;});var n=b.querySelector('.jcl-n');if(n.textContent!==String(c))n.textContent=c;});}
tb.forEach(function(b){b.addEventListener('click',function(){topic=b.getAttribute('data-topic');tb.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});run();});});
vb.forEach(function(b){b.addEventListener('click',function(){var v=b.getAttribute('data-vd');vd=(vd===v)?'':v;vb.forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-vd')===vd?'true':'false');});run();});});
q.addEventListener('input',run);
root.querySelector('.jcl-clear').addEventListener('click',function(){q.value='';topic='';vd='';tb.forEach(function(x){x.setAttribute('aria-pressed',x.getAttribute('data-topic')===''?'true':'false');});vb.forEach(function(x){x.setAttribute('aria-pressed','false');});run();q.focus();});
if(q.value)run();})();</script>"""


def main() -> int:
    s = PAGE.read_text(encoding="utf-8")
    o = s
    if START in s:
        a, b = s.index(START), s.index(END) + len(END)
        region = s[a:b]
    else:  # first run: the original list
        sec = re.search(r'<section class="jc-sec" id="latest">.*?</section>', s, re.S)
        if not sec:
            raise SystemExit("build_landing: #latest section not found")
        lst = re.search(r'\n?[ \t]*<div class="jc-list">.*\n[ \t]*</div>\n(?=\s*</section>)', sec.group(0), re.S)
        if not lst:
            raise SystemExit("build_landing: .jc-list not found in #latest")
        a, b = sec.start() + lst.start(), sec.start() + lst.end()
        region = s[a:b]
    raw = re.findall(r'<a class="jc-item[^"]*".*?</a>', region, re.S)
    if not raw:
        raise SystemExit("build_landing: no jc-item tiles found")
    tiles = [parse_tile(x) for x in raw]
    seen = set()
    for t in tiles:
        if t["href"] in seen:
            raise SystemExit(f"build_landing: duplicate tile {t['href']}")
        seen.add(t["href"])
    tiles = [t for _, t in sorted(enumerate(tiles), key=lambda p: (-p[1]["d"].toordinal(), p[0]))]
    block = build_block(tiles, s)
    if START in s:
        s = s[:a] + block + s[b:]
    else:
        s = s[:a] + "\n" + block + "\n" + s[b:]
    # CSS: replace in place, else put it before jc-order-css (so finalize.py's jc-hero-css stays last in <head>)
    if '<style id="jc-landing-css">' in s:
        s = re.sub(r'<style id="jc-landing-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    elif '<style id="jc-order-css">' in s:
        s = s.replace('<style id="jc-order-css">', CSS + '\n<style id="jc-order-css">', 1)
    else:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    s = render_composition(s, tiles, TOPICS)
    others = [t for t in tiles if t["topic"] == OTHER[0]]
    if others:
        print("build_landing: categories filed under Other:", sorted({text(t["cat"]) for t in others}))
    if s == o:
        print(f"build_landing: no change ({len(tiles)} appraisals)")
        return 0
    if "--check" in sys.argv:
        print("build_landing: journal-club/index.html is stale")
        return 1
    PAGE.write_text(s, encoding="utf-8")
    print(f"build_landing: updated journal-club/index.html ({len(tiles)} appraisals)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
