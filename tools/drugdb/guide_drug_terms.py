#!/usr/bin/env python3
"""Shared drug-name matcher for the guides (Dec 2026): which medicines a guide names, and whether each one is
registered with FDA Philippines (the Drug Index / Dosis data).

Used by
  tools/drugdb/guide_drug_inventory.py   inventory of every content guide (report + JSON)
  tools/drugdb/build_drug_availability.py  drugs/availability.json for the chips
  patch_drug_chips.py                     wraps the first mention per section in <span class="rx" ...>

GENERIC names only (Dr. Rivero, Dec 1 2026): brand names, drug classes ("SGLT2 inhibitor", "ESA", "statin") and
nutrients/body substances are never matched. Rules (see RULES below, printed by --rules):
  * a PH generic is matched by its own name, its single ingredient, the ingredient without a trailing salt word
    (amlodipine besilate -> amlodipine), and nonproprietary synonyms from synonyms.py (acetaminophen -> paracetamol);
  * combinations are matched only by an established combination name (co-trimoxazole, co-amoxiclav) from synonyms.py;
  * variant-spelling slugs (data/drugs/aliases.json) resolve to their main page;
  * a word that names a nutrient, body substance or lab value (iron, calcium, potassium, sodium, zinc, vitamin D,
    glucose, albumin, insulin, oxygen ...) is never matched alone; a specific product name is (ferrous sulfate,
    iron sucrose, calcium carbonate, sodium bicarbonate, potassium chloride, insulin glargine, cholecalciferol);
  * names in tools/drugdb/guide_drug_terms.json "skip" (brand-like registry entries, English words) are never matched,
    "force" maps an extra spelling to a slug;
  * NOT registered: a name in "not_registered" (curated INN list) that matches no PH generic, registered name or
    registry generic name. A word that looks like a medicine (INN stem) but is in neither list is reported as
    "unclear" by the inventory and never marked on a page.
"""
from __future__ import annotations

import glob
import json
import re
import sys
import unicodedata
from collections import defaultdict
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DATA = REPO / "data" / "drugs"
CONF = HERE / "guide_drug_terms.json"
sys.path.insert(0, str(HERE))
import synonyms  # noqa: E402

RULES = __doc__

# Trailing salt words dropped from an ingredient to get the bare molecule name.
SALTS = {"hydrochloride", "hcl", "sodium", "potassium", "calcium", "magnesium", "besilate", "besylate", "maleate", "mesylate",
         "mesilate", "tartrate", "succinate", "fumarate", "citrate", "sulfate", "sulphate", "phosphate", "acetate", "bromide",
         "chloride", "carbonate", "dihydrate", "monohydrate", "trihydrate", "hemihydrate", "hyclate", "propionate", "valerate",
         "dipropionate", "furoate", "xinafoate", "trometamol", "tromethamine", "medoxomil", "cilexetil", "disoproxil",
         "alafenamide", "bitartrate", "hydrobromide", "lactate", "gluconate", "pamoate", "embonate", "nitrate", "anhydrous",
         "base", "free", "micronized", "usp", "bp", "dipivoxil", "etexilate", "disodium", "dipotassium"}

# Never matched on their own: nutrients, body substances, lab values, classes and words with a common other meaning.
NOT_ALONE = {
    "calcium", "potassium", "sodium", "magnesium", "phosphorus", "phosphate", "glucose", "dextrose", "albumin", "water",
    "oxygen", "iron", "zinc", "bicarbonate", "chloride", "urea", "creatinine", "protein", "insulin", "vitamin", "vitamins",
    "minerals", "amino acids", "multivitamins", "electrolytes", "lactate", "citrate", "acetate", "glycine", "sugar", "salt",
    "fat", "fiber", "copper", "selenium", "iodine", "folate", "carbon", "charcoal", "alcohol", "ethanol", "nitrogen",
    "hydrogen", "air", "saline", "heme", "cholesterol", "uric acid", "collagen", "caffeine", "nicotine", "lecithin",
    "glutathione", "tea", "each", "none", "sulfur", "biotin", "retinol", "thiamine", "riboflavin", "niacin", "pyridoxine",
    "ascorbic", "ascorbic acid", "vitamin c", "vitamin d", "vitamin e", "vitamin a", "vitamin k", "vitamin b", "vitamin b12",
    "vitamin b6", "vitamin b1", "lithium", "barium", "manganese", "chromium", "silver", "gold", "menthol", "camphor",
    "eugenol", "glycerin", "glycerol", "lactose", "sucrose", "fructose", "starch", "cellulose", "honey", "ginger",
    "garlic", "turmeric", "curcumin", "probiotic", "probiotics", "omega 3", "fish oil", "insulin human", "human insulin",
    "regular insulin", "carbohydrate", "amino acid", "plasma", "blood", "platelets", "red blood cells", "magnesium oxide",
    "immunoglobulin", "hemoglobin", "heparin sodium", "bile", "potassium citrate", "sodium chloride", "calcium chloride",
    "calcium gluconate", "sodium citrate", "ammonium chloride", "lactated ringers", "ringer", "ringers", "dialysate",
}

