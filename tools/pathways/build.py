#!/usr/bin/env python3
"""Build Kidney Pathways for Doctors: /kidney-pathways/ and its pathways, from content.py.

    python3 tools/pathways/build.py

Stops if a link points to a page that is not in the repository. Shares the page shell and the base look of
My Kidney Journey (tools/journey/build.py, assets/my-kidney-journey.css); its own look and behavior are in
assets/kidney-pathways.css and assets/kidney-pathways.js.
"""
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


J = load("journey_build", ROOT / "tools/journey/build.py")
C = load("pathways_content", HERE / "content.py")
G = load("pathways_figures", HERE / "figures.py")
E, check, have, ver, SITE = J.E, J.check, J.have, J.ver, J.SITE
P, SRC, GRID, ORDER = C.P, C.SRC, C.GRID, C.ORDER
BASE = "/kidney-pathways/"
NAME = "Kidney Pathways for Doctors"
OURS = {BASE} | {BASE + p["slug"] for p in P.values()}
WHEN = {"now": "Today", "soon": "Soon"}


def ok(url):
    return url if url in OURS else check(url)


def rich(text):
    """Escape, then turn [[/path|words]] into a link."""
    return re.sub(r"\[\[(.+?)\|(.+?)\]\]", lambda m: f'<a href="{ok(m[1])}">{m[2]}</a>', E(text))


