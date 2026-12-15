"""Conservative formulation identity and reference-label scope.

Accepts FDA crawler rows (dosage_strength_form, or separate dosage_strength /
dosage_form) and normalized registry rows. Original fields are never rewritten.
Identity normalizes spelling/spacing only, not chemical or strength equivalence.
Route/form matching identifies a reference, not Philippine approval or a dose.
"""
import hashlib
import html
import json
import re
from urllib.parse import urlencode, urlparse


def text(value):
    return re.sub(r"\s+", " ", str(value or "")).strip()


ROUTES = {
    "otic": r"\botic\b|\bear\s+drops?\b|\bauricular\b",
    "ophthalmic": r"ophthalm|\beye\b",
    "intravitreal": r"intravitreal",
    "vaginal": r"vaginal|pessar|ovule",
    "rectal": r"rectal|enema",
    "nasal": r"nasal|intranasal",
    "inhalation": r"inhal|nebul|respule|turbuhaler|accuhaler|rotacap",
    "transdermal": r"transdermal|\bpatch\b",
    "intravenous": r"intravenous|\bi\.?v\.?\b",
    "intramuscular": r"intramuscular|\bi\.?m\.?\b",
    "subcutaneous": r"subcutaneous|\bs\.?c\.?\b",
    "intrathecal": r"intrathecal",
    "intraperitoneal": r"intraperitoneal",
    "epidural": r"epidural",
    "intradermal": r"intradermal",
    "intra-articular": r"intra[ -]articular",
    "intra-arterial": r"intra[ -]arterial",
    "perineural": r"perineural",
    "infiltration": r"infiltration",
    "intravesical": r"intravesical",
    "intracavernosal": r"intracavernosal",
    "oral": r"\boral\b",
    "sublingual": r"\bsublingual\b",
    "buccal": r"\bbuccal\b",
    "oropharyngeal": r"\boropharyngeal\b|mouth\s*paint|mouthwash|gargle|oromucosal",
    "dental": r"\bdental\b|\bperiodontal\b",
    "topical": r"\btopical\b|cutaneous|\bskin\b|dusting|shampoo|liniment|scalp",
}
FORM_PATTERNS = [
    ("ear drops", r"\bear\s+drops?\b"),
    ("eye drops", r"\beye\s+drops?\b"),
    ("cream", r"\bcream\b"), ("ointment", r"\bointment\b"),
    ("gel", r"\bgel\b"), ("lotion", r"\blotion\b"),
    ("patch", r"\bpatch(?:es)?\b"),
    ("tablet", r"\b(?:tablet|caplet)s?\b"),
    ("capsule", r"\b(?:capsule|softgel)s?\b"),
    ("suppository", r"\b(?:suppositor(?:y|ies)|pessar(?:y|ies)|ovule)s?\b"),
    ("syrup", r"\b(?:syrup|elixir)\b"),
    ("powder", r"\bpowder\b"), ("granules", r"\bgranules?\b"),
    ("suspension", r"\bsuspension\b"), ("solution", r"\bsolution\b"),
    ("drops", r"\bdrops?\b"), ("spray", r"\bspray\b"),
    ("insert", r"\binserts?\b"),
    ("injection", r"\binjection\b"), ("infusion", r"\binfusion\b"),
]
RELEASE = re.compile(r"\b(extended|sustained|prolonged|modified|delayed|controlled)[ -]+release\b", re.I)


def _form_modifiers(value):
    """Keep each explicit release/coating qualifier; never infer interchangeability."""
    s = text(value).lower()
    modifiers = {m.group(1).lower() + "-release" for m in RELEASE.finditer(s)}
    if re.search(r"\benteric[ -]+coated\b", s):
        modifiers.add("enteric-coated")
    return " ".join(sorted(modifiers))


def _qualify_form(name, value):
    modifiers = _form_modifiers(name + " " + value)
    base = text(re.sub(r"\benteric[ -]+coated\b", "", RELEASE.sub("", name), flags=re.I))
    return (modifiers + " " if modifiers else "") + base


def routes_of(form):
    """All explicit routes; ambiguous plain drops/solution/powder stay unknown."""
    s = text(form).lower()
    routes = {route for route, pattern in ROUTES.items() if re.search(pattern, s)}
    if not routes:
        if re.search(r"inject|infusion", s):
            return ["parenteral (unspecified)"]
        if re.search(r"\b(?:cream|ointment|lotion|gel)\b", s):
            routes.add("topical")
        elif re.search(r"\b(?:tablet|caplet|capsule|softgel|syrup|elixir|lozenge)s?\b", s):
            routes.add("oral")
    return sorted(routes) or ["unknown"]


