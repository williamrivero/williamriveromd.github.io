#!/usr/bin/env python3
"""What's new on renalcarematters.com (/updates, Nov 30 2026, Dr. Rivero: "a changelog or Site Updates in Connect so
visitors can keep up with site changes and updates").

Reads data/site-updates.json (one entry per change a reader would notice, newest first; edit the wording there) and writes:
  updates.html              the page, in the site shell of the Videos pages (header and menu, themes, footer)
  updates-latest.json       {"latest": date, "count": n}: the menu script marks Connect > What's new "New" for 30 days
                            after an update until the visitor opens /updates (assets/site-nav.js, markNew())
  images/og/updates.jpg     1200 x 630 share card

Same-day grouping (Dec 7 2026, Dr. Rivero: "just combine entries if same project and same date"; "no need for blow by
blow updates"): entries that share a date and a project become ONE card. The project is the entry's optional "project"
field, else the title before its first colon ("Kidney Care Finder: satellite view" -> "Kidney Care Finder"). A combined
card shows every tag its entries carry, the most common link, and a short summary: an optional hand-written one from
data["groups"] ({date, project, title?, text, link?}), else the project name and the entries' subtitles in one sentence. Keep adding
one entry per change; the grouping is automatic.

Run: python3 tools/updates/build_updates.py   (--check exits 1 when a file is stale)
"""
import datetime as dt
import html
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools" / "academy" / "explainers"))
import build_watch_pages as bw  # noqa: E402  (site shell: header, menu, themes, fonts, footer)
sys.path.insert(0, str(REPO / "tools" / "updates"))
import updates_landing as ul  # noqa: E402  (RCM landing composition: hero, release timeline panel, count tiles)

SITE = "https://renalcarematters.com"
DATA = REPO / "data" / "site-updates.json"
TAGS = {  # tag -> (css class, light bg, light text, dark text)
    "New": "n", "Improved": "i", "Clinical update": "c", "Fix": "f"}

CSS = """<style id="up-css">
.up-filter{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 6px}
.up-chip{font:700 13.5px/1 Inter,system-ui,sans-serif;border:1px solid var(--border);background:var(--card);color:var(--text-mid);border-radius:999px;padding:9px 14px;cursor:pointer}
.up-chip[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
html[data-theme~="dark"] .up-chip[aria-pressed="true"]{background:#8fd3d8;border-color:#8fd3d8;color:#0f1724}
.up-chip:focus-visible{outline:3px solid #b8860b;outline-offset:2px}
.up-month{margin:30px 0 0}
.up-month h2{font:800 22px/1.2 Inter,system-ui,sans-serif;color:var(--navy);margin:0 0 12px;letter-spacing:-.01em}
html[data-theme~="dark"] .up-month h2{color:#fff}
.up-list{list-style:none;margin:0;padding:0;border-left:2px solid var(--border);margin-left:6px}
.up-item{position:relative;padding:0 0 18px 22px}
.up-item:before{content:"";position:absolute;left:-7px;top:6px;width:12px;height:12px;border-radius:50%;background:var(--card);border:2px solid var(--teal)}
.up-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px 18px 15px;box-shadow:0 1px 3px rgba(15,30,46,.05)}
.up-meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin:0 0 6px;font:700 12.5px/1 Inter,system-ui,sans-serif;color:var(--muted)}
.up-tag{font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;border-radius:999px;padding:5px 9px}
.up-tag.n{background:#dcfce7;color:#14532d}.up-tag.i{background:#dbeafe;color:#1e3a8a}.up-tag.c{background:#fde7ef;color:#831843}.up-tag.f{background:#fef3c7;color:#713f12}
html[data-theme~="dark"] .up-tag.n{background:rgba(74,222,128,.16);color:#86efac}html[data-theme~="dark"] .up-tag.i{background:rgba(96,165,250,.16);color:#93c5fd}
html[data-theme~="dark"] .up-tag.c{background:rgba(244,114,182,.16);color:#f9a8d4}html[data-theme~="dark"] .up-tag.f{background:rgba(250,204,21,.14);color:#fde68a}
.up-card h3{font:800 17.5px/1.3 Inter,system-ui,sans-serif;margin:0 0 5px}
.up-card h3 a{color:var(--navy);text-decoration:none}.up-card h3 a:hover{text-decoration:underline}
html[data-theme~="dark"] .up-card h3 a{color:#fff}
.up-card p{margin:0;color:var(--text-mid);font-size:15.5px;line-height:1.6}
.up-go{display:inline-block;margin-top:8px;font:700 13.5px/1 Inter,system-ui,sans-serif;color:var(--teal);text-decoration:none}
.up-go:hover{text-decoration:underline}
.up-note{margin:34px 0 0;color:var(--muted);font-size:14px}
.up-item[hidden],.up-month[hidden]{display:none}
@media (max-width:600px){.up-card{padding:12px 14px 13px}.up-item{padding-left:18px}}
@media print{.up-filter{display:none}.up-card{box-shadow:none;break-inside:avoid}}
</style>"""

