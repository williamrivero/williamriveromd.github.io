#!/usr/bin/env python3
"""Handouts landing page /downloads/ and the "Prepare & print" tool /downloads/prepare (Dec 1 2026, Dr. Rivero).

Dr. Rivero: a landing page for the patient handouts "formatted like the other main section landing pages", with an intro
and explanations; then "Infuse with tools before printing, e.g. if the clinician wants to annotate and add notes before
sending to print."

Reads
  guides/index.html            the Downloads tiles (data-section="download"): title, teaser, href, data-tags, data-text
  docs/handouts/NEW-TILES.md   new handouts written up for the index (title, teaser, tags); shown only when published
  data/handouts.json           per-slug overrides (edit this): category, audience, published, featured, title, desc, guide
  downloads/<slug>.html        each companion's own meta: description, "Last reviewed" date, languages, its guide (the QR)
  downloads/<slug>.pdf         page count (pdfinfo) and fillable yes/no (AcroForm fields, pypdf)
Writes
  downloads/index.html                 the landing page (generated: never hand-edit)
  downloads/prepare.html               the Prepare & print tool page (noindex)
  assets/handout-prepare.<hash>.js     fingerprinted copy of assets/handout-prepare.js (old copies pruned)
  assets/handout-booklet.<hash>.js     fingerprinted copy of assets/handout-booklet.js: the cards' Print booklet button
                                       (portrait PDFs of 3+ pages; folded A4 or Letter booklet made in the browser)
  images/og/handouts.jpg               1200 x 630 share card (typeset)
  images/downloads/<name>.webp         first-page thumbnails, only where one is missing (240 px wide, pdftoppm);
                                       --refresh-thumbs remakes all of them from the current PDFs; src carries ?v=<hash>
Then the page gets the section-hero color wash and title (patch_hero_wash.py) and the menu script (patch_site_nav.py)
in memory, so --check compares the final bytes.

  python3 tools/handouts/build_handouts_index.py           # build
  python3 tools/handouts/build_handouts_index.py --check   # exit 1 if a file is stale (writes nothing)
"""

# Shared fingerprint retention (also supports direct script execution).
import sys as _retention_sys
from pathlib import Path as _RetentionPath
_retention_sys.path.insert(0, str(_RetentionPath(__file__).resolve().parents[2]))
from tools.asset_retention import prune_asset, may_prune
import datetime as dt
import hashlib
import html
import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO))
sys.path.insert(0, str(REPO / "tools" / "academy" / "explainers"))
import build_watch_pages as bw  # noqa: E402  (site shell: header and menu, themes, fonts, footer)
import patch_hero_wash as phw  # noqa: E402
import patch_site_nav as psn  # noqa: E402
import patch_share_slot as pss  # noqa: E402
from tools.handouts import landing_composition as lc
from tools.handouts import handout_pages as hp
from tools.handouts import packet_page as pk  # Dec 23 2026: several handouts in one PDF (/downloads/packet)
import explainer_embed as xe  # noqa: E402  (cartoon explainer thumbnail card + video lightbox)

SITE = "https://renalcarematters.com"
DL = REPO / "downloads"
DATA = REPO / "data" / "handouts.json"
NEW_TILES = REPO / "docs" / "handouts" / "NEW-TILES.md"
JS_SRC = REPO / "assets" / "handout-prepare.js"
BK_SRC = REPO / "assets" / "handout-booklet.js"   # Print booklet (Dec 11 2026): folded A4/Letter booklets, made in the browser
BOOKLET_MIN = 3                                    # fewer pages gain nothing from folding
PDFJS = "/assets/vendor/pdfjs-4.10.38"
PDFLIB = "/assets/vendor/pdf-lib-1.17.1/pdf-lib.min.js"

CATS = [  # key, label, one line. Dec 16 2026 (William): filed from a patient's point of view; Logs holds only blank logs.
    ("basics", "Start here: CKD basics", "New to kidney disease? Your first-visit roadmap, your CKD stage, your lab results, your care plan and the common mistakes to avoid."),
    ("conditions", "Kidney conditions & tests", "Specific conditions and complications, and what to expect from a test: anemia, lupus, stones, bones, pregnancy, symptoms, a biopsy, recovery after AKI."),
    ("diet", "Diet & nutrition", "Food guides, swaps, meal plans and fluid limits built around Filipino kitchens, plus staying active."),
    ("medicines", "Medicines & safety", "Medicines, home injections (EPO, insulin), supplements, vaccines and what to avoid."),
    ("dialysis", "Dialysis & transplant", "Choosing a treatment, hemodialysis, peritoneal dialysis, the access, travel, and kidney transplant and donation."),
    ("logs", "Logs & trackers", "Blank logs and records to fill in at home and bring to every visit."),
    ("emergencies", "Emergencies & disasters", "What to do when dialysis is missed, a typhoon hits or a warning sign appears."),
    ("support", "Work, money & family", "PhilHealth and coverage forms, going back to work, talking to your employer, and caring for a family member."),
    ("comics", "Comics for kids and families", "Illustrated Bato and Friends comics to read with children: what is happening in the body, and what helps."),
    ("staff", "Staff & quality", "Forms and references for dialysis units: quality, surveys, codes and vaccines."),
]
CAT_LABEL = {k: v for k, v, _ in CATS}
AUD = {"patients": "Patients & caregivers", "clinicians": "Clinicians", "staff": "Dialysis staff"}
LANGS = [("en", "English"), ("tl", "Tagalog"), ("ceb", "Cebuano"), ("kap", "Kapampangan")]
LANG_SHORT = {"en": "EN", "tl": "TL", "ceb": "CEB", "kap": "KAP"}
MONTHS = "January February March April May June July August September October November December".split()


# ---------------------------------------------------------------- data
def tiles():
    """Downloads tiles on guides/index.html, in page order."""
    s = (REPO / "guides" / "index.html").read_text(encoding="utf-8")
    i = s.find('id="sec-downloads"')
    blk = s[i:s.find("<!-- LIBRARY OUTRO", i)] if i >= 0 else ""
    out = []
    for m in re.finditer(r'<a href="([^"]+)" class="guide-tile[^"]*"[^>]*?data-tags="([^"]*)"(?:[^>]*?data-text="([^"]*)")?[^>]*>(.*?)</a>', blk, re.S):
        href, tags, text, inner = m.groups()
        t = re.search(r'tile-title">(.*?)</div>', inner, re.S)
        z = re.search(r'tile-teaser">(.*?)</div>', inner, re.S)
        slug = href.rsplit("/", 1)[-1].rsplit(".", 1)[0]
        out.append({"slug": slug, "href": href, "tags": tags.split(), "keywords": html.unescape(text or ""),
                    "title": html.unescape(re.sub(r"<[^>]+>", "", t.group(1))).strip() if t else slug,
                    "teaser": html.unescape(re.sub(r"<[^>]+>", "", z.group(1))).strip() if z else "", "on_index": True})
    return out


def new_tiles():
    """Rows of the table in docs/handouts/NEW-TILES.md (not on the index yet)."""
    if not NEW_TILES.exists():
        return []
    out = []
    kw = {}
    s = NEW_TILES.read_text(encoding="utf-8")
    for m in re.finditer(r'<a href="\.\./downloads/([^"]+)\.pdf"[^>]*data-text="([^"]*)"', s):
        kw[m.group(1)] = html.unescape(m.group(2))
    for line in s.splitlines():
        m = re.match(r"\|\s*\d+\s*\|\s*`downloads/([^`]+)\.pdf`\s*\|\s*(.*?)\s*\|\s*(.*?)\s*\|\s*`[^`]*`\s*\|\s*(.*?)\s*\|\s*$", line)
        if not m:
            continue
        slug, title, teaser, chips = m.groups()
        tags = re.search(r"tags `([^`]*)`", chips)
        out.append({"slug": slug, "href": f"../downloads/{slug}.pdf", "tags": tags.group(1).split() if tags else [],
                    "keywords": kw.get(slug, ""), "title": title, "teaser": teaser, "on_index": False})
    return out


def pdf_info(pdf: Path):
    """(pages, fillable): pages from pdfinfo, fillable = the PDF has an AcroForm with 5 or more fields."""
    pages, fields = 0, 0
    try:
        out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
        m = re.search(r"^Pages:\s+(\d+)", out, re.M)
        pages = int(m.group(1)) if m else 0
    except (OSError, subprocess.CalledProcessError):
        pass
    try:
        import pypdf
        fields = len(pypdf.PdfReader(str(pdf)).get_fields() or {})
    except Exception:  # noqa: BLE001  (a damaged PDF must not stop the page)
        fields = 0
    return pages, fields > 0


def portrait(pdf: Path) -> bool:
    """Every page taller than wide (landscape cheat sheets would print tiny on a folded A5 page)."""
    try:
        import pypdf
        return all(float(p.mediabox.height) > float(p.mediabox.width) for p in pypdf.PdfReader(str(pdf)).pages)
    except Exception:  # noqa: BLE001
        return False


def companion(name: str):
    """Meta read from downloads/<name>.html: description, reviewed date, languages, guide slug."""
    f = DL / f"{name}.html"
    if not f.exists():
        return {}
    s = f.read_text(encoding="utf-8")
    out = {"html": f"/downloads/{name}"}
    m = re.search(r'<meta name="description" content="([^"]*)"', s)
    if m:
        out["desc"] = html.unescape(m.group(1))
    m = re.search(r"Last reviewed:?\s*(?:<[^>]+>\s*)?(" + "|".join(MONTHS) + r")\s+(\d{1,2}),\s+(\d{4})", s)
    if m:
        out["reviewed"] = dt.date(int(m.group(3)), MONTHS.index(m.group(1)) + 1, int(m.group(2)))
    else:
        m = re.search(r'<meta name="dcterms.modified" content="(\d{4}-\d{2}-\d{2})"', s)
        if m:
            out["reviewed"] = dt.date.fromisoformat(m.group(1))
    body = re.sub(r"<head>.*?</head>", "", s, flags=re.S)
    out["languages"] = ["en"] + [k for k, w in LANGS[1:] if w in body]
    qr = re.search(r'alt="QR code to https://renalcarematters\.com/guides/([a-z0-9-]+)"', s)
    links = re.findall(r"renalcarematters\.com/guides/([a-z0-9-]+)", s)
    cands = ([qr.group(1)] if qr else []) + sorted(
        set(links), key=lambda g: (-links.count(g), g))   # name breaks ties: set order changes per run
    cands = [g for g in cands if not g.startswith("calc-") and g not in ("symptom-checker", "index")]
    for g in cands:
        if guide_exists(g):
            out["guide"] = g
            break
    return out


_GUIDES = None


def guide_exists(g: str) -> bool:
    """True if guides/<g>.html is in the repo (the work tree may be sparse, so ask git too)."""
    global _GUIDES
    if (REPO / "guides" / f"{g}.html").exists():
        return True
    if _GUIDES is None:
        try:
            out = subprocess.run(["git", "-C", str(REPO), "ls-tree", "--name-only", "HEAD", "guides/"],
                                 capture_output=True, text=True, check=True).stdout
            _GUIDES = {Path(x).stem for x in out.split()}
        except (OSError, subprocess.CalledProcessError):
            _GUIDES = set()
    return g in _GUIDES


def audience_from_tags(tags):
    a = []
    if {"patient", "caregiver"} & set(tags) or not tags:
        a.append("patients")
    if {"clinician", "nephrologist", "internist-gp", "dietitian"} & set(tags):
        a.append("clinicians")
    if "dialysis-staff" in tags:
        a.append("staff")
    return a or ["patients"]