TOKEN = re.compile(r"[A-Za-z0-9]+")
PREFIXES = {"anti", "non", "pre", "post", "de", "un", "pseudo", "hypo", "hyper", "pro", "semi", "self", "over", "under"}
JOIN_WORDS = {"as", "with", "in", "and", "of", "for", "plus", "or"}
GAP_OK = re.compile(r"^(?:[\s\u00a0\-\u2010\u2011]{1,3}|\s?[/+]\s?)$")  # one name: spaces/hyphen; "/" or "+" joins a combination
MAX_N = 6

# Word stems that mark an international nonproprietary name (for the inventory's "unclear" list only).
INN_STEM = re.compile(
    r"(?:mab|gliflozin|gliptin|glutide|glinide|dustat|tide|pril|prilat|sartan|sentan|olol|alol|statin|azole|conazole|"
    r"cillin|cycline|mycin|micin|floxacin|oxacin|vir|parin|xaban|gatran|tinib|ciclib|limus|semide|thiazide|dipine|"
    r"prazole|tidine|setron|triptan|azepam|azolam|barbital|racetam|trigine|lukast|dronate|platin|rubicin|taxel|"
    r"nidazole|penem|cef[a-z]+|sporin|pamil|tiazem|terol|sonide|metasone|olone|nisone|lutamide|relin|tropin|"
    r"poetin|grastim|kinra|cept|copan|parsentan|vaptan|lukast|azoline|imod|ufen|profen|fenac|oxicam|coxib|caine|"
    r"curium|curonium|sulfan|mustine|trexate|fovir|buvir|asvir|previr|navir|ticagrel|grel|setrag|pidem|zepine|"
    r"peridol|apine|oxetine|alopram|faxine|triptyline|pramine|tadine|lizumab|ximab|zumab|umab|cept|ase|plase|"
    r"zomib|degib|lisib|rafenib|ciclovir|amivir|glitazone|formin|glipizide|lukast|carbazepine|acetam|toin|fibrate|"
    r"mide|tropium|stigmine|osin|azosin|oxacin|zolamide|calcet|cinacet|sevelam|lanthan|ferric|ferrous|kalemer|"
    r"romer|cyclosilicate|dronic|parib|bulin|asone|olimus|semide|tapide|olone)$")


def fold(s: str) -> str:
    return unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode()


def norm(s: str) -> str:
    return " ".join(w.lower() for w in TOKEN.findall(fold(s)))


def strip_salt(s: str) -> str:
    w = norm(s).split()
    while len(w) > 1 and w[-1] in SALTS:
        w.pop()
    return " ".join(w)


def load_conf() -> dict:
    return json.load(open(CONF, encoding="utf-8")) if CONF.exists() else {}


@lru_cache(maxsize=1)
def ph_data():
    """(generics, alias->main, registry rows per slug)."""
    generics = json.load(open(DATA / "generics.json", encoding="utf-8"))
    aliases = json.load(open(DATA / "aliases.json", encoding="utf-8"))
    alias_main = {k: v["main"] for k, v in aliases.items() if v.get("main") in generics}
    reg = defaultdict(list)
    for f in sorted(glob.glob(str(DATA / "registry" / "*.json"))):
        for p in json.load(open(f, encoding="utf-8")):
            if p.get("generic_slug"):
                reg[p["generic_slug"]].append(p)
    return generics, alias_main, reg


def main_slug(slug: str) -> str:
    _, alias_main, _ = ph_data()
    seen = set()
    while slug in alias_main and slug not in seen:
        seen.add(slug)
        slug = alias_main[slug]
    return slug


