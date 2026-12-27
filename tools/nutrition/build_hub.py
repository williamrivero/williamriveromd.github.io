#!/usr/bin/env python3
"""Build /nutrition-tools, the landing page of Assess > Nutrition Tools.

    python3 tools/nutrition/build_hub.py            # write nutrition-tools.html
    python3 tools/nutrition/build_hub.py --check    # exit 1 when the page is stale

RCM landing composition, in the look of the three nutrition tools (assets/ckd-nutri-landing.css): reel and right panel,
count tiles, "start here" scenarios, then the library. Nothing on the page is typed in by hand that a tool can say:
  - the panel ("One patient, three checks") is worked out by the tools' own engine, foods and samples (hub_panel.cjs);
  - the counts come from the tools' data files (landing_composition.py);
  - the "More calculators" cards are read from the Nutrition section of guides/calculators.html, so a calculator added
    there appears here on the next run. One missing from GROUPS lands in the last group.
Share card: python3 tools/nutrition/hub_share_card.py. Page styles and behavior: assets/nutrition-hub.css / .js.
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
sys.path[:0] = [str(HERE), str(ROOT)]
import build_theme_dim  # noqa: E402
import explainer_embed  # noqa: E402
import landing_composition as LC  # noqa: E402
import patch_share_slot  # noqa: E402

PAGE = ROOT / "nutrition-tools.html"
URL = "https://renalcarematters.com/nutrition-tools"
TITLE = "Nutrition Tools for Kidney Care"
DESC = ("Set daily kidney nutrition targets, check a recipe per serving and read a food label against the same limits. "
        "Free nutrition calculators for CKD and dialysis, built on Filipino food.")
OG_ALT = "Nutrition Tools share card: one sample meal limit used to check a bowl of sinigang and a pack of instant noodles, Renal Care Matters"
E = lambda s: html.escape(str(s), quote=True)  # noqa: E731

RX, RECIPE, LABEL = "/guides/calc-ckd-nutrition-rx", "/guides/ckd-recipe-analyzer", "/guides/ckd-label-scanner"
NUTRIENTS = [("sodium", "Sodium"), ("potassium", "Potassium"), ("phosphorus", "Phosphorus"), ("protein", "Protein")]
SCALE = 250   # the bars run from 0 to 250% of one meal's limit, so the limit mark sits at 40%

GROUPS = [
    ("eat", "What is on the plate", "Estimate one nutrient from everyday Filipino food.",
     ["calc-sodium-intake", "calc-potassium-load", "calc-phosphorus-load", "calc-fiber-intake-tracker", "calc-lowcarb-ckd-planner"]),
    ("protein", "Protein and malnutrition risk", "For the dialysis unit and the clinic.",
     ["calc-npcr", "calc-nri", "calc-ketoanalogue-plan-check", "calc-ketoanalogue-dose"]),
    ("body", "Body size, energy and activity", "The numbers behind a diet and exercise plan.",
     ["calc-bmi-bsa-ibw", "calc-energy-expenditure", "calc-physical-activity-met", "calc-exercise-hr-zones"]),
]

LEARN = [
    ("/kidney-kitchen/", "Recipes", "Kidney Kitchen", "Filipino and international recipes with a Nutrition Facts label for one plate.", "/images/kitchen/kk-sinigang-isda-800.webp"),
    ("/guides/filipino-food-comparison", "Compare", "Filipino Food Comparison", "Put two foods side by side, in the grams you plan to eat.", "/images/kitchen/kk-daing-bangus-800.webp"),
    ("/handouts/kidney-meal-plans-on-a-budget", "Handout", "Kidney Meal Plans on a Budget", "A printable guide to planning the week.", "/images/downloads/rcm-kidney-meal-plans-on-a-budget.webp"),
    ("/handouts/carinderia-pocket-guide", "Handout", "Carinderia Pocket Guide", "What to point at when you eat out.", "/images/downloads/rcm-carinderia-pocket-guide.webp"),
]


def num(v):
    return f"{v:,.0f}" if v >= 20 else f"{v:.1f}".rstrip("0").rstrip(".")


def panel():
    return json.loads(subprocess.run(["node", str(HERE / "hub_panel.cjs"), "sinigang", "noodles"], cwd=ROOT, capture_output=True, text=True, check=True).stdout)


def calculators():
    s = (ROOT / "guides/calculators.html").read_text(encoding="utf-8")
    sec = re.search(r'<section class="section" id="nutrition".*?</section>', s, re.S).group(0)
    out = {}
    for href, body in re.findall(r'<a class="related-card[^"]*" href="([^"]+)\.html">(.*?)</a>', sec, re.S):
        get = lambda c: html.unescape(re.search(rf'related-card-{c}">(.*?)</div>', body, re.S).group(1)).strip()  # noqa: E731
        out[href] = dict(tag=get("tag"), title=get("title").replace(" — ", ": "), desc=get("desc"))
    return out


# ---- right panel ------------------------------------------------------------------------------------------------
def row(i, name, sub, value, unit, state, badge, pct):
    w = 0 if pct is None else max(1.5, min(100, pct / SCALE * 100))
    bar = (f'<i class="nth-fill" data-s="{state}" style="--w:{w / 100:.4f}"></i>' if pct is not None else '<i class="nth-fill nth-none"></i>')
    return (f'<li style="--i:{i}"><span class="cnh-rn">{E(name)}<small>{E(sub)}</small></span>'
            f'<span class="cnh-rv">{E(value)} <small>{E(unit)}</small></span><span class="cnh-badge" data-s="{state}">{E(badge)}</span>'
            f'<span class="nth-bar" aria-hidden="true">{bar}<b></b></span></li>')


def food_rows(food, meal, unknown=None, not_on=""):
    out = []
    for i, (k, name) in enumerate(NUTRIENTS):
        v, least = food["values"][k], bool(unknown and unknown[k])
        unit = "g" if k == "protein" else "mg"
        if v["v"] is None:
            add = [a["text"] for a in food.get("additives", []) if a["kind"] == k]
            out.append(row(i, name, f"Ingredients list {add[0]}" if add else f"Limit {num(meal[k])} {unit}", "?", unit, "unknown", not_on, None))
            continue
        pct = round(v["pct"])
        if k == "protein":
            state, badge, sub = ("ok" if pct >= 100 else "info"), f"{pct}% of goal", f"Goal {num(meal[k])} g or more"
        else:
            state, badge, sub = v["level"], f"{pct}%" + (" or more" if least else ""), f"Limit {num(meal[k])} {unit}"
        out.append(row(i, name, sub, ("≥ " if least else "") + num(v["v"]), unit, state, badge, v["pct"]))
    return "".join(out)


def steps(p):
    day, meal, dish, pack = p["day"], p["meal"], p["dish"], p["pack"]
    first = "".join(row(i, n, f"{num(day[k])} mg for the day" if k != "protein" else f"{num(day['proteinLo'])}–{num(day['proteinHi'])} g for the day",
                        ("≤ " if k != "protein" else "≥ ") + num(meal[k]), "g" if k == "protein" else "mg", "min", "one meal", 100)
                    for i, (k, n) in enumerate(NUTRIENTS))
    na = round(dish["values"]["sodium"]["pct"])
    top = re.sub(r"^1 pack | \(.*?\)", "", dish["top"]["sodium"])
    kadd = next(a["text"] for a in pack["additives"] if a["kind"] == "potassium")
    padd = next(a["text"] for a in pack["additives"] if a["kind"] == "phosphorus")
    times = pack["values"]["sodium"]["pct"] / 100
    return [
        dict(tab="Targets", topic="Set the targets", href=RX, link="Open the Nutrition Calculator", head="Targets for one meal",
             desc="Protein, energy, sodium, potassium, phosphorus and fluid for the day, by CKD stage and dialysis, then a 7-day Filipino meal plan.",
             rows=first, note=f"The calculator shares the day out by meal. This main meal gets 30% of the day's sodium, potassium and phosphorus."),
        dict(tab="Recipe", topic="Check a recipe", href=RECIPE, link="Open the Recipe Analyzer", head=f"{dish['name']}, one of {dish['serves']} servings",
             desc="Paste the ingredients as you would write them. Each serving is measured against the limits for one meal.",
             rows=food_rows(dish, meal, dish["unknown"]),
             note=f"One bowl uses {na}% of the meal's sodium. Most of it comes from the {top}, so that is the ingredient to change."),
        dict(tab="Label", topic="Read a label", href=LABEL, link="Open the Food Label Scanner", head=f"Instant noodles, {pack['serving']}",
             desc="Scan the barcode, the ingredients and the Nutrition Facts panel. Photos are read on your own device.",
             rows=food_rows(pack, meal, not_on="not on label"),
             note=f"One pack holds {times:.1f} times the meal's sodium. The label gives no potassium or phosphorus, but the ingredients list {kadd} and {padd}."),
    ]


def hero(p, st):
    pt = p["patient"]
    who = f"Fictional patient · hemodialysis · {pt['weight']} kg · potassium {pt['serumK']} mmol/L · phosphorus {pt['serumP']} mg/dL"
    sheets = "".join(
        f'<div class="cnh-sheet{" cnh-done" if i == 0 else ""}" data-s="{"on" if i == 0 else "off"}" data-topic="{E(s["topic"])}" data-desc="{E(s["desc"])}" data-href="{s["href"]}" data-link="{E(s["link"])}">'
        f'<p class="cnh-phead"><span>{E(s["head"])}</span></p><ol class="cnh-rows nth-rows">{s["rows"]}</ol><p class="nth-note">{E(s["note"])}</p></div>'
        for i, s in enumerate(st))
    tabs = "".join(f'<button type="button" data-go="{i}" aria-pressed="{"true" if i == 0 else "false"}"><b>{i + 1}</b> {s["tab"]}</button>' for i, s in enumerate(st))
    s0 = st[0]
    return f"""<section class="cnh-hero nth-hero" aria-labelledby="nth-title">