def items():
    data = json.loads(DATA.read_text(encoding="utf-8")).get("handouts", {})
    seen, rows = set(), []
    for t in tiles() + new_tiles():
        if t["slug"] in seen:
            continue
        seen.add(t["slug"])
        o = data.get(t["slug"], {})
        it = dict(t)
        it["published"] = bool(o.get("published", t["on_index"]))
        it["featured"] = bool(o.get("featured", False))
        it["added"] = dt.date.fromisoformat(o["added"]) if o.get("added") else None
        it["category"] = o.get("category")   # Dec 16 2026: no default (a missing one used to land in Logs & trackers)
        assert it["category"] in CAT_LABEL, f"{t['slug']}: unknown category {it['category']!r}"
        it["audience"] = o.get("audience") or audience_from_tags(t["tags"])
        for a in it["audience"]:
            assert a in AUD, f"{t['slug']}: unknown audience {a!r}"
        is_pdf = t["href"].endswith(".pdf")
        name = re.sub(r"-fillable$", "", t["slug"])
        it["pdf"] = f"/downloads/{t['slug']}.pdf" if is_pdf else None
        pdf = DL / f"{t['slug']}.pdf"
        if is_pdf and not pdf.exists():
            it["published"] = False                       # never list a handout whose PDF is missing
            it["missing"] = True
        it["page"] = None if is_pdf else "/guides/" + t["href"].rsplit("/", 1)[-1].rsplit(".", 1)[0]
        c = companion(name)
        it["html"] = c.get("html")
        it["desc"] = o.get("desc") or c.get("desc") or t["teaser"]
        it["title"] = o.get("title") or t["title"]
        it["share"] = o.get("share")
        it["landing"] = hp.path(t["slug"])   # Dec 11 2026: the handout's own page; tiles and Share point here, not the PDF
        it["reviewed"] = c.get("reviewed")
        it["languages"] = o.get("languages") or c.get("languages") or ["en"]
        g = o.get("guide", c.get("guide"))
        it["guide"] = g if g and guide_exists(g) else None
        it["pages"], it["fillable"] = pdf_info(pdf) if is_pdf and pdf.exists() else (0, False)
        it["booklet"] = bool(is_pdf and pdf.exists() and it["pages"] >= BOOKLET_MIN and portrait(pdf))
        thumb = REPO / "images" / "downloads" / f"{name}.webp"
        it["thumb_file"], it["thumb_src"] = thumb, (pdf if is_pdf and pdf.exists() else None)
        it["thumb"] = f"/images/downloads/{name}.webp"
        it["tl"] = tl_row(it, o.get("taglish"), name) if is_pdf and pdf.exists() else None
        rows.append(it)
    return rows


def tl_row(it, tlo, name):
    """Dec 16 2026 (William): conversational Taglish copy of a handout, shown through a Taglish pill on the same tile
    and an EN | Taglish switch on the share page. Needs a "taglish" entry in data/handouts.json AND downloads/<slug>-tl.pdf."""
    tpdf = DL / f"{it['slug']}-tl.pdf"
    if not tlo or not tpdf.exists():
        return None
    r = dict(it)
    pages, fill = pdf_info(tpdf)
    r.update(slug=it["slug"] + "-tl", tl_of=it["slug"], tl=None, title=tlo["title"], desc=tlo["desc"], share=tlo.get("share"),
             teaser="", languages=["tl"], pdf=f"/downloads/{it['slug']}-tl.pdf", pages=pages, fillable=fill,
             booklet=bool(pages >= BOOKLET_MIN and portrait(tpdf)), html=None, landing=hp.path(it["slug"] + "-tl"),
             thumb_file=REPO / "images" / "downloads" / f"{name}-tl.webp", thumb_src=tpdf,
             thumb=f"/images/downloads/{name}-tl.webp")
    return r


REFRESH = "--refresh-thumbs" in sys.argv   # Dec 1 2026: rebuild every first-page thumbnail from the current PDF


def ensure_thumbs(rows, check: bool):
    """First-page thumbnail (240 px wide WebP), made only where none exists. Returns the ones it would make."""
    made = []
    for it in rows:
        f, src = it["thumb_file"], it["thumb_src"]
        if src is None or not it["published"] or (f.exists() and not REFRESH):
            continue
        made.append(f)
        if check:
            continue
        from PIL import Image
        tmp = Path("/tmp") / f"ho-thumb-{f.stem}"
        subprocess.run(["pdftoppm", "-r", "60", "-f", "1", "-l", "1", "-png", "-singlefile", str(src), str(tmp)], check=True)
        im = Image.open(str(tmp) + ".png").convert("RGB")
        im = im.resize((240, round(im.height * 240 / im.width)), Image.LANCZOS)
        f.parent.mkdir(parents=True, exist_ok=True)
        im.save(f, "WEBP", quality=80, method=6)
    for it in rows:
        if it["thumb_file"].exists():
            from PIL import Image
            with Image.open(it["thumb_file"]) as im:
                it["thumb_wh"] = im.size
            it["thumb"] = it["thumb"].split("?")[0] + "?v=" + hashlib.sha1(it["thumb_file"].read_bytes()).hexdigest()[:8]
        else:
            it["thumb_wh"] = (240, 339)
    return made


# ---------------------------------------------------------------- landing page
def fmt_day(d: dt.date) -> str:
    return f"{MONTHS[d.month - 1]} {d.day}, {d.year}"


def esc(s) -> str:
    return html.escape(str(s), quote=True)


ICON = {
    "dl": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 10l5 5 5-5M5 20h14"/></svg>',
    "pen": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 20l4.5-1 10-10a2.1 2.1 0 0 0-3-3l-10 10z"/><path d="M14 6.5l3 3"/></svg>',
    "book": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v15H6.5A2.5 2.5 0 0 0 4 20.5z"/><path d="M4 20.5A2.5 2.5 0 0 0 6.5 23H20v-5"/></svg>',
    "fold": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v15"/><path d="M12 5C9.5 3.6 6.5 3.2 3 3.5v15c3.5-.3 6.5.1 9 1.5 2.5-1.4 5.5-1.8 9-1.5v-15c-3.5-.3-6.5.1-9 1.5z"/></svg>',
    "share": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>',
    "eye": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>',
}


def tile_json(r) -> str:
    """What the Taglish pill swaps on a tile (TL_JS): title, description, cover, page, PDF, prepare, booklet, share."""
    w, h = r["thumb_wh"]
    return json.dumps({"t": r["title"], "d": r["desc"], "img": r["thumb"], "w": w, "h": h, "href": r["landing"],
                       "pdf": r["pdf"], "slug": r["slug"], "pages": r["pages"], "bk": bool(r["booklet"]),
                       "su": SITE + r["landing"], "st": hp.caption(r)}, ensure_ascii=False, separators=(",", ":"))


def card(it, eager=False) -> str:
    """One handout tile. Every tile has the same rows (Dec 11 2026, William: "too large with uneven content"):
    cover strip, title (2 lines), description (2 lines), language/fillable tags, one meta line, one row of
    equal action buttons, one links line. Long text is clamped in CSS; the full text stays in the HTML."""
    tags = []
    if it["fillable"]:
        tags.append('<li class="b-fill">Fillable</li>')
    if len(it["languages"]) > 1:
        tags.append(f'<li class="b-lang" title="{esc(", ".join(dict(LANGS)[x] for x in it["languages"]))}">'
                    f'{"+".join(LANG_SHORT[x] for x in it["languages"] if x != "en")} card</li>')
    meta = []
    if it["pages"]:
        meta.append(f'{it["pages"]} page{"s" if it["pages"] != 1 else ""}')
    rev_full = ""
    if it["reviewed"]:
        r = it["reviewed"]
        rev_full = f'Last reviewed {MONTHS[r.month - 1]} {r.day}, {r.year}'
        meta.append(f'Reviewed {MONTHS[r.month - 1][:3]}. {r.year}')
    href = it["landing"]
    w, h = it["thumb_wh"]
    blank = ""
    thumb = (f'<a class="ho-thumb" href="{esc(href)}"{blank} tabindex="-1" aria-hidden="true">'
             f'<img src="{esc(it["thumb"])}" alt="" width="{w}" height="{h}" loading="{"eager" if eager else "lazy"}" decoding="async"></a>')
    acts = []
    if it["pdf"]:
        acts.append(f'<a class="ho-btn ho-btn-main" href="{esc(it["pdf"])}" target="_blank" rel="noopener" type="application/pdf" '
                    f'aria-label="Download PDF" title="Download the PDF">{ICON["dl"]}<span>Download</span></a>')
        acts.append(f'<a class="ho-btn ho-btn-ghost" href="/downloads/prepare?h={esc(it["slug"])}" aria-label="Prepare &amp; print" '
                    f'title="Fill in, mark up and add notes before printing">{ICON["pen"]}<span>Prepare</span></a>')
        if it["booklet"]:
            acts.append(f'<button type="button" class="ho-btn ho-btn-ghost ho-bk" data-pdf="{esc(it["pdf"])}" data-slug="{esc(it["slug"])}" '
                        f'data-title="{esc(it["title"])}" data-pages="{it["pages"]}" aria-haspopup="dialog" aria-label="Print booklet" '
                        f'title="Print as a fold-and-staple booklet">{ICON["fold"]}<span>Booklet</span></button>')
    else:
        acts.append(f'<a class="ho-btn ho-btn-main ho-btn-wide" href="{esc(it["page"])}">{ICON["eye"]}<span>Open the printable form</span></a>')
    links = []
    if it["guide"]:
        links.append(f'<a href="/guides/{esc(it["guide"])}">Open the guide</a>')
    if it["html"]:
        links.append(f'<a href="{esc(it["html"])}">View online</a>')
    q = " ".join([it["title"], it["desc"], it["keywords"], CAT_LABEL[it["category"]]]).lower()
    langs, alt = list(it["languages"]), ""
    tl = it.get("tl")
    if tl:
        q += " taglish tagalog " + " ".join([tl["title"], tl["desc"]]).lower()
        if "tl" not in langs:
            langs.append("tl")
        alt = f' data-en="{esc(tile_json(it))}" data-tl="{esc(tile_json(tl))}"'
        tags.insert(0, '<li class="b-tl"><button type="button" class="ho-tlpill" aria-pressed="false" '
                       f'title="Show this handout in Taglish" aria-label="Taglish version of {esc(it["title"])}">Taglish</button></li>')
    return (f'<article class="ho-card" data-cat="{it["category"]}" data-for="{" ".join(it["audience"])}" '
            f'data-fill="{1 if it["fillable"] else 0}" data-lang="{" ".join(langs)}" data-q="{esc(re.sub(r"\s+", " ", q))}"{alt}>'
            f'{thumb}<button type="button" class="ho-share" data-share-url="{SITE}{esc(it["landing"])}" '
            f'data-share-title="{esc(it["title"])}" data-share-text="{esc(hp.caption(it))}" '
            f'aria-label="Share {esc(it["title"])}" title="Share this handout (sends its page, not the PDF)">{ICON["share"]}</button>{pk.tile_button(it)}'
            f'<div class="ho-body"><h3><a href="{esc(href)}"{blank}>{esc(it["title"])}</a></h3>'
            f'<p class="ho-desc" title="{esc(it["desc"])}">{esc(it["desc"])}</p>'
            + (f'<ul class="ho-badges" aria-label="Details">{"".join(tags)}</ul>' if tags else "")
            + f'<p class="ho-meta"{f" title={chr(34)}{esc(rev_full)}{chr(34)}" if rev_full else ""}>{" · ".join(meta)}</p>'
            f'<div class="ho-acts">{"".join(acts)}</div>'
            f'<p class="ho-links">{" · ".join(links)}</p>'
            "</div></article>")


