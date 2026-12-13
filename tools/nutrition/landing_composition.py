#!/usr/bin/env python3
"""RCM landing composition for the three CKD nutrition tools (Dec 8 2026, Dr. Rivero: "Apply rcm landing composition to
them when done"):

    guides/calc-ckd-nutrition-rx.html   Nutrition Calculator & Meal Planner   right panel: prescription → meal budget
    guides/ckd-recipe-analyzer.html     Recipe Nutrition Analyzer           right panel: dish decoder
    guides/ckd-label-scanner.html       Nutrition Label Scanner             right panel: label scan

The same family as the Lab Interpreter, Videos and What's new landings: a dark hero with an eyebrow, the title, a reel
(prev / pause / next), the lead, two actions, the guide's meta line and share slot, and a right-hand panel; then count
tiles and three "start here" scenarios. Every number in the right panel is computed in the browser by the tools' own
engine (assets/ckd-nutrition-core.js: targets(), mealBudget(), rate(), analyzeRecipe(), parseLabel(),
scanIngredients()) from the tools' own samples (window.RCMRecipeExamples, window.RCMLabelSamples), so the hero can never
disagree with the tool. Without JavaScript the first example shows with its row names only.

The calculator's hero is NOT a `section.hero`: the calc-v2 layer (assets/calc-ui.js) rebuilds any `.hero` into its
compact header, which would hide this composition.

    python3 tools/nutrition/landing_composition.py           # patch the three pages in place (idempotent)
    python3 tools/nutrition/landing_composition.py --check   # exit 1 when a page would change
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
START = "<!-- CNH-COMPOSITION-START -->"
END = "<!-- CNH-COMPOSITION-END -->"
ASSETS_RE = re.compile(r"<!-- CNH-COMPOSITION-ASSETS -->.*?<!-- /CNH-COMPOSITION-ASSETS -->", re.S)
E = lambda v: html.escape(str(v), quote=True)


def js(name):
    return (ROOT / "assets" / name).read_text(encoding="utf-8")


def n_foods():
    return len(re.findall(r'\{"id":', js("ckd-foods.js")))


def n_examples():
    s = js("ckd-recipe.js")
    blk = s[s.index("var EXAMPLES = {"):s.index("};", s.index("var EXAMPLES = {"))]
    return len(re.findall(r"^\s+\w+: \[", blk, re.M))


def n_samples():
    s = js("ckd-label.js")
    blk = s[s.index("var SAMPLES = {"):s.index("};", s.index("var SAMPLES = {"))]
    return len(re.findall(r"^\s+\w+: \[", blk, re.M))


def n_ingredient_entries():
    # entries in the ingredient library (assets/ckd-ingredients.js), herbs included, combined rules left out
    s = js("ckd-ingredients.js")
    cur = len(re.findall(r"^    \{ id: '", s, re.M)) - len(re.findall(r"rule: true", s))
    herbs = s[s.index("var HERBS = "):s.index("\n", s.index("var HERBS = "))]
    return cur + herbs.count('"id":')


def n_fields():
    s = js("ckd-label.js")
    blk = s[s.index("var FIELDS = ["):s.index("];", s.index("var FIELDS = ["))]
    return len(re.findall(r"\['\w+',", blk))


def n_stages():
    s = js("ckd-nutrition-core.js")
    blk = s[s.index("var STAGES = {"):s.index("};", s.index("var STAGES = {"))]
    return len([k for k in re.findall(r"^\s+(\w+):\s*\{", blk, re.M) if k != "none"])


def n_strategies():
    s = js("ckd-nutrition-core.js")
    blk = s[s.index("var PROTEIN = {"):s.index("};", s.index("var PROTEIN = {"))]
    return len(re.findall(r"^\s+\w+:\s*\{", blk, re.M))


# Sample patient shared by the recipe and label panels (fictional).
HD_PATIENT = dict(stage="hd", weight=58, height=158, sex="F", age=56, serumK=5.6, serumP=6.1, urineOutput=200)

# Calculator reel: fictional patients run through targets() and mealBudget().
CALC_PATIENTS = [
    dict(id="g3b", label="CKD G3b, standard protein", desc="70 kg man, potassium and phosphorus normal: KDIGO 2024 protein 0.8 g/kg/day, sodium under 2 g, no potassium or phosphorus limit.",
         head="70 KG · M · CKD G3b · K 4.8 · P 3.9", p=dict(stage="g3b", weight=70, height=168, sex="M", age=61, proteinStrategy="kdigo", serumK=4.8, serumP=3.9)),
    dict(id="g4dm", label="CKD G4 with diabetes", desc="62 kg woman with diabetes: the clinician picks the KDOQI 2020 diabetes range, 0.6–0.8 g/kg/day, with a moderate potassium limit.",
         head="62 KG · F · CKD G4 · DIABETES · K 5.2", p=dict(stage="g4", weight=62, height=155, sex="F", age=64, diabetes=True, proteinStrategy="dm", serumK=5.2, serumP=4.4)),
    dict(id="g5vlpd", label="CKD G5, very low protein", desc="A supervised very low-protein diet with ketoanalogues, 0.28–0.43 g/kg/day; phosphorus is high, so it is restricted too.",
         head="55 KG · M · CKD G5 · VLPD + KA · P 5.4", p=dict(stage="g5", weight=55, height=163, sex="M", age=58, proteinStrategy="vlpd", serumK=4.9, serumP=5.4)),
    dict(id="hd", label="Hemodialysis", desc="On dialysis the protein goal rises to 1.0–1.2 g/kg/day, and fluid becomes 500 mL plus the day’s urine output.",
         head="58 KG · F · HEMODIALYSIS · K 5.6 · P 6.1", p=HD_PATIENT),
    dict(id="pd", label="Peritoneal dialysis", desc="Low potassium is common on PD, so no potassium limit at a normal serum level; the PD team sets the fluid.",
         head="64 KG · M · PERITONEAL DIALYSIS · K 3.6 · P 5.2", p=dict(stage="pd", weight=64, height=170, sex="M", age=49, serumK=3.6, serumP=5.2)),
]

PAGES = {
    "calc": dict(
        file="guides/calc-ckd-nutrition-rx.html", kind="calc", video="nutrition-rx", h1="CKD Nutrition Calculator &amp; <em>Meal Planner</em>",
        eyebrow="Nutrition · CKD · Calculator and meal planner", reel_name="Patients",
        actions=[("#calculator", "Open the calculator", True), ("ckd-recipe-analyzer.html", "Check a recipe", False)],
        panel_top="Prescription · per meal", panel_aria="Prescription to meal budget: sample patients run through the calculator",
        note="Fictional patients run live through the calculator’s own rules. Per meal = 30% of the day (three meals and a snack).",
        legend=[("min", "Goal"), ("ok", "Limit"), ("info", "No fixed limit")],
        tiles=lambda: [(n_stages(), "Stages and settings", "CKD G1 to dialysis and transplant →", "#calculator"),
                       (n_strategies(), "Protein strategies", "The clinician picks; default 0.8 g/kg →", "#calculator"),
                       (6, "Daily targets", "Protein, energy, Na, K, P, fluid →", "#calculator")],
        source="Counts are read from the calculator below. Targets are saved on this device and fill in the Recipe Analyzer and Label Scanner.",
        scenarios=[("New CKD G4 patient?", "Enter weight, height and the latest potassium and phosphorus, then pick the protein strategy you prescribe.", "#calculator", "Set the targets"),
                   ("Patient on dialysis?", "Choose hemodialysis or PD. Protein becomes a minimum goal and fluid follows urine output.", "#calculator", "Choose the stage"),
                   ("Checking a dish or a pack next?", "The targets are saved on this device, so the Recipe Analyzer and Label Scanner judge food against them.", "ckd-recipe-analyzer.html", "Open the Recipe Analyzer")],
        related=[("calculators.html", "‹ All calculators"), ("ckd-recipe-analyzer.html", "Recipe Analyzer"), ("ckd-label-scanner.html", "Label Scanner")],
        items=CALC_PATIENTS,
        rows=["Protein", "Energy", "Sodium", "Potassium", "Phosphorus", "Fluid"],
    ),
    "recipe": dict(
        file="guides/ckd-recipe-analyzer.html", kind="recipe",
        eyebrow="Nutrition · CKD · Recipe analyzer", reel_name="Dishes",
        actions=[("#analyzer", "Analyze a recipe", True), ("calc-ckd-nutrition-rx.html", "Set the patient’s targets", False)],
        panel_top="Dish decoder · per serving", panel_aria="Dish decoder: sample recipes judged against one patient’s meal budget",
        note="The tool’s own example recipes, read live by the analyzer (USDA values) for a fictional patient. Not a real patient.",
        legend=[("ok", "Within budget"), ("caution", "Above"), ("high", "Well above")],
        tiles=lambda: [(n_foods(), "Foods in the table", "Filipino-first, USDA values →", "#analyzer"),
                       (n_examples(), "Example dishes", "Tinola to pancit bihon →", "#analyzer"),
                       (5, "Values per serving", "Na, K, P, protein and fluid →", "#analyzer")],
        source="Counts are read from the analyzer below. A value the table does not have stays unknown; it is never counted as zero.",
        scenarios=[("Cooking sinigang tonight?", "Paste the recipe as you would write it: “2 cups kangkong”, “1 pack sinigang mix”. Each line is matched to a food.", "#analyzer", "Paste a recipe"),
                   ("On dialysis and love sabaw?", "Set how much sabaw is eaten and tick leached vegetables to see the potassium and fluid change.", "#analyzer", "Try the options"),
                   ("An ingredient not matched?", "Choose the closest food from the list or leave it out; the totals say which values are missing.", "#analyzer", "Fix a line")],
        related=[("calc-ckd-nutrition-rx.html", "Nutrition Calculator & Meal Planner"), ("ckd-label-scanner.html", "Label Scanner"), ("/guides/", "All guides")],
        rows=["Sodium", "Potassium", "Phosphorus", "Protein", "Fluid"],
    ),
    "label": dict(
        file="guides/ckd-label-scanner.html", kind="label", video="cibus",
        eyebrow="Nutrition · CKD · Label scanner", reel_name="Labels",
        actions=[("#scanner", "Scan a label", True), ("calc-ckd-nutrition-rx.html", "Set the patient’s targets", False)],
        panel_top="Label scan · one serving", panel_aria="Label scan: sample labels read and judged against one patient’s meal budget",
        note="The tool’s own sample labels (fictional products), read live by the scanner for a fictional patient.",
        legend=[("ok", "Within budget"), ("caution", "Above"), ("high", "Well above"), ("unknown", "Not on label")],
        tiles=lambda: [(n_fields(), "Label values read", "Every one can be corrected →", "#scanner"),
                       (n_ingredient_entries(), "Ingredients watched", "Additives, herbs, cancer flags →", "#ingredients"),
                       (0, "Files uploaded", "The photo is read on this device →", "#scanner")],
        source="Counts are read from the scanner below. A value missing from the label is shown as unknown, never as zero.",
        scenarios=[("Holding a pack at the store?", "Take a photo of the Nutrition Facts and the ingredient list. The text is read on your phone.", "#scanner", "Take a photo"),
                   ("No potassium on the label?", "Most Philippine labels do not list it. The scanner says so, and checks the ingredients for potassium and phosphate additives.", "#scanner", "Try a sample label"),
                   ("Photo hard to read?", "Type the values from the label instead, or correct what was read before judging it.", "#scanner", "Type the values")],
        related=[("calc-ckd-nutrition-rx.html", "Nutrition Calculator & Meal Planner"), ("ckd-recipe-analyzer.html", "Recipe Analyzer"), ("/guides/", "All guides")],
        rows=["Sodium", "Potassium", "Phosphorus", "Protein", "Additives"],
    ),
}


def original(s):
    """The guide's own title, lead paragraph(s) and meta line: read from the old hero, or back from our block."""
    if START in s:
        blk = s[s.index(START):s.index(END)]
        h1 = re.search(r'<h1 id="cnh-title">(.*?)</h1>', blk, re.S).group(1).strip()
        desc = re.search(r'<!-- cnh-desc -->(.*?)<!-- /cnh-desc -->', blk, re.S).group(1).strip()
        meta = re.search(r'<div class="hero-meta">.*?\n</div>', blk, re.S).group(0)
        return h1, desc, meta
    hero = re.search(r'<section class="hero">.*?</section>', s, re.S).group(0)
    h1 = re.search(r'<h1[^>]*>(.*?)</h1>', hero, re.S).group(1).strip()   # first (English) h1
    subs = re.findall(r'<p class="hero-sub([^"]*)"([^>]*)>(.*?)</p>', hero, re.S)
    desc = "".join(f'<p class="cnh-desc{c}"{a}>{t.strip()}</p>' for c, a, t in subs)
    meta = re.search(r'<div class="hero-meta">.*?\n</div>', hero, re.S).group(0)
    return h1, desc, meta


