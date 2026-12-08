#!/usr/bin/env python3
"""RCM landing composition for the Lab Interpreter, /guides/lab-interpreter-guide (Dec 8 2026, Dr. Rivero:
"apply RCM landing composition to Lab interpreter and refine the layout of the page").

The same family as the Videos, What's new, Journal Club and Atlas landings: a dark hero with an eyebrow, the title, a
reel that walks through the seven lab panels (prev / pause / next), the lead, two actions and the guide's meta line,
and a right-hand visual panel; then count tiles and three "start here" scenarios. The interpreter below stays the
single source of truth: the panel names, sample values and value counts are read from the page itself, and the
right panel's colors and notes are computed in the browser by the tool's own interpKey()/calcDerived(), so the hero
can never disagree with the tool.

Right panel = "report decoder": a sample lab sheet for the panel on the reel; a scan line passes down it and each
row gets its At Goal / Watch / Flag badge, then the reading of the most important row. Motion is transform/opacity
only and stops for reduced motion, Dim, E-paper, data saver, "Pause hero effects" (rcm-hero-effects.js), the panel's
Pause button, hover and keyboard focus. Without JavaScript the first panel's sample values show as a plain list.

    python3 tools/lab_interpreter/landing_composition.py           # patch the page in place (idempotent)
    python3 tools/lab_interpreter/landing_composition.py --check   # exit 1 when the page would change
"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "lab-interpreter-guide.html"
START = "<!-- LIL-COMPOSITION-START -->"
END = "<!-- LIL-COMPOSITION-END -->"
ASSETS_RE = re.compile(r"<!-- LIL-COMPOSITION-ASSETS -->.*?<!-- /LIL-COMPOSITION-ASSETS -->", re.S)
E = lambda v: html.escape(str(v), quote=True)

# Reel: (tab id, label, what it reads, rows shown in the decoder). Row keys are the tool's own field keys; the
# HD panel shows the tool's derived URR, spKt/V and nPCR after the two BUN values.
PANELS = [
    ("kidney", "Kidney function", "Creatinine, eGFR, BUN, albuminuria and urinalysis, staged by the KDIGO 2024 G and A categories.",
     ["creatinine", "egfr", "uacr", "urine_rbc_hpf"]),
    ("cbc", "CBC & iron studies", "Hemoglobin, red cell indices, ferritin and TSAT under the KDIGO 2026 anemia rules, with the Mentzer index for thalassemia trait.",
     ["hgb", "mcv", "ferritin", "tsat"]),
    ("metabolic", "Electrolytes & metabolic", "Sodium, potassium, bicarbonate, magnesium, albumin, liver enzymes and uric acid, with the anion gap.",
     ["potassium", "bicarb", "magnesium", "uricacid"]),
    ("lipids", "Lipid panel", "Cholesterol, LDL, HDL, triglycerides and Lp(a), with very-high-risk targets for CKD and dialysis.",
     ["totalchol", "hdl", "tg", "lpa"]),
    ("diabetes", "Diabetes & glucose", "Fasting glucose, HbA1c and insulin against the KDIGO 2022 targets for diabetes in CKD, with HOMA-IR and the TyG index.",
     ["fbs", "hba1c", "fasting_insulin"]),
    ("ckdmbd", "CKD-MBD", "Calcium, phosphorus, intact PTH, vitamin D and alkaline phosphatase, read by CKD stage (KDIGO 2017).",
     ["calcium", "phosphorus", "ipth", "vitd"]),
    ("hdadequacy", "HD adequacy", "Pre- and post-dialysis BUN, ultrafiltration and weight give the URR, Daugirdas spKt/V and nPCR.",
     ["bun_pre", "bun_post"]),
]
LABELS = {  # short sheet labels (the tool's FIELD_META labels are longer); units are the Conventional (US) ones
    "creatinine": ("Creatinine", "mg/dL"), "egfr": ("eGFR", "mL/min/1.73m²"), "uacr": ("UACR", "mg/g"),
    "urine_rbc_hpf": ("Urine RBC", "/HPF"), "hgb": ("Hemoglobin", "g/L"), "mcv": ("MCV", "fL"),
    "ferritin": ("Ferritin", "ng/mL"), "tsat": ("TSAT", "%"), "potassium": ("Potassium", "mEq/L"),
    "bicarb": ("Bicarbonate", "mEq/L"), "magnesium": ("Magnesium", "mg/dL"), "uricacid": ("Uric acid", "mg/dL"),
    "totalchol": ("Total cholesterol", "mg/dL"), "hdl": ("HDL-C", "mg/dL"), "tg": ("Triglycerides", "mg/dL"),
    "lpa": ("Lp(a)", "mg/dL"), "fbs": ("Fasting glucose", "mg/dL"), "hba1c": ("HbA1c", "%"),
    "fasting_insulin": ("Fasting insulin", "µIU/mL"), "calcium": ("Calcium", "mg/dL"), "phosphorus": ("Phosphorus", "mg/dL"),
    "ipth": ("Intact PTH", "pg/mL"), "vitd": ("25-OH vitamin D", "ng/mL"), "bun_pre": ("Pre-HD BUN", "mg/dL"),
    "bun_post": ("Post-HD BUN", "mg/dL"),
}
SCENARIOS = [
    ("Holding a printed result?", "Take a photo or upload the PDF. The values fill in on this device and nothing is uploaded.",
     "#uploadCard", "Upload a PDF or photo"),
    ("Patient on hemodialysis?", "Choose ESKD on Hemodialysis. Targets switch to pre-dialysis ranges and the HD Adequacy panel opens.",
     "#interpreter", "Set the clinical context"),
    ("Comparing two visits?", "Upload two dated reports, then choose Compare over time to see each value side by side with its trend.",
     "#uploadCard", "Compare reports"),
]


def samples(s):
    m = re.search(r"var SAMPLE_DATA = \{(.*?)\n\};", s, re.S)
    if not m:
        raise ValueError("SAMPLE_DATA not found")
    out = {}
    for pm in re.finditer(r"\n  (\w+): \{(.*?)\n  \}", m.group(1), re.S):
        out[pm.group(1)] = {k: v for k, v in re.findall(r"(\w+): '([^']*)'", pm.group(2)) if v != ""}
    return out


def counts(s):
    values = len(set(re.findall(r'<div id="inp-(\w+)"></div>', s)))
    a, b = s.index("function calcDerived()"), s.index("// DOM RENDERING")
    derived = len(re.findall(r"res\.push\(", s[a:b]))
    return values, derived


def sheet(pid, rows, smp, first):
    lis = "".join(
        f'<li style="--i:{i}"><span class="lil-rn">{E(LABELS[k][0])}</span><span class="lil-rv">{E(smp[k])}'
        f' <small>{E(LABELS[k][1])}</small></span><span class="lil-badge" data-k="{k}">—</span></li>'
        for i, k in enumerate(rows) if k in smp)
    return f'<div class="lil-sheet" data-p="{pid}"{"" if first else " hidden"}><ol class="lil-rows">{lis}</ol></div>'


def render(s):
    sys.path.insert(0, str(ROOT)); import explainer_embed as xe   # cartoon explainer card + video lightbox (Dec 8 2026)
    xpl = xe.embed("lab-interpreter", "lab-interpreter-explainer")
    smp = samples(s)
    nvals, nder = counts(s)
    p0 = PANELS[0]
    data = dict(panels=[dict(id=p, label=l, desc=d, rows=r) for p, l, d, r in PANELS], samples=smp,
                labels={k: list(v) for k, v in LABELS.items()})
    payload = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    # Keep the guide's own title, lead and meta line (four languages, published date, references, read time).
    if START in s:   # re-run: read them back from our own block
        blk = s[s.index(START):s.index(END)]
        h1 = re.search(r'<h1 id="lil-title">(.*?)</h1>', blk, re.S).group(1).strip()
        sub = re.search(r'<p class="lil-desc">(.*?)</p>', blk, re.S).group(1).strip()
    else:
        h1 = re.search(r'<h1>(.*?)</h1>', s[s.index('<section class="hero">'):], re.S).group(1).strip()
        sub = re.search(r'<p class="hero-sub">(.*?)</p>', s, re.S)
        sub = sub.group(1).strip() if sub else ""
    css = re.search(r'<style id="rcm-share-slot-css">.*?</style>', s, re.S)   # patch_share_slot.py's sizing, kept
    css = css.group(0) if css else ""
    meta = re.search(r'<div class="hero-meta">.*?\n</div>', s, re.S).group(0)
    scen = "".join(f'<article class="lil-scenario"><h3>{E(q)}</h3><p>{E(t)}</p><a href="{h}">{E(a)} →</a></article>'
                   for q, t, h, a in SCENARIOS)
    return f'''{START}
<section class="lil-hero" aria-labelledby="lil-title">
 <div class="lil-grid">
  <div class="lil-copy">
   <p class="lil-eyebrow">Review · Lab Interpreter</p>
   <h1 id="lil-title">{h1}</h1>
   <div class="lil-reel">
    <div class="lil-reel-top"><span>Panels <span id="lil-position">01 / {len(PANELS):02}</span></span>
     <div class="lil-controls" hidden><button type="button" id="lil-prev" aria-label="Previous lab panel">‹</button><button type="button" id="lil-pause" aria-label="Pause the preview" aria-pressed="false">Ⅱ</button><button type="button" id="lil-next" aria-label="Next lab panel">›</button></div>
    </div>
    <h2 id="lil-topic">{E(p0[1])}</h2>
    <p class="lil-topic-desc" id="lil-topic-desc">{E(p0[2])}</p>
    <a class="lil-topic-link" id="lil-topic-link" href="#interpreter" data-tab="{p0[0]}">Open this panel →</a>
   </div>
   <p class="lil-desc">{sub}</p>
   <div class="lil-actions"><a class="lil-button lil-primary" href="#interpreter">Open the interpreter</a><a class="lil-button" href="#uploadCard">Upload a PDF or photo</a></div>
{xpl}
{meta}
<div class="rcm-share-slot" aria-hidden="true"></div>{css}
   <span id="lil-status" class="lil-vh" role="status"></span>
  </div>
  <div class="lil-visual" role="region" aria-label="Report decoder: sample values read by the interpreter">
   <div class="lil-ptop"><span>Sample report · decoded</span><span class="lil-pos" id="lil-ppos">{E(p0[1])}</span>
    <button type="button" class="lil-ppause" aria-pressed="false" hidden><span aria-hidden="true">Ⅱ</span> <span class="lil-plbl">Pause</span></button></div>
   <div class="lil-paper">
    <div class="lil-phead"><span>SAMPLE PATIENT · 62 / M · CKD G3b WITH DIABETES</span><span id="lil-psec">{E(p0[1].upper())}</span></div>
    <div class="lil-sheets">{sheet(p0[0], p0[3], smp.get(p0[0], {}), True)}</div>
    <span class="lil-scan" aria-hidden="true"></span>
   </div>
   <div class="lil-reading" id="lil-reading"><p class="lil-rh">Reading</p><p class="lil-rt" id="lil-rt">Open the interpreter to see each value colored against its guideline target.</p></div>
   <div class="lil-legend" aria-hidden="true"><span class="lil-lg n"><i></i>At Goal <b id="lil-cn">–</b></span><span class="lil-lg w"><i></i>Watch <b id="lil-cw">–</b></span><span class="lil-lg f"><i></i>Flag <b id="lil-cf">–</b></span></div>
   <p class="lil-note">Sample values from the tool’s “Try Sample Data”, read live by the interpreter below. Not a real patient.</p>
  </div>
 </div>
</section>
<section class="lil-section" aria-label="What the interpreter covers">
 <div class="lil-counts">
  <a class="lil-count" href="#interpreter" aria-label="{nvals} lab values interpreted"><strong aria-hidden="true">{nvals}</strong><span>Lab values</span><small>Each colored against its target →</small></a>
  <a class="lil-count" href="#derived" aria-label="{nder} derived calculations"><strong aria-hidden="true">{nder}</strong><span>Derived calculations</span><small>eGFR, anion gap, Kt/V and more →</small></a>
  <a class="lil-count" href="#how-to-use" aria-label="{len(PANELS)} lab panels"><strong aria-hidden="true">{len(PANELS)}</strong><span>Lab panels</span><small>How to use the tool →</small></a>
 </div>
 <p class="lil-source">Counts are read from the interpreter below. Everything runs in your browser: no values or files leave this device.</p>
</section>
<section class="lil-section" aria-labelledby="lil-scen-title">
 <p class="lil-eyebrow lil-eyebrow-dk">Start with what you need</p><h2 id="lil-scen-title">Pick the way in that fits the result in your hand.</h2>
 <div class="lil-scenarios">{scen}</div>
</section>
<script type="application/json" id="lil-data">{payload}</script>
{END}'''


def apply(s):
    block = render(s)
    if START in s:
        s = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: block, s, count=1, flags=re.S)
    else:
        s, n = re.subn(r'<section class="hero">.*?</section>', lambda _: block, s, count=1, flags=re.S)
        if n != 1:
            raise ValueError("Original hero not found")
        s = re.sub(r'<style id="vtrim-css">.*?</style>\n?', "", s, count=1, flags=re.S)   # no vignette any more
    tags = []
    for ext in ("css", "js"):
        v = hashlib.sha256((ROOT / "assets" / f"lab-interpreter-landing.{ext}").read_bytes()).hexdigest()[:10]
        url = f"/assets/lab-interpreter-landing.{ext}?v={v}"
        tags.append(f'<link rel="stylesheet" href="{url}">' if ext == "css" else f'<script defer src="{url}"></script>')
    v = hashlib.sha256((ROOT / "assets" / "rcm-hero-effects.js").read_bytes()).hexdigest()[:10]
    tags.append(f'<script defer src="/assets/rcm-hero-effects.js?v={v}"></script>')
    blk = "<!-- LIL-COMPOSITION-ASSETS -->\n" + "\n".join(tags) + "\n<!-- /LIL-COMPOSITION-ASSETS -->"
    if ASSETS_RE.search(s):
        s = ASSETS_RE.sub(lambda _: blk, s, count=1)
    else:
        s = s.replace("</head>", blk + "\n</head>", 1)
    return s


def main():
    old = PAGE.read_text(encoding="utf-8")
    new = apply(old)
    if "--check" in sys.argv:
        print("lab interpreter landing:", "stale" if new != old else "current")
        sys.exit(1 if new != old else 0)
    if new != old:
        PAGE.write_text(new, encoding="utf-8")
    print("lab interpreter landing:", "updated" if new != old else "unchanged")


if __name__ == "__main__":
    main()