PAGE_CSS = r"""<style id="ho-css">
.w-hero.ho-anim{background:linear-gradient(135deg,#fdf1cf 0%,#fbe7c4 38%,#f7f0e2 68%,#e6f3ee 100%);}
html[data-theme~="dark"] .w-hero.ho-anim{background:linear-gradient(135deg,#2b210c 0%,#1f1a12 45%,#15212a 78%,#10292b 100%);}
.w-hero.ho-anim .in{padding:44px 20px 38px;}
.w-hero.ho-anim .w-tag{color:#6b4a00;background:rgba(146,113,10,.12);border-color:rgba(146,113,10,.3);}
html[data-theme~="dark"] .w-hero.ho-anim .w-tag{color:#f3d27a;background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.32);}
.w-hero.ho-anim .w-crumb{color:#4a3a14;} html[data-theme~="dark"] .w-hero.ho-anim .w-crumb{color:#d8cfbd;}
.w-hero.ho-anim .w-crumb a{color:#6b4a00;} html[data-theme~="dark"] .w-hero.ho-anim .w-crumb a{color:#f3d27a;}
.w-hero.ho-anim .w-lead{font-size:18px;color:#3d3426;max-width:760px;}
html[data-theme~="dark"] .w-hero.ho-anim .w-lead{color:#e4dccb;}
.w-hero.ho-anim .w-stat{background:rgba(255,255,255,.82);color:#3d3426;}
.w-hero.ho-anim .w-stat b{color:#6b4a00;}
html[data-theme~="dark"] .w-hero.ho-anim .w-stat{background:rgba(31,26,18,.85);color:#e4dccb;}
html[data-theme~="dark"] .w-hero.ho-anim .w-stat b{color:#fff;}
.ho-hbtns{display:flex;flex-wrap:wrap;gap:10px;margin:20px 0 0;}
.ho-hbtn{display:inline-flex;align-items:center;min-height:44px;padding:10px 18px;border-radius:999px;font:700 15px/1 Inter,system-ui,sans-serif;text-decoration:none;border:2px solid #92710a;color:#5c3f00;background:rgba(255,255,255,.75);}
.ho-hbtn:hover{background:#fff;}
.ho-hbtn.main{background:#6b4a00;border-color:#6b4a00;color:#fff;} .ho-hbtn.main:hover{background:#7f5a06;}
html[data-theme~="dark"] .ho-hbtn{background:rgba(31,26,18,.7);border-color:#e0a43a;color:#f3d27a;}
html[data-theme~="dark"] .ho-hbtn.main{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
.ho-hbtn:focus-visible,.ho-btn:focus-visible,.ho-chip:focus-visible,.ho-search input:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
.ho-float{position:absolute;inset:0;overflow:hidden;pointer-events:none;z-index:1;}
.hw-w,.hw-i{position:absolute;top:0;left:0;opacity:0;will-change:transform,opacity;}
.hw-w{font:600 16px/1 Inter,system-ui,sans-serif;white-space:nowrap;}
.hw-i svg{display:block;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;}
.hw-c0{color:#92710a;} .hw-c1{color:#b45309;} .hw-c2{color:#1A6B72;} .hw-c3{color:#7c4a03;}
html[data-theme~="dark"] .hw-c0{color:#f3d27a;} html[data-theme~="dark"] .hw-c1{color:#fdba74;} html[data-theme~="dark"] .hw-c2{color:#7fd6c4;} html[data-theme~="dark"] .hw-c3{color:#fcd34d;}
.ho-float.paused .hw-w,.ho-float.paused .hw-i{animation-play-state:paused!important;}
@keyframes hw-drift{0%{transform:translate(var(--x0),var(--y0)) rotate(var(--r));opacity:0;}12%,88%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--y1)) rotate(var(--r));opacity:0;}}
@keyframes hw-rise{0%{transform:translate(var(--x0),0) rotate(var(--r));opacity:0;}15%,80%{opacity:var(--op);}100%{transform:translate(var(--x1),var(--rise)) rotate(var(--r2));opacity:0;}}
@media (prefers-reduced-motion:reduce){.hw-w,.hw-i{animation:none!important;opacity:.09;}}
html[data-shade=epaper] .ho-float{display:none;}
.ho-sec{margin:38px 0 0;scroll-margin-top:72px;}
.ho-sec>h2{font:800 clamp(22px,2.6vw,28px)/1.2 Inter,system-ui,sans-serif;color:var(--navy);margin:0 0 6px;letter-spacing:-.015em;}
html[data-theme~="dark"] .ho-sec>h2{color:#fff;}
.ho-sec>.ho-intro{color:var(--text-mid);margin:0 0 16px;max-width:820px;font-size:16.5px;}
.ho-how{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:14px;}
.ho-tip{background:var(--card);border:1px solid var(--border);border-top:4px solid #c9a227;border-radius:14px;padding:15px 17px;}
.ho-tip h3{font:800 16.5px/1.3 Inter,system-ui,sans-serif;margin:0 0 6px;color:var(--text);}
.ho-tip p{margin:0;color:var(--text-mid);font-size:15px;line-height:1.6;}
.ho-note{margin:16px 0 0;padding:14px 18px;border-radius:14px;background:#fff8e6;border:1px solid #ecd08a;color:#3d3426;font-size:15.5px;line-height:1.6;}
.ho-note b{color:#5c3f00;}
html[data-theme~="dark"] .ho-note{background:rgba(146,113,10,.14);border-color:rgba(243,210,122,.35);color:#e4dccb;}
html[data-theme~="dark"] .ho-note b{color:#f3d27a;}
.ho-tools{position:sticky;top:56px;z-index:20;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--border);}
.ho-bar{display:flex;gap:8px;align-items:center;}
.ho-search{display:flex;gap:8px;align-items:center;flex:1;min-width:0;}
.ho-search input{flex:1;min-width:0;min-height:44px;font:500 16px Manrope,system-ui,sans-serif;padding:9px 14px;border-radius:12px;border:1px solid var(--border);background:var(--card);color:var(--text);}
.ho-search input::placeholder{color:var(--muted);}
.ho-dd{position:relative;flex:none;}
.ho-ddb{display:inline-flex;align-items:center;gap:7px;min-height:44px;max-width:300px;padding:8px 12px 8px 14px;border-radius:12px;border:1px solid var(--border);background:var(--card);color:var(--text);font:700 14px/1.1 Inter,system-ui,sans-serif;cursor:pointer;white-space:nowrap;}
.ho-ddb .k{color:var(--muted);font-weight:700;}
.ho-ddb .v{overflow:hidden;text-overflow:ellipsis;min-width:0;}
.ho-ddb .n{display:none;}
.ho-ddb-all,.ho-moreb{display:none;}
.ho-ddf{width:17px;height:17px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.ho-ddb.on{border-color:#6b4a00;box-shadow:inset 0 0 0 1px #6b4a00;}
.ho-ddb.on .v{color:#6b4a00;}
html[data-theme~="dark"] .ho-ddb.on{border-color:#f3d27a;box-shadow:inset 0 0 0 1px #f3d27a;}
html[data-theme~="dark"] .ho-ddb.on .v{color:#f3d27a;}
.ho-ddc{width:16px;height:16px;flex:none;fill:none;stroke:currentColor;stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round;transition:transform .15s;}
.ho-ddb[aria-expanded="true"] .ho-ddc{transform:rotate(180deg);}
.ho-ddp{position:absolute;top:calc(100% + 6px);right:0;width:min(560px,calc(100vw - 40px));z-index:30;background:var(--card);border:1px solid var(--border);border-radius:14px;padding:12px 14px 14px;box-shadow:0 14px 34px rgba(15,23,42,.18);}
html[data-theme~="dark"] .ho-ddp{box-shadow:0 14px 34px rgba(0,0,0,.55);}
.ho-ddp[hidden]{display:none;}
.ho-chips{display:flex;flex-wrap:wrap;gap:7px;margin:0;align-items:center;}
.ho-ddp .ho-chips+.ho-chips{margin-top:12px;padding-top:12px;border-top:1px solid var(--border);}
.ho-chips .lab{flex:0 0 100%;font:800 11px/1 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 2px;}
.ho-chip{font:700 13.5px/1 Inter,system-ui,sans-serif;border:1px solid var(--border);background:var(--card);color:var(--text-mid);border-radius:999px;padding:8px 13px;cursor:pointer;min-height:36px;}
.ho-ddx{margin:12px 0 0;text-align:right;}
.ho-ddok{font:700 14px/1 Inter,system-ui,sans-serif;min-height:40px;padding:8px 18px;border-radius:10px;border:1px solid var(--border);background:var(--bg);color:var(--text);cursor:pointer;}
@media (pointer:coarse){.ho-chip{min-height:44px;padding:10px 15px;}.ho-ddok{min-height:44px;}.ho-links{margin-top:0;}.ho-links a{display:inline-block;padding:11px 0;}}
.ho-chip[aria-pressed="true"]{background:#6b4a00;border-color:#6b4a00;color:#fff;}
html[data-theme~="dark"] .ho-chip[aria-pressed="true"]{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
.ho-sub{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;margin:7px 0 0;min-height:22px;}
.ho-count{margin:0;font:600 13.5px/1.3 Inter,system-ui,sans-serif;color:var(--muted);}
.ho-act{display:flex;flex-wrap:wrap;gap:6px;align-items:center;}
.ho-act:empty{display:none;}
.ho-af{display:inline-flex;align-items:center;gap:5px;font:700 12.5px/1 Inter,system-ui,sans-serif;min-height:28px;padding:4px 8px 4px 11px;border-radius:999px;border:1px solid #6b4a00;background:#6b4a00;color:#fff;cursor:pointer;}
.ho-af svg{width:13px;height:13px;fill:none;stroke:currentColor;stroke-width:2.6;stroke-linecap:round;}
html[data-theme~="dark"] .ho-af{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
.ho-clr{font:700 12.5px/1 Inter,system-ui,sans-serif;min-height:28px;padding:4px 6px;border:0;background:none;color:var(--text-mid);text-decoration:underline;text-underline-offset:3px;cursor:pointer;}
@media (pointer:coarse){.ho-af,.ho-clr{min-height:44px;}.ho-af{padding:4px 10px 4px 13px;}}
.ho-ddb:focus-visible,.ho-ddok:focus-visible,.ho-af:focus-visible,.ho-clr:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
.ho-feat{background:linear-gradient(135deg,#fff7e0,#fdf0d6);border:1px solid #ecd08a;border-radius:18px;padding:18px 20px 20px;margin-inline:-21px;}
html[data-theme~="dark"] .ho-feat{background:linear-gradient(135deg,rgba(146,113,10,.16),rgba(180,83,9,.08));border-color:rgba(243,210,122,.3);}
.ho-feat>h2{margin-top:0;}
.ho-cat{margin:30px 0 0;scroll-margin-top:190px;}
.ho-cat h2{display:flex;align-items:center;gap:10px;font:800 21px/1.25 Inter,system-ui,sans-serif;color:var(--navy);margin:0 0 4px;}
.ho-cat h2:before{content:"";width:5px;height:22px;border-radius:3px;background:#c9a227;}
html[data-theme~="dark"] .ho-cat h2{color:#fff;}
.ho-cat .ho-cd{margin:0 0 12px;color:var(--muted);font-size:15px;}
.ho-cath{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;margin:0 0 4px;}.ho-cath h2{margin:0;}
.ho-catl{font:700 14px/1.3 Inter,system-ui,sans-serif;color:#1A6B72;display:inline-flex;align-items:center;min-height:44px;}
html[data-theme~="dark"] .ho-catl{color:#7fd6c4;}
.ho-catsh{display:inline-flex;align-items:center;gap:7px;min-height:44px;padding:0 16px;border-radius:999px;border:0;background:#1A6B72;color:#fff;font:700 14px/1 Inter,system-ui,sans-serif;cursor:pointer;margin-left:auto;}
.ho-catsh svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.ho-catsh:hover{background:#0e4a50;}.ho-catsh:focus-visible,.ho-catl:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html[data-theme~="dark"] .ho-catsh{background:#0e4a50;color:#e6fffb;box-shadow:inset 0 0 0 2px #7fd6c4;}
@media (max-width:600px){.ho-catsh{margin-left:0;}}
.ho-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:14px;align-items:stretch;grid-auto-rows:1fr;}
.ho-card{position:relative;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--border);border-radius:14px;overflow:hidden;box-shadow:0 1px 3px rgba(15,30,46,.05);transition:transform .15s,box-shadow .15s;}
.ho-card:hover{transform:translateY(-2px);box-shadow:0 6px 18px rgba(15,30,46,.1);}
.ho-share{position:absolute;top:8px;left:8px;z-index:2;display:flex;align-items:center;justify-content:center;width:44px;height:44px;padding:0;border-radius:12px;border:1px solid rgba(31,56,100,.22);background:rgba(255,255,255,.94);color:#1A6B72;cursor:pointer;box-shadow:0 2px 6px rgba(15,30,46,.16);}
.ho-share svg{width:19px;height:19px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.ho-share:hover{background:#1A6B72;color:#fff;border-color:#1A6B72;}
.ho-share:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html[data-theme~="dark"] .ho-share{background:rgba(23,34,53,.94);color:#7fd6c4;border-color:#2c3a52;}
html[data-theme~="dark"] .ho-share:hover{background:#0e4a50;color:#fff;}
.ho-thumb{display:block;aspect-ratio:2/1;overflow:hidden;background:#fff;border-bottom:1px solid var(--border);}
.ho-thumb img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 0;}
.ho-body{position:relative;min-width:0;flex:1;display:flex;flex-direction:column;padding:11px 12px 12px;}
.ho-body h3{font:800 15px/1.3 Inter,system-ui,sans-serif;margin:0 0 4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.6em;}
.ho-body h3 a{color:var(--navy);text-decoration:none;} .ho-body h3 a:hover{text-decoration:underline;}
.ho-body h3 a:after{content:"";position:absolute;inset:0;z-index:0;}
html[data-theme~="dark"] .ho-body h3 a{color:#fff;}
.ho-desc{margin:0 0 8px;color:var(--text-mid);font-size:13.5px;line-height:1.45;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;min-height:2.9em;}
.ho-badges{list-style:none;display:flex;align-items:center;gap:4px;margin:0;padding:0;position:absolute;bottom:calc(100% + 8px);left:8px;z-index:1;max-width:calc(100% - 16px);pointer-events:none;}
.ho-badges li{display:inline-flex;align-items:center;min-height:26px;box-sizing:border-box;font:800 11px/1 Inter,system-ui,sans-serif;padding:0 9px;border-radius:999px;white-space:nowrap;box-shadow:0 1px 3px rgba(15,30,46,.18);}
.ho-badges .b-fill{background:#dcfce7;color:#14532d;} .ho-badges .b-lang{background:#e0e7ff;color:#312e81;}
html[data-theme~="dark"] .ho-badges .b-fill{background:#14532d;color:#bbf7d0;}
html[data-theme~="dark"] .ho-badges .b-lang{background:#312e81;color:#e0e7ff;}
.ho-badges .b-tl{padding:0;background:none;pointer-events:auto;}
.ho-tlpill{display:inline-flex;align-items:center;gap:5px;min-height:26px;box-sizing:border-box;padding:0 11px;border-radius:999px;border:1.5px solid #1a6b72;background:#fff;color:#0e4a50;font:800 12px/1 Inter,system-ui,sans-serif;letter-spacing:.02em;cursor:pointer;position:relative;}
.ho-tlpill::before{content:"";position:absolute;inset:-9px -4px;}
.ho-tlpill::after{content:"";width:7px;height:7px;border-radius:50%;border:1.5px solid currentColor;}
.ho-tlpill[aria-pressed="true"]{background:#0e4a50;border-color:#0e4a50;color:#fff;}
.ho-tlpill[aria-pressed="true"]::after{background:#7fd6c4;border-color:#7fd6c4;}
.ho-tlpill:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
html[data-theme~="dark"] .ho-tlpill{background:#0f1520;border-color:#7fd6c4;color:#7fd6c4;}
html[data-theme~="dark"] .ho-tlpill[aria-pressed="true"]{background:#7fd6c4;border-color:#7fd6c4;color:#0f1520;}
html[data-theme~="dark"] .ho-tlpill[aria-pressed="true"]::after{background:#0f1520;border-color:#0f1520;}
.ho-meta{margin:0 0 9px;font:600 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--muted);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-height:1.3em;}
.ho-acts{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:auto;position:relative;z-index:1;}
.ho-btn{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3px;min-height:48px;padding:6px 4px;border-radius:10px;font:700 12px/1.1 Inter,system-ui,sans-serif;text-decoration:none;text-align:center;}
.ho-btn-wide{grid-column:1/-1;flex-direction:row;gap:7px;min-height:44px;font-size:13.5px;}
.ho-btn svg{width:17px;height:17px;flex:none;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round;}
.ho-btn-main{background:#6b4a00;color:#fff;border:2px solid #6b4a00;} .ho-btn-main:hover{background:#7f5a06;}
.ho-btn-ghost{background:transparent;color:#5c3f00;border:2px solid rgba(146,113,10,.45);}
.ho-btn-ghost:hover{background:#fff8e6;}
html[data-theme~="dark"] .ho-btn-main{background:#f3d27a;border-color:#f3d27a;color:#1f1a12;}
html[data-theme~="dark"] .ho-btn-ghost{color:#f3d27a;border-color:rgba(243,210,122,.5);}
html[data-theme~="dark"] .ho-btn-ghost:hover{background:rgba(243,210,122,.1);}
button.ho-btn{cursor:pointer;font-family:Inter,system-ui,sans-serif;}
/* Print booklet dialog (#hb-dlg) styles live in assets/handout-booklet.js (injected), so the handout pages get them too. */
.ho-links{margin:8px 0 0;font:700 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--muted);min-height:1.3em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;position:relative;z-index:1;}
.ho-links a{color:var(--teal);text-decoration:none;} .ho-links a:hover{text-decoration:underline;}
.ho-card[hidden],.ho-cat[hidden],.ho-feat[hidden],.ho-late[hidden]{display:none;}
/* Latest Handouts & Booklets strip (Dec 11 2026, William): newest first, one row that scrolls sideways */
.ho-late-row{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(220px,232px);gap:14px;overflow-x:auto;
 scroll-snap-type:x proximity;padding:2px 2px 12px;margin:0 -2px;overscroll-behavior-x:contain;}
.ho-late-row>.ho-card{scroll-snap-align:start;}
.ho-late .ho-new{display:inline-block;margin-left:8px;padding:2px 9px;border-radius:999px;background:#008C82;color:#fff;
 font:700 11px/1.5 Inter,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;vertical-align:3px;}
html[data-theme~="dark"] .ho-late .ho-new{background:#0e4a50;}
.ho-added{position:absolute;top:8px;right:8px;z-index:1;padding:2px 8px;border-radius:999px;background:rgba(7,27,66,.88);color:#fff;
 font:600 11px/1.5 Inter,system-ui,sans-serif;}
@media (max-width:600px){.ho-late-row{grid-auto-columns:78%;}
 .ho-late-row>.ho-card{grid-template-columns:none;display:flex;}
 .ho-late-row .ho-body{position:relative;}
 .ho-late-row .ho-thumb{aspect-ratio:2/1;height:auto;width:100%;}
 .ho-late-row .ho-thumb img{height:100%;}
 .ho-late-row .ho-badges{position:absolute;bottom:calc(100% + 8px);left:8px;flex-direction:row;max-width:none;}}
@media print{.ho-late{display:none;}}
.ho-empty{padding:18px;border:1px dashed var(--border);border-radius:14px;color:var(--text-mid);}
.ho-cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;}
.ho-box{background:var(--card);border:1px solid var(--border);border-radius:16px;padding:16px 18px;}
.ho-box h3{font:800 17px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:var(--text);}
.ho-box ul{margin:0;padding-left:20px;color:var(--text-mid);font-size:15px;line-height:1.6;}
.ho-box li{margin:0 0 6px;}
.ho-box p{margin:0 0 8px;color:var(--text-mid);font-size:15px;line-height:1.6;}
.ho-rel{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;}
.ho-rel a{display:block;background:var(--card);border:1px solid var(--border);border-radius:14px;padding:14px 16px;text-decoration:none;color:var(--text);}
.ho-rel a:hover{border-color:#c9a227;}
.ho-rel b{display:block;font:800 16px/1.3 Inter,system-ui,sans-serif;color:var(--navy);margin-bottom:4px;}
html[data-theme~="dark"] .ho-rel b{color:#fff;}
.ho-rel span{color:var(--text-mid);font-size:14.5px;line-height:1.5;}
@media (max-width:600px){.w-hero.ho-anim .in{padding:30px 16px 26px;}.ho-grid{grid-template-columns:1fr;gap:10px;}
 .ho-card{display:grid;grid-template-columns:88px 1fr;}
 .ho-thumb{aspect-ratio:auto;height:100%;border-bottom:0;border-right:1px solid var(--border);}
 .ho-body{position:static;padding:10px 11px 10px;}
 .ho-body h3{font-size:14.5px;}
 .ho-desc{font-size:13px;margin-bottom:6px;}
 .ho-badges{bottom:8px;left:6px;max-width:76px;flex-direction:column;align-items:flex-start;}
 .ho-badges li{font-size:10px;padding:0 7px;min-height:24px;}
 .ho-feat{padding:14px 12px 14px;margin-inline:-13px;}
 .ho-share{top:6px;left:6px;width:44px;height:44px;}
 .ho-meta{margin-bottom:7px;}
 .ho-btn{min-height:44px;}
 .ho-btn-wide{min-height:49px;}
 .ho-links{margin-top:6px;}
 .ho-tools{top:0;position:relative;padding:8px 0 6px;}.ho-hbtn{flex:1 1 auto;justify-content:center;}
 .ho-bar{flex-wrap:wrap;}.ho-search{flex:1 1 0;}
 .ho-dd{display:none;position:static;flex:1 1 100%;min-width:0;}.ho-dd .ho-ddb{display:none;}
 .ho-ddb-all{display:inline-flex;flex:none;padding:8px 11px 8px 12px;}
 .ho-ddb.on .n:not([hidden]){display:inline-grid;place-items:center;min-width:22px;height:22px;padding:0 6px;border-radius:999px;background:#6b4a00;color:#fff;font:800 12.5px/1 Inter,system-ui,sans-serif;}
 html[data-theme~="dark"] .ho-ddb.on .n:not([hidden]){background:#f3d27a;color:#1f1a12;}
 .ho-fopen .ho-dd{display:block;}
 .ho-fopen .ho-ddp,.ho-fopen .ho-ddp[hidden]{display:block;position:static;width:auto;margin-top:0;box-shadow:none;}
 .ho-sub{margin-top:5px;}
 #browse>.ho-intro{margin-bottom:8px;}
 .ho-more{display:none;}.ho-more-on .ho-more{display:inline;}
 .ho-moreb{display:inline-flex;align-items:center;min-height:44px;padding:0;border:0;background:none;color:var(--teal);font:700 15px/1.2 Manrope,system-ui,sans-serif;text-decoration:underline;text-underline-offset:3px;cursor:pointer;vertical-align:middle;}
 .ho-more-on .ho-moreb{display:none;}}
@media print{.ho-float,.ho-tools,.ho-hbtns,.ho-acts,.rcm-share,.rcm-share-slot{display:none!important;}.ho-card{break-inside:avoid;box-shadow:none;transform:none;}
 .w-hero.ho-anim{background:none;}}
</style>
<noscript><style>.ho-tools,.ho-bk,.ho-moreb{display:none!important}.ho-more{display:inline!important}</style></noscript>"""