<div class="cnh-grid">
<div class="cnh-copy">
<p class="cnh-eyebrow">Assess · Nutrition Tools</p>
<h1 id="nth-title">Every meal, checked against <em>one set of limits</em></h1>
<p class="cnh-desc">Kidney nutrition tools for clinicians, patients and the people who cook for them. Set the targets once, then check a recipe or a food label against them.</p>
<div class="cnh-reel" role="group" aria-label="The three main tools">
<div class="cnh-reel-top"><span id="nth-pos">Step 1 of 3</span><span class="cnh-controls" hidden><button type="button" id="nth-prev" aria-label="Previous tool">←</button><button type="button" id="nth-pause" aria-label="Pause the preview" aria-pressed="false">Ⅱ</button><button type="button" id="nth-next" aria-label="Next tool">→</button></span></div>
<h2 id="cnh-topic">{E(s0["topic"])}</h2>
<p class="cnh-topic-desc" id="nth-desc">{E(s0["desc"])}</p>
<a class="cnh-topic-link" id="nth-link" href="{s0["href"]}">{E(s0["link"])} →</a>
</div>
<div class="cnh-actions"><a class="cnh-button cnh-primary" href="{RX}">Set the targets</a><a class="cnh-button" href="#all-tools">See all the tools</a></div>
{explainer_embed.embed("nutrition-tools", "nutrition-tools-explainer")}
<div class="hero-meta"></div>
</div>
<div class="cnh-visual nth-visual" role="group" aria-label="One patient, three checks">
<script>document.currentScript.parentNode.classList.add('cnh-js')</script>
<div class="cnh-ptop"><span>One patient, three checks</span></div>
<div class="nth-tabs" hidden>{tabs}</div>
<div class="cnh-paper"><div class="cnh-sheets">{sheets}</div></div>
<p class="nth-key"><span><i></i>Limit for one meal</span></p>
<p class="cnh-note">{E(who)}. Worked out by the tools themselves.</p>
<p class="cnh-vh" id="nth-status" aria-live="polite"></p>
</div>
</div>
</section>"""


def card(href, tag, title, desc, img, cls="nth-card"):
    pic = f'<img src="{img}" alt="" width="220" height="160" loading="lazy" decoding="async">' if img else ""
    return f'<a class="{cls}" href="{href}">{pic}<span class="nth-ct"><small>{E(tag)}</small><b>{E(title)}</b><span>{E(desc)}</span></span></a>'


def body():
    p = panel()
    st, calcs = steps(p), calculators()
    calcs.pop("calc-ckd-nutrition-rx")
    total, foods, ingr = len(calcs) + 3, LC.n_foods(), LC.n_ingredient_entries()
    count = lambda href, n, t, s: f'<a class="cnh-count" href="{href}"><strong>{n:,}</strong><span>{t}</span><small>{s} →</small></a>'  # noqa: E731
    main3 = [
        (RX, "ckd-nutrition-calculator", "1", "CKD Nutrition Calculator & Meal Planner", "Daily targets by CKD stage and dialysis, a 7-day Filipino meal plan, and a prescription to print.", "For clinicians and dietitians"),
        (RECIPE, "ckd-recipe-analyzer", "2", "Recipe Analyzer", "Paste a recipe. See what one serving holds, which ingredient drives it, and what to swap.", "For whoever cooks"),
        (LABEL, "ckd-label-scanner", "3", "Food Label Scanner", "Read a pack in the store: Nutrition Facts, plus phosphate, potassium and sodium additives.", "For whoever shops"),
    ]
    trio = "".join(f'<li><a class="nth-main" href="{h}"><img src="/images/og/{i}.jpg" alt="" width="1200" height="630" loading="lazy" decoding="async"><span class="nth-ct"><small>Step {n} · {E(w)}</small><b>{E(t)}</b><span>{E(d)}</span></span></a></li>'
                   for h, i, n, t, d, w in main3)
    seen = {c for g in GROUPS for c in g[3]}
    rest = [c for c in calcs if c not in seen]
    groups = ""
    for gi, (key, title, lead, names) in enumerate(GROUPS):
        names = [n for n in names if n in calcs] + (rest if gi == len(GROUPS) - 1 else [])
        cards = "".join(f'<li>{card("/guides/" + n, calcs[n]["tag"], calcs[n]["title"], calcs[n]["desc"], None)}</li>' for n in names)
        groups += f'<section class="nth-group" id="{key}" aria-labelledby="{key}-h"><h3 id="{key}-h">{title}</h3><p>{lead}</p><ul class="nth-cards">{cards}</ul></section>'
    learn = "".join(f"<li>{card(h, t, n, d, i)}</li>" for h, t, n, d, i in LEARN)
    scen = [("You are writing a diet prescription", "Enter the stage, weight and latest potassium and phosphorus. Print the targets with a meal plan the family will recognize.", RX, "Start with the calculator"),
            ("You cook for someone with kidney disease", "Paste tonight's recipe and see one serving. Then change the ingredient that uses up the most sodium.", RECIPE, "Check a recipe"),
            ("You are holding a pack in the store", "Scan it before it goes in the cart. Phosphate additives are often in the ingredients even when the panel leaves phosphorus out.", LABEL, "Scan a label")]
    scenarios = "".join(f'<div class="cnh-scenario"><h3>{E(t)}</h3><p>{E(d)}</p><a href="{h}">{E(a)} →</a></div>' for t, d, h, a in scen)
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": URL, "url": URL, "name": TITLE, "description": DESC, "inLanguage": "en",
         "isPartOf": {"@type": "WebSite", "name": "Renal Care Matters", "url": "https://renalcarematters.com/"},
         "mainEntity": {"@type": "ItemList", "numberOfItems": total, "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": t, "url": "https://renalcarematters.com" + h} for i, (h, t) in enumerate(
                 [(m[0], m[3]) for m in main3] + [("/guides/" + n, calcs[n]["title"]) for g in GROUPS for n in g[3] if n in calcs] + [("/guides/" + n, calcs[n]["title"]) for n in rest])]}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": "https://renalcarematters.com/"},
            {"@type": "ListItem", "position": 2, "name": "Nutrition Tools", "item": URL}]}]}
    return ld, f"""<main>
{hero(p, st)}
<section class="cnh-section" aria-label="In numbers"><div class="cnh-counts">
{count("#all-tools", total, "nutrition tools", "See them all")}{count(RECIPE, foods, "foods in the recipe table", "Check a recipe")}{count(LABEL, ingr, "ingredients explained", "Scan a label")}
</div><p class="cnh-source">Counted from the tools themselves. Food values come from USDA FoodData Central and the sources named in each tool.</p></section>
<section class="cnh-section" aria-labelledby="cnh-scen-title"><p class="cnh-eyebrow cnh-eyebrow-dk">Start here</p><h2 id="cnh-scen-title">Which one is you today?</h2><div class="cnh-scenarios">{scenarios}</div></section>
<section class="cnh-section nth-lib" id="all-tools" aria-labelledby="nth-three"><h2 id="nth-three">Three tools that share the same targets</h2>
<p class="nth-lead">Set the targets in the calculator and the other two read them. The targets stay on the device you used.</p><ul class="nth-trio">{trio}</ul></section>
<section class="cnh-section nth-lib" aria-labelledby="nth-more"><h2 id="nth-more">More nutrition calculators</h2>{groups}</section>
<section class="cnh-section nth-lib" aria-labelledby="nth-learn"><h2 id="nth-learn">From numbers to food</h2><ul class="nth-cards nth-cards4">{learn}</ul>
<p class="nth-more-link"><a href="/downloads/?cat=diet">All diet handouts →</a></p></section>
<section class="cnh-section nth-lib" aria-labelledby="nth-care"><div class="nth-care"><h2 id="nth-care">Before you change a diet</h2>
<p>These tools support a decision; they do not make it. Limits that are too strict can cost weight and muscle, especially on dialysis. Patients: bring the result to your kidney doctor or dietitian before cutting out a food. Food tables and labels are estimates, and a value a label leaves out is not zero.</p></div></section>
</main>"""


def build():
    helpp = (ROOT / "help.html").read_text(encoding="utf-8")
    boot = re.search(r"<!-- rc-theme-boot -->.*?<!-- /rc-theme-boot -->", helpp, re.S).group(0)
    fonts = re.search(r'<link rel="icon" type="image/x-icon".*?</noscript>', helpp, re.S).group(0)
    nav = re.search(r'<header class="site-header">.*?</header>', helpp, re.S).group(0).replace(' class="is-current"', "")
    ver = lambda a: hashlib.md5((ROOT / a).read_bytes()).hexdigest()[:8]  # noqa: E731
    ld, main = body()
    og = "https://renalcarematters.com/images/og/nutrition-tools.jpg"
    for href in set(re.findall(r'href="(/[^"#?]+)', main)):
        q = ROOT / href.strip("/")
        if not (q.with_suffix(".html").exists() or (q / "index.html").exists()):
            sys.exit(f"build_hub.py: no page for {href}")
    for src in set(re.findall(r'src="(/images/[^"]+)', main)):
        if not (ROOT / src.strip("/")).exists():
            sys.exit(f"build_hub.py: no picture {src}")
    text = f"""<!DOCTYPE html>