def page(url, title, desc, ld, body, card):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{J.BOOT}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)} · Renal Care Matters</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{SITE}{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}/images/og/{card}.jpg">
<meta name="twitter:card" content="summary_large_image">
{J.FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('kp-js')</script>
<link rel="stylesheet" href="/assets/my-kidney-journey.css?v={ver('assets/my-kidney-journey.css')}">
<link rel="stylesheet" href="/assets/kidney-pathways.css?v={ver('assets/kidney-pathways.css')}">
<link rel="stylesheet" href="/assets/title-gradient.css?v=3">
<script defer src="/assets/title-gradient.js?v=3"></script>
</head>
<body>
{J.NAV}
{body}
<footer class="guide-footer">© 2026 renalcarematters.com · <a href="/terms">Terms of use</a></footer>
{J.FLOAT}
<script src="/assets/kidney-pathways.js?v={ver('assets/kidney-pathways.js')}" defer></script>
<script src="/assets/share-buttons.js" defer></script>
</body>
</html>
"""


def step(n, s):
    if "table" in s:
        head, rows = s["table"]
        th = "".join(f'<th scope="col">{E(h)}</th>' for h in head)
        tr = "".join("<tr>" + f'<th scope="row">{rich(r[0])}</th>' + "".join(f'<td data-l="{E(head[i + 1])}">{rich(c)}</td>' for i, c in enumerate(r[1:])) + "</tr>\n" for r in rows)
        main = f'<table class="kp-table no-balance"><thead><tr>{th}</tr></thead><tbody>\n{tr}</tbody></table>'
    else:
        li = "".join(f'<div class="kp-row{" is-" + w if w else ""}"><dt>{rich(a)}</dt><dd>{f"<b class=kp-when>{WHEN[w]}</b> " if w else ""}{rich(b)}</dd></div>\n' for a, b, w in s["rows"])
        main = f'<dl class="kp-rows"><div class="kp-head" aria-hidden="true"><span>If you find</span><span>Then</span></div>\n{li}</dl>'
    note = f'<p class="kp-note">{rich(s["note"])}</p>' if s.get("note") else ""
    src = "; ".join(f'<a href="#src-{k}">{E(SRC[k][0])}</a>, {E(t)}' for k, t in s["src"])
    links = "".join(f'<li><a href="{ok(u)}">{E(t)}</a></li>' for u, t in s["links"])
    links = f'<ul class="kp-links" aria-label="Related pages">{links}</ul>' if links else ""
    return f"""<section class="kp-step" id="step-{n}"><h2><span class="kp-n" aria-hidden="true">{n}</span>{E(s["q"])}</h2>
<p class="kp-why"><b>Why it matters.</b> {rich(s["why"])}</p>
{main}
{note}{links}<p class="kp-src">Source: {src}.</p></section>
"""


def figure(k):
    f = G.F[k]
    li = "".join(f'<li><b>{E(a)}</b> {E(b)}</li>' for a, b in f["key"])
    end = f'<p>{E(f["end"])}</p>' if f["end"] else ""
    return f'''<figure class="kp-fig" id="picture">{G.svg(k)}<figcaption><h2>{E(f["title"])}</h2><ol class="{"kp-plain" if k == "clearance" else ""}">{li}</ol>{end}</figcaption></figure>
'''


def pathway(key):
    p = P[key]
    url = BASE + p["slug"]
    steps = "".join(step(i + 1, s) for i, s in enumerate(p["steps"]))
    stops = [(f"step-{i + 1}", s["nav"]) for i, s in enumerate(p["steps"])] + [("orders", "Copy list")]
    rail = "".join(f'<li><a href="#{i}"><span>{E(t)}</span></a></li>' for i, t in stops)
    otitle, olist = p["orders"]
    hand = ""
    for slug, title in p["patient"]:
        thumb = f"images/downloads/rcm-{slug}.webp"
        pic = f'<img src="/{thumb}" alt="" loading="lazy" decoding="async">' if have(thumb) else '<span class="kj-nothumb"></span>'
        tl = f'<a class="kj-tl" href="/handouts/{slug}-tl" lang="tl" aria-label="{E(title)}, in Taglish">Taglish</a>' if have(f"handouts/{slug}-tl.html") else ""
        hand += f'<li><a class="kj-cover" href="{check("/handouts/" + slug)}" tabindex="-1" aria-hidden="true">{pic}</a><div><h4><a class="kj-link" href="/handouts/{slug}">{E(title)}</a></h4>{tl}</div></li>\n'
    js, jt = p["journey"]
    case = f'<p class="kp-case">Practice with a case: <a href="{check(p["case"][0])}">{E(p["case"][1])}</a>, in Renal Rounds.</p>' if p["case"] else ""
    used = [k for k in SRC if any(k == a for s in p["steps"] for a, _ in s["src"])]
    refs = "".join(f'<li id="src-{k}"><a href="{E(SRC[k][2])}" rel="noopener">{E(SRC[k][0])}</a>. {E(SRC[k][1])}</li>' for k in used)
    nxt = "".join(f'<li><a href="{BASE}{P[k]["slug"]}"><b>{E(P[k]["title"])}</b><span>{E(P[k]["line"])}</span></a></li>' for k in p["next"])
    body = f"""<main class="kj kp" id="main">
<section class="kj-hero kj-hero-path"><div class="kj-in">
<p class="kj-back"><a href="{BASE}">{NAME}</a></p>
<h1>{E(p["title"])}</h1>
<p class="kj-lead">{E(p["lead"])}</p>
</div></section>
<div class="kj-body">
<nav class="kj-rail kp-rail" aria-label="Steps on this pathway"><ol>{rail}</ol></nav>
<div class="kj-col">
<aside class="kj-urgent" aria-labelledby="today-h"><h2 id="today-h">{p.get("todayh", "Hospital or nephrologist today")}</h2><ul>{"".join(f"<li>{E(t)}</li>" for t in p["today"])}</ul></aside>
{figure(key)}{steps}<section class="kp-orders" id="orders"><div class="kp-ohead"><h2>{E(otitle)}: list to copy</h2><button type="button" class="kj-btn kp-js-only" data-copy>Copy list</button></div>
<ul data-list data-title="{E(otitle)}">{"".join(f"<li>{E(o)}</li>" for o in olist)}</ul><p class="kp-said" role="status" data-said></p></section>
<section class="kp-give"><h2>For your patient</h2><ul class="kj-hand">
{hand}</ul><p>Or send the patient version of this visit: <a href="{check("/my-kidney-journey/" + js)}">{E(jt)}</a>, in My Kidney Journey.</p>{case}</section>
<section class="kj-next"><h2>Where next</h2><ul>{nxt}</ul><p><a href="{BASE}">See all pathways</a></p></section>
<section class="kp-refs"><h2>Sources</h2><ul>{refs}</ul>
<p>Grades are printed as each source gives them. KDIGO: 1 is a recommendation, 2 is a suggestion, and A to D is the certainty of evidence. KDIGO practice points carry no grade. “Practice suggestion” marks advice from this site that no guideline grades.</p>
<p>For licensed clinicians. It supports your judgment and does not replace it. Check doses against the current product label.</p></section>
</div></div>
</main>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "MedicalWebPage", "name": p["title"], "description": p["desc"], "url": SITE + url, "inLanguage": "en", "audience": {"@type": "MedicalAudience", "audienceType": "Clinician"}, "isPartOf": {"@type": "WebPage", "name": NAME, "url": SITE + BASE}},
        J.crumbs_ld([("Home", "/"), (NAME, BASE), (p["title"], url)])]}
    J.write(ROOT / BASE.strip("/") / f'{p["slug"]}.html', page(url, p["title"], p["desc"], ld, body, f"kidney-pathways-{key}"))


RISK = ["Low risk", "Moderately increased risk", "High risk", "Very high risk"]
ALB = [("A1", "below 30"), ("A2", "30 to 300"), ("A3", "above 300")]


