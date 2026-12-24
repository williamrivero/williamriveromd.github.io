#!/usr/bin/env python3
"""Sitewide search index for the header search overlay (Dec 8 2026, Dr. Rivero).

Writes data/site-search.json, the one file the magnifier in the top bar (assets/site-nav.js) fetches the first
time a visitor opens search. It is built only from what the site already publishes, so nothing is hand-edited:

  guides     guides/index.html tiles (title, teaser, data-text) + the first terms of guides/search-index.json
  handouts   downloads/index.html cards (title, description, data-q)
  tools      the tool cards of assets/site-nav.js (label + hint, so a renamed tool such as Rx Check follows the menu),
             a few sub-tools, and every calculator in guides/calc-search-index.json
  videos     watch/*.html (title + description)
  drugs      drugs/search-index.json generic names, class and up to 3 brands
  academy    academy/*.html (track hubs first, then modules)
  journal    journal-club/*.html appraisals
  pages      section landing pages (Academy, Atlas, Physiology, About ...)

Format: {"v":1,"g":[[group id, label], ...],"r":[[group index, title, url, description, keywords], ...]}.
Run after adding pages; the sitemap workflow runs it on every push. Idempotent: same input, same bytes.

    python3 tools/search/build_site_search.py           # write
    python3 tools/search/build_site_search.py --check   # exit 1 if stale
"""
import glob
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "data", "site-search.json")

GROUPS = [("guides", "Guides"), ("handouts", "Handouts & Booklets"), ("tools", "Tools"), ("videos", "How-to videos"),
          ("drugs", "Drugs"), ("academy", "Academy"), ("journal", "Journal Club"), ("pages", "Pages")]
GI = {g: i for i, (g, _) in enumerate(GROUPS)}


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def clean(s, n=None):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(s)
    s = re.sub(r"\s+", " ", s).strip()
    if n and len(s) > n:
        s = s[:n].rsplit(" ", 1)[0].rstrip(",;:—-") + "…"
    return s


def meta(s, name):
    m = re.search(r'<meta\s+(?:name|property)="%s"\s+content="([^"]*)"' % re.escape(name), s)
    return clean(m.group(1)) if m else ""


def title_of(s):
    m = re.search(r"<title>(.*?)</title>", s, re.S)
    t = clean(m.group(1)) if m else ""
    return re.split(r"\s+[·|]\s+", t)[0].strip()


def h1_of(s):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    return clean(m.group(1)) if m else ""


def kw(*parts, n=260):
    """Lowercase, de-duplicated keyword string (search only; never shown)."""
    seen, out = set(), []
    for p in parts:
        for w in re.findall(r"[a-z0-9][a-z0-9'’+-]*", clean(p).lower()):
            if len(w) > 1 and w not in seen:
                seen.add(w)
                out.append(w)
    s = " ".join(out)
    return s[:n].rsplit(" ", 1)[0] if len(s) > n else s


def clean_url(u):
    u = re.sub(r"\.html(?=$|[#?])", "", u)
    u = re.sub(r"/index(?=$|[#?])", "/", u)
    return u


def guides(rows):
    s = read("guides/index.html")
    terms = json.loads(read("guides/search-index.json"))
    seen = set()
    for m in re.finditer(r'<a href="([^"]+\.html)" class="guide-tile[^"]*"([^>]*)>(.*?)</a>', s, re.S):
        href, attrs, body = m.groups()
        if href.startswith(("http", "/", "../")) or href.startswith("calc-") or href in seen:
            continue
        seen.add(href)
        t = re.search(r'class="tile-title">(.*?)</div>', body, re.S)
        d = re.search(r'class="tile-teaser">(.*?)</div>', body, re.S)
        dt = re.search(r'data-text="([^"]*)"', attrs)
        extra = " ".join((terms.get(href) or "").split()[:40])
        rows.append([GI["guides"], clean(t.group(1)) if t else href, clean_url("/guides/" + href),
                     clean(d.group(1) if d else "", 140), kw(dt.group(1) if dt else "", extra)])


