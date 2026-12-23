#!/usr/bin/env python3
"""Navigation aids data + guide breadcrumbs (Dec 8 2026, Dr. Rivero: "Do this, some are there already, improve on them").

Two jobs, both idempotent (a second run changes nothing):

1. data/nav-aids.json, fetched by assets/nav-aids.js on guide pages only (lazily, after the page is idle):
     {"v":1,"g":{"/guides/<stem>":[section label, section anchor, sub label, sub anchor, audience]},
      "k":{"/guides/<stem>":[[kind, title, url], ...]}}
   "k" is the "Keep going" block shown where a guide's content ends: the matching handout, tool, calculator and
   video. Each pick prefers an explicit link (the guide links the item, the item's page links the guide, a
   calculator's Related Guides lists the guide) and otherwise needs a clear text match (TF-IDF over the title,
   description and keywords in data/site-search.json). Nothing is added when nothing fits.

2. Breadcrumbs on content guides: a <nav class="rcm-crumbs"> right before each hero label (.hero-tag):
   Home > Guides > <category> > <sub-group>, from the guide's tile in guides/index.html, plus a BreadcrumbList
   JSON-LD block (skipped where a guide already has one). Styles come from site-nav.js frameCss().

    python3 tools/nav/build_nav_aids.py           # write both
    python3 tools/nav/build_nav_aids.py --check   # exit 1 if anything is stale
Run after tools/search/build_site_search.py (it reads data/site-search.json); the sitemap workflow does.
"""
import html
import json
import math
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "data", "nav-aids.json")
SITE = "https://renalcarematters.com"

STOP = set("""a an and are as at be by can do does for from has have how i if in into is it its my of on or our
per so than that the their them then there these this to too up us use used using via was we what when where which
who why will with without you your yours not no all any more most less very also only just about after before
guide guides patient patients care clinician clinicians kidney kidneys renal philippines filipino pdf download
companion handout free plain-language plain language card log page explainer video watch tool tools calculator
calculators what's new one two three""".split())


def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return f.read()