def render(s, c):
    sys.path.insert(0, str(ROOT)); import explainer_embed as xe   # one cartoon explainer for all three tools (Dec 8 2026)
    vid = c.get("video", "nutrition-tools")   # the Label Scanner shows its own Cibus explainer (Dec 12 2026)
    xpl = xe.embed(vid, vid + "-explainer")
    h1, desc, meta = original(s)
    h1 = c.get("h1", h1)
    css = re.search(r'<style id="rcm-share-slot-css">.*?</style>', s, re.S)   # patch_share_slot.py's sizing, kept
    css = css.group(0) if css else ""
    items = c.get("items")
    first_label = items[0]["label"] if items else "Example"
    first_desc = items[0]["desc"] if items else ""
    data = dict(kind=c["kind"], rows=c["rows"], patient=HD_PATIENT,
                items=[dict(id=i["id"], label=i["label"], desc=i["desc"], head=i["head"], p=i["p"]) for i in (items or [])])
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    rows = "".join(f'<li style="--i:{i}"><span class="cnh-rn">{E(r)}</span><span class="cnh-rv">—</span><span class="cnh-badge">—</span></li>'
                   for i, r in enumerate(c["rows"]))
    acts = "".join(f'<a class="cnh-button{" cnh-primary" if p else ""}" href="{h}">{E(t)}</a>' for h, t, p in c["actions"])
    rel = " · ".join(f'<a href="{h}">{E(t)}</a>' for h, t in c["related"])
    leg = "".join(f'<span class="cnh-lg {k}"><i></i>{E(t)}</span>' for k, t in c["legend"])
    tiles = "".join(f'<a class="cnh-count" href="{h}" aria-label="{n} {E(t.lower())}"><strong aria-hidden="true">{n}</strong><span>{E(t)}</span><small>{E(sm)}</small></a>'
                    for n, t, sm, h in c["tiles"]())
    scen = "".join(f'<article class="cnh-scenario"><h3>{E(q)}</h3><p>{E(t)}</p><a href="{h}">{E(a)} →</a></article>'
                   for q, t, h, a in c["scenarios"])
    head0 = items[0]["head"] if items else "SAMPLE PATIENT · HEMODIALYSIS · 58 KG · K 5.6 · P 6.1"
    n = len(items) if items else (n_examples() if c["kind"] == "recipe" else n_samples())
    return f'''{START}
<section class="cnh-hero" aria-labelledby="cnh-title" data-kind="{c["kind"]}">
 <div class="cnh-grid">
  <div class="cnh-copy">
   <p class="cnh-eyebrow">{E(c["eyebrow"])}</p>
   <h1 id="cnh-title">{h1}</h1>
   <div class="cnh-reel">
    <div class="cnh-reel-top"><span>{E(c["reel_name"])} <span id="cnh-position">01 / {n:02}</span></span>
     <div class="cnh-controls" hidden><button type="button" id="cnh-prev" aria-label="Previous example">‹</button><button type="button" id="cnh-pause" aria-label="Pause the preview" aria-pressed="false">Ⅱ</button><button type="button" id="cnh-next" aria-label="Next example">›</button></div>
    </div>
    <h2 id="cnh-topic">{E(first_label)}</h2>
    <p class="cnh-topic-desc" id="cnh-topic-desc">{E(first_desc)}</p>
    <a class="cnh-topic-link" id="cnh-topic-link" href="{c["actions"][0][0]}">{"Enter your own patient" if c["kind"] == "calc" else "Load this example"} →</a>
   </div>
   <!-- cnh-desc -->{desc}<!-- /cnh-desc -->
   <div class="cnh-actions">{acts}</div>
{xpl}
   <p class="cnh-related">{rel}</p>
{meta}
<div class="rcm-share-slot" aria-hidden="true"></div>{css}
   <span id="cnh-status" class="cnh-vh" role="status"></span>
  </div>
  <div class="cnh-visual" role="region" aria-label="{E(c["panel_aria"])}">
   <div class="cnh-ptop"><span>{E(c["panel_top"])}</span><span class="cnh-pos" id="cnh-ppos">{E(first_label)}</span>
    <button type="button" class="cnh-ppause" aria-pressed="false" hidden><span aria-hidden="true">Ⅱ</span> <span class="cnh-plbl">Pause</span></button></div>
   <div class="cnh-paper">
    <div class="cnh-phead"><span id="cnh-psub">{E(head0)}</span><span id="cnh-psec">{E(first_label.upper())}</span></div>
    <div class="cnh-sheets"><div class="cnh-sheet"><ol class="cnh-rows">{rows}</ol></div></div>
    <span class="cnh-scan" aria-hidden="true"></span>
   </div>
   <div class="cnh-reading" id="cnh-reading"><p class="cnh-rh">Reading</p><p class="cnh-rt" id="cnh-rt">Open the tool below to see each value judged against the patient’s targets.</p></div>
   <div class="cnh-legend" aria-hidden="true">{leg}</div>
   <p class="cnh-note">{E(c["note"])}</p>
  </div>
 </div>
</section>
<section class="cnh-section" aria-label="What the tool covers">
 <div class="cnh-counts">{tiles}</div>
 <p class="cnh-source">{E(c["source"])}</p>
</section>
<section class="cnh-section" aria-labelledby="cnh-scen-title">
 <p class="cnh-eyebrow cnh-eyebrow-dk">Start with what you need</p><h2 id="cnh-scen-title">Pick the way in that fits the question in front of you.</h2>
 <div class="cnh-scenarios">{scen}</div>
</section>
<script type="application/json" id="cnh-data">{payload}</script>
{END}'''


