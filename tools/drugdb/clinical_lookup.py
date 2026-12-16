"""Compile local calculator scopes and indication tags from the exact source fields."""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/drugs"

def scopes():
    rules = json.loads(Path(__file__).with_name('clearance_methods.json').read_text())
    result = {}
    for slug, rule in rules.items():
        source = rule['source']
        path = DATA / source / (slug+'.json')
        if not path.exists():
            continue
        record = json.loads(path.read_text())
        if source == 'labels':
            # Viread has an independent label-only calculation. No delegated
            # record or dose information is exported by this exception.
            if (DATA / 'renal' / (slug+'.json')).exists() and slug != 'tenofovir-disoproxil':
                continue
            text = record['sections'].get('dosage_and_administration') or ''
        else:
            if record.get('review_status','').lower() != 'approved' or 'delegated' in str(record.get('reviewed_by')).lower():
                continue
            text = record.get('kidney_function_basis') or ''
        if hashlib.sha256(text.encode()).hexdigest() == rule['sha256']:
            result[slug] = {k:v for k,v in rule.items() if k!='sha256'}
    return result

# Require both a curated candidate and a matching indication. Exclude PK, adverse
# events and warnings. Subtypes are deliberately narrower than the parent topic.
GROUPS = {
    'hf': (r'\bwith (?:chronic )?heart failure\b','dapagliflozin empagliflozin sacubitril-valsartan finerenone'),
    'ckd': (r'\bwith chronic kidney disease\b','dapagliflozin empagliflozin finerenone'),
    'nvaf': (r'\bnon[- ]?valvular atrial fibrillation\b','apixaban rivaroxaban dabigatran-etexilate'),
    'gout': (r'\bgout\b','allopurinol febuxostat'),
    'uti': (r'\burinary tract infections?\b', 'amoxicillin-clavulanic-acid ampicillin avibactam-ceftazidime aztreonam cefaclor cefadroxil cefazolin cefepime cefixime cefotaxime cefoxitin cefpodoxime ceftazidime ceftolozane-tazobactam ceftriaxone cefuroxime cilastatin-imipenem ciprofloxacin ertapenem fosfomycin levofloxacin meropenem-vaborbactam nitrofurantoin sulfamethoxazole-trimethoprim'),
    'cystitis': (r'\bcystitis\b','fosfomycin ciprofloxacin cefpodoxime'),
    'pyelo': (r'\bpyelonephritis\b','cefepime levofloxacin avibactam-ceftazidime ceftolozane-tazobactam meropenem-vaborbactam ertapenem'),
    'complicated': (r'\bcomplicated urinary tract infections?','cefepime levofloxacin avibactam-ceftazidime ceftolozane-tazobactam meropenem-vaborbactam ertapenem'),
    'uncomplicated': (r'\buncomplicated (?:urinary tract infections?|cystitis)','fosfomycin cefuroxime cefpodoxime ciprofloxacin levofloxacin cefixime cefepime'),
    'pneumonia': (r'\bpneumonia\b','cefepime azithromycin clarithromycin ceftriaxone levofloxacin moxifloxacin ceftaroline-fosamil piperacillin-tazobactam ertapenem doxycycline'),
    'hypertension': (r'\bhypertension\b','amlodipine amlodipine-valsartan losartan lisinopril valsartan telmisartan candesartan hydrochlorothiazide irbesartan enalapril nifedipine ramipril'),
    'diabetes': (r'\btype (?:2|ii) diabetes','metformin empagliflozin dapagliflozin sitagliptin linagliptin glimepiride glipizide canagliflozin semaglutide dulaglutide'),
    'nsaid': (r'\b(?:arthritis|pain|osteoarthritis)\b','ibuprofen naproxen diclofenac celecoxib meloxicam ketorolac indomethacin mefenamic-acid piroxicam'),
}

def scoped_matches():
    """Hold a match for recheck if the product, route or indication changes."""
    candidates = json.loads(Path(__file__).with_name('lookup_scopes.json').read_text())
    for row in candidates:
        if row.get('source') == 'labels-eu':
            # EU SmPC rows: exact section 4.1 and retrieval date must match.
            path = DATA / 'labels-eu' / (row['slug'] + '.json')
            if path.exists():
                record = json.loads(path.read_text())
                s41 = record.get('sections', {}).get('4.1') or {}
                if (record.get('retrieved') == row['version']
                        and hashlib.sha256(json.dumps(s41, sort_keys=True).encode()).hexdigest() == row['sha256']):
                    yield row
            continue
        path = DATA / 'labels' / (row['slug'] + '.json')
        if not path.exists():
            continue
        record = json.loads(path.read_text())
        label = record.get('label', {})
        text = record.get('sections', {}).get(row['section']) or ''
        if (label.get('set_id') == row['set_id'] and label.get('version') == row['version']
                and label.get('route') == row['route'].split(' / ')
                and hashlib.sha256(text.encode()).hexdigest() == row['sha256']):
            yield row


def tags():
    result = {}
    for topic,(pattern,slugs) in GROUPS.items():
        for slug in slugs.split():
            path = DATA / 'labels' / (slug+'.json')
            if not path.exists():
                continue
            section = json.loads(path.read_text())['sections'].get('indications_and_usage') or ''
            if re.search(pattern,section,re.I):
                result.setdefault(topic,[]).append(slug)
    for row in scoped_matches():
        result.setdefault(row['topic'], []).append(row['slug'])
    return result


def script():
    reasons = {}
    for row in scoped_matches():
        reasons.setdefault(row['topic'], {})[row['slug']] = row['route'].title() + ' · ' + row['scope']
    labelled = tags()
    # Guideline-listed medicines stay separate from label matches and never repeat one.
    guidelines = {}
    for row in json.loads((Path(__file__).with_name('guideline_scopes.json')).read_text()):
        if row['slug'] not in labelled.get(row['topic'], []):
            guidelines.setdefault(row['topic'], {})[row['slug']] = {k: row.get(k) for k in ('guideline', 'year', 'url', 'scope', 'review', 'reviewed')}
    return 'window.dosisLookup='+json.dumps(dict(scopes=scopes(),tags=labelled,reasons=reasons,guidelines=guidelines),ensure_ascii=False,separators=(',',':'))+';\n'