def clean(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def toks(s):
    return [w for w in re.findall(r"[a-z][a-z0-9-]{2,}", (s or "").lower()) if w not in STOP]


def stem_of(url):
    m = re.search(r"/guides/([a-z0-9-]+?)(?:\.html)?(?:[#?].*)?$", url)
    return m.group(1) if m else None


def norm(url):
    """Site-absolute, extensionless (downloads keep .pdf)."""
    u = url.split("#")[0].split("?")[0]
    u = re.sub(r"^(\.\./)+", "/", u)
    if not u.startswith("/"):
        u = "/guides/" + u
    return re.sub(r"\.html$", "", u)


# ---------------------------------------------------------------- guides index: categories
def categories():
    s = read("guides/index.html")
    out = {}
    sec_re = re.compile(r'<div class="guide-section" id="(sec-[a-z-]+)" data-section="([a-z-]+)">\s*'
                        r'<div class="section-header"[^>]*>.*?<span class="section-name">(.*?)</span>', re.S)
    secs = [(m.start(), m.group(1), clean(m.group(3))) for m in sec_re.finditer(s)]
    secs.append((len(s), None, None))
    for i in range(len(secs) - 1):
        a, sid, sname = secs[i]
        if sid in (None, "sec-downloads"):
            continue
        body = s[a:secs[i + 1][0]]
        parts = re.split(r'(<div class="sub-group" id="[a-z-]+" data-sub="[a-z-]+">\s*<div class="sub-head"><span class="sub-name">.*?</span>)', body, flags=re.S)
        cur = (None, None)
        for part in parts:
            m = re.match(r'<div class="sub-group" id="([a-z-]+)"[^>]*>\s*<div class="sub-head"><span class="sub-name">(.*?)</span>', part, re.S)
            if m:
                cur = (clean(m.group(2)), m.group(1))
                continue
            for h in re.findall(r'<a href="([^"]+)" class="guide-tile', part):
                st = stem_of(norm(h))
                if st and st not in out and "/guides/" in norm(h):
                    out[st] = [sname, sid, cur[0], cur[1]]
    aud = {}
    m = re.search(r"var AUD = (\{.*?\});", s)
    if m:
        for k, v in json.loads(m.group(1)).items():
            aud[k[:-5]] = v
    for st, v in out.items():
        v.append(aud.get(st, ""))
    return out


# ---------------------------------------------------------------- related ("Keep going")
W = lambda s: set(s.split())
ORDER = ["handout", "tool", "calculator", "video"]
# Hand picks for the guides most people start from (the text match is thin there or picks a narrower item)
OVERRIDES = {
    "first-nephrology-visit-guide": [("handout", "/handouts/my-kidney-care-plan")],
    "understanding-ckd": [("handout", "/downloads/rcm-know-your-ckd-stage.pdf"), ("calculator", "/guides/calc-egfr-ckd-epi"), ("tool", "/guides/lab-interpreter-guide")],
    "slowing-ckd-progression": [("handout", "/downloads/rcm-know-your-ckd-stage.pdf"), ("calculator", "/guides/calc-kfre")],
    "living-with-dialysis": [("handout", "/downloads/rcm-emergency-red-flag-card.pdf"), ("tool", "/kidney-care/"), ("calculator", "/guides/calc-idwg-fluid")],
    "starting-dialysis-new-beginning": [("handout", "/downloads/rcm-av-fistula-graft-self-care.pdf"), ("calculator", "/guides/calc-starting-dialysis-planner")],
    "kidney-transplant": [("handout", "/downloads/rcm-kidney-transplant-philippines.pdf"), ("calculator", "/guides/calc-donor-esrd-risk")],
    "organ-donation-philippines": [("handout", "/downloads/rcm-kidney-donation-philippines.pdf"), ("calculator", "/guides/calc-donor-esrd-risk")],
    "understanding-lab-results": [("tool", "/guides/lab-interpreter-guide")],
}
TOOLS = [
    ("/guides/lab-interpreter-guide", "Lab Interpreter", W("lab labs laboratory creatinine egfr results result test tests testing uacr albuminuria proteinuria urinalysis numbers hemoglobin ferritin")),
    ("/drugs/rx-check", "Renal Rx Check", W("medicine medicines medication medications drug drugs dose doses dosing nsaid nsaids antibiotic antibiotics metformin prescription prescribing painkillers pain")),
    ("/drugs/interactions", "Interaction Analyzer", W("interaction interactions supplement supplements herbal herbs vitamins polypharmacy")),
    ("/guides/ckd-recipe-analyzer", "Recipe Analyzer", W("recipe recipes cooking dish dishes meal meals food foods diet sodium salt potassium phosphorus protein ulam")),
    ("/guides/ckd-label-scanner", "Food Label Scanner", W("label labels packaged processed snacks canned instant noodles additives")),
    ("/kidney-care/", "Kidney Care Finder", W("dialysis center centers unit units transplant philhealth hmo travel transfer transient nephrologist")),
    ("/guides/symptom-checker", "Symptom Checker", W("symptom symptoms swelling edema breathless emergency urgent warning signs red-flag fever")),
]
def keep_going(cats):
    d = json.loads(read("data/site-search.json"))
    recs = d["r"]
    guides = {}
    for g, title, url, desc, kw in recs:
        if g == 0:
            st = stem_of(url)
            if st and st in cats:
                guides[st] = (title, desc, kw)
    items = []   # (kind, title, url, tokens)
    seen = set()
    for g, title, url, desc, kw in recs:
        u = norm(url)
        if u in seen:
            continue
        if g == 1:
            if re.search(r"(log|form|tracker|survey|workbook|flowsheet|flyer|booklet)", u):
                continue   # blank logs, forms and unit paperwork are not "next reads"
            kind = "handout"
        elif g == 2:
            kind = "calculator" if re.search(r"/guides/(calc-|mdcalc-|ckd-dri-calculator)", u) else "tool"
            if u in ("/guides/calculators", "/drugs/", "/renal-arcade", "/kidney-care/"):
                continue   # hubs, not a match
        elif g == 3:
            kind = "video"
        else:
            continue
        seen.add(u)
        items.append([kind, title, u, toks(title) * 3 + toks(desc) + toks(kw)])
    # document frequency over guides + items
    docs = [toks(t) * 3 + toks(ds) + toks(k) for t, ds, k in guides.values()] + [it[3] for it in items]
    df = Counter()
    for dt in docs:
        df.update(set(dt))
    N = len(docs)

    def vec(ts):
        c = Counter(ts)
        v = {w: (1 + math.log(n)) * math.log(N / df[w]) for w, n in c.items() if df[w]}
        nrm = math.sqrt(sum(x * x for x in v.values())) or 1
        return {w: x / nrm for w, x in v.items()}

    ivec = [vec(it[3]) for it in items]
    by_url = {it[2]: i for i, it in enumerate(items)}

    # explicit links: guide page -> item, item page -> guide
    links = {}
    for st in guides:
        p = os.path.join(ROOT, "guides", st + ".html")
        if not os.path.exists(p):
            continue
        s = read("guides/" + st + ".html")
        main = s.split('<div class="related-guides"')[0]
        got = set()
        for h in re.findall(r'href="([^"#]+\.(?:pdf|html))', main):
            u = norm(h if h.startswith(("/", "../")) else ("/guides/" + h))
            if u in by_url:
                got.add(u)
        links[st] = got
    back = {}
    for it in items:
        if it[0] == "calculator":
            path = it[2].lstrip("/") + ".html"
        elif it[0] == "handout":
            path = it[2].lstrip("/")[:-4] + ".html"
        else:
            continue
        if not os.path.exists(os.path.join(ROOT, path)):
            continue
        s = read(path)
        for h in re.findall(r'href="([^"#?]+?)(?:\.html)?["#?]', s):
            st = stem_of(norm(h if h.startswith(("/", "../")) else ("/guides/" + h)))
            if st in guides and st != stem_of(it[2]):
                back.setdefault(st, set()).add(it[2])
    tool_video = {"/drugs/rx-check": "/watch/rx-check", "/drugs/interactions": "/watch/interaction-checker",
                  "/drugs/med-scheduler": "/watch/med-scheduler", "/guides/lab-interpreter-guide": "/watch/lab-interpreter",
                  "/guides/calc-ckd-nutrition-rx": "/watch/nutrition-tools", "/guides/ckd-recipe-analyzer": "/watch/nutrition-tools",
                  "/guides/ckd-label-scanner": "/watch/nutrition-tools", "/kidney-care/": "/watch/kidney-care"}
    MIN = {"handout": 0.16, "calculator": 0.17, "video": 0.2}
    out = {}
    for st, (title, desc, kw) in sorted(guides.items()):
        gt = toks(title) * 3 + toks(desc) + toks(kw)
        gv = vec(gt)
        fwd, bk = links.get(st, set()), back.get(st, set())
        best = {}
        for i, it in enumerate(items):
            kind, u = it[0], it[2]
            if u == "/guides/" + st or kind == "tool":
                continue
            sim = sum(x * ivec[i].get(w, 0) for w, x in gv.items())
            if sim < 0.06:
                continue   # an explicit link alone is not enough: the topic must match too
            score = sim + (0.35 if u in fwd else 0) + (0.15 if u in bk else 0)
            if score < MIN[kind]:
                continue
            if kind not in best or score > best[kind][0]:
                best[kind] = (score, it)
        # one interactive tool, by the guide's own words (title words count three times)
        tool, tscore = None, 0
        for u, label, words in TOOLS:
            if u == "/guides/" + st:
                continue
            sc = sum(1 for w in gt if w in words)
            if sc > tscore:
                tool, tscore = (u, label), sc
        picks = []
        if "handout" in best:
            picks.append(["handout", best["handout"][1][1], best["handout"][1][2]])
        if tool and tscore >= 4:
            picks.append(["tool", tool[1], tool[0]])
        if "calculator" in best:
            picks.append(["calculator", best["calculator"][1][1], best["calculator"][1][2]])
        if "video" in best:
            picks.append(["video", best["video"][1][1], best["video"][1][2]])
        else:   # the explainer of the tool or calculator picked above, when it has one
            for kind, t, u in list(picks):
                v = tool_video.get(u)
                if v and v in by_url:
                    picks.append(["video", items[by_url[v]][1], v])
                    break
        tl = {u: label for u, label, _ in TOOLS}
        for kind, u in OVERRIDES.get(st, ()):
            if kind == "tool" and u in tl:
                picks = [p for p in picks if p[0] != kind] + [[kind, tl[u], u]]
            elif u in by_url:
                picks = [p for p in picks if p[0] != kind] + [[kind, items[by_url[u]][1], u]]
        picks.sort(key=lambda p: ORDER.index(p[0]))
        if picks:
            out["/guides/" + st] = picks
    return out


# ---------------------------------------------------------------- breadcrumbs in guide heroes
CRUMB_RE = re.compile(r'<nav class="rcm-crumbs"[^>]*>.*?</nav>\s*', re.S)
LD_RE = re.compile(r'<script type="application/ld\+json" id="rcm-crumbs-ld">.*?</script>\n', re.S)


def crumb_html(cat):
    sname, sid, sub, subid, _ = cat
    a = '<a href="/">Home</a><span aria-hidden="true">›</span><a href="/guides/">Guides</a>'
    a += '<span aria-hidden="true">›</span><a href="/guides/#%s">%s</a>' % (sid, html.escape(sname))
    if sub:
        a += '<span aria-hidden="true">›</span><a href="/guides/#%s">%s</a>' % (subid, html.escape(sub))
    return '<nav class="rcm-crumbs" aria-label="Breadcrumb">%s</nav>' % a


def crumb_ld(cat, st, title):
    sname, sid, sub, subid, _ = cat
    el = [("Home", SITE + "/"), ("Guides", SITE + "/guides/"), (sname, SITE + "/guides/#" + sid)]
    if sub:
        el.append((sub, SITE + "/guides/#" + subid))
    el.append((title, SITE + "/guides/" + st))
    data = {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(el)]}
    return '<script type="application/ld+json" id="rcm-crumbs-ld">%s</script>\n' % json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def patch_guide(text, st, cat):
    t = CRUMB_RE.sub("", text)
    t = LD_RE.sub("", t)
    # Keep the full category names in structured data and the navigation index.
    # These guides use compact visible labels to fit the four links on phones.
    display = list(cat)
    if st == "acute-kidney-injury-on-ckd" and cat[3] == "crit-aki":
        display[0], display[2] = "AKI", "AKI and CKD"
    elif st in ("organ-donation-philippines", "transplant-allograft-failure") and cat[3] == "neph-transplant":
        display[0], display[2] = "Nephrology", "Transplant"
    nav = crumb_html(display)
    # before each hero label that opens a hero (patient hero, separate clinician hero)
    t = t.replace('<div class="hero-tag', nav + '<div class="hero-tag')
    if 'rcm-crumbs' not in t:
        return text
    if '"BreadcrumbList"' not in t:
        tm = re.search(r"<title>(.*?)</title>", t, re.S)
        title = re.split(r"\s+[·|]\s+", clean(tm.group(1)))[0] if tm else st
        t = t.replace("</head>", crumb_ld(cat, st, title) + "</head>", 1)
    return t


def main():
    check = "--check" in sys.argv
    cats = categories()
    data = {"v": 1, "g": {"/guides/" + k: v for k, v in sorted(cats.items())}, "k": keep_going(cats)}
    body = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n"
    stale = 0
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if old != body:
        stale += 1
        if not check:
            with open(OUT, "w", encoding="utf-8") as f:
                f.write(body)
    pages = 0
    for st, cat in sorted(cats.items()):
        p = os.path.join(ROOT, "guides", st + ".html")
        if not os.path.exists(p) or st.startswith(("calc-", "mdcalc-")):
            continue
        s = read("guides/" + st + ".html")
        n = patch_guide(s, st, cat)
        if n != s:
            pages += 1
            if not check:
                with open(p, "w", encoding="utf-8") as f:
                    f.write(n)
    print("nav-aids: %d guides with a category, %d with Keep going; data %s; guide pages %s: %d"
          % (len(cats), len(data["k"]), "stale" if old != body else "current", "to update" if check else "updated", pages))
    if check and (stale or pages):
        sys.exit(1)


if __name__ == "__main__":
    main()