# Filters: progressive (every card is in the HTML; this only hides). Runs right after the cards, before first paint, so a
# ?cat= link never shifts the layout. State in the URL: ?cat=&for=&q=&fill=1&lang=
FILTER_JS = r"""<script id="ho-filter-js">(function(){
var root=document.getElementById('browse');if(!root)return;
var cards=[].slice.call(document.querySelectorAll('#ho-all .ho-card')),cats=[].slice.call(document.querySelectorAll('#ho-all .ho-cat'));
var feat=document.getElementById('featured'),late=document.getElementById('latest'),q=document.getElementById('ho-q'),cnt=document.getElementById('ho-count');
var st={cat:'',for:'',fill:'',lang:'',q:''},act=document.getElementById('ho-act');
var dds=[].slice.call(document.querySelectorAll('.ho-dd')).map(function(el){var b=el.querySelector('.ho-ddb');return {el:el,b:b,p:el.querySelector('.ho-ddp'),v:b.querySelector('.v'),
 k:el.classList.contains('ho-dd-cat')?'cat':'for',label:b.querySelector('.k').textContent};});
function shut(d,focus){if(d.p.hidden)return;d.p.hidden=true;d.b.setAttribute('aria-expanded','false');if(focus)d.b.focus();}
function shutAll(){dds.forEach(function(d){shut(d);});}
var tl=root.querySelector('.ho-tools'),all=document.getElementById('ho-ddb-all');
function allOn(){return !!(all&&all.offsetParent!==null);}
function shutF(focus){if(!tl||!tl.classList.contains('ho-fopen'))return;tl.classList.remove('ho-fopen');all.setAttribute('aria-expanded','false');if(focus)all.focus();}
if(all)all.addEventListener('click',function(){var o=!tl.classList.contains('ho-fopen');shutAll();tl.classList.toggle('ho-fopen',o);all.setAttribute('aria-expanded',String(o));
 if(o){var f=tl.querySelector('.ho-chip[aria-pressed="true"]')||tl.querySelector('.ho-chip');if(f)f.focus({preventScroll:true});}});
var mb=root.querySelector('.ho-moreb');if(mb)mb.addEventListener('click',function(){document.getElementById('ho-intro').classList.add('ho-more-on');mb.setAttribute('aria-expanded','true');});
dds.forEach(function(d){d.b.addEventListener('click',function(){var open=d.p.hidden;shutAll();if(open){d.p.hidden=false;d.b.setAttribute('aria-expanded','true');
 var f=d.p.querySelector('.ho-chip[aria-pressed="true"]')||d.p.querySelector('.ho-chip');if(f)f.focus({preventScroll:true});}});
 var ok=d.p.querySelector('.ho-ddok');if(ok)ok.addEventListener('click',function(){if(allOn())shutF(true);else shut(d,true);});});
document.addEventListener('pointerdown',function(e){dds.forEach(function(d){if(!d.el.contains(e.target))shut(d);});if(tl&&!tl.contains(e.target))shutF();});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){dds.forEach(function(d){if(!d.p.hidden)shut(d,true);});shutF(true);}});
document.addEventListener('focusin',function(e){dds.forEach(function(d){if(!d.el.contains(e.target))shut(d);});if(tl&&!tl.contains(e.target))shutF();});
try{var u=new URLSearchParams(location.search);Object.keys(st).forEach(function(k){st[k]=(u.get(k)||'').trim();});}catch(e){}
if(st.cat==='transplant')st.cat='dialysis';  /* Dec 16 2026: Transplant merged into Dialysis & transplant; old links keep working */
if(q)q.value=st.q;
function apply(push){
 var words=st.q.toLowerCase().split(/\s+/).filter(Boolean),n=0;
 cards.forEach(function(c){var ok=(!st.cat||c.getAttribute('data-cat')===st.cat)&&(!st.for||(' '+c.getAttribute('data-for')+' ').indexOf(' '+st.for+' ')>=0)
  &&(!st.fill||c.getAttribute('data-fill')==='1')&&(!st.lang||(' '+c.getAttribute('data-lang')+' ').indexOf(' '+st.lang+' ')>=0);
  if(ok&&words.length){var t=c.getAttribute('data-q');ok=words.every(function(w){return t.indexOf(w)>=0;});}
  c.hidden=!ok;if(ok)n++;});
 cats.forEach(function(s){s.hidden=!s.querySelector('.ho-card:not([hidden])');});
 var any=st.cat||st.for||st.fill||st.lang||st.q;if(feat)feat.hidden=!!any;if(late)late.hidden=!!any;
 var on=[];document.querySelectorAll('.ho-chip').forEach(function(b){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v'),p=st[k]===v;b.setAttribute('aria-pressed',String(p));if(p)on.push(b);});
 dds.forEach(function(d){var keys=d.k==='cat'?['cat']:['for','fill','lang'],sel=on.filter(function(b){return keys.indexOf(b.getAttribute('data-k'))>=0;});
  d.v.textContent=sel.length?sel.map(function(b){return b.textContent;}).join(' · '):'All';d.b.classList.toggle('on',sel.length>0);var nb=d.b.querySelector('.n');if(nb){nb.textContent=sel.length;nb.hidden=!sel.length;}
  d.b.setAttribute('aria-label',d.label+': '+d.v.textContent);});
 if(all){var an=all.querySelector('.n');an.textContent=on.length;an.hidden=!on.length;all.classList.toggle('on',on.length>0);all.setAttribute('aria-label',on.length?'Filters: '+on.length+' on':'Filters');}
 if(act){act.textContent='';on.forEach(function(b){var x=document.createElement('button');x.type='button';x.className='ho-af';x.setAttribute('data-k',b.getAttribute('data-k'));
   x.setAttribute('aria-label','Remove filter: '+b.textContent);x.innerHTML='<span></span><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>';x.firstChild.textContent=b.textContent;act.appendChild(x);});
  if(on.length+(st.q?1:0)>1||(on.length&&st.q)){var c=document.createElement('button');c.type='button';c.className='ho-clr';c.textContent='Clear all';act.appendChild(c);}}
 cnt.textContent=any?(n?'Showing '+n+' of '+cards.length+' handouts':'No handout matches. Try another word, or clear the filters.'):cards.length+' handouts';
 var em=document.getElementById('ho-empty');if(em)em.hidden=n>0;
 if(push){var p=new URLSearchParams();Object.keys(st).forEach(function(k){if(st[k])p.set(k,st[k]);});var s=p.toString();
  history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash);}}
document.querySelectorAll('.ho-chip').forEach(function(b){b.addEventListener('click',function(){var k=b.getAttribute('data-k'),v=b.getAttribute('data-v');
 st[k]=st[k]===v?'':v;apply(true);if(k==='cat'&&!allOn())dds.forEach(function(d){if(d.k==='cat')shut(d,true);});});});
if(act)act.addEventListener('click',function(e){var x=e.target.closest('button');if(!x)return;
 if(x.classList.contains('ho-clr')){st.cat=st.for=st.fill=st.lang=st.q='';if(q)q.value='';apply(true);if(q)q.focus();return;}
 var k=x.getAttribute('data-k');st[k]='';apply(true);var n=act.querySelector('button');(n||(allOn()?all:document.getElementById(k==='cat'?'ho-ddb-cat':'ho-ddb-for'))).focus();});
var tm;if(q)q.addEventListener('input',function(){clearTimeout(tm);tm=setTimeout(function(){st.q=q.value.trim();apply(true);},120);});
var f=document.getElementById('ho-form');if(f)f.addEventListener('submit',function(e){e.preventDefault();st.q=q.value.trim();apply(true);});
apply(false);
if(st.cat||st.for||st.fill||st.lang||st.q){addEventListener('load',function(){if(!location.hash)root.scrollIntoView({block:'start'});});}
})();</script>"""


