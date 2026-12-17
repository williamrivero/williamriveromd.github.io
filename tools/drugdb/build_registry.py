#!/usr/bin/env python3
"""Normalize the PH FDA crawl into data/drugs/registry.json and data/drugs/generics.json.

Input (from the crawler, run on a Philippine connection):
  --crawl-dir DIR  containing ph-fda-drugs.json, ph-fda-pipil.json, ph-fda-vat-exempt.json
Output:
  data/drugs/registry/<a-z|0>.json  sharded list of products (Cloudflare 25 MB file cap), each with generic_slug + ingredients[] + pi_links[] + vat_exempt
  data/drugs/generics.json   {slug: {name, ingredients[], products, categories[], rx, otc, hr, dispensing[]}}
  data/drugs/_dispensing_flags.json  products whose classification text is contradictory or unrecognized
Each product also gets "dispensing": "Rx" | "OTC" | "HR" normalized from the free-text classification.
Missed-in-crawl carry-forward (Dec 2 2026): a registration the previous build had (--previous-registry, default the
current shards) that this crawl lacks is KEPT with "missed_in_crawl": "<date of the first crawl that missed it>" while
its expiry date is today or later, and dropped once it expires or is listed in data/drugs/registry_removed.json
(portal-confirmed cancelled / not found). data/drugs/_missed_in_crawl.json lists the kept ones for the portal check.
data/drugs/registry_renumbered.json links an old number to its replacement (renumbered_to / renumbered_from).
Stop rule: if more than 2% (--max-missing-pct) of the previous registrations are missing from the crawl, the build stops
before writing anything (a broken or partial crawl); --allow-large-drop overrides it.
Slug rule (shared contract): lowercase base ingredient names (parenthetical salts / "as ..." removed,
trailing salt words removed unless the salt IS the drug, e.g. potassium chloride), combinations sorted
alphabetically and joined with "-".
"""
import argparse, datetime, json, os, re, unicodedata
from collections import Counter, defaultdict
from urllib.parse import urlencode
from formulations import product_formulation

SALT_WORDS = set("""hydrochloride hcl dihydrochloride sodium potassium calcium magnesium besilate besylate mesilate mesylate
maleate fumarate succinate tartrate bitartrate citrate acetate sulfate sulphate phosphate bromide hydrobromide chloride
nitrate lactate gluconate malate tosilate tosylate camsylate dipropionate propionate valerate butyrate furoate
monohydrate dihydrate trihydrate hemihydrate sesquihydrate anhydrous hyclate pamoate embonate trometamol tromethamine
meglumine disodium dipotassium hemifumarate erbumine arginine lysine olamine axetil pivoxil medoxomil cilexetil
proxetil etabonate decanoate enanthate cypionate palmitate stearate xinafoate bisulfate hydrogen hemisulfate
mononitrate dinitrate carbonate oxalate saccharinate""".split())
# words that are themselves the active moiety when they come first
LEADING_ACTIVE = set("""sodium potassium calcium magnesium ferrous ferric zinc lithium aluminum aluminium iron copper
selenium chromium manganese ammonium silver bismuth barium cobalt""".split())
SPLIT = re.compile(r"\s*(?:\+|/(?!\s*\d)| and |, (?=[A-Z])|;)\s*", re.I)

