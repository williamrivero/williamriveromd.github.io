#!/usr/bin/env python3
"""
tools/symptom_checker/build_data.py — renalcarematters.com

Builds data/symptom-checker.json, the ONE data file the floating Symptom Checker flyout reads,
from the full page guides/symptom-checker.html (the page stays the source of truth).

What comes from where:
  * contexts, symptom groups, symptoms, modifier questions and their options, the empty-state text,
    the "What to bring" checklist, the limits text and the related guides: parsed from the page HTML
    (all four languages: EN / TL / CEB / KAP; a language the page leaves out is stored as null).
  * the four triage bands (headline, subline) and their "What to do now" steps: BAND_INFO and ACTIONS,
    read by evaluating the page's own triage script in Node.
  * the triage rules: RULES / COMBOS below, a declarative copy of the page's RULES functions and its
    combo escalation in recompute(). Their reasons are the page's own strings, word for word.
    tests/symptom-checker-parity.cjs proves they give the same band (and reason) as the page's code for
    every symptom x modifier combination, so the two can never disagree silently.

The served, fingerprinted copy (assets/symptom-widget.<hash>.json) is written by patch_symptom_widget.py.
`source_sha1` lets that patcher warn when the page changed after this file was built.

Usage:
    python3 tools/symptom_checker/build_data.py          # write data/symptom-checker.json
    python3 tools/symptom_checker/build_data.py --check  # exit 1 if the file is stale
Then: node tests/symptom-checker-parity.cjs && python3 patch_symptom_widget.py
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

try:
    from bs4 import BeautifulSoup, Tag
except ImportError:   # patch_symptom_widget.py only needs source_sha1() (CI has no bs4)
    BeautifulSoup = Tag = None

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "guides" / "symptom-checker.html"
OUT = ROOT / "data" / "symptom-checker.json"
LANGS = ("en", "tl", "ceb", "kap")

# ── Triage rules: a declarative copy of RULES{} in the page (same order, same reasons) ──────────────
# A rule list is checked top to bottom; the first rule whose "if" holds (or that has no "if") applies.
# Conditions: {"mod": name, "in": [values]}  any ticked value of that modifier is in the list
#             {"ctx": [ids]}                 any of these contexts is ticked
#             {"any": [...]} / {"all": [...]}
ER, SAMEDAY, URGENT, ROUTINE = 4, 3, 2, 1


def r(tier, reason, cond=None):
    d = {"tier": tier, "reason": reason}
    if cond is not None:
        d["if"] = cond
    return d


def mod(name, *vals):
    return {"mod": name, "in": list(vals)}


RULES = {
    "chest-pain": [
        r(ER, "Chest pain at rest or with concerning features (radiation, sweating, breathlessness) — possible ACS until proven otherwise.",
          {"any": [mod("chest-pain-when", "rest"), mod("chest-pain-features", "diaphoresis", "dyspnea", "radiate")]}),
        r(SAMEDAY, "Chest pain only with exertion — possible stable angina, needs same-day cardiac evaluation.", mod("chest-pain-when", "exertion")),
        r(SAMEDAY, "Chest pain reported. Conservative triage: same-day evaluation."),
    ],
    "dyspnea": [
        r(ER, "Severe dyspnea — cannot speak full sentences.", mod("dyspnea-severity", "cannot-talk")),
        r(ER, "Dyspnea at rest — needs immediate evaluation for pulmonary edema, PE, or ACS.", mod("dyspnea-severity", "rest")),
        r(SAMEDAY, "New exertional dyspnea — same-day evaluation, especially with kidney/heart history.", mod("dyspnea-severity", "mild")),
        r(SAMEDAY, "Dyspnea reported — same-day evaluation."),
    ],
    "fluid": [
        r(ER, "Acute fluid overload signs (orthopnea or +2 kg overnight) — likely pulmonary congestion.", mod("fluid-features", "orthopnea", "weight-2kg")),
        r(SAMEDAY, "Needing extra pillows to breathe is early fluid overload — same-day review.", mod("fluid-features", "multiple-pillows")),
        r(SAMEDAY, "Possible fluid overload — same-day review."),
    ],
    "palpitations": [
        r(ER, "Palpitations with near-syncope or chest pain — concerning for malignant arrhythmia.", mod("palp-features", "near-faint", "chest")),
        r(SAMEDAY, "Prolonged palpitations — same-day ECG, especially in CKD/dialysis patients (electrolyte risk).", mod("palp-features", "hours")),
        r(URGENT, "Palpitations noted — schedule ECG within a few days."),
    ],
    "urine-output": [
        r(URGENT, "Anuria — common if anuric on HD already, but report at next dialysis session if new.",
          {"all": [mod("urine-amount", "none"), {"ctx": ["hd"]}]}),
        r(SAMEDAY, "No urine on peritoneal dialysis — possible loss of residual kidney function; same-day review with your PD team.", {"all": [mod("urine-amount", "none"), {"ctx": ["pd"]}]}),
        r(ER, "No urine output for many hours — possible obstruction or severe AKI.", mod("urine-amount", "none")),
        r(SAMEDAY, "Marked oliguria — same-day evaluation for AKI, obstruction, or volume depletion.", mod("urine-amount", "very-little")),
        r(URGENT, "Reduced urine output — urgent visit within days for AKI workup.", mod("urine-amount", "less")),
        r(URGENT, "Urine output change noted — urgent review."),
    ],
    "hematuria": [
        r(ER, "Blood clots in urine — risk of clot retention; needs urgent urology evaluation.", mod("hem-features", "clots")),
        r(SAMEDAY, "Hematuria with fever — possible complicated UTI or pyelonephritis.", mod("hem-features", "fever")),
        r(SAMEDAY, "Hematuria with flank pain — possible stone or pyelonephritis.", mod("hem-features", "pain")),
        r(SAMEDAY, "Visible blood in urine — same-day evaluation; never normal."),
    ],
    "foamy": [r(URGENT, "Persistent foamy urine — possible proteinuria; urinalysis within days.")],
    "nocturia": [r(ROUTINE, "New nocturia is a quiet early-CKD signal (loss of urine-concentrating ability) — mention it at your next visit.")],
    "creeping-bp": [r(ROUTINE, "Rising blood pressure over time is worth a kidney check — mention it at your next visit. Seek care now instead if you also have chest pain, a severe headache, or vision changes.")],
    "cold-tired": [r(ROUTINE, "Feeling cold, tired, or \"just off\" can be an early anemia-of-CKD signal (low erythropoietin) — mention it at your next visit.")],
    "itchy-skin": [r(ROUTINE, "Itchy skin without a rash can be an early uremic signal — mention it at your next visit.")],
    "abnormal-test": [r(ROUTINE, "One abnormal blood or urine result deserves a proper look, not an automatic \"repeat in a year\" — bring it to your next visit.")],
    "polypharmacy": [r(ROUTINE, "Taking several prescribed and non-prescribed products raises the risk of a quiet kidney-harming interaction (e.g. the NSAID + ACE-inhibitor/ARB + diuretic \"triple whammy\") — bring every bottle to your next visit for a brown-bag review.")],
    "edema": [
        r(ER, "Unilateral leg swelling — DVT until proven otherwise.", mod("edema-where", "one-leg")),
        r(SAMEDAY, "Generalized or abdominal swelling — same-day evaluation for fluid overload or nephrotic syndrome.", mod("edema-where", "generalized", "abdomen")),
        r(SAMEDAY, "New or worse leg swelling in cardiac/dialysis patient — same-day review for fluid status.",
          {"all": [mod("edema-where", "legs"), {"ctx": ["hf", "hd", "pd"]}]}),
        r(URGENT, "Facial / periorbital swelling — possible nephrotic syndrome; visit within days.", mod("edema-where", "face")),
        r(URGENT, "New leg swelling — urgent evaluation.", mod("edema-where", "legs")),
        r(URGENT, "New swelling — urgent evaluation."),
    ],
    "vomiting": [
        r(ER, "GI bleeding (blood in vomit or black stools) — needs immediate evaluation, especially on CKD/dialysis.", mod("vomit-features", "hematemesis", "melena")),
        r(SAMEDAY, "Persistent vomiting >24h — risk of dehydration, electrolyte derangement, missed medications.", mod("vomit-features", "prolonged")),
        r(URGENT, "Vomiting — urgent visit if it continues."),
    ],
    "abdpain": [
        r(ER, "Severe abdominal pain on PD — peritonitis until proven otherwise. Go to ER; do not start a new exchange.", {"ctx": ["pd"]}),
        r(ER, "Cloudy PD effluent — peritonitis.", mod("abd-features", "cloudy-pd")),
        r(ER, "Rigid abdomen — possible peritonitis or surgical abdomen.", mod("abd-features", "rigid")),
        r(SAMEDAY, "Severe abdominal pain — same-day evaluation."),
    ],
    "neuro": [
        r(ER, "Neurologic red flag — seizure, new confusion, focal weakness, or thunderclap headache all require immediate evaluation.",
          mod("neuro-features", "confusion", "seizure", "weakness", "worst-ever")),
        r(ER, "Severe neurologic symptoms reported — go to the ER."),
    ],
    "fever": [
        r(ER, "Fever in a dialysis or transplant patient is treated as sepsis / line infection until proven otherwise.", {"ctx": ["hd", "pd", "tx"]}),
        r(SAMEDAY, "High fever (≥39°C) — same-day evaluation, especially with comorbidities.", mod("fever-temp", "high")),
        r(URGENT, "Fever — urgent visit if persists >48 h or with new symptoms."),
    ],
    "syncope": [
        r(ER, "Syncope with chest pain, during exertion, or with head injury — needs immediate evaluation.",
          mod("syncope-features", "with-chest", "during-exertion", "head-injury")),
        r(SAMEDAY, "Syncope or near-syncope — same-day workup for arrhythmia, hypotension, or electrolyte cause."),
    ],
    "hypo": [
        r(ER, "Hypoglycemia with confusion or inability to take sugar by mouth — give IV glucose.", mod("hypo-features", "confusion")),
        r(SAMEDAY, "Recurrent hypoglycemia — same-day medication review.", mod("hypo-features", "recurrent")),
        r(URGENT, "Hypoglycemia episode — treat with 15g carbs now, see doctor within days to adjust meds."),
    ],
    "dka": [r(ER, "Possible diabetic ketoacidosis — always an emergency, even if you feel okay.")],
    "access": [
        r(ER, "Uncontrolled bleeding from access — apply firm pressure and go to ER.", mod("access-features", "bleeding")),
        r(ER, "Loss of thrill — access likely thrombosed; urgent intervention needed to save it.", mod("access-features", "no-thrill")),
        r(SAMEDAY, "Hot, red, painful access — likely infection; needs same-day antibiotics + culture.", mod("access-features", "hot-red")),
        r(SAMEDAY, "Newly swollen arm — possible central vein stenosis or thrombosis.", mod("access-features", "swollen")),
        r(SAMEDAY, "Access problem — same-day review at your dialysis unit."),
    ],
    "missed": [
        r(ER, "Missed multiple HD sessions or with overload symptoms — risk of hyperkalemia and pulmonary edema.", mod("missed-features", "multiple", "symptoms")),
        r(SAMEDAY, "Missed dialysis — contact your unit today to reschedule or get make-up run."),
    ],
}

# Combo escalation, from recompute(): {"sym": key} = that symptom is ticked; {"count_gte": n} = n or more symptoms ticked
COMBOS = [
    {"key": "_combo_pulm_edema", "tier": ER,
     "reason": "Dyspnea + edema + fluid signs together suggest acute pulmonary edema — go to ER.",
     "if": {"all": [{"sym": "dyspnea"}, {"sym": "edema"}, {"any": [{"sym": "fluid"}, {"sym": "urine-output"}, {"sym": "chest-pain"}]}]}},
    {"key": "_combo_pd_peritonitis", "tier": ER,
     "reason": "PD patient with fever + abdominal pain = peritonitis until ruled out.",
     "if": {"all": [{"ctx": ["pd"]}, {"sym": "fever"}, {"sym": "abdpain"}]}},
]

# Band colors for the flyout (the page's own band classes: tb-er red, tb-sameday orange, tb-urgent amber, tb-routine green)
TIER_KEYS = {4: "er", 3: "sameday", 2: "urgent", 1: "routine"}

# "Most relevant guide" in the expanded result: the page's four Related Guides, picked by what is ticked.
# Navigation only (no clinical wording). First match wins; the last entry is the default.
RELATED_WHEN = {
    "peritoneal-dialysis-ckd.html": {"ctx": ["pd"]},
    "hemodialysis-complications.html": {"any": [{"ctx": ["hd"]}, {"sym": "access"}, {"sym": "missed"}]},
    "lab-interpreter-guide.html": {"sym": "abnormal-test"},
    "understanding-ckd.html": None,
}


# ── HTML helpers ──────────────────────────────────────────────────────────────────────────────────
def inner(el):
    return "".join(str(c) for c in el.contents).strip()


def norm(html):
    return re.sub(r"\s+", " ", html).strip()


def langs(el, exclude=None):
    """{en,tl,ceb,kap} from the .lang-xx spans that belong to el itself (not to a nested `exclude` element
    or a nested .lang-xx). Inner HTML is kept (<strong>, <em>)."""
    out = {}
    for lg in LANGS:
        parts = []
        for s in el.find_all(class_=f"lang-{lg}"):
            skip = False
            for p in s.parents:
                if p is el:
                    break
                cls = p.get("class") or []
                if any(c.startswith("lang-") for c in cls) or (exclude and exclude in cls):
                    skip = True
                    break
            if not skip:
                parts.append(norm(inner(s)))
        out[lg] = " ".join(parts) if parts else None
    if not out["en"]:
        raise SystemExit(f"no English text in: {str(el)[:160]}")
    return out


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def node_eval(script):
    """Run the page's triage script in Node and return BAND_INFO / ACTIONS as JSON."""
    js = script + "\nprocess.stdout.write(JSON.stringify({BAND_INFO, ACTIONS}));"
    res = subprocess.run(["node", "-e", js], capture_output=True, text=True)
    if res.returncode:
        raise SystemExit("node failed: " + res.stderr[:500])
    return json.loads(res.stdout)