# Dec 16 2026 (William): a "Taglish" pill on tiles that have a Taglish copy. Tapping it switches that tile (cover, title,
# description, page link, Download, Prepare, Booklet, Share) to the Taglish PDF; the choice is remembered on this device
# (localStorage rcm-ho-lang) and applied to every such tile. Tiles without a Taglish copy have no pill.
TL_JS = r"""<script id="ho-tl-js">(function(){
var K='rcm-ho-lang',cards=[].slice.call(document.querySelectorAll('.ho-card[data-tl]'));if(!cards.length)return;
function set(c,lang){var d;try{d=JSON.parse(c.getAttribute(lang==='tl'?'data-tl':'data-en'));}catch(e){return;}
 var im=c.querySelector('.ho-thumb img');if(im){im.src=d.img;im.width=d.w;im.height=d.h;}
 c.querySelectorAll('.ho-thumb,.ho-body h3 a').forEach(function(a){a.href=d.href;});
 var h=c.querySelector('.ho-body h3 a');if(h)h.textContent=d.t;
 var p=c.querySelector('.ho-desc');if(p){p.textContent=d.d;p.title=d.d;}
 var m=c.querySelector('.ho-btn-main[type="application/pdf"]');if(m)m.href=d.pdf;
 c.querySelectorAll('a.ho-btn[href^="/downloads/prepare"]').forEach(function(a){a.href='/downloads/prepare?h='+encodeURIComponent(d.slug);});
 var b=c.querySelector('.ho-bk');if(b){b.hidden=!d.bk;b.setAttribute('data-pdf',d.pdf);b.setAttribute('data-slug',d.slug);b.setAttribute('data-title',d.t);b.setAttribute('data-pages',d.pages);}
 var s=c.querySelector('.ho-share');if(s){s.setAttribute('data-share-url',d.su);s.setAttribute('data-share-title',d.t);s.setAttribute('data-share-text',d.st);s.setAttribute('aria-label','Share '+d.t);}
 var mt=c.querySelector('.ho-meta');if(mt&&d.pages){mt.textContent=mt.textContent.replace(/^\d+ pages?/,d.pages+' page'+(d.pages===1?'':'s'));}
 var pl=c.querySelector('.ho-tlpill');if(pl){pl.setAttribute('aria-pressed',String(lang==='tl'));pl.title=lang==='tl'?'Showing Taglish. Tap to show English':'Show this handout in Taglish';}
 c.setAttribute('lang',lang==='tl'?'tl':'en');}
function all(lang){cards.forEach(function(c){set(c,lang);});}
var cur='en';try{cur=localStorage.getItem(K)==='tl'?'tl':'en';}catch(e){}
if(cur==='tl')all('tl');
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.ho-tlpill');if(!b)return;e.preventDefault();
 cur=b.getAttribute('aria-pressed')==='true'?'en':'tl';try{localStorage.setItem(K,cur);}catch(_){}all(cur);});
})();</script>"""