def grid():
    """The KDIGO risk grid. Without scripts it is a plain table of tests per year; with them each cell gives the next step."""
    body = ""
    for g, rng, cells in GRID:
        tds = ""
        for (a, ar), (risk, n) in zip(ALB, cells):
            refer = g in ("G4", "G5") or a == "A3" or (g, a) == ("G3b", "A2")
            go = "prepare" if g in ("G4", "G5") else "refer" if refer else "follow"
            if g in ("G1", "G2") and a == "A1":
                say = "CKD only if there is another sign of kidney damage, such as blood in the urine or an abnormal ultrasound. Otherwise treat the risk factors and test once a year."
            elif g == "G5":
                say = "Refer within a week if not yet known to nephrology. Plan transplant, dialysis or conservative care now."
            elif g == "G4":
                say = "Refer, even if stable. Save the arm veins and start teaching the treatment options."
            elif a == "A3":
                say = "Refer, sooner if there is blood in the urine. Start or raise the ACE inhibitor or ARB, and add an SGLT2 inhibitor if eligible."
            elif g == "G3b" and a == "A2":
                say = "Treat, and refer. Blood pressure, an ACE inhibitor or ARB, an SGLT2 inhibitor if eligible, and a statin by age and risk."
            elif a == "A2":
                say = "Treat: blood pressure, an ACE inhibitor or ARB, an SGLT2 inhibitor if eligible, and a statin by age and risk."
            else:
                say = "Treat blood pressure and heart risk. Consider an SGLT2 inhibitor at eGFR 20 to 45. Add cystatin C if the eGFR does not fit the patient."
            tds += (f'<td class="r{risk}"><button type="button" data-g="{g}" data-gr="{rng}" data-a="{a}" data-ar="{ar}" data-risk="{RISK[risk]}" data-n="{n}" data-say="{E(say)}" data-go="{BASE}{P[go]["slug"]}" data-got="{E(P[go]["title"])}" '
                    f'aria-label="{g}, {a}: {RISK[risk].lower()}, test {n} times a year">{n}</button></td>')
        body += f'<tr><th scope="row"><b>{g}</b><span>{rng}</span></th>{tds}</tr>\n'
    heads = "".join(f'<th scope="col"><b>{a}</b><span>{r}</span></th>' for a, r in ALB)
    return f"""<div class="kp-gridbox"><h2 id="grid-h">Have both numbers? Tap the cell.</h2>
<table class="kp-grid no-balance" aria-labelledby="grid-h"><thead><tr><td><span>eGFR, by UACR (mg/g)</span></td>{heads}</tr></thead><tbody>
{body}</tbody></table>
<div class="kp-out" data-out aria-live="polite"><p>Each number is how many times a year to test, once CKD is confirmed.</p></div></div>"""


LANES = [("Something is wrong today", ["aki", "potassium"]), ("A new finding", ["new", "refer"]),
         ("Known CKD", ["follow", "prepare"]), ("Another doctor asks", ["clearance", "diet"])]
assert sorted(k for _, ks in LANES for k in ks) == sorted(ORDER)


def hub():
    def card(k):
        p = P[k]
        return f'<li><a href="{BASE}{p["slug"]}">{G.svg(k, True)}<b>{E(p["title"]).replace("below 30", "below&nbsp;30")}</b><span>{E(p["line"])}</span></a></li>'
    lanes = "".join(f'<li><h3>{E(h)}</h3><ul>{"".join(card(k) for k in ks)}</ul></li>' for h, ks in LANES)
    more = [("/guides/practical-outpatient-algorithms", "Practical outpatient algorithms", "Edema, sodium, acid-base, resistant hypertension and more"),
            ("/drugs/rx-check", "Rx Check", "Check a whole prescription for kidney dose and interactions"),
            ("/guides/calculators", "Calculators", "eGFR, KFRE, AKI staging, FENa and the rest"),
            ("/clinical-reasoning/", "Renal Rounds", "Practice cases, one clue at a time"),
            ("/kidney-care/map/", "Kidney Care Finder", "Dialysis and transplant centers, and nephrologists by region")]
    tl = "".join(f'<li><a href="{check(u)}"><b>{E(t)}</b><span>{E(d)}</span></a></li>' for u, t, d in more)
    desc = "Decision pathways for doctors: low eGFR, CKD follow-up, referral, AKI, high potassium, preparing for dialysis or transplant, nephrology clearance and renal diet."
    body = f"""<main class="kj kp" id="main">
<section class="kj-hero kp-hero"><div class="kj-in kp-top">
<div><h1>{NAME}</h1>
<p class="kj-lead">Start from the problem in front of you. Each pathway gives the decision points, why they matter, what to order, and when to call a nephrologist.</p>
<p class="kp-pt">Looking for the patient version? See <a href="{check("/my-kidney-journey/")}">My Kidney Journey</a>.</p></div>
{grid()}
</div></section>
<div class="kp-hub">
<section><h2>What is in front of you?</h2><p class="kp-root">Your patient</p><ul class="kp-map">{lanes}</ul></section>
<section class="kp-more"><h2>Tools for the same visit</h2><ul class="kj-tools">{tl}</ul>
<p class="kp-fine">Risk grid and test frequency: KDIGO 2024 CKD guideline. Albuminuria of 30 mg/g is 3 mg/mmol. For licensed clinicians. These pages support your judgment and do not replace it.</p></section>
</div>
</main>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": NAME, "description": desc, "url": SITE + BASE, "inLanguage": "en", "hasPart": [{"@type": "MedicalWebPage", "name": p["title"], "url": SITE + BASE + p["slug"]} for p in P.values()]},
        J.crumbs_ld([("Home", "/"), (NAME, BASE)])]}
    J.write(ROOT / BASE.strip("/") / "index.html", page(BASE, NAME, desc, ld, body, "kidney-pathways"))


if __name__ == "__main__":
    (ROOT / BASE.strip("/")).mkdir(exist_ok=True)
    hub()
    for k in ORDER:
        pathway(k)
    print("built", 1 + len(P), "pages in", BASE)