@lru_cache(maxsize=1)
def term_map() -> dict[str, str]:
    """Normalized generic name -> main PH generic slug."""
    generics, alias_main, _ = ph_data()
    conf = load_conf()
    skip = {norm(x) for x in conf.get("skip", [])}
    cand: dict[str, set] = defaultdict(set)
    singles = {strip_salt(g["ingredients"][0]) for g in generics.values() if len(g.get("ingredients") or []) == 1}
    singles |= {synonyms.norm(n) for grp in synonyms.GROUPS for n, _ in grp}
    for slug, g in generics.items():
        ings = g.get("ingredients") or []
        ms = main_slug(slug)
        if len(ings) == 1:
            names = {norm(g.get("name", "")), norm(ings[0]), strip_salt(ings[0])}
            st = synonyms.search_terms(ings, g.get("name", ""))
            names |= {norm(x) for k in ("own", "miss") for x in st.get(k) or []}
        else:
            st = synonyms.search_terms(ings, g.get("name", ""))
            names = {norm(x) for k in ("own", "miss") for x in st.get(k) or []}
            if len(ings) == 2:      # "sacubitril/valsartan", "piperacillin-tazobactam", "trimethoprim-sulfamethoxazole"
                a, b = (strip_salt(i) for i in ings)
                if a in singles and b in singles and a not in NOT_ALONE and b not in NOT_ALONE:
                    names |= {f"{a} {b}", f"{b} {a}"}
        for n in names:
            if (n and len(n.replace(" ", "")) >= 4 and n not in NOT_ALONE and n not in skip and not re.match(r"^\d", n)
                    and n.split()[-1] not in JOIN_WORDS):
                cand[n].add(ms)
    out = {}
    for n, slugs in cand.items():
        if len(slugs) == 1:
            out[n] = next(iter(slugs))
            continue
        # several pages claim one name: the page whose own name is the term, else single-ingredient, else most products
        def rank(s):
            g = generics[s]
            return (norm(g.get("name", "")) == n, strip_salt(g.get("name", "")) == n, len(g.get("ingredients") or []) == 1,
                    g.get("products", 0))
        out[n] = max(slugs, key=rank)
    for n, s in (conf.get("force") or {}).items():
        if s in generics:
            out[norm(n)] = main_slug(s)
    return out


@lru_cache(maxsize=1)
def ph_name_blob() -> str:
    """Every registered / registry generic name, normalized, for the 'is it really absent?' check."""
    generics, _, reg = ph_data()
    names = set()
    for s, g in generics.items():
        names.add(norm(g.get("name", "")))
        names |= {norm(x) for x in g.get("registered_names") or []}
        names |= {norm(x) for x in g.get("ingredients") or []}
    for rows in reg.values():
        for p in rows:
            names.add(norm(p.get("generic_name") or ""))
    return " | ".join(sorted(names))


@lru_cache(maxsize=1)
def nr_map() -> dict[str, str]:
    """Normalized not-registered name -> display name (curated list minus anything found in the PH data)."""
    conf = load_conf()
    tm = term_map()
    blob = " " + ph_name_blob() + " "
    out = {}
    for name in conf.get("not_registered", []):
        n = norm(name)
        if not n or n in tm:
            continue
        if re.search(r"(?<![a-z0-9])" + re.escape(n) + r"(?![a-z0-9])", blob):
            continue                     # appears inside a registered name: not "not registered"
        out[n] = name
    return out


@lru_cache(maxsize=1)
def nr_same() -> dict[str, str]:
    """Spellings of one not-registered medicine -> the key used on the page (darbepoetin -> darbepoetin alfa)."""
    return {norm(k): norm(v) for k, v in (load_conf().get("not_registered_same") or {}).items()}


def ph_mentions_name(n: str) -> bool:
    return bool(re.search(r"(?<![a-z0-9])" + re.escape(norm(n)) + r"(?![a-z0-9])", " " + ph_name_blob() + " "))


def find(text: str):
    """Yield (start, end, kind, key) for drug names in raw text; kind 'ph' (key = slug) or 'nr' (key = normalized name).
    Longest match first, no overlaps. Case-insensitive; tokens of one name separated only by spaces or a hyphen."""
    tm, nm = term_map(), nr_map()
    toks = [(m.start(), m.end(), fold(m.group()).lower()) for m in TOKEN.finditer(text)]
    i = 0
    while i < len(toks):
        hit = None
        for n in range(min(MAX_N, len(toks) - i), 0, -1):
            ok = True
            for k in range(i, i + n - 1):
                if not GAP_OK.match(text[toks[k][1]:toks[k + 1][0]]):
                    ok = False
                    break
            if not ok:
                continue
            key = " ".join(t[2] for t in toks[i:i + n])
            if key in tm:
                hit = (toks[i][0], toks[i + n - 1][1], "ph", tm[key], n)
                break
            if key in nm:
                hit = (toks[i][0], toks[i + n - 1][1], "nr", nr_same().get(key, key), n)
                break
        if hit:
            # a name glued to a preceding/following letter or digit by a hyphen is part of a longer word (anti-xyz-ab)
            s, e = hit[0], hit[1]
            before = text[s - 1] if s > 0 else " "
            pm = re.search(r"([A-Za-z]+)[-\u2010\u2011]$", text[max(0, s - 12):s])
            if pm and pm.group(1).lower() in PREFIXES:                          # anti-heparin, non-insulin
                i += 1
                continue
            yield hit[:4]
            i += hit[4]
        else:
            i += 1