def landing(rows) -> str:
    pub = [r for r in rows if r["published"]]
    langs = sorted({x for r in pub for x in r["languages"]}, key=lambda x: [k for k, _ in LANGS].index(x))
    n_fill = sum(1 for r in pub if r["fillable"])
    n_pages = sum(r["pages"] for r in pub)
    used_cats = [c for c in CATS if any(r["category"] == c[0] for r in pub)]
    used_aud = [a for a in AUD if any(a in r["audience"] for r in pub)]
    featured = [r for r in pub if r["featured"]]

    hero, scenarios = lc.render(pub, used_cats, SLOT, xe.embed("handouts", "handouts-explainer"))

    how = """<section class="ho-sec" id="how" aria-labelledby="how-h"><h2 id="how-h">How to use these handouts</h2>
<p class="ho-intro">Each handout is a PDF made to print on A4 paper. Most also open as a web page, and many can be filled in on a phone or computer before you print.</p>
<div class="ho-how">
<div class="ho-tip"><h3>Print at 100%</h3><p>Choose A4 paper and &ldquo;Actual size&rdquo; or 100% in the print box, not &ldquo;Fit to page&rdquo;, so tables, tick boxes and the QR code keep their size. Black and white works; color helps with the food tables.</p></div>
<div class="ho-tip"><h3>Print as a booklet</h3><p>Handouts of three pages or more have <b>Print booklet</b>: it lays two pages on each side of an A4 (or Letter) sheet in booklet order. Print on both sides (flip on the short edge; if your printer only flips on the long edge, choose that in the panel and the backs are turned for you), fold the stack in half and staple on the fold.</p></div>
<div class="ho-tip"><h3>Fill in on screen</h3><p>Handouts marked <b>Fillable</b> have boxes you can type in. Open the PDF in a PDF app (Adobe Acrobat Reader, the iPhone or iPad Files app, or your computer&rsquo;s PDF viewer), type, save, then print or share it.</p></div>
<div class="ho-tip"><h3>Save it to your phone</h3><p>Download the PDF and keep it in your phone&rsquo;s Files or Downloads folder, so it opens without a signal: useful in a typhoon or a power outage.</p></div>
<div class="ho-tip"><h3>QR code to the full guide</h3><p>Each handout carries a QR code and a link to its guide on renalcarematters.com. Scan it with the phone camera to read more, watch the figures and see the references.</p></div>
<div class="ho-tip"><h3>Four languages</h3><p>Most handouts are in English. Some have Tagalog, Cebuano and Kapampangan pages or wallet cards; their cards here show the languages.</p></div>
<div class="ho-tip"><h3>Review dates</h3><p>Every handout shows when it was last reviewed. Medicine advice and benefits change: if a handout is more than a year old, check the guide for updates.</p></div>
</div>
<p class="ho-note"><b>Education, not personal medical advice.</b> These handouts explain kidney care in general. Your own targets (blood pressure, weight, fluid allowance, potassium, phosphorus and the rest) are left as write-in blanks on purpose: <b>ask your care team for your own targets</b> and write them in. If a handout and your doctor disagree, follow your doctor.</p>
</section>"""

    # Dec 16 2026 (William: "streamline the pills, on a desktop they occupy a significant amount of window space"):
    # the chip rows now sit in two dropdown panels beside the search box (one slim row on desktop), and the chosen
    # filters show as removable chips next to the count. The chips keep their classes and data-k/data-v, so the
    # filter script and ?cat=&for=&fill=&lang= links work unchanged.
    # Phones (<= 600 px, Dec 16 2026, William: check it does not take too much of a phone screen): search and one "Filters"
    # button share one row; Filters opens both panels in place. The long intro folds behind "What the card buttons do".
    chev = '<svg class="ho-ddc" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
    def chip(k, v, label):
        return f'<button type="button" class="ho-chip" data-k="{k}" data-v="{v}" aria-pressed="false">{esc(label)}</button>'
    def group(label, inner):
        return f'<div class="ho-chips" role="group" aria-label="{label}"><span class="lab">{label}</span>{inner}</div>'
    cat_panel = group("Category", "".join(chip("cat", k, l) for k, l, _ in used_cats))
    for_panel = group("Who it is for", "".join(chip("for", a, AUD[a]) for a in used_aud))
    if n_fill:
        for_panel += group("Format", chip("fill", "1", "Fillable only"))
    if len(langs) > 1:
        for_panel += group("Language", "".join(chip("lang", k, dict(LANGS)[k]) for k in langs))
    def dd(key, label, panel, extra=""):
        return (f'<div class="ho-dd ho-dd-{key}"><button type="button" class="ho-ddb" id="ho-ddb-{key}" aria-expanded="false" '
                f'aria-controls="ho-ddp-{key}"><span class="k">{label}</span><span class="v" data-dd="{key}">All</span><span class="n" hidden></span>{chev}</button>'
                f'<div class="ho-ddp" id="ho-ddp-{key}" role="group" aria-labelledby="ho-ddb-{key}" hidden>{panel}{extra}</div></div>')
    done = '<p class="ho-ddx"><button type="button" class="ho-ddok">Done</button></p>'
    tools = (f'<div class="ho-tools"><div class="ho-bar"><form class="ho-search" id="ho-form" role="search" action="/downloads/" method="get">'
             f'<label for="ho-q" class="sr" style="position:absolute;left:-9999px">Search the handouts</label>'
             f'<input id="ho-q" name="q" type="search" placeholder="Search: potassium, fluid log, typhoon, PhilHealth…" autocomplete="off"></form>'
             f'<button type="button" class="ho-ddb ho-ddb-all" id="ho-ddb-all" aria-expanded="false" aria-controls="ho-ddp-cat ho-ddp-for">'
             f'<svg class="ho-ddf" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg><span class="k2">Filters</span><span class="n" hidden></span>{chev}</button>'
             f'{dd("cat", "Category", cat_panel)}{dd("for", "For", for_panel, done)}</div>'
             f'<div class="ho-sub"><p class="ho-count" id="ho-count" aria-live="polite">{len(pub)} handouts</p>'
             f'<div class="ho-act" id="ho-act" aria-label="Filters in use"></div><a class="ho-pkl" id="ho-pkl" href="/downloads/packet">Build a packet</a>'
             '<span id="ho-pks" role="status" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"></span></div></div>')

    late = ""
    newest = sorted((r for r in pub if r.get("added")), key=lambda r: (r["added"], r["title"].lower()), reverse=True)[:12]
    if newest:
        cards = []
        for r in newest:
            c = card(r, True)
            lab = f'Added {MONTHS[r["added"].month - 1][:3]}. {r["added"].day}'.replace("May.", "May")
            c = c.replace('<a class="ho-thumb"', f'<span class="ho-added">{lab}</span><a class="ho-thumb"', 1)
            cards.append(c)
        late = ('<section class="ho-sec ho-late" id="latest" aria-labelledby="late-h">'
                '<h2 id="late-h">Latest Handouts &amp; Booklets<span class="ho-new">New</span></h2>'
                '<p class="ho-intro">The newest handouts first. Scroll sideways for more; every handout is also listed by category below.</p>'
                f'<div class="ho-late-row">{"".join(cards)}</div></section>')

    feat = ""
    if featured:
        feat = ('<section class="ho-sec ho-feat" id="featured" aria-labelledby="feat-h"><h2 id="feat-h">Featured this season</h2>'
                '<p class="ho-intro">Christmas and New Year bring lechon, ham, queso de bola and long days away from home. Plan ahead with these.</p>'
                f'<div class="ho-grid">{"".join(card(r, True) for r in featured)}</div></section>')

    groups = []
    for k, label, line in used_cats:
        rs = sorted((r for r in pub if r["category"] == k), key=lambda r: r["title"].lower())
        h2 = f'<h2 id="cat-{k}-h">{esc(label)}</h2>'
        if k in hp.COLLECTIONS:   # Dec 17 2026 (William): one Share per category, sending the category's own page
            c = hp.coll(k)
            h2 = (f'<div class="ho-cath">{h2}<a class="ho-catl" href="{hp.coll_href(k)}">Open as one page</a>'
                  f'<button type="button" class="ho-catsh" data-share-url="{SITE}{hp.coll_href(k)}" data-share-title="{esc(c["title"])}" '
                  f'data-share-text="{esc(c["share"])}" aria-label="Share all {esc(label)} {esc(c["noun"])}" title="Share the page with all {esc(label)} {esc(c["noun"])}">'
                  f'{ICON["share"]}<span>Share all</span></button></div>')
        groups.append(f'<section class="ho-cat" id="cat-{k}" aria-labelledby="cat-{k}-h">{h2}'
                      f'<p class="ho-cd">{esc(line)}</p><div class="ho-grid">{"".join(card(r) for r in rs)}</div></section>')
    browse = (f'<section class="ho-sec" id="browse" aria-labelledby="browse-h"><h2 id="browse-h">Browse the handouts</h2>'
              f'<p class="ho-intro" id="ho-intro">Search, or pick a category.<span class="ho-more" id="ho-more"> Every card opens the handout&rsquo;s page with its <b>Download</b> button; the <b>Share</b> button on the cover sends that page, with its title and a short description, not the PDF file. <b>Prepare &amp; print</b> lets you fill it in, mark it up and add notes before printing, and <b>Print booklet</b> makes a fold-and-staple A5 booklet from A4 paper.</span> <button type="button" class="ho-moreb" aria-expanded="false" aria-controls="ho-more">What the card buttons do</button></p>'
              f'{tools}<div id="ho-all">{"".join(groups)}</div>'
              f'<p class="ho-empty" id="ho-empty" hidden>No handout matches. Try another word, or clear the filters.</p></section>')

    clin = """<section class="ho-sec" id="clinicians" aria-labelledby="clin-h"><h2 id="clin-h">For clinicians</h2>
<p class="ho-intro">The handouts are written for the patient in front of you: short, practical and built around Filipino food and the Philippine health system. Ways to use them in clinic:</p>
<div class="ho-cols">
<div class="ho-box"><h3>Print and explain</h3><ul>
<li>Print the handout before the visit and go through it with the patient and the family, marking the parts that matter for this patient.</li>
<li>Write the patient&rsquo;s own targets in the blanks: blood pressure, target weight, fluid allowance, potassium and phosphorus goals. The handouts never fill these in for you.</li>
<li>Close with teach-back: ask the patient to say in their own words what they will do at home, and what sign means they should call or go to the emergency room.</li></ul></div>
<div class="ho-box"><h3>Prepare &amp; print</h3><p>Open any handout with <b>Prepare &amp; print</b> to fill its form fields, highlight lines, add notes, stamps and a <b>Clinician notes</b> page (patient&rsquo;s name, date, targets, medicines to note, next visit), choose which pages to include, then print, save or share the finished PDF.</p>
<p>Everything happens in your browser: the PDF and your notes are not uploaded, and nothing leaves your device. Nothing is kept unless you tick the option to keep a draft.</p></div>
<div class="ho-box"><h3>Build one packet</h3><p>Tap <b>+</b> on the covers you want, or open the <a href="/downloads/packet">packet builder</a>, to put up to __PKMAX__ handouts in one PDF: your order, English or Taglish, only the pages you choose, and a cover page with the patient&rsquo;s name, your message and the clinic. Print it, make it a booklet, or share it.</p></div>
<div class="ho-box"><h3>From the handout to the guide</h3><ul>
<li>The QR code on each handout opens its guide. Guides with a <b>Clinicians</b> tab carry the evidence, the references and the clinician summary.</li>
<li>Check doses and kidney adjustments in the <a href="/drugs/">Drug Reference</a>, combinations in the <a href="/drugs/interactions">Interaction checker</a>, and build a dosing timetable with the <a href="/drugs/med-scheduler">Med Scheduler</a>.</li>
<li>Work out the numbers with the <a href="/guides/calculators">Calculators</a> (eGFR, fluid gains, potassium and phosphorus loads and more).</li></ul></div>
</div></section>"""

    clin = clin.replace("__PKMAX__", str(pk.MAX))

    made = """<section class="ho-sec" id="made" aria-labelledby="made-h"><h2 id="made-h">How these handouts are made</h2>
<div class="ho-cols">
<div class="ho-box"><h3>Sources</h3><p>Each handout follows its guide on this site and the guidelines that guide cites: KDIGO and KDOQI for kidney care, the American Diabetes Association (ADA) Standards of Care for diabetes, the Philippine Society of Nephrology (PSN), and the Department of Health (DOH) and PhilHealth where a handout says so. Each handout lists its references in APA format.</p></div>
<div class="ho-box"><h3>Review and corrections</h3><p>Every handout carries a &ldquo;Last reviewed&rdquo; date. Found an error? Use the &ldquo;Report a correction&rdquo; link under the Share panel of the matching guide, or tell us on the <a href="/review">Feedback</a> page.</p></div>
<div class="ho-box"><h3>Credit and license</h3><p>Handouts carry the credit &ldquo;&copy; renalcarematters.com&rdquo;. The PDF handouts are licensed CC BY-NC-ND 4.0: you may print and share them unchanged, for free, with the credit. See the <a href="/terms">Terms of use</a>.</p></div>
</div></section>"""

    related = """<section class="ho-sec" id="related" aria-labelledby="rel-h"><h2 id="rel-h">Related</h2>
<div class="ho-rel">
<a href="/guides/"><b>Guides</b><span>The full library: every handout&rsquo;s guide, in English, Tagalog, Cebuano and Kapampangan.</span></a>
<a href="/academy/patients-care-partners"><b>Patients &amp; Care Partners</b><span>The Renal Care Academy track for patients and families, with printable worksheets.</span></a>
<a href="/watch/"><b>How-to videos</b><span>Short cartoon explainers for the tools on this site.</span></a>
</div></section>"""

    body = hero + '\n<main class="w-main">\n' + "\n".join([scenarios, late, feat, browse, FILTER_JS, TL_JS, pk.TILE_JS, how, clin, made, related]) + "\n</main>"

    url, img = f"{SITE}/downloads/", f"{SITE}/images/og/handouts.jpg"
    desc = (f"{len(pub)} free printable kidney-care handouts and booklets: Filipino food guides, logs and trackers, emergency plans and "
            "medicine cards, many fillable on screen. Print at A4, with a QR code to each guide.")
    title = "Handouts &amp; Booklets · Renal Care Matters"
    jsonld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": "Handouts & Booklets",
                         "description": desc, "url": url, "inLanguage": "en",
                         "isPartOf": {"@type": "WebSite", "name": "Renal Care Matters", "url": SITE + "/"},
                         "license": "https://creativecommons.org/licenses/by-nc-nd/4.0/",
                         "mainEntity": {"@type": "ItemList", "numberOfItems": len(pub), "itemListElement": [
                             {"@type": "ListItem", "position": i + 1, "item": {
                                 "@type": "DigitalDocument", "name": r["title"], "url": SITE + (r["pdf"] or r["page"]),
                                 **({"encodingFormat": "application/pdf"} if r["pdf"] else {}),
                                 **({"dateModified": r["reviewed"].isoformat()} if r["reviewed"] else {})}}
                             for i, r in enumerate(sorted(pub, key=lambda r: r["title"].lower()))]}},
                        ensure_ascii=False).replace("</", "<\\/")
    meta = f"""<title>{title}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="Handouts &amp; Booklets for kidney care">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Printable handouts and booklets on renalcarematters.com">
<meta property="og:locale" content="en_PH">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Handouts &amp; Booklets for kidney care">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<script type="application/ld+json">{jsonld}</script>"""
    tail = (lc.script() + '\n<script defer src="/assets/share-buttons.js"></script>'
            + f'\n<script defer src="/assets/{bk_name()}" data-pdflib="{PDFLIB}"></script>'
            + f'\n<script defer src="/assets/{hp.share_js()}"></script>')
    page = bw.shell("downloads/index.html", meta, PAGE_CSS.replace("</style>", pk.TILE_CSS + "</style>", 1) + lc.css(), body, tail)
    return finish(page, "downloads/index.html", hero=True)


SLOT = pss.SLOT + pss.CSS


def finish(page: str, rel: str, hero: bool) -> str:
    """Apply the patchers in memory so the file on disk equals what they would leave (idempotent, --check safe)."""
    if hero:
        tag_re, sel = next((t, s) for r, t, s in phw.TARGETS if r == rel)
        page = phw.patch(page, tag_re, sel)
        page = phw.title(page, rel)
    page = psn.patch_text(page, psn.script_tag())
    page, _ = pss.patch(page)
    from tools.brand.identity import version_identity_links
    tg = '<link rel="stylesheet" href="/assets/title-gradient.css?v=3">\n<script defer src="/assets/title-gradient.js?v=3"></script>'
    if "/assets/title-gradient.js?v=3" not in page:   # what tools/apply_title_gradients.py leaves (was builder drift)
        page = page.replace("</head>", tg + "\n</head>", 1)
    return version_identity_links(page)