JS = """<script>(function(){var chips=document.querySelectorAll('.up-chip');if(!chips.length)return;
function show(t){chips.forEach(function(c){c.setAttribute('aria-pressed',c.getAttribute('data-t')===t?'true':'false')});
document.querySelectorAll('.up-item').forEach(function(li){li.hidden=!(t==='all'||(' '+li.getAttribute('data-t')+' ').indexOf(' '+t+' ')>-1)});
document.querySelectorAll('.up-month').forEach(function(m){m.hidden=!m.querySelector('.up-item:not([hidden])')});}
chips.forEach(function(c){c.addEventListener('click',function(){show(c.getAttribute('data-t'))})});})();</script>"""


TAG_ORDER = ["New", "Clinical update", "Improved", "Fix"]


def project_of(e: dict) -> str:
    if e.get("project"):
        return e["project"].strip()
    t = e["title"]
    return t.split(":", 1)[0].strip() if ":" in t else ""


def subtitle(e: dict) -> str:
    t = e["title"]
    p = project_of(e)
    if p and t.startswith(p) and ":" in t[len(p):len(p) + 2]:
        t = t[len(p):].lstrip(" :")
    return t


def group_entries(entries: list, overrides: list) -> list:
    """Merge entries with the same date and project into one card dict, keeping first-appearance order."""
    ov = {(g["date"], g["project"]): g for g in overrides}
    out, index = [], {}
    for e in entries:
        p = project_of(e)
        key = (e["date"], p)
        if p and key in index:
            out[index[key]]["items"].append(e)
            continue
        if p:
            index[key] = len(out)
        out.append({"date": e["date"], "project": p, "items": [e]})
    cards = []
    for g in out:
        items = g["items"]
        if len(items) == 1:
            e = items[0]
            cards.append({"date": e["date"], "tags": [e["tag"]], "title": e["title"], "text": e["text"],
                          "link": e.get("link", ""), "n": 1})
            continue
        tags = sorted({e["tag"] for e in items}, key=TAG_ORDER.index)
        links = [e.get("link", "") for e in items if e.get("link")]
        link = max(links, key=lambda l: (links.count(l), -len(l), -links.index(l))) if links else ""   # ties: the landing page
        o = ov.get((g["date"], g["project"]))
        if o:
            title, text, link = o.get("title") or g["project"], o["text"], o.get("link") or link
        else:
            subs = [subtitle(e) for e in items]
            shown = subs[:4]
            parts = [shown[0][:1].upper() + shown[0][1:]] + shown[1:]
            if len(subs) > len(shown):
                text = "; ".join(parts) + "; and more."
            else:
                text = "; ".join(parts[:-1]) + "; and " + parts[-1] + "."
            title = g["project"]
        cards.append({"date": g["date"], "tags": tags, "title": title, "text": text, "link": link, "n": len(items)})
    return cards