def engine_script(html):
    a = html.index("const TIER = {")
    b = html.index("// Wire up event handlers", a)
    return html[a:b].rsplit("// ───", 1)[0]


def source_sha1(html):
    """Hash of what the flyout data depends on: the #checker .. #limits sections and the triage script."""
    a = html.index('<section class="section" id="checker">')
    b = html.index("</main>", a)
    rel = html.index("<!-- RELATED-GUIDES-START -->")
    rel_end = html.index("<!-- RELATED-GUIDES-END -->")
    blob = html[a:b] + html[rel:rel_end] + engine_script(html)
    return hashlib.sha1(blob.encode("utf-8")).hexdigest()


def build():
    html = PAGE.read_text(encoding="utf-8")
    soup = BeautifulSoup(html, "html.parser")
    checker = soup.select_one("#checker")
    page_js = node_eval(engine_script(html))
    bands, actions = page_js["BAND_INFO"], page_js["ACTIONS"]

    titles = checker.select(".ctx-title")
    def strip_num(d):
        return {k: (re.sub(r"^\d+\.\s*", "", v) if v else v) for k, v in d.items()}

    ui = {
        "context_title": strip_num(langs(titles[0])),
        "symptoms_title": strip_num(langs(titles[1])),
        "privacy": langs(checker.find("p", recursive=False)),
        "yes": langs(checker.select_one(".sym-toggle label")),
        "clear_all": langs(checker.select_one(".clear-btn")),
        "none_head": langs(checker.select_one("#outHeadline")),
        "none_msg": langs(checker.select_one("#outMessage")),
        # headings the page writes from its script (renderOutput)
        "what_to_do": {"en": "What to do now", "tl": "Ano ang gagawin ngayon", "ceb": "Unsa ang himuon karon", "kap": "Nanu ing gawan mu ngeni"},
        "what_triggered": {"en": "What triggered this", "tl": "Bakit ganito", "ceb": "Ngano kini", "kap": "Nanu ing dahilan"},
        "related_title": langs(soup.select_one(".related-guides h2")),
    }
    # The two script-written headings are taken from the page script, checked here so they cannot drift
    for k, needle in (("what_to_do", "What to do now"), ("what_triggered", "What triggered this")):
        for lg, txt in ui[k].items():
            if f'<span class="lang-{lg}"' not in html or txt not in html:
                raise SystemExit(f"page no longer has '{txt}' ({k}/{lg}): update build_data.py")

    contexts = []
    for lab in checker.select(".ctx-check"):
        inp = lab.find("input")
        contexts.append({
            "id": inp["data-ctx"], "input": inp["id"],
            "label": langs(lab.find("strong")),
            "sub": langs(lab.select_one(".ctx-sub")),
        })

    groups, symptoms = [], {}
    for g in checker.select(".sym-group"):
        h3 = g.find("h3")
        label = langs(h3)
        gid = slug(label["en"])
        keys = []
        for c in g.select(".sym-card"):
            key = c["data-sym"]
            keys.append(key)
            name = c.select_one(".sym-name")
            tag = name.select_one(".sym-tag-tl")
            det = c.select_one(".sym-detail")
            desc = det.select_one(".sym-desc") if det else None
            mods, pending_label = [], None
            if det:
                for ch in det.find_all(recursive=False):
                    if not isinstance(ch, Tag):
                        continue
                    cls = ch.get("class") or []
                    if "sym-mod-label" in cls:
                        pending_label = langs(ch)
                    elif "sym-mod-row" in cls:
                        opts = []
                        types = set()
                        for inp in ch.find_all("input"):
                            types.add(inp["type"])
                            lab = ch.find("label", attrs={"for": inp["id"]})
                            opts.append({"id": inp["id"], "value": inp["value"], "label": langs(lab)})
                        if len(types) != 1:
                            raise SystemExit(f"mixed input types in {ch['data-mod-name']}")
                        mods.append({"name": ch["data-mod-name"], "type": types.pop(),
                                     "label": pending_label, "options": opts})
                        pending_label = None
            if key not in RULES:
                raise SystemExit(f"symptom '{key}' has no rule in build_data.py")
            symptoms[key] = {
                "label": langs(name, exclude="sym-tag-tl"),
                "sub": langs(tag) if tag else None,
                "desc": langs(desc) if desc else None,
                "showIf": c["data-show-if"].split(",") if c.get("data-show-if") else None,
                "mods": mods,
            }
        groups.append({"id": gid, "icon": h3.select_one(".sg-icon").get_text(strip=True), "label": label, "symptoms": keys})

    extra = set(RULES) - set(symptoms)
    if extra:
        raise SystemExit(f"rules for symptoms the page no longer has: {sorted(extra)}")
    # every modifier value a rule names must exist on the page
    values = {m["name"]: {o["value"] for o in m["options"]} for s in symptoms.values() for m in s["mods"]}
    ctx_ids = {c["id"] for c in contexts}

    def check(cond, where):
        if cond is None:
            return
        if "mod" in cond:
            missing = set(cond["in"]) - values.get(cond["mod"], set())
            if cond["mod"] not in values or missing:
                raise SystemExit(f"{where}: unknown modifier {cond['mod']} / values {missing}")
        elif "ctx" in cond:
            if set(cond["ctx"]) - ctx_ids:
                raise SystemExit(f"{where}: unknown context {cond['ctx']}")
        elif "sym" in cond:
            if cond["sym"] not in symptoms:
                raise SystemExit(f"{where}: unknown symptom {cond['sym']}")
        for sub in cond.get("any", []) + cond.get("all", []):
            check(sub, where)

    for key, lst in RULES.items():
        for rule in lst:
            check(rule.get("if"), key)
        if "if" in lst[-1]:
            raise SystemExit(f"{key}: the last rule must have no condition (the page always returns a band)")
    for cb in COMBOS:
        check(cb["if"], cb["key"])

    tiers = {}
    for t, k in TIER_KEYS.items():
        b = bands[str(t)]
        tiers[str(t)] = {
            "key": k, "emoji": b["emoji"],
            "head": {lg: b[f"{lg}_head"] for lg in LANGS},
            "sub": {lg: b[f"{lg}_sub"] for lg in LANGS},
            "actions": {lg: actions[str(t)][lg] for lg in LANGS},
        }

    wtb = soup.select_one("#what-to-bring")
    teal = wtb.select_one(".callout-teal")
    blue = wtb.select_one(".callout-blue")
    bring = {
        "title": langs(wtb.find("h2")),
        "intro": langs(wtb.find("p", recursive=False)),
        "checklist_title": langs(teal.find("strong")),
        "items": [langs(li) for li in teal.select("li")],
        "drive_title": langs(blue.find("strong")),
    }
    blue_strong = blue.find("strong")
    blue_strong.extract()
    bring["drive_text"] = langs(blue)

    lim = soup.select_one("#limits")
    legal_p = lim.select_one(".legal p")
    items, cur = [], None
    # The limits paragraph is a run of <strong>lead</strong> + text spans; split at each <strong>
    for node in list(legal_p.children):
        if isinstance(node, Tag) and node.name == "strong":
            cur = {"lead": langs(node), "parts": []}
            items.append(cur)
        elif isinstance(node, Tag) and cur is not None and any(c.startswith("lang-") for c in (node.get("class") or [])):
            cur["parts"].append(node)
    limits = {"title": langs(lim.find("h2")), "items": []}
    for it in items:
        text = {}
        for lg in LANGS:
            bits = [norm(inner(p)) for p in it["parts"] if f"lang-{lg}" in p.get("class", [])]
            text[lg] = " ".join(bits) if bits else None
        limits["items"].append({"lead": it["lead"], "text": text})

    related = []
    for a in soup.select(".related-guides .related-card"):
        href = a["href"]
        if href not in RELATED_WHEN:
            raise SystemExit(f"related guide {href} has no RELATED_WHEN entry")
        related.append({"href": href, "title": a.find("h3").get_text(strip=True),
                        "blurb": a.find("p").get_text(strip=True), "when": RELATED_WHEN[href]})
    related.sort(key=lambda x: list(RELATED_WHEN).index(x["href"]))
    for rel in related:
        check(rel["when"], rel["href"])

    return {
        "version": 1,
        "source": "guides/symptom-checker.html",
        "source_sha1": source_sha1(html),
        "langs": list(LANGS),
        "ui": ui,
        "contexts": contexts,
        "groups": groups,
        "symptoms": symptoms,
        "rules": RULES,
        "combos": COMBOS,
        "tiers": tiers,
        "bring": bring,
        "limits": limits,
        "related": related,
    }


def main():
    data = build()
    text = json.dumps(data, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("data/symptom-checker.json is stale: run python3 tools/symptom_checker/build_data.py")
            sys.exit(1)
        print("data/symptom-checker.json is current")
        return
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    n_opts = sum(len(m["options"]) for s in data["symptoms"].values() for m in s["mods"])
    print(f"wrote {OUT.relative_to(ROOT)}: {len(data['contexts'])} contexts, {len(data['groups'])} groups, "
          f"{len(data['symptoms'])} symptoms, {n_opts} modifier options, {len(text)//1024} KB")


if __name__ == "__main__":
    main()