# ---------------------------------------------------------------- Prepare & print page
def js_name() -> str:
    h = hashlib.sha256(JS_SRC.read_bytes()).hexdigest()[:10]
    return f"handout-prepare.{h}.js"


def bk_name() -> str:
    h = hashlib.sha256(BK_SRC.read_bytes()).hexdigest()[:10]
    return f"handout-booklet.{h}.js"


def prepare_page(rows) -> str:
    catalog = {r["slug"]: {"t": r["title"], "pdf": r["pdf"], "lang": r["languages"], "pub": r["published"],
                           "guide": r["guide"]}
               for r in rows if r["pdf"] and not r.get("missing")}
    pub = sorted((r for r in rows if r["published"] and r["pdf"] and not r.get("missing") and not r.get("tl_of")), key=lambda r: r["title"].lower())
    pick = "".join(f'<li><a href="/downloads/prepare?h={esc(r["slug"])}">{esc(r["title"])}</a></li>' for r in pub)
    cfg = json.dumps({"pdfjs": PDFJS + "/pdf.min.mjs", "worker": PDFJS + "/pdf.worker.min.mjs", "pdflib": PDFLIB,
                      "handouts": catalog}, ensure_ascii=False).replace("</", "<\\/")
    meta = f"""<title>Prepare &amp; print a handout · Renal Care Matters</title>
<meta name="robots" content="noindex">
<meta name="description" content="Fill in, mark up and add clinician notes to a renalcarematters.com handout, then print, save or share it. Everything stays on your device.">
<link rel="canonical" href="{SITE}/downloads/prepare">"""
    css = PREP_CSS
    body = f"""<section class="w-hero hp-hero"><div class="in">
<nav class="w-crumb" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">›</span><a href="/downloads/">Handouts &amp; Booklets</a><span aria-hidden="true">›</span><span>Prepare &amp; print</span></nav>
<span class="w-tag">Prepare &amp; print</span>
<h1 id="hp-title">Prepare a handout</h1>
<p class="w-lead">Fill it in, mark it up, add a notes page, then print, save or share it.</p>
<p class="hp-privacy"><b>Private.</b> The handout opens and changes in this browser only; nothing is uploaded.</p>
</div></section>
<main class="w-main hp-main" id="hp">
<noscript><p class="hp-msg">This tool needs JavaScript. You can still <a href="/downloads/">download the handouts</a> and fill them in a PDF app.</p></noscript>
<div id="hp-pick" class="hp-pick" hidden><h2>Choose a handout</h2><ul>{pick}</ul></div>
<div id="hp-app" hidden></div>
</main>"""
    tail = (f'<script type="application/json" id="hp-config">{cfg}</script>\n'
            f'<script defer src="/assets/{js_name()}"></script>\n'
            f'<script defer src="/assets/{bk_name()}" data-pdflib="{PDFLIB}"></script>\n'
            '<script defer src="/assets/patient-profile.js?v=1"></script>')
    return finish(bw.shell("downloads/prepare.html", meta, css, body, tail), "downloads/prepare.html", hero=False)


PREP_CSS = r"""<style id="hp-css">
.hp-hero{background:linear-gradient(135deg,#fdf1cf 0%,#f7f0e2 60%,#e6f3ee 100%);}
html[data-theme~="dark"] .hp-hero{background:linear-gradient(135deg,#2b210c 0%,#1f1a12 55%,#10292b 100%);}
.hp-hero .in{padding:26px 20px 22px;}
.hp-hero h1{font-size:clamp(26px,3.6vw,38px);margin:10px 0 6px;}
.hp-hero .w-tag{color:#6b4a00;background:rgba(146,113,10,.12);border-color:rgba(146,113,10,.3);}
html[data-theme~="dark"] .hp-hero .w-tag{color:#f3d27a;background:rgba(243,210,122,.1);border-color:rgba(243,210,122,.32);}
.hp-hero .w-crumb a{color:#6b4a00;} html[data-theme~="dark"] .hp-hero .w-crumb a{color:#f3d27a;}
.hp-privacy{margin:10px 0 0;font-size:14.5px;line-height:1.55;color:var(--text-mid);max-width:860px;}
.hp-main{max-width:1280px;}
.hp-pick ul{columns:2 300px;padding-left:20px;line-height:1.9;}
.hp-msg{padding:14px 16px;border-radius:12px;background:var(--card);border:1px solid var(--border);}
.hp-err{color:#b42318;} html[data-theme~="dark"] .hp-err{color:#fca5a5;}
.hp-bar{position:sticky;top:56px;z-index:30;padding:8px;margin:12px 0 0;background:var(--card);border:1px solid var(--border);border-radius:14px;box-shadow:0 4px 14px rgba(15,30,46,.08);}
/* Dec 9 2026 (Renal Care Matters: "the buttons and tools above the PDF can be laid out better"): one row in three groups,
   mark-up tools in a segmented tray | undo, redo | Print, Save PDF, Share pushed right; tool options on their own line below. */
.hp-row{display:flex;align-items:center;gap:10px;}
.hp-bar .grp{display:flex;align-items:center;gap:2px;}
.hp-tools{padding:3px;border-radius:12px;background:var(--soft);min-width:0;overflow-x:auto;scrollbar-width:none;}
.hp-tools::-webkit-scrollbar{display:none;}
.hp-hist{padding-left:8px;border-left:1px solid var(--border);}
.hp-out{margin-left:auto;gap:6px;}
.hp-tool .s{display:none;}
.hp-b.hp-ghost{border-color:var(--border);}
.hp-legacy{margin:0 0 10px;padding:10px 12px;border:1px solid #b8860b;border-radius:10px;background:var(--soft);font-size:13.5px;line-height:1.5;}
.hp-legacy p{margin:0 0 8px;}
.hp-legacy .hp-b{margin:2px 4px 2px 0;}
.hp-b{display:inline-flex;align-items:center;justify-content:center;gap:6px;min-height:40px;min-width:40px;padding:6px 10px;border-radius:10px;border:1px solid transparent;background:transparent;color:var(--text);font:700 13.5px/1 Inter,system-ui,sans-serif;cursor:pointer;}
.hp-b:hover{background:var(--soft);}
.hp-b[aria-pressed="true"]{background:#6b4a00;color:#fff;}
html[data-theme~="dark"] .hp-b[aria-pressed="true"]{background:#f3d27a;color:#1f1a12;}
.hp-b:disabled{opacity:.45;cursor:default;}
.hp-b svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
.hp-b.main{background:#6b4a00;color:#fff;} .hp-b.main:hover{background:#7f5a06;}
html[data-theme~="dark"] .hp-b.main{background:#f3d27a;color:#1f1a12;}
.hp-b:focus-visible,.hp-sw:focus-visible{outline:3px solid #b8860b;outline-offset:2px;}
.hp-sw{width:26px;height:26px;border-radius:50%;border:2px solid var(--border);cursor:pointer;padding:0;}
.hp-sw[aria-pressed="true"]{border-color:var(--text);box-shadow:0 0 0 2px var(--card) inset;}
.hp-opts{display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;min-height:30px;margin:8px 2px 0;padding-top:8px;border-top:1px solid var(--border);font:600 13px/1.3 Inter,system-ui,sans-serif;color:var(--text-mid);}
.hp-opts:empty{display:none;}
.hp-opts .hp-b{min-height:34px;}
.hp-opts select{min-height:34px;border-radius:8px;border:1px solid var(--border);background:var(--card);color:var(--text);font:600 13px Inter,system-ui,sans-serif;}
.hp-status{margin:8px 2px 0;font:600 14px/1.4 Manrope,system-ui,sans-serif;color:var(--text-mid);min-height:20px;}
.hp-lang{margin:10px 0 0;padding:10px 14px;border-radius:12px;background:#e0e7ff;color:#312e81;font-size:14.5px;}
html[data-theme~="dark"] .hp-lang{background:rgba(165,180,252,.14);color:#c7d2fe;}
.hp-wrap{display:grid;grid-template-columns:150px minmax(0,1fr) 300px;gap:16px;margin-top:14px;align-items:start;}
.hp-thumbs{position:sticky;top:130px;max-height:calc(100vh - 150px);overflow:auto;display:flex;flex-direction:column;gap:10px;padding:2px;}
.hp-th{display:block;background:var(--card);border:1px solid var(--border);border-radius:10px;padding:6px;text-align:center;font:700 12px/1.2 Inter,system-ui,sans-serif;color:var(--text-mid);}
.hp-th canvas{display:block;width:100%;height:auto;margin:0 auto 6px;border-radius:4px;background:#fff;cursor:pointer;}
.hp-th.off canvas{opacity:.3;}
.hp-th label{display:flex;gap:6px;align-items:center;justify-content:center;cursor:pointer;}
.hp-th input{width:18px;height:18px;accent-color:#6b4a00;}
.hp-pages{display:flex;flex-direction:column;gap:18px;align-items:center;}
.hp-page{position:relative;background:#fff;box-shadow:0 4px 18px rgba(15,30,46,.16);border-radius:4px;touch-action:pan-x pan-y pinch-zoom;}
.hp-page.off{opacity:.45;}
.hp-page canvas.pdf{display:block;width:100%;height:auto;}
.hp-page canvas.ink{position:absolute;inset:0;width:100%;height:100%;}
.hp-page canvas.ink{pointer-events:none;}
.hp-page .flds{position:absolute;inset:0;z-index:2;}
.hp-page .lay{position:absolute;inset:0;z-index:3;}
.hp-tool-select .hp-page .lay{pointer-events:none;} .hp-tool-select .hp-page .hp-a{pointer-events:auto;}
.hp-tool-draw .hp-page .lay{touch-action:none;cursor:crosshair;}
.hp-tool-note .hp-page .lay,.hp-tool-text .hp-page .lay,.hp-tool-stamp .hp-page .lay{cursor:copy;}
.hp-tool-erase .hp-page .lay{cursor:not-allowed;touch-action:none;}
.hp-f{position:absolute;box-sizing:border-box;margin:0;padding:0 2px;border:1px solid rgba(37,99,235,.45);background:rgba(219,234,254,.55);color:#111;font-family:Helvetica,Arial,sans-serif;border-radius:2px;}
.hp-f:focus{outline:2px solid #2563eb;background:rgba(255,255,255,.95);}
textarea.hp-f{resize:none;line-height:1.2;}
input[type=checkbox].hp-f{accent-color:#1d4ed8;background:none;}
.hp-a{position:absolute;box-sizing:border-box;}
.hp-a.note{background:#fef3a7;border:1px solid #d4b106;box-shadow:0 2px 6px rgba(0,0,0,.18);padding:4px;border-radius:3px;}
.hp-a.text{background:rgba(255,255,255,.01);border:1px dashed rgba(107,74,0,.55);padding:2px;}
.hp-a textarea{display:block;width:100%;height:100%;border:0;background:transparent;resize:none;font-family:Helvetica,Arial,sans-serif;color:inherit;padding:0;margin:0;line-height:1.2;outline:none;overflow:hidden;}
.hp-a.stamp{display:flex;align-items:center;justify-content:center;cursor:move;}
.hp-a.sel{outline:2px solid #2563eb;outline-offset:2px;}
.hp-a .x{position:absolute;top:-12px;right:-12px;width:24px;height:24px;border-radius:50%;border:0;background:#1f2937;color:#fff;font:700 14px/24px Inter,system-ui,sans-serif;cursor:pointer;display:none;}
.hp-a.sel .x{display:block;}
.hp-a .grip{position:absolute;left:-10px;top:-10px;width:20px;height:20px;border-radius:50%;background:#2563eb;cursor:move;display:none;touch-action:none;}
.hp-a.sel .grip{display:block;}
.hp-side{position:sticky;top:130px;max-height:calc(100vh - 150px);overflow:auto;display:flex;flex-direction:column;gap:12px;}
.hp-card{background:var(--card);border:1px solid var(--border);border-radius:14px;padding:12px 14px;}
.hp-card h3{font:800 15px/1.3 Inter,system-ui,sans-serif;margin:0 0 8px;color:var(--text);}
.hp-card label{display:block;font:700 12.5px/1.3 Inter,system-ui,sans-serif;color:var(--text-mid);margin:8px 0 3px;}
.hp-card input[type=text],.hp-card input[type=date],.hp-card textarea{width:100%;box-sizing:border-box;min-height:36px;padding:6px 9px;border-radius:8px;border:1px solid var(--border);background:var(--bg);color:var(--text);font:500 14px Manrope,system-ui,sans-serif;}
.hp-card textarea{min-height:60px;resize:vertical;}
.hp-card .row2{display:grid;grid-template-columns:1fr 1fr;gap:6px;}
.hp-card .chk{display:flex;gap:8px;align-items:flex-start;font:600 13px/1.4 Manrope,system-ui,sans-serif;color:var(--text-mid);margin:8px 0 0;}
.hp-card .chk input{width:18px;height:18px;margin:1px 0 0;accent-color:#6b4a00;flex:none;}
.hp-card .small{font-size:12.5px;color:var(--muted);margin:6px 0 0;line-height:1.45;}
.hp-cn-prev{border:1px dashed #c9a227;border-radius:10px;padding:8px 10px;font-size:12.5px;color:var(--text-mid);}
@media (max-width:1100px){.hp-wrap{grid-template-columns:110px minmax(0,1fr);}.hp-side{grid-column:1/-1;position:static;max-height:none;}}
/* Narrower screens: tool labels go under their icons; below 1000 px the tools take a full row and the
   history and output groups share the second row (iPad portrait); phones keep 44 px targets. */
@media (max-width:1240px){.hp-tool{flex-direction:column;gap:3px;min-width:58px;padding:5px 6px;font-size:11.5px;}}
@media (max-width:1000px){.hp-row{flex-wrap:wrap;row-gap:8px;}.hp-tools{flex:1 1 100%;justify-content:space-between;}.hp-tools .hp-tool{flex:1 1 0;}.hp-hist{border-left:0;padding-left:0;}}
@media (max-width:700px){.hp-wrap{grid-template-columns:1fr;}.hp-thumbs{position:static;flex-direction:row;overflow-x:auto;max-height:none;}
 .hp-th{flex:0 0 92px;}.hp-bar{padding:6px;}.hp-hero .in{padding:20px 16px 16px;}
 .hp-tools .hp-tool{min-width:44px;min-height:48px;padding:4px 2px;font-size:10.5px;}.hp-tool[data-tool="select"] .l{display:none;}.hp-tool .s{display:inline;}
 .hp-b.hp-ico{min-width:44px;min-height:44px;}.hp-out .hp-b{min-height:44px;padding:6px 10px;}.hp-opts{margin-top:6px;padding-top:6px;}}
@media (max-width:400px){.hp-out .hp-b{padding:6px 8px;font-size:12.5px;}.hp-out .hp-b svg{display:none;}.hp-out #hp-print svg{display:inline;}}
/* Dec 18 2026 (Renal Care Matters: "streamline"): shorter hero; the side panel is four folding cards with a state
   line in each header; the notes page fields show only while it is ticked; under 1100 px the panel sits ABOVE the
   pages (it used to fall below all of them), cards folded, two per row on tablets. */
.hp-hero .in{padding:18px 20px 16px;}
.hp-hero h1{font-size:clamp(24px,3vw,34px);margin:8px 0 4px;}
.hp-hero .w-lead{margin:0;}
.hp-privacy{margin:6px 0 0;font-size:14px;}
details.hp-card{padding:0;}
details.hp-card>summary{display:flex;align-items:center;gap:8px;min-height:48px;padding:6px 14px;cursor:pointer;list-style:none;border-radius:14px;}
details.hp-card>summary::-webkit-details-marker{display:none;}
details.hp-card>summary:focus-visible{outline:3px solid #b8860b;outline-offset:-2px;}
details.hp-card>summary .t{font:800 15px/1.3 Inter,system-ui,sans-serif;color:var(--text);}
details.hp-card>summary .st{margin-left:auto;font:600 12.5px/1.2 Inter,system-ui,sans-serif;color:var(--text-mid);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:55%;}
details.hp-card>summary::after{content:"";flex:none;width:8px;height:8px;margin:0 2px 3px 4px;border-right:2px solid var(--text-mid);border-bottom:2px solid var(--text-mid);transform:rotate(45deg);transition:transform .15s;}
details.hp-card[open]>summary::after{transform:rotate(-135deg);margin-bottom:-3px;}
details.hp-card .bd{padding:0 14px 14px;}
details.hp-card .bd>:first-child{margin-top:0;}
.hp-card h4{font:800 13.5px/1.3 Inter,system-ui,sans-serif;color:var(--text);margin:14px 0 0;}
.hp-card:has(#hp-notes-on:not(:checked)) .hp-notes-body{display:none;}
.hp-b.hp-sm{min-height:36px;margin-top:8px;font-size:13px;}
.hp-help{margin:0;padding-left:18px;font-size:13px;line-height:1.5;color:var(--text-mid);}
.hp-help li{margin:0 0 5px;}
/* The shared "Remember patient demographics" block (assets/patient-profile.js) in the house card style. */
.hp-card div.no-print{margin:8px 0 0!important;font-size:12.5px!important;}
.hp-card div.no-print label{display:flex!important;gap:8px;align-items:flex-start!important;margin:0;font:600 13px/1.4 Manrope,system-ui,sans-serif;color:var(--text-mid);}
.hp-card div.no-print label input{width:18px;height:18px;margin:1px 0 0;accent-color:#6b4a00;flex:none;}
.hp-card div.no-print p{margin:4px 0 0 26px!important;font-size:12px;line-height:1.45;color:var(--muted);}
.hp-card div.no-print p:empty{display:none;}
.hp-card #rcm-forget-patient{margin:6px 0 0 26px;min-height:32px;padding:4px 10px;border-radius:8px;border:1px solid var(--border);background:transparent;color:var(--text);font:700 12.5px Inter,system-ui,sans-serif;cursor:pointer;}
@media (max-width:1100px){.hp-side{grid-row:1;display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));align-items:start;}}
@media (max-width:700px){.hp-side{gap:6px;}details.hp-card>summary{min-height:44px;padding:4px 12px;}details.hp-card .bd{padding:0 12px 12px;}}
@media print{.hp-bar,.hp-side,.hp-thumbs,.hp-hero,.site-header,.float-controls,footer{display:none!important;}}
/* Dec 16 2026: clinic logo status under the Clinic box, its preview on the page, and the Print / Save PDF menu
   (full pages or a folded booklet). Menu items are 56 px touch targets. */
.hp-clogo-st{margin:6px 0 2px;font-size:13px;line-height:1.45;color:var(--text-mid);}
.hp-clogo-st:empty{display:none;}
.hp-clogo-st.on{display:flex;gap:10px;align-items:center;padding:8px 10px;border-radius:10px;background:#eef8f1;border:1px solid #9fd3b1;color:#1d4d32;}
html[data-theme~="dark"] .hp-clogo-st.on{background:rgba(134,239,172,.1);border-color:rgba(134,239,172,.35);color:#c9f5d7;}
.hp-clogo-st img{width:38px;height:38px;object-fit:contain;flex:none;background:#fff;border-radius:50%;}
.hp-clogo{position:absolute;z-index:4;pointer-events:none;object-fit:contain;outline:1.5px dashed rgba(29,78,216,.55);outline-offset:3px;border-radius:4px;}
.hp-menu{position:fixed;z-index:1000;display:flex;flex-direction:column;gap:4px;padding:6px;background:var(--card);border:1px solid var(--border);border-radius:14px;box-shadow:0 14px 40px rgba(15,30,46,.22);}
.hp-menu[hidden]{display:none;}
.hp-menu button{display:flex;gap:12px;align-items:center;width:100%;min-height:56px;padding:8px 12px;border:0;border-radius:10px;background:transparent;color:var(--text);text-align:left;cursor:pointer;font:inherit;}
.hp-menu button:hover:not(:disabled),.hp-menu button:focus-visible{background:var(--soft);}
.hp-menu button:focus-visible{outline:3px solid #b8860b;outline-offset:-1px;}
.hp-menu button:disabled{opacity:.55;cursor:default;}
.hp-menu svg{width:22px;height:22px;flex:none;fill:none;stroke:#6b4a00;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;}
html[data-theme~="dark"] .hp-menu svg{stroke:#f3d27a;}
.hp-menu b{display:block;font:700 15px/1.25 Inter,system-ui,sans-serif;}
.hp-menu small{display:block;margin-top:2px;font-size:13px;line-height:1.35;color:var(--text-mid);}
</style>"""