def form_of(value):
    s = text(value).lower()
    # 'Ear drops' describes presentation, not whether it is a solution or a
    # suspension. Preserve an explicit physical form when both are named.
    if re.search(r"\b(?:eye|ear)\s+drops?\b", s):
        for physical in ("suspension", "solution"):
            if re.search(r"\b" + physical + r"\b", s):
                return _qualify_form(physical, s)
    for name, pattern in FORM_PATTERNS:
        if re.search(pattern, s):
            return _qualify_form(name, s)
    return "unknown"


def _split_strength_form(product):
    strength = text(product.get("dosage_strength"))
    form = text(product.get("dosage_form"))
    combined = text(product.get("dosage_strength_form"))
    if not combined:
        combined = text(" ".join((strength, form)))
    if not form:
        # Find the first form word. Parenthetical strength equivalents before it
        # remain with the strength, so '(10 mg / mL)' cannot leave a stray ')'.
        hits = [m for _, pat in FORM_PATTERNS for m in [re.search(pat, combined, re.I)] if m]
        if hits:
            start = min(m.start() for m in hits)
            route_hits = [m for pattern in ROUTES.values() for m in [re.search(pattern, combined[:start], re.I)] if m]
            if route_hits:
                start = min(m.start() for m in route_hits)
            # Route and release qualifiers belong with the form.
            qualifier = re.search(r"(?:sterile |otic |ophthalmic |oral |topical |vaginal |rectal |nasal |film[ -]coated |enteric[ -]coated |(?:extended|sustained|prolonged|modified|delayed|controlled)[ -]release )+$", combined[:start], re.I)
            if qualifier:
                start = qualifier.start()
            # A formulation written as '(Cream)' keeps its opening bracket with
            # the form instead of appending it to the strength.
            if combined[:start].rstrip().endswith('('):
                start = combined[:start].rfind('(')
            form = combined[start:].strip()
            if not strength:
                strength = combined[:start].strip(" ,;-")
        else:
            form = combined
    if not strength and combined.endswith(form):
        strength = combined[:-len(form)].strip(" ,;-") if form else ""
    return strength, form, combined


def _identity_text(value):
    # Unit spelling/whitespace only; do not equate percentages with mg/mL.
    s = text(value).lower().replace("μ", "u").replace("µ", "u")
    s = re.sub(r"\s*([/%()])\s*", r"\1", s)
    s = re.sub(r"(?<=\d)\s+(?=[a-z%])", "", s)
    return s


def product_formulation(product):
    strength, raw_form, combined = _split_strength_form(product)
    ingredients = sorted({_identity_text(i) for i in product.get("ingredients", []) if text(i)})
    if not ingredients:
        ingredients = [_identity_text(product.get("generic_name") or product.get("generic_slug"))]
    routes = routes_of(raw_form)
    normalized_form = form_of(raw_form)
    # Keep the full form in the key so release and other qualifiers cannot merge.
    identity = {"ingredients": ingredients, "strength": _identity_text(strength),
                "form": _identity_text(raw_form), "routes": routes}
    rn = text(product.get("registration_number"))
    provenance = {"publisher": "FDA Philippines", "registration_number": rn,
                  "url": "https://verification.fda.gov.ph/drug_productsview.php?" + urlencode({"registration_number": rn}) if rn else "https://verification.fda.gov.ph/"}
    # Copy only an actual stored verification timestamp. Generation is not verification.
    source = product.get("source") if isinstance(product.get("source"), dict) else {}
    for field in ("verified_at", "retrieved_at", "fetched_at"):
        value = product.get(field) or source.get(field)
        if value:
            provenance[field] = value
    return {"key": hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()[:20],
            "ingredients": ingredients, "strength": strength, "form": normalized_form,
            "raw_form": raw_form, "raw_strength_form": combined, "routes": routes,
            "provenance": provenance}


US_ROUTES = {"TOPICAL": "topical", "CUTANEOUS": "topical", "ORAL": "oral", "BUCCAL": "buccal",
             "SUBLINGUAL": "sublingual", "OROPHARYNGEAL": "oropharyngeal", "OPHTHALMIC": "ophthalmic",
             "AURICULAR (OTIC)": "otic", "OTIC": "otic", "VAGINAL": "vaginal",
             "RECTAL": "rectal", "NASAL": "nasal", "TRANSDERMAL": "transdermal",
             "RESPIRATORY (INHALATION)": "inhalation", "INHALATION": "inhalation",
             "INTRAVENOUS": "intravenous", "INTRAMUSCULAR": "intramuscular", "SUBCUTANEOUS": "subcutaneous",
             "INTRATHECAL": "intrathecal", "INTRAPERITONEAL": "intraperitoneal", "INTRAVITREAL": "intravitreal",
             "EPIDURAL": "epidural", "INTRADERMAL": "intradermal", "INTRA-ARTICULAR": "intra-articular",
             "INTRA-ARTERIAL": "intra-arterial", "PERINEURAL": "perineural", "INFILTRATION": "infiltration",
             "INTRAVESICAL": "intravesical", "INTRACAVERNOUS": "intracavernosal", "DENTAL": "dental", "PERIODONTAL": "dental"}