def handouts(rows):
    s = read("downloads/index.html")
    for m in re.finditer(r'<article class="ho-card"([^>]*)>(.*?)</article>', s, re.S):
        attrs, body = m.groups()
        a = re.search(r'<h3><a href="([^"]+)"[^>]*>(.*?)</a>', body, re.S)
        if not a:
            continue
        d = re.search(r'class="ho-desc">(.*?)</p>', body, re.S)
        q = re.search(r'data-q="([^"]*)"', attrs)
        rows.append([GI["handouts"], clean(a.group(2)), a.group(1), clean(d.group(1) if d else "", 140),
                     kw(q.group(1) if q else "", "handout pdf printable")])


# Tools from the menu (label + hint come from assets/site-nav.js ITEMS) and their sub-links.
MENU_TOOLS = [("rxcheck", "/drugs/rx-check", "rx check renal dose dosing prescription adjust egfr crcl safety prescribe"),
              ("drugs", "/drugs/", "drug index monographs medicines dosing brands philippines"),
              ("calculators", "/guides/calculators", "calculator calculators score egfr"),
              ("labs", "/guides/lab-interpreter-guide", "lab interpreter laboratory results report pdf photo creatinine potassium"),
              ("nutrition", "/guides/calculators#nutrition", "nutrition diet protein potassium phosphorus sodium"),
              ("locator", "/kidney-care/", "kidney care finder dialysis center facility near me hospital assistance"),
              ("reasoning", "/clinical-reasoning/", "renal rounds clinical reasoning case"),
              ("arcade", "/renal-arcade", "games arcade play")]
SUB_TOOLS = [("Interaction Analyzer", "/drugs/interactions", "Check interactions between the medicines on a list", "interaction interactions drug checker"),
             ("Med Scheduler", "/drugs/med-scheduler", "Turn a medicine list into a daily schedule", "medication schedule timetable pill"),
             ("SC/PWD discount calculator", "/drugs/scpwd-calculator", "Senior citizen and PWD discounts on medicines", "senior citizen pwd discount vat"),
             ("Nutrition Calculator", "/guides/calc-ckd-nutrition-rx", "Diet prescription for CKD, dialysis and transplant", "nutrition prescription protein energy diet"),
             ("Recipe Analyzer", "/guides/ckd-recipe-analyzer", "Potassium, phosphorus, sodium and protein in a recipe", "recipe filipino food analyzer"),
             ("Food Label Scanner", "/guides/ckd-label-scanner", "Read a nutrition label for kidney diet limits", "food label scanner nutrition facts"),
             ("Symptom Checker", "/guides/symptom-checker", "When to call, when to go to the ER", "symptoms emergency warning signs")]


def tools(rows):
    nav = read("assets/site-nav.js")
    items = {}
    for m in re.finditer(r'(\w+):\s*\{\s*label:\s*"([^"]+)"[^}]*?hint:\s*"([^"]+)"', nav):
        items[m.group(1)] = (m.group(2), m.group(3))
    for key, url, k in MENU_TOOLS:
        if key in items:
            label, hint = items[key]
            rows.append([GI["tools"], label, url, hint, kw(label, k)])
    for t, u, d, k in SUB_TOOLS:
        rows.append([GI["tools"], t, u, d, kw(t, k)])
    calc = json.loads(read("guides/calc-search-index.json"))
    have = {r[2] for r in rows}
    for c in calc.get("tools", []):
        h = c.get("h", "")
        u = h if h.startswith(("http", "/")) else clean_url("/guides/" + h)
        if u in have:
            continue
        t = re.split(r"\s+[—–]\s+", clean(c.get("t", "")))[0]
        rows.append([GI["tools"], t, u, clean(c.get("d", ""), 120), kw(c.get("t", ""), c.get("k", ""), "calculator")])


def videos(rows):
    for p in sorted(glob.glob(os.path.join(ROOT, "watch", "*.html"))):
        name = os.path.basename(p)[:-5]
        if name == "index":
            continue
        s = read(os.path.relpath(p, ROOT))
        if 'name="robots" content="noindex' in s:
            continue
        t = title_of(s).replace(": a cartoon explainer", "")
        rows.append([GI["videos"], t, "/watch/" + name, meta(s, "description")[:140], kw(t, "video explainer watch")])


def drugs(rows):
    for d in json.loads(read("drugs/search-index.json")):
        b = d.get("b") or []
        desc = d.get("c", "")
        if b:
            desc = (desc + " · " if desc else "") + ", ".join(b[:3])
        rows.append([GI["drugs"], d["n"], "/drugs/" + d["s"], clean(desc, 110),
                     kw(" ".join(d.get("i") or []), " ".join(b[:12]), n=200)])