# ---------------------------------------------------------------- share card
def og_card() -> bytes:
    """Matching dark landing share card with the canonical Care Loop artwork."""
    from PIL import Image, ImageDraw, ImageFont
    import io
    im = Image.new("RGB", (1200, 630), "#091f30")
    d = ImageDraw.Draw(im)
    for x in range(1200):
        t = x / 1200
        d.line((x, 0, x, 630), fill=(int(9-3*t), int(31+17*t), int(48+2*t)))
    fonts = DL / "_fonts"
    bold = ImageFont.truetype(str(fonts / "Inter-ExtraBold.ttf"), 78)
    small = ImageFont.truetype(str(fonts / "Inter-SemiBold.ttf"), 24)
    mid = ImageFont.truetype(str(fonts / "Inter-SemiBold.ttf"), 27)
    logo = Image.open(REPO / "brand/logo-horizontal-dark.png").convert("RGBA")
    logo.thumbnail((230, 87), Image.Resampling.LANCZOS)
    im.paste(logo, (66, 44), logo)
    d.text((68, 176), "PRINTABLE HANDOUTS & BOOKLETS", font=small, fill="#a4d3ce")
    d.text((62, 226), "Kidney care.", font=bold, fill="#f3f7f7")
    d.text((62, 315), "To take home.", font=bold, fill="#eacd8e")
    d.text((68, 438), "Free to print, fill in, and share.", font=mid, fill="#c2d6dd")
    d.text((68, 548), "renalcarematters.com/downloads", font=small, fill="#aac7d0")
    # Use a real catalog cover, preserving its original printed content.
    cover = Image.open(REPO / "images/downloads/rcm-cholesterol-diet-guide.webp").convert("RGBA")
    cover.thumbnail((260, 370), Image.Resampling.LANCZOS)
    d.rounded_rectangle((866, 162, 1142, 552), 10, fill="#1d5054")
    im.paste(cover, (840, 145), cover)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=86, optimize=True, progressive=True)
    return buf.getvalue()


# ---------------------------------------------------------------- main
def main() -> int:
    check = "--check" in sys.argv
    rows = items()
    tls = [r["tl"] for r in rows if r.get("tl")]
    thumbs = ensure_thumbs(rows + tls, check)
    out = {DL / "index.html": landing(rows).encode("utf-8"),
           DL / "prepare.html": prepare_page(rows + tls).encode("utf-8"),
           DL / "packet.html": pk.page(rows, CATS, bw, finish, bk_name(), PDFLIB, hp.share_js()).encode("utf-8"),
           REPO / "assets" / js_name(): JS_SRC.read_bytes(),
           REPO / "assets" / pk.js_name(): pk.SRC.read_bytes(),
           REPO / "assets" / bk_name(): BK_SRC.read_bytes(),
           REPO / "images" / "og" / "handouts.jpg": og_card()}
    pages, page_imgs, old_pages = hp.build(rows + tls, CAT_LABEL, dict(LANGS), MONTHS, bw, finish, bk_name(), PDFLIB, check)
    out.update(pages)
    thumbs = thumbs + page_imgs
    stale = [p for p, b in out.items() if not p.exists() or p.read_bytes() != b]
    old_js = ([p for p in (REPO / "assets").glob("handout-prepare.*.js") if p.name != js_name()]
              + [p for p in (REPO / "assets").glob("handout-booklet.*.js") if p.name != bk_name()]
              + [p for p in (REPO / "assets").glob("handout-packet.*.js") if p.name != pk.js_name()])
    if check:
        bad = [str(p.relative_to(REPO)) for p in stale + thumbs + old_pages + [p for p in old_js if may_prune(p)]]
        if bad:
            print("handouts: stale:", ", ".join(bad))
            return 1
        print("handouts: up to date")
        return 0
    for p, b in out.items():
        if p in stale:
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(b)
    for p in old_js:
        prune_asset(p)
    for p in old_pages:
        if p.suffix == ".html":
            p.unlink()
        else:
            prune_asset(p)
    pub = [r for r in rows if r["published"]]
    hidden = [r["slug"] for r in rows if not r["published"]]
    print(f"handouts: {len(pub)} published, {len(hidden)} hidden; wrote {len(stale)} file(s), {len(thumbs)} thumbnail(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