def fmt_day(d: dt.date) -> str:
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def build_card(n_new: int, latest: dt.date, out: Path) -> bytes:
    from PIL import Image, ImageDraw, ImageFont
    import io
    w, h = 1200, 630
    im = Image.new("RGB", (w, h), (244, 246, 249))
    d = ImageDraw.Draw(im, "RGBA")
    for i in range(h):  # soft mint-to-cream wash, like the site heroes
        t = i / h
        d.line([(0, i), (w, i)], fill=(int(226 + 27 * t), int(241 + 3 * t), int(238 - 4 * t)))
    bold = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
    semi = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
    # Use the locally installed Inter family on macOS; CI keeps its Linux font paths.
    mac_fonts = Path.home() / "Library" / "Fonts"
    if not Path(bold).exists() and (mac_fonts / "Inter_24pt-ExtraBold.ttf").exists():
        bold = str(mac_fonts / "Inter_24pt-ExtraBold.ttf")
    if not Path(semi).exists() and (mac_fonts / "Inter_24pt-SemiBold.ttf").exists():
        semi = str(mac_fonts / "Inter_24pt-SemiBold.ttf")
    try:
        fb, fm, fs = ImageFont.truetype(bold, 92), ImageFont.truetype(semi, 34), ImageFont.truetype(bold, 26)
    except OSError:
        fb, fm, fs = ImageFont.truetype(bw.FONT, 92), ImageFont.truetype(bw.FONT, 34), ImageFont.truetype(bw.FONT, 26)
    d.rounded_rectangle((70, 92, 70 + d.textlength("SITE UPDATES", font=fs) + 40, 140), 24, fill=(26, 107, 114, 30), outline=(26, 107, 114, 90), width=2)
    d.text((90, 101), "SITE UPDATES", font=fs, fill=(14, 74, 80))
    d.text((66, 170), "What's new", font=fb, fill=(31, 56, 100))
    d.text((70, 300), "New features and changes on renalcarematters.com,", font=fm, fill=(61, 74, 92))
    d.text((70, 346), "newest first.", font=fm, fill=(61, 74, 92))
    label = f"{n_new} updates in {latest.strftime('%B %Y')}"
    d.rounded_rectangle((70, 470, 70 + d.textlength(label, font=fs) + 44, 526), 28, fill=(31, 56, 100))
    d.text((92, 483), label, font=fs, fill=(255, 255, 255))
    # sparkle mark, the menu icon for What's new
    cx, cy = 1010, 300
    for s, a in ((150, 255), (60, 200)):
        pts = [(cx, cy - s), (cx + s * .22, cy - s * .22), (cx + s, cy), (cx + s * .22, cy + s * .22),
               (cx, cy + s), (cx - s * .22, cy + s * .22), (cx - s, cy), (cx - s * .22, cy - s * .22)]
        d.polygon(pts, fill=(212, 175, 79, a) if s > 100 else (26, 107, 114, a))
        cx, cy = 1120, 470
    d.text((w - 330, h - 52), "renalcarematters.com", font=ImageFont.truetype(semi, 24), fill=(71, 85, 105))
    # Approved Care Loop lockup (canonical PNG export, never redrawn), top left with clear space
    mark = Image.open(REPO / "brand" / "logo-horizontal-light-transparent.png").convert("RGBA")
    mark = mark.resize((round(mark.width * 62 / mark.height), 62), Image.LANCZOS)
    im.paste(mark, (66, 18), mark)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=86, optimize=True, progressive=True)
    return buf.getvalue()


