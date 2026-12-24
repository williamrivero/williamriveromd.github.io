#!/usr/bin/env python3
"""Build My Kidney Journey: /my-kidney-journey/ and its eight pathways, from content.py
and know.py (the folded "Want to know more?" rows).

    python3 tools/journey/build.py

Stops if a link in content.py points to a page that is not in the repository. Adds a thumbnail to every
handout that has a cover, and a Taglish link where the Taglish handout exists. Page behavior is in
assets/my-kidney-journey.js, looks in assets/my-kidney-journey.css.
"""
import hashlib
import html
import json
import pathlib
import re
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT))
import build_theme_dim  # noqa: E402
import patch_share_slot  # noqa: E402
from journey_map import journey_map  # noqa: E402
from content import G, GROUPS, H, K, P, SEVEN, T, C, V  # noqa: E402
from know import KNOW  # noqa: E402

BASE = "/my-kidney-journey/"
SITE = "https://renalcarematters.com"
FILES = set(subprocess.run(["git", "ls-tree", "-r", "--name-only", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\n"))
E = lambda s: html.escape(s, quote=True)  # noqa: E731
uid = lambda s: hashlib.md5(s.encode()).hexdigest()[:7]  # noqa: E731


def write(path, text):
    """Leave each page as the site-wide patchers would, so they never rewrite it: share row slot, own Dim ids."""
    text = patch_share_slot.patch(text)[0]
    path.write_text(build_theme_dim.refresh_dimg(path, text))


def have(path):
    return path in FILES or (ROOT / path).exists()


def ver(asset):
    return hashlib.md5((ROOT / asset).read_bytes()).hexdigest()[:8]


def check(url):
    p = re.split(r"[?#]", url)[0].strip("/")
    if not (have(p + ".html") or have(p + "/index.html")):
        sys.exit(f"build.py: no page for {url}")
    return url


HELP = (ROOT / "help.html").read_text()
BOOT = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", HELP, re.S).group(0)
# help.html is a landing page; these pages keep their own hero, so they leave its landing light out.
BOOT = re.sub(r'<script>document\.documentElement\.dataset\.landing=.*?</script>\n?|<link rel="stylesheet" href="/assets/landing-lighting\.css[^>]*>\n?', "", BOOT)
FONTS = re.search(r'<link rel="icon" type="image/x-icon".*?</noscript>', HELP, re.S).group(0)
NAV = re.search(r'<header class="site-header">.*?</header>', HELP, re.S).group(0).replace(' class="is-current"', "")
FLOAT = ('<div class="float-controls no-print"><button type="button" class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change the appearance">'
         '<span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>')


def page(url, title, desc, card, alt, ld, body, key):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
{BOOT}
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
<meta property="og:image:alt" content="{E(alt)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE}/images/og/{card}.jpg">
{FONTS}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script>document.documentElement.classList.add('kj-js')</script>
<link rel="stylesheet" href="/assets/my-kidney-journey.css?v={ver('assets/my-kidney-journey.css')}">
<link rel="stylesheet" href="/assets/title-gradient.css?v=3">
<script defer src="/assets/title-gradient.js?v=3"></script>
</head>
<body data-journey="{key}">
{NAV}
{body}
<footer class="guide-footer">© 2026 renalcarematters.com · <a href="/terms">Terms of use</a></footer>
{FLOAT}
<script src="/assets/my-kidney-journey.js?v={ver('assets/my-kidney-journey.js')}" defer></script>
<script src="/assets/share-buttons.js" defer></script>
</body>
</html>
"""


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(items)]}


def when(o, labels):
    """data-when plus the line that says why the item appeared."""
    w = o if isinstance(o, str) else None
    if not w:
        return "", ""
    return f' data-when="{w}"', f'<span class="kj-why">For you: {E(labels[w][0].lower() + labels[w][1:] if not labels[w].startswith("I ") else labels[w])}</span>'


def link(res, cls="kj-link"):
    return f'<a class="{cls}" href="{E(check(res["url"]))}">{E(res["title"])}</a>'


def pathway(key):
    p = P[key]
    labels = dict(p["more"])
    for part in ("understand", "take"):
        for o in p[part]:
            w = (o[2] if part == "understand" else o)["when"]
            assert w is None or w in labels, (key, o)

    under = ""
    for h, text, res in p["understand"]:
        a, why = when(res["when"], labels)
        under += f'<li{a}><h3>{E(h)}</h3><div><p>{E(text)}</p><p class="kj-more">{E(res["kind"])}: {link(res)}</p>{why}</div></li>\n'

    know = KNOW[key]
    steps = "".join(f"<li><b>{E(t)}</b><span>{E(x)}</span></li>" for t, x in know["steps"])
    more_rows = f'<details><summary>What usually happens next</summary><ol class="kj-steps">{steps}</ol></details>\n'
    for q, a, res in know["qs"]:
        extra = f'<p class="kj-more">{E(res["kind"])}: {link(res)}</p>' if res else ""
        more_rows += f'<details><summary>{E(q)}</summary><div><p>{E(a)}</p>{extra}</div></details>\n'

    prep = ""
    for item in p["prepare"]:
        text, res, w = (item + (None,))[:3]
        a, why = when(w, labels)
        i = uid(text)
        more = f'<span class="kj-more">{E(res["kind"])}: {link(res)}</span>' if res else ""
        prep += f'<li{a}><input type="checkbox" id="p{i}" data-prep="{i}"><div><label for="p{i}">{E(text)}</label>{more}{why}</div></li>\n'

    ask = ""
    for item in p["ask"]:
        text, w = (item + (None,))[:2]
        a, why = when(w, labels)
        i = uid(text)
        ask += f'<li{a}><input type="checkbox" id="q{i}" data-ask="{i}"><div><label for="q{i}">{E(text)}</label>{why}</div></li>\n'

    hand, online = "", ""
    for res in p["take"]:
        a, why = when(res["when"], labels)
        if res["kind"] == H:
            slug = res["url"].split("/")[2]
            thumb = f"images/downloads/rcm-{slug}.webp"
            pic = f'<img src="/{thumb}" alt="" loading="lazy" decoding="async">' if have(thumb) else '<span class="kj-nothumb" aria-hidden="true"></span>'
            tl = f'<a class="kj-tl" href="/handouts/{slug}-tl" lang="tl" aria-label="{E(res["title"])}, in Taglish">Taglish</a>' if have(f"handouts/{slug}-tl.html") else ""
            hand += f'<li{a}><a class="kj-cover" href="{E(check(res["url"]))}" tabindex="-1" aria-hidden="true">{pic}</a><div><h4>{link(res)}</h4><p>{E(res["why"])}</p>{tl}{why}</div></li>\n'
        else:
            online += f'<li{a}><h4>{link(res)}</h4><p>{E(res["kind"])}. {E(res["why"])}</p>{why}</li>\n'

    er = SEVEN
    if p.get("er") == ["access bleeding"]:
        er = er.replace("heavy bleeding from a dialysis access", "bleeding from the dialysis access that is heavy or does not stop with firm, steady pressure")
    elif p.get("er"):
        er = er.replace(", or heavy bleeding", ", heavy bleeding") + ", or " + p["er"][0]
    chips = "".join(f'<label class="kj-chip"><input type="checkbox" data-more="{k}"><span>{E(t)}</span></label>' for k, t in p["more"])
    nxt = "".join(f'<li><a href="{BASE}{P[k]["slug"]}"><b>{E(t)}</b><span>{E(P[k]["say"])}</span></a></li>' for k, t in p["next"])
    stops = [("understand", "Understand today"), ("prepare", "Prepare"), ("ask", "Questions to ask"), ("take", "Take home")]
    rail = "".join(f'<li><a href="#{i}"><span>{t.replace("Understand today", "Understand")}</span><small data-count="{i}"></small></a></li>' for i, t in stops)
    url = BASE + p["slug"]

    body = f"""<main class="kj" id="main">
<section class="kj-hero kj-hero-path"><div class="kj-in">
<p class="kj-back"><a href="{BASE}">My Kidney Journey</a></p>
<h1>{E(p["say"])}</h1>
<p class="kj-lead">{E(p["lead"])}</p>
</div></section>
<div class="kj-body">
<nav class="kj-rail" aria-label="Stops on this pathway"><ol>{rail}</ol><button type="button" class="kj-btn kj-js-only" data-print>Print my visit sheet</button></nav>
<div class="kj-col">
<aside class="kj-urgent" aria-labelledby="urgent-h"><h2 id="urgent-h">When not to wait</h2>
<p><b>Call 911 or go to the nearest emergency room</b> for {E(er)}.</p>
<p><b>Get medical help the same day</b> for any of these:</p><ul>{"".join(f"<li>{E(u)}</li>" for u in p["urgent"])}</ul></aside>
<fieldset class="kj-tell kj-js-only"><legend>{E(p.get("pick", "Tick anything that applies, and we will add what fits."))}</legend><div class="kj-chips">{chips}</div><p class="kj-said" role="status" data-said></p></fieldset>
<section class="kj-stop" id="understand"><h2>Understand today</h2><ol class="kj-under">
{under}</ol>
<div class="kj-know"><h3>Want to know more?</h3><p class="kj-sub">Tap only what you need. You can skip this and come back another day.</p>
{more_rows}</div></section>
<section class="kj-stop" id="prepare"><h2>Prepare</h2><p class="kj-sub">Tick each one as you finish. You do not have to do it all in one day.</p><ul class="kj-ticks">
{prep}</ul></section>
<section class="kj-stop" id="ask"><h2>Questions to ask</h2><p class="kj-sub kj-js-only">Tick the ones that matter most to you. They go on your visit sheet with space for the answers.</p><ul class="kj-ticks" data-asks>
{ask}</ul>
<form class="kj-own kj-js-only" data-own><label for="own-q">Add your own question</label><div><input id="own-q" type="text" maxlength="160" autocomplete="off"><button class="kj-btn kj-btn-line">Add</button></div></form>
<div class="kj-sheet kj-js-only"><p><b>Your visit sheet</b> has your questions, your list and the warning signs on paper.</p><button type="button" class="kj-btn" data-print>Print my visit sheet</button></div></section>
<section class="kj-stop" id="take"><h2>Take home</h2><h3 class="kj-h3">Print and keep</h3><ul class="kj-hand">
{hand}</ul><h3 class="kj-h3">Use on your phone or computer</h3><ul class="kj-online">
{online}</ul></section>
<section class="kj-next"><h2>Where next</h2><ul>{nxt}</ul><p><a href="{BASE}">See all eight starting points</a></p></section>
<p class="kj-note">This pathway helps you prepare. It does not replace advice from your own doctor. <span class="kj-js-only">Your ticks and questions stay on this device only. <button type="button" class="kj-text" data-clear>Clear my answers</button></span></p>
</div></div>
</main>
<div class="kj-print" id="kj-print" aria-hidden="true"></div>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "name": p["seo"], "description": p["desc"], "url": SITE + url, "inLanguage": "en", "isPartOf": {"@type": "WebPage", "name": "My Kidney Journey", "url": SITE + BASE}},
        crumbs_ld([("Home", "/"), ("My Kidney Journey", BASE), (p["say"].rstrip("."), url)])]}
    write(ROOT / BASE.strip("/") / f'{p["slug"]}.html', page(url, p["seo"], p["desc"], f"my-kidney-journey-{key}", p["say"] + " A pathway from Renal Care Matters.", ld, body, key))