def apply(s, c):
    block = render(s, c)
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<section class="hero">.*?</section>', lambda _: block, s, count=1, flags=re.S)
        if n != 1:
            raise ValueError(c["file"] + ": original hero not found")
        s = re.sub(r'<style id="vtrim-css">.*?</style>\n?', "", s, count=1, flags=re.S)   # no vignette any more
    tags = []
    for ext in ("css", "js"):
        v = hashlib.sha256((ROOT / "assets" / f"ckd-nutri-landing.{ext}").read_bytes()).hexdigest()[:10]
        url = f"/assets/ckd-nutri-landing.{ext}?v={v}"
        tags.append(f'<link rel="stylesheet" href="{url}">' if ext == "css" else f'<script defer src="{url}"></script>')
    v = hashlib.sha256((ROOT / "assets" / "rcm-hero-effects.js").read_bytes()).hexdigest()[:10]
    tags.append(f'<script defer src="/assets/rcm-hero-effects.js?v={v}"></script>')
    blk = "<!-- CNH-COMPOSITION-ASSETS -->\n" + "\n".join(tags) + "\n<!-- /CNH-COMPOSITION-ASSETS -->"
    if ASSETS_RE.search(s):
        s = ASSETS_RE.sub(lambda _: blk, s, count=1)
    else:
        s = s.replace("</head>", blk + "\n</head>", 1)
    return s


def main():
    stale = False
    for key, c in PAGES.items():
        path = ROOT / c["file"]
        old = path.read_text(encoding="utf-8")
        new = apply(old, c)
        if "--check" in sys.argv:
            print(f"{c['file']}:", "stale" if new != old else "current")
            stale |= new != old
            continue
        if new != old:
            path.write_text(new, encoding="utf-8")
        print(f"{c['file']}:", "updated" if new != old else "unchanged")
    sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