def stem_candidates(text: str):
    """Single words that look like an INN (for the inventory's 'unclear' list)."""
    for m in TOKEN.finditer(text):
        w = fold(m.group())
        if len(w) >= 6 and w.isalpha() and not w.isupper() and INN_STEM.search(w.lower()):
            yield w.lower()


# ── HTML walker ──────────────────────────────────────────────────────────────
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}


class Walk(HTMLParser):
    """Raw text chunks with absolute offsets and context.

    ctx = {"section": id of the enclosing section.section or None, "lang": nearest data-lang or None,
           "skip": True inside chrome (see skip rules), "rx": slug/name of an enclosing existing marker}
    """

    SKIP_TAGS = {"script", "style", "nav", "header", "footer", "template", "noscript", "svg", "button", "select",
                 "dialog", "textarea", "label", "a", "h1", "h2", "h3", "h4", "h5", "h6", "summary", "code", "pre",
                 "sup", "figcaption", "form", "option", "title", "head", "dt", "input"}
    SKIP_CLASS = re.compile(
        r"\b(?:ref-acc|ref-section|glossary-acc|glossary-section|related-guides|related-cards|dr-card-wrap|dr-card|"
        r"nav-strip|hero-meta|hero-cards|ov-card|rcm-share|rcm-share-slot|site-header|guide-footer|audience-tabs|"
        r"hero-toc|translation-notice|header-lang|float-controls|print-btn|dl-fab|fig-abbrevs|section-tag|atlas-see|"
        r"xpl|kp-vid|calc-wrap|calc-card|calc-input|calc-result|unit-btn|tab-btn|qa-q|toc|hero)\b")

    def __init__(self, text: str):
        super().__init__(convert_charrefs=False)
        self.raw = text
        self.line_start = [0]
        for m in re.finditer("\n", text):
            self.line_start.append(m.end())
        self.stack: list[dict] = []
        self.chunks: list[tuple[int, str, dict]] = []
        self.feed(text)
        self.close()

    def _off(self):
        ln, col = self.getpos()
        return self.line_start[ln - 1] + col

    def _top(self):
        return self.stack[-1] if self.stack else {"section": None, "lang": None, "skip": False, "rx": None, "tag": ""}

    def handle_starttag(self, tag, attrs):
        if tag in VOID:
            return
        a = dict(attrs)
        top = self._top()
        cls = a.get("class") or ""
        section = top["section"]
        if tag == "section" and re.search(r"(?:^|\s)section(?:\s|$)", cls):
            section = a.get("id") or f"@{self._off()}"
        rx = top["rx"]
        if tag == "span" and re.search(r"(?:^|\s)rx(?:\s|$)", cls):
            rx = a.get("data-rx") or ("nr:" + norm(a.get("data-rx-nr") or ""))
        skip = top["skip"] or tag in self.SKIP_TAGS or bool(self.SKIP_CLASS.search(cls)) or "hidden" in a \
            or a.get("aria-hidden") == "true"
        self.stack.append({"tag": tag, "section": section, "lang": a.get("data-lang") or top["lang"], "skip": skip, "rx": rx})

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i]["tag"] == tag:
                del self.stack[i:]
                return

    def handle_data(self, data):
        top = self._top()
        self.chunks.append((self._off(), data, dict(top)))


RX_RE = re.compile(r'<span class="rx" data-rx(?:-nr)?="[^"]*">([^<]*)</span>')


def strip_markers(text: str) -> str:
    return RX_RE.sub(lambda m: m.group(1), text)


def content_guides() -> list[Path]:
    sys.path.insert(0, str(REPO))
    from patch_symptom_widget import eligible  # noqa: E402
    extra = {"kidney-physiology.html", "lab-interpreter-guide.html", "drug-index.html"}
    out = []
    for f in sorted(glob.glob(str(REPO / "guides" / "*.html"))):
        n = Path(f).name
        if not eligible(n) or n in extra or n.startswith(("normal-kidney-physiology", "preview-")):
            continue
        if re.search(r" \d+\.html$", n):
            continue                   # Finder duplicates
        out.append(Path(f))
    return out


if __name__ == "__main__":
    print(RULES)
    print(f"{len(term_map()):,} generic names -> PH slugs; {len(nr_map())} curated not-registered names")