def hub():
    tools = [("/guides/", "Guides", "What is happening in your body, and what the evidence says"),
             ("/downloads/", "Handouts and booklets", "Pages to print, fill in and bring, many in Taglish too"),
             ("/guides/calculators", "Calculators", "eGFR, kidney failure risk, and planners for dialysis and recovery"),
             ("/kidney-kitchen/", "Kidney Kitchen", "Filipino recipes with a nutrition label for your plate"),
             ("/drugs/", "Dosis", "The drug reference, with a medicine scheduler"),
             ("/kidney-care/", "Kidney Care Finder", "Dialysis and transplant centers, laboratories and financial help on a map"),
             ("/watch/", "How-to videos", "Short videos that show you how each tool works")]
    tl = "".join(f'<li><a href="{check(u)}"><b>{E(t)}</b><span>{E(d)}</span></a></li>' for u, t, d in tools)
    title, desc = "My Kidney Journey: what brings you here today?", "Choose where you are, from a first high creatinine to dialysis or transplant. Get what to understand, what to prepare, questions to ask and handouts to take home."
    body = f"""<main class="kj" id="main">
<section class="kj-hero kj-hero-hub"><div class="kj-in">
<div class="kj-copy"><h1>My Kidney Journey</h1>
<p class="kj-cont" data-continue hidden></p>
<div class="kj-side"><p class="kj-lead">Find where you are on the map. We will show you what to understand today, what to prepare, what to ask, and what to take home.</p>
<p class="kj-er">Severe breathlessness, chest pain, fainting, new confusion or a seizure? Call 911 or go to the nearest emergency room now.</p></div></div>
{journey_map(P, GROUPS, BASE, uid, E, check)}
</div></section>
<div class="kj-hubbody">
<section><h2>Not sure where you are?</h2><p class="kj-p">If you have a laboratory report, start with the <a href="{check('/guides/lab-interpreter-guide')}">Lab Interpreter</a>. If you have symptoms and no results yet, start with the <a href="{check('/guides/symptom-checker')}">symptom checker</a>.</p></section>
<section><h2>Go straight to a tool</h2><ul class="kj-tools">{tl}</ul></section>
</div>
</main>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "name": "My Kidney Journey", "description": desc, "url": SITE + BASE, "inLanguage": "en",
         "hasPart": [{"@type": "WebPage", "name": p["seo"], "url": SITE + BASE + p["slug"]} for p in P.values()]},
        crumbs_ld([("Home", "/"), ("My Kidney Journey", BASE)])]}
    write(ROOT / BASE.strip("/") / "index.html", page(BASE, title, desc, "my-kidney-journey", "My Kidney Journey: what brings you here today? Eight starting points.", ld, body, "hub"))


if __name__ == "__main__":
    (ROOT / BASE.strip("/")).mkdir(exist_ok=True)
    hub()
    for k in P:
        pathway(k)
    print("built", 1 + len(P), "pages in", BASE)