def label_scope(label):
    """Scope of a fetcher record, alternate label, or flat openFDA label."""
    if not isinstance(label, dict):
        return {"routes": [], "forms": [], "title": "", "url": ""}
    meta = label.get("label") if isinstance(label.get("label"), dict) else label.get("openfda", {})
    if not meta:
        meta = label
    routes = meta.get("route", label.get("route", [])) or []
    routes = [routes] if isinstance(routes, str) else routes
    routes = sorted({US_ROUTES[r.upper()] for r in routes if r.upper() in US_ROUTES})
    sections = label.get("sections", label)
    values = []
    # Descriptions can mention comparator formulations and excluded routes.
    # Only the explicit dosage-form section supports form inference.
    for field in ("dosage_forms_and_strengths",):
        value = sections.get(field, "")
        values.extend(value if isinstance(value, list) else [value])
    scope_text = " ".join(text(v) for v in values)
    # Explicit label form metadata takes precedence; broad route categories are
    # insufficient to claim a cream/solution match.
    metadata_forms = meta.get("forms", [])
    if isinstance(metadata_forms, str):
        metadata_forms = [metadata_forms]
    forms = {form_of(v) for v in metadata_forms}
    forms.discard("unknown")
    if not forms and scope_text:
        forms = {_qualify_form(name, scope_text) for name, pat in FORM_PATTERNS if re.search(pat, scope_text, re.I)}
    elif forms and _form_modifiers(scope_text):
        # If a broad metadata form omits a release/coating qualifier made
        # explicit in the dosage-form section, it must not cover plain forms.
        # Mixed sections are deliberately conservative: do not guess which
        # release variant an unqualified occurrence refers to.
        forms = {_qualify_form(form_of(form), form + " " + scope_text) for form in forms}
    if not forms:
        # Some older OTC labels omit the dosage-form and description fields.
        # Accept only a direct statement naming THIS label's generic and form,
        # e.g. 'Clotrimazole cream USP is indicated'. Mentions of comparator
        # creams, other routes, or a form elsewhere in prose cannot match.
        generic = meta.get("generic_name", "")
        if isinstance(generic, list):
            generic = generic[0] if generic else ""
        generic = text(generic)
        indication = sections.get("indications_and_usage", "")
        indication = " ".join(map(text, indication)) if isinstance(indication, list) else text(indication)
        if generic:
            statement = re.search(r"\b" + re.escape(generic) + r"\s+([a-z -]{2,45}?)(?:\s+USP)?\s+is indicated\b", indication, re.I)
            if statement:
                form = form_of(statement.group(1))
                if form != "unknown":
                    forms.add(form)
    if "oral_er" in metadata_forms:
        # A modified-release class cannot establish plain-tablet coverage when
        # an older dosage-form section omits its release qualifier.
        forms = {form for form in forms if _form_modifiers(form)}
    title_value = meta.get("brand_name") or label.get("title")
    title = text(title_value[0] if isinstance(title_value, list) and title_value else title_value)
    src = label.get("source", {})
    url = src.get("dailymed_url", "") if isinstance(src, dict) else ""
    return {"routes": routes, "forms": sorted(forms), "title": title, "url": url}


def brand_text(product):
    brand = text(product.get("brand_name"))
    return brand if brand and brand.lower() != "none" else "Unbranded"


def insulin_concentration(formulation):
    product = text(formulation.get("raw_strength_form"))
    found = re.search(r"\b(\d+)\s*(?:units?|iu)\s*(?:\([^)]*\)\s*)?/\s*ml\b", product, re.I)
    if not found:
        found = re.search(r"\bU[- ]?(\d+)\b", product, re.I)
    return found[1] if found else ""


def insulin_mismatch(formulation, label):
    """Compare insulin strength only against explicitly listed product concentrations."""
    if not label or "insulin" not in text(label.get("ingredients") or label.get("slug")).lower():
        return False
    section = text((label.get("sections") or {}).get("dosage_forms_and_strengths"))
    concentrations = set(re.findall(r"\b(\d+)\s*(?:units?|iu)\s*/\s*ml\b", section, re.I))
    concentrations.update(re.findall(r"\bU[- ]?(\d+)\b", section, re.I))
    return insulin_concentration(formulation) not in concentrations