def page(entries: list) -> str:
    """entries = cards from group_entries()."""
    latest = max(dt.date.fromisoformat(e["date"]) for e in entries)
    months = []
    for e in entries:
        k = e["date"][:7]
        if not months or months[-1][0] != k:
            months.append((k, []))
        months[-1][1].append(e)
    body_months = []
    nth = {}
    for k, items in months:
        d0 = dt.date.fromisoformat(k + "-01")
        lis = []
        for e in items:
            d = dt.date.fromisoformat(e["date"])
            i = nth[e["date"]] = nth.get(e["date"], -1) + 1
            cls = " ".join(TAGS[t] for t in e["tags"])
            title = html.escape(e["title"])
            link = e.get("link", "")
            h3 = f'<a href="{html.escape(link)}">{title}</a>' if link else title
            tag_html = "".join(f'<span class="up-tag {TAGS[t]}">{html.escape(t)}</span>' for t in e["tags"])
            lis.append(f'<li class="up-item" id="{ul.card_id(e, i)}" data-t="{cls}"><article class="up-card">'
                       f'<div class="up-meta">{tag_html}'
                       f'<time datetime="{e["date"]}">{fmt_day(d)}</time></div>'
                       f'<h3>{h3}</h3><p>{html.escape(e["text"])}</p>'
                       + (f'<a class="up-go" href="{html.escape(link)}">Open &rarr;</a>' if link else "")
                       + '</article></li>')
        body_months.append(f'<section class="up-month" aria-labelledby="m{k}"><h2 id="m{k}">{d0.strftime("%B %Y")}</h2>'
                           f'<ol class="up-list">{"".join(lis)}</ol></section>')
    counts = {t: sum(1 for e in entries if t in e["tags"]) for t in TAGS}
    chips = '<button type="button" class="up-chip" data-t="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" class="up-chip" data-t="{c}" aria-pressed="false">{html.escape(t)} ({counts[t]})</button>'
        for t, c in TAGS.items() if counts[t])
    hero = ul.render(entries) + "\n" + ul.counts(entries)
    main = (f'<main class="w-main" id="updates"><div class="up-filter" role="group" aria-label="Show updates">{chips}</div>'
            + "".join(body_months)
            + '<p class="up-note">Spotted something that needs fixing? Every guide has a "Report a correction" link under its '
              'Share panel, or tell us on the <a href="/review">Feedback</a> page.</p></main>')
    url, img = f"{SITE}/updates", f"{SITE}/images/og/updates.jpg"
    desc = "New features and changes on renalcarematters.com: courses, guides, the Atlas, the Academy, the Drug Reference and the calculators."
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": "What's new", "description": desc,
                         "url": url, "dateModified": latest.isoformat(),
                         "mainEntity": {"@type": "ItemList", "itemListElement": [
                             {"@type": "ListItem", "position": i + 1, "name": e["title"],
                              "url": SITE + e["link"] if e.get("link", "").startswith("/") else url}
                             for i, e in enumerate(entries)]}}).replace("</", "<\\/")
    meta = f"""<title>What's new · Renal Care Matters</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="What's new · Renal Care Matters">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="What's new on renalcarematters.com">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="What's new · Renal Care Matters">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{jsonld}</script>"""
    sys.path.insert(0, str(REPO))
    import hero_title   # the landing-page title treatment (also written by patch_hero_wash.py)
    tcss = f'<style id="hx-title-css">{hero_title.css("updates.html")}</style>\n'
    from tools.brand.identity import version_identity_links
    return version_identity_links(bw.shell("updates.html", meta, CSS + "\n" + tcss + ul.head_tags(), hero + "\n" + main, JS))


def main() -> int:
    check = "--check" in sys.argv
    data = json.loads(DATA.read_text(encoding="utf-8"))
    entries = data["entries"]
    for e in entries:
        assert e["tag"] in TAGS, f"unknown tag {e['tag']!r} in {e['title']!r}"
        dt.date.fromisoformat(e["date"])
    # "hidden": true keeps an entry in the data but off the page (e.g. Rx Check while Dr. Rivero checks it, Dec 7 2026)
    entries = [e for e in entries if not e.get("hidden")]
    entries = sorted(entries, key=lambda e: e["date"], reverse=True)   # stable: keeps the file's order within a day
    for g in data.get("groups", []):
        dt.date.fromisoformat(g["date"])
        assert g.get("project") and g.get("text"), f"group needs project and text: {g!r}"
    cards = group_entries(entries, data.get("groups", []))
    latest = cards[0]["date"]
    n_month = sum(1 for e in cards if e["date"][:7] == latest[:7])
    out = {REPO / "updates.html": page(cards).encode("utf-8"),
           REPO / "about" / "whats-new.html": page(cards).encode("utf-8"),
           REPO / "updates-latest.json": (json.dumps({"latest": latest, "count": len(cards)}) + "\n").encode("utf-8"),
           REPO / "images" / "og" / "updates.jpg": build_card(n_month, dt.date.fromisoformat(latest), None)}
    stale = [p for p, b in out.items() if not p.exists() or p.read_bytes() != b]
    if check:
        if stale:
            print("stale:", ", ".join(str(p.relative_to(REPO)) for p in stale))
            return 1
        return 0
    for p, b in out.items():
        if p in stale:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
    print(f"updates: {len(entries)} entries in {len(cards)} cards, latest {latest}; wrote {len(stale)} file(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