def ascii_fold(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()

def base_ingredient(part):
    p = ascii_fold(part)
    p = re.sub(r"\([^)]*\)", " ", p)            # (as besilate), (equivalent to ...)
    p = re.sub(r"\[[^\]]*\]", " ", p)
    p = re.sub(r"\bequivalent to\b.*$", " ", p, flags=re.I)
    p = re.sub(r"\b\d[\d.,]*\s*(mg|mcg|g|iu|ml|%|units?)\b.*$", " ", p, flags=re.I)
    p = re.sub(r"^\s*[\d.,]+\s*%?\s*", " ", p)          # leading "10% Dextrose", "4.25 ..."
    words = [w for w in re.split(r"[^A-Za-z0-9\-']+", p.lower()) if w]
    if not words: return ""
    if words[0] not in LEADING_ACTIVE:
        while len(words) > 1 and words[-1] in SALT_WORDS:
            # These nitrate esters identify distinct active ingredients, not
            # interchangeable salts of a common isosorbide ingredient.
            if words[0] == "isosorbide" and words[-1] in {"mononitrate", "dinitrate"}:
                break
            words.pop()
    return " ".join(words).strip("-' ")

SYNONYMS = {"potassium clavulanate": "clavulanic acid", "clavulanate potassium": "clavulanic acid",
            "clavulanate": "clavulanic acid", "paracetamol": "paracetamol", "acetaminophen": "paracetamol",
            "salbutamol": "salbutamol", "albuterol": "salbutamol", "vitamin b1": "thiamine",
            "vitamin c": "ascorbic acid", "co-trimoxazole": "sulfamethoxazole + trimethoprim",
            "trimetazidime": "trimetazidine"}
COMBO_ALIASES = {"co-amoxiclav": ["amoxicillin", "clavulanic acid"], "co-trimoxazole": ["sulfamethoxazole", "trimethoprim"],
                 "cotrimoxazole": ["sulfamethoxazole", "trimethoprim"], "ampicillin sulbactam": ["ampicillin", "sulbactam"]}
def is_veterinary(rec):
    rn = (rec.get("registration_number") or "").upper()
    txt = " ".join(str(rec.get(k) or "") for k in ("generic_name", "pharmacologic_category", "classification")).lower()
    return rn.startswith("VR") or "veterinary" in txt or "(vet)" in txt or " vet " in f" {txt} "

def normalize_dispensing(classification):
    """Map the PH FDA classification text (many spellings and typos) to "Rx" | "OTC" | "HR".
    Returns (code or None, flag or None). A text naming both prescription and OTC (the one
    'Prescription Drug (OTC)' record) is resolved to the stricter "Rx" and flagged for review."""
    t = re.sub(r"\s+", " ", (classification or "")).strip().lower()
    if not t:
        return None, "missing classification"
    hr = "household" in t or "hone remedy" in t or "home remedy" in t or re.search(r"\(hr\)", t) is not None
    otc = "over-the" in t or "over the" in t or re.search(r"\botc\b", t) is not None
    rx = "prescri" in t or re.search(r"\brx\b", t) is not None
    if hr and not (otc or rx):
        return "HR", None
    if rx and otc:
        return "Rx", f"conflicting classification text {classification!r}: resolved to Rx (stricter); verify with FDA PH"
    if rx:
        return "Rx", None
    if otc:
        return "OTC", None
    return None, f"unrecognized classification {classification!r}"


# Iron products are often registered as "Iron (as Iron Sucrose)" or "Iron [as Ferric hydroxide sucrose
# complex]". Stripping the parenthetical would file them under a bare "Iron" page, so when the base is a
# bare iron word and the parenthetical names a specific iron compound, that compound becomes the
# ingredient. Canonical names match the slugs already in use (iron-sucrose, ferrous-sulfate,
# iron-hydroxide-polymaltose-complex). Sucroferric oxyhydroxide is a phosphate binder, never iron sucrose.
IRON_COMPOUNDS = [  # (pattern on the folded, lowercased parenthetical text, canonical ingredient)
    (r"sucroferric|oxyhydroxide", None),
    (r"sucrose", "iron sucrose"),
    (r"carboxymaltose", "ferric carboxymaltose"),
    (r"derisomaltose|isomaltoside", "ferric derisomaltose"),
    (r"polymaltose", "iron hydroxide polymaltose complex"),
    (r"dextran", "iron dextran"),
    (r"ferumoxytol", "ferumoxytol"),
    (r"sodium ferric gluconate|ferric sodium gluconate", "sodium ferric gluconate"),
    (r"gluconate", "ferrous gluconate"),
    (r"fumarate", "ferrous fumarate"),
    (r"sulfate|sulphate", "ferrous sulfate"),
    (r"pyrophosphate", "ferric pyrophosphate"),
    (r"carbonyl", "carbonyl iron"),
    (r"bisglycinate|glycinate", "ferrous bisglycinate"),
    (r"ferrous ascorbate", "ferrous ascorbate"),
    (r"ferric citrate", "ferric citrate"),
]
IRON_PAREN = re.compile(r"\b(iron|ferric|ferrous)\s*(\((?:[^()]|\([^()]*\))*\)|\[[^\]]*\])", re.I)

def iron_compound(text):
    t = ascii_fold(text or "").lower()
    for pat, name in IRON_COMPOUNDS:
        if re.search(pat, t):
            return name
    return None

def resolve_iron_parentheticals(g):
    """'Iron (as Iron Sucrose) + Folic Acid' -> 'iron sucrose + Folic Acid'. Leaves other text alone."""
    def sub(m):
        name = iron_compound(m.group(2)[1:-1])
        return name if name else m.group(0)
    return IRON_PAREN.sub(sub, g)

def ingredients_of(generic_name):
    g = ascii_fold(generic_name or "")
    g = resolve_iron_parentheticals(g)
    m = re.search(r"\(([^()]*\+[^()]*)\)", g)       # "Co-amoxiclav (Amoxicillin + Clavulanic Acid)"
    if m: g = m.group(1)
    g = re.sub(r"\((?:as|equiv|equivalent|e\.q\.|eq\.)[^)]*\)", " ", g, flags=re.I)
    parts = [SYNONYMS.get(b, b) for b in (base_ingredient(x) for x in SPLIT.split(g) if x and x.strip())]
    exp = []
    for p in parts:
        exp.extend(COMBO_ALIASES.get(p, [p]))
    parts = exp
    out = []
    for p in parts:
        if p and p not in out: out.append(p)
    return sorted(out)

def slug_of(ings):
    s = "-".join(re.sub(r"[^a-z0-9]+", "-", i).strip("-") for i in ings)
    return re.sub(r"-{2,}", "-", s)[:120] or "unknown"

def parse_expiry(text):
    t = re.sub(r"\s+", " ", text or "").strip()
    for fmt in ("%d %B %Y", "%d %b %Y", "%B %d, %Y", "%Y-%m-%d"):
        try:
            return datetime.datetime.strptime(t, fmt).date()
        except ValueError:
            pass
    return None


def load_shards(shard_dir):
    out = {}
    if os.path.isdir(shard_dir):
        for f in sorted(os.listdir(shard_dir)):
            if f.endswith(".json"):
                for p in json.load(open(os.path.join(shard_dir, f))):
                    rn = (p.get("registration_number") or "").strip()
                    if rn:
                        out[rn] = p
    return out


def load_field_swaps(out_dir):
    """data/drugs/registry_field_swaps.json: portal records with generic_name and brand_name swapped."""
    path = os.path.join(out_dir, "registry_field_swaps.json")
    return (json.load(open(path)) or {}).get("items", {}) if os.path.exists(path) else {}


def unswap_fields(rn, r, swaps):
    """Return r with generic_name/brand_name swapped back when the portal still shows the recorded swapped values."""
    e = swaps.get(rn)
    norm = lambda v: re.sub(r"\s+", " ", v or "").strip()
    if not e or norm(r.get("generic_name")) != norm(e.get("portal_generic_name")) \
            or norm(r.get("brand_name")) != norm(e.get("portal_brand_name")):
        return r
    return dict(r, generic_name=r.get("brand_name"), brand_name=r.get("generic_name"), fields_swapped_back=True)


def suspected_swaps(products, generics, swaps):
    """Products whose brand field names a known multi-product generic while their own generic is (nearly) unique."""
    out = []
    for p in products:
        rn, b = p["registration_number"], (p.get("brand_name") or "").strip()
        if not b or rn in swaps or p.get("fields_swapped_back"):
            continue
        bs = slug_of(ingredients_of(b)) if ingredients_of(b) else ""
        gs = p.get("generic_slug")
        if bs and bs != gs and generics.get(bs, {}).get("products", 0) >= 2 and generics.get(gs, {}).get("products", 0) <= 3:
            out.append({"registration_number": rn, "generic_name": p.get("generic_name"), "brand_name": b,
                        "generic_slug": gs, "brand_as_slug": bs})
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--crawl-dir", required=True)
    ap.add_argument("--out-dir", default=os.path.join(os.path.dirname(__file__), "..", "..", "data", "drugs"))
    ap.add_argument("--previous-registry", help="registry shard folder of the last build (default: <out-dir>/registry); "
                    "registrations it has that the crawl lacks are kept, flagged missed_in_crawl, until they expire")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today in Manila); expiry dates before it are lapsed")
    ap.add_argument("--max-missing-pct", type=float, default=2.0,
                    help="stop when more than this share of the previous registrations is missing from the crawl")
    ap.add_argument("--allow-large-drop", action="store_true", help="override the missing-share stop rule")
    a = ap.parse_args()
    os.makedirs(a.out_dir, exist_ok=True)
    today = (datetime.date.fromisoformat(a.today) if a.today else
             (datetime.datetime.utcnow() + datetime.timedelta(hours=8)).date())
    drugs = json.load(open(os.path.join(a.crawl_dir, "ph-fda-drugs.json")))
    provenance_path = os.path.join(a.crawl_dir, 'ph-fda-provenance.json')
    provenance = json.load(open(provenance_path)) if os.path.exists(provenance_path) else {}
    if provenance and (provenance.get('mode') != 'enumeration' or
                       any(q.get('status') == 'failed' for q in provenance.get('queries', []))):
        raise ValueError('Refusing a bounded or failed crawl as the master registry')
    pipil = json.load(open(os.path.join(a.crawl_dir, "ph-fda-pipil.json"))) if os.path.exists(os.path.join(a.crawl_dir, "ph-fda-pipil.json")) else []
    vat = json.load(open(os.path.join(a.crawl_dir, "ph-fda-vat-exempt.json"))) if os.path.exists(os.path.join(a.crawl_dir, "ph-fda-vat-exempt.json")) else []
    pi_by_rn = defaultdict(list)
    for r in pipil:
        rn = (r.get("registration_number") or "").strip()
        if rn and r.get("file_link"):
            e = {"version": r.get("version"), "file_link": r.get("file_link")}
            if e not in pi_by_rn[rn]: pi_by_rn[rn].append(e)
    vat_slugs = {slug_of(ingredients_of(v.get("generic_name"))) for v in vat}
    products = []
    flags = []
    vet = 0
    swaps = load_field_swaps(a.out_dir)
    for rn, r in sorted(drugs.items()):
        if is_veterinary(dict(r, registration_number=rn)):
            vet += 1; continue
        r = unswap_fields(rn, r, swaps)
        ings = ingredients_of(r.get("generic_name"))
        if not ings: continue
        slug = slug_of(ings)
        p = {k: (v.strip() if isinstance(v, str) else v) for k, v in r.items()}
        p["registration_number"] = rn
        p["generic_slug"] = slug
        p["ingredients"] = ings
        p['source_url'] = 'https://verification.fda.gov.ph/drug_productsview.php?' + urlencode({'registration_number': rn})
        observation = provenance.get('products', {}).get(rn, {})
        if observation.get('retrieved_at'):
            p['retrieved_at'] = observation['retrieved_at']
        # Retrieval is source observation, never clinical or registration verification.
        p['formulation'] = product_formulation(p)
        p["pi_links"] = pi_by_rn.get(rn, [])
        p["vat_exempt"] = slug in vat_slugs
        disp, flag = normalize_dispensing(r.get("classification"))
        p["dispensing"] = disp
        if flag:
            p["dispensing_flag"] = flag
            flags.append({"registration_number": rn, "brand_name": p.get("brand_name"), "generic_name": p.get("generic_name"),
                          "classification": r.get("classification"), "dispensing": disp, "flag": flag})
        products.append(p)
    if not products:
        raise ValueError('Refusing to replace the registry with zero human drug products')

    # Missed-in-crawl carry-forward (Dec 2 2026, Dr. Rivero): a registration the last build had, that this crawl
    # lacks, and whose expiry date is still in the future is kept, flagged with the date of the first crawl that
    # missed it, instead of deleted. It drops out once it expires, or when the FDA portal confirms removal
    # (data/drugs/registry_removed.json). A later crawl that lists it again replaces it with the fresh record.
    shard_dir = os.path.join(a.out_dir, "registry")
    prev = load_shards(a.previous_registry or shard_dir)
    removed = (json.load(open(os.path.join(a.out_dir, "registry_removed.json"))) or {}).get("items", {}) \
        if os.path.exists(os.path.join(a.out_dir, "registry_removed.json")) else {}
    have = {p["registration_number"] for p in products}
    missing = [rn for rn in sorted(prev) if rn not in have and not is_veterinary(prev[rn])]
    if prev and len(missing) > len(prev) * a.max_missing_pct / 100 and not a.allow_large_drop:
        raise SystemExit(f"STOP: {len(missing)} of {len(prev)} previous registrations ({100*len(missing)/len(prev):.1f}%) "
                         f"are missing from this crawl, over the {a.max_missing_pct}% stop rule. Check the crawl; "
                         f"rerun with --allow-large-drop only if the drop is real.")
    carried, lapsed, confirmed = [], [], []
    for rn in missing:
        q = unswap_fields(rn, dict(prev[rn]), swaps)
        if rn in removed:
            confirmed.append(q); continue
        exp = parse_expiry(q.get("expiry_date"))
        if exp is not None and exp < today:
            lapsed.append(q); continue
        ings = ingredients_of(q.get("generic_name"))
        if ings:
            q["ingredients"] = ings
            q["generic_slug"] = slug_of(ings)
        q["vat_exempt"] = q.get("generic_slug") in vat_slugs
        q["missed_in_crawl"] = q.get("missed_in_crawl") or today.isoformat()
        carried.append(q)
    products.extend(carried)

    # Renumbered registrations (data/drugs/registry_renumbered.json, from portal checks): the old number points to
    # its replacement, which lists the old number back; the drug pages show only the current number.
    ren_path = os.path.join(a.out_dir, "registry_renumbered.json")
    ren = (json.load(open(ren_path)) or {}).get("items", {}) if os.path.exists(ren_path) else {}
    by_rn = {p["registration_number"]: p for p in products}
    for old_rn, rec in sorted(ren.items()):
        new_rn = rec.get("to") if isinstance(rec, dict) else rec
        if old_rn in by_rn and new_rn in by_rn:
            by_rn[old_rn]["renumbered_to"] = new_rn
            froms = by_rn[new_rn].setdefault("renumbered_from", [])
            if old_rn not in froms: froms.append(old_rn)

    gen = defaultdict(lambda: {"name": Counter(), "ingredients": None, "products": 0,
                               "categories": Counter(), "rx": 0, "otc": 0, "hr": 0, "dispensing": set()})
    for p in products:
        if p.get("renumbered_to"):
            continue                     # the replacement registration is counted instead
        g = gen[p["generic_slug"]]
        g["name"][re.sub(r"\s+", " ", p.get("generic_name") or "").strip()] += 1
        g["ingredients"] = p["ingredients"]
        g["products"] += 1
        if p.get("pharmacologic_category"): g["categories"][p["pharmacologic_category"].strip()] += 1
        disp = p.get("dispensing")
        # rx / otc counts keep their historical meaning (household remedies counted with OTC); hr is separate
        if disp == "Rx": g["rx"] += 1
        elif disp in ("OTC", "HR"): g["otc"] += 1
        if disp == "HR": g["hr"] += 1
        if disp: g["dispensing"].add(disp)
    generics = {}
    for slug, g in sorted(gen.items()):
        # display name: title-cased base ingredients joined with " + "
        disp = " + ".join(i[:1].upper() + i[1:] for i in g["ingredients"])
        generics[slug] = {"name": disp, "ingredients": g["ingredients"], "products": g["products"],
                          "registered_names": [n for n, _ in g["name"].most_common(5)],
                          "categories": [c for c, _ in g["categories"].most_common(3)],
                          "rx": g["rx"], "otc": g["otc"], "hr": g["hr"],
                          "dispensing": [d for d in ("Rx", "OTC", "HR") if d in g["dispensing"]],
                          "vat_exempt": slug in vat_slugs}
    # Cloudflare Pages caps files at 25 MB, so the registry is sharded by the slug's first character.
    os.makedirs(shard_dir, exist_ok=True)
    for f in os.listdir(shard_dir):
        if f.endswith(".json"): os.remove(os.path.join(shard_dir, f))
    shards = defaultdict(list)
    for p in sorted(products, key=lambda p: p["registration_number"]):
        c = p["generic_slug"][0]
        shards[c if c.isalpha() else "0"].append(p)
    for c, lst in shards.items():
        json.dump(lst, open(os.path.join(shard_dir, f"{c}.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    old = os.path.join(a.out_dir, "registry.json")
    if os.path.exists(old): os.remove(old)
    json.dump(generics, open(os.path.join(a.out_dir, "generics.json"), "w"), ensure_ascii=False, indent=1)
    # products whose classification text could not be normalized cleanly, for Dr. Rivero's review
    json.dump(flags, open(os.path.join(a.out_dir, "_dispensing_flags.json"), "w"), ensure_ascii=False, indent=1)
    # registrations kept although this crawl lacked them, for the portal check
    json.dump([{k: q.get(k) for k in ("registration_number", "brand_name", "generic_name", "generic_slug",
                                      "dosage_strength_form", "expiry_date", "missed_in_crawl")} for q in carried],
              open(os.path.join(a.out_dir, "_missed_in_crawl.json"), "w"), ensure_ascii=False, indent=1)
    sus = suspected_swaps(products, generics, swaps)
    json.dump(sus, open(os.path.join(a.out_dir, "_suspected_swaps.json"), "w"), ensure_ascii=False, indent=1)
    print(f"generic/brand fields swapped back: {sum(1 for p in products if p.get('fields_swapped_back'))}; "
          f"suspected new swaps for review (data/drugs/_suspected_swaps.json): {len(sus)}")
    print("dispensing:", dict(Counter(p["dispensing"] for p in products)), " flagged:", len(flags))
    print(f"veterinary skipped {vet}  products {len(products)}  generics {len(generics)}  with PI {sum(1 for p in products if p['pi_links'])}  VAT-exempt generics {sum(1 for g in generics.values() if g['vat_exempt'])}")
    new_now = sum(1 for q in carried if q["missed_in_crawl"] == today.isoformat())
    print(f"missing from this crawl vs previous build: {len(missing)}  -> kept, flagged missed_in_crawl: {len(carried)} "
          f"({new_now} first missed today, {len(carried) - new_now} still missing from earlier crawls); "
          f"dropped as expired: {len(lapsed)}; dropped as portal-confirmed removals: {len(confirmed)}")
    for q in carried[:25]:
        print(f"  kept  {q['registration_number']:<16} {(q.get('brand_name') or '')[:24]:<24} {q.get('generic_slug','')[:30]:<30} "
              f"expires {q.get('expiry_date')}  missed since {q['missed_in_crawl']}")
    if len(carried) > 25:
        print(f"  ... {len(carried) - 25} more in _missed_in_crawl.json")

if __name__ == "__main__":
    main()