def academy(rows):
    hubs, mods = [], []
    for p in sorted(glob.glob(os.path.join(ROOT, "academy", "*.html"))):
        f = os.path.basename(p)
        if re.search(r"pretest|review-deck|-final-exam|404", f):
            continue
        s = read("academy/" + f)
        if 'content="noindex' in s:
            continue
        t = title_of(s) or h1_of(s)
        if not t:
            continue
        row = [GI["academy"], t, clean_url("/academy/" + f), meta(s, "description")[:130], kw(meta(s, "keywords"), n=160)]
        (mods if re.search(r"-\d\d-", f) else hubs).append(row)
    rows.extend(hubs + mods)


def journal(rows):
    for p in sorted(glob.glob(os.path.join(ROOT, "journal-club", "*.html"))):
        f = os.path.basename(p)
        if f == "index.html":
            continue
        s = read("journal-club/" + f)
        if 'content="noindex' in s:
            continue
        rows.append([GI["journal"], title_of(s), clean_url("/journal-club/" + f), meta(s, "description")[:140],
                     kw(meta(s, "keywords"), "journal club appraisal trial study", n=180)])


PAGES = [("Home", "/", "Renal Care Matters home"), ("My Kidney Journey", "/my-kidney-journey/", "What brings you here today? A pathway for high creatinine, new CKD, a first visit, dialysis, transplant, caregivers and after the hospital"), ("Kidney Pathways for Doctors", "/kidney-pathways/", "Clinician pathways: low eGFR or albuminuria, CKD follow-up, when to refer, AKI, high potassium, preparing for kidney failure, nephrology clearance before surgery or contrast, renal diet referral"), ("Guides", "/guides/", "Every guide, by topic and audience"),
         ("Handouts & Booklets", "/downloads/", "Printable, fillable handouts and booklets (PDF)"),
         ("Academy", "/academy/", "Training for every role in kidney care"),
         ("Physiology course", "/guides/normal-kidney-physiology", "Normal kidney physiology, a 13-part course"),
         ("How the kidney works", "/guides/how-the-kidney-works", "Interactive nephron: tap a segment for its transporters, hormones, drugs and diseases"),
         ("Nephrology Atlas", "/atlas/", "Illustrations, 3D models, radiology and biopsy cases, video lessons"),
         ("Journal Club", "/journal-club/", "Appraise new kidney research before you use it"),
         ("Emergency Readiness", "/academy/emergency-readiness", "Resuscitation and disaster training, quick cards"),
         ("How-to videos", "/watch/", "Short explainers that show how to use each tool"),
         ("What's new", "/updates", "Site updates and new features"),
         ("About", "/about", "Clinics, schedules and appointments"),
         ("Feedback", "/review", "Rate the site, tell us what to improve"),
         ("Help", "/help", "How do I save a page, print a booklet, use sample data, fix an old page, change theme or language? Report a problem"),
         ("Why it's free", "/why-free", "A word from the author on funding, ties and accuracy")]


def pages(rows):
    for t, u, d in PAGES:
        rows.append([GI["pages"], t, u, d, kw(t, d)])


def build():
    rows = []
    for fn in (guides, handouts, tools, videos, drugs, academy, journal, pages):
        fn(rows)
    # one row per URL (first one wins: a guide stays a guide even if a menu also lists it)
    seen, out = set(), []
    for r in rows:
        if r[2] in seen or not r[1]:
            continue
        seen.add(r[2])
        # drop keywords already in the title or description
        shown = set(re.findall(r"[a-z0-9]+", (r[1] + " " + r[3]).lower()))
        r[4] = " ".join(w for w in r[4].split() if w not in shown)
        out.append(r)
    data = {"v": 1, "g": [list(g) for g in GROUPS], "r": out}
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")) + "\n"


def main():
    text = build()
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if "--check" in sys.argv:
        sys.exit(0 if old == text else 1)
    if old != text:
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        with open(OUT, "w", encoding="utf-8") as f:
            f.write(text)
    d = json.loads(text)
    counts = {}
    for r in d["r"]:
        counts[d["g"][r[0]][1]] = counts.get(d["g"][r[0]][1], 0) + 1
    print("site-search.json: %d entries, %d KB %s" % (len(d["r"]), len(text.encode()) // 1024, counts))


if __name__ == "__main__":
    main()