def matching_reference(formulation, label):
    if insulin_mismatch(formulation, label):
        return False
    scope = label_scope(label)
    # Plain drops do not establish solution versus suspension equivalence.
    forms = {formulation["form"]}
    return ("unknown" not in formulation["routes"] and
            set(formulation["routes"]).issubset(scope["routes"]) and
            bool(forms & set(scope["forms"])))


def formulation_groups(products):
    groups = {}
    for product in products:
        formulation = product_formulation(product)
        group = groups.setdefault(formulation["key"], dict(formulation, products=[]))
        group["products"].append(product)
    return sorted(groups.values(), key=lambda g: (g["routes"], g["form"], g["strength"], g["key"]))


def _link(url, label):
    parsed = urlparse(text(url))
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        return html.escape(text(label))
    return '<a href="' + html.escape(url, quote=True) + '" target="_blank" rel="noopener">' + html.escape(text(label)) + '</a>'


def render_formulations(products, label=None):
    """Accessible body HTML for generator sec('formulations', ..., body).

    Lists exact strengths/forms and FDA provenance; it never supplies dosing.
    A matching US reference still requires PH insert and strength verification.
    """
    groups = formulation_groups(products)
    if not groups:
        return ""
    labels = [label] + (label.get("alternate_labels", []) if isinstance(label, dict) else [])
    out = ['<p>Choose the route and formulation before using prescribing information. '
           'A reference label for another formulation does not establish dosing for this product. The matching status below checks US reference labels only; EMA and national references, when available, are identified separately on this page.</p>']
    for group in groups:
        heading = ", ".join(group["routes"]).capitalize() + " · " + group["form"]
        brands = sorted({brand_text(p) for p in group["products"]})
        preview = ", ".join(brands[:3]) + ("…" if len(brands) > 3 else "")
        summary = heading + (" · " + group["strength"] if group["strength"] else "") + " · " + preview
        out.append('<details class="dd-acc dd-formulation" id="formulation-' + group["key"] + '"' +
                   (' open' if 'otic' in group["routes"] else '') + '><summary><span>' + html.escape(summary) + '</span></summary><div class="dd-acc-body">')
        out.append('<p><strong>Strength:</strong> ' + html.escape(group["strength"] or "Not separately identified; see registration text") +
                   '<br><strong>Registered formulation:</strong> ' + html.escape(group["raw_form"]) + '</p>')
        matches = [candidate for candidate in labels if candidate and matching_reference(group, candidate)]
        if not matches and insulin_mismatch(group, label):
            concentration = insulin_concentration(group)
            prefix = f"U-{concentration} · " if concentration else ""
            out.append('<p><strong>' + prefix + 'No matching reference label for this insulin concentration.</strong> Verify the exact product insert before prescribing or switching.</p>')
        elif matches:
            scope = label_scope(matches[0])
            out.append('<p><strong>Reference label matches the route and form:</strong> ' +
                       _link(scope["url"], scope["title"] or "US label") +
                       '. Confirm the strength and Philippine-approved indications and doses in the product insert.</p>')
        else:
            out.append('<p><strong>No applicable route-and-form prescribing guidance is available in the matched US reference labels.</strong> '
                       'Use the Philippine-approved product insert; do not apply dosing from another formulation.</p>')
        out.append('<ul>')
        for product in sorted(group["products"], key=lambda p: (text(p.get("brand_name")), text(p.get("registration_number")))):
            rn = text(product.get("registration_number"))
            provenance = product_formulation(product)["provenance"]
            name = brand_text(product)
            out.append('<li>' + html.escape(name) + ' — ' + _link(provenance["url"], rn or "FDA portal") +
                       '; ' + html.escape(text(product.get("dosage_strength_form")) or group["raw_strength_form"] or "Strength/form not stated in the imported record"))
            links = [p for p in product.get("pi_links", []) if isinstance(p, dict) and p.get("file_link")]
            if links:
                out.append(' · ' + " · ".join(_link(p["file_link"], "Philippine package insert " + text(p.get("version"))) for p in links))
            else:
                out.append(' · Philippine package insert not linked in the imported record.')
            for field, caption in (("retrieved_at", "Source retrieved"), ("verified_at", "Verified"), ("fetched_at", "Source fetched")):
                if provenance.get(field):
                    out.append(' · ' + caption + ': ' + html.escape(text(provenance[field])))
            out.append('</li>')
        out.append('</ul></div></details>')
    return "\n".join(out)


def pending_kidney_review(record):
    """A delegated attribution cannot establish clinician sign-off."""
    return bool(record and "delegated" in text(record.get("reviewed_by")).lower())