<html lang="en">
<head>
{boot}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(TITLE)} · Renal Care Matters</title>
<meta name="description" content="{E(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Renal Care Matters">
<meta property="og:title" content="{E(TITLE)}">
<meta property="og:description" content="{E(DESC)}">
<meta property="og:url" content="{URL}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{E(OG_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(TITLE)}">
<meta name="twitter:description" content="{E(DESC)}">
<meta name="twitter:image" content="{og}">
{fonts}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link rel="stylesheet" href="/assets/ckd-nutri-landing.css?v={ver('assets/ckd-nutri-landing.css')}">
<link rel="stylesheet" href="/assets/nutrition-hub.css?v={ver('assets/nutrition-hub.css')}">
<link rel="stylesheet" href="/assets/title-gradient.css?v=3">
<script defer src="/assets/title-gradient.js?v=3"></script>
{HERO_FX}
</head>
<body>
{nav}
{main}
<footer class="guide-footer">© 2026 renalcarematters.com · <a href="/terms">Terms of use</a></footer>
<div class="float-controls no-print"><button type="button" class="float-btn" id="darkToggle" onclick="toggleDark()" aria-label="Change the appearance"><span class="float-tooltip">Appearance</span><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"/></svg></button></div>
<script src="/assets/nutrition-hub.js?v={ver('assets/nutrition-hub.js')}" defer></script>
<script src="/assets/share-buttons.js" defer></script>
</body>
</html>
"""
    text = patch_share_slot.patch(text)[0]
    return build_theme_dim.refresh_dimg(PAGE, text)


# The site-wide hero lighting (rays, particles, one "Pause animation" button), as tools/refresh_hero_effects.py tags it.
HERO_FX = "\n".join(re.findall(r'<(?:link|script)[^>]*rcm-hero-effects[^>]*>(?:</script>)?', (ROOT / "guides/ckd-recipe-analyzer.html").read_text(encoding="utf-8")))


if __name__ == "__main__":
    new = build()
    if "--check" in sys.argv:
        stale = not PAGE.exists() or PAGE.read_text(encoding="utf-8") != new
        print("nutrition-tools.html:", "stale" if stale else "current")
        sys.exit(1 if stale else 0)
    PAGE.write_text(new, encoding="utf-8")
    print(f"nutrition-tools.html written ({len(new) // 1024} KB)")
