#!/usr/bin/env python3
"""Reproduce the review queue without changing facility links or published records."""
import csv
import hashlib
import json
import math
import re
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from itertools import product
from pathlib import Path
from phone_normalize import normalize_phone

ROOT = Path(__file__).resolve().parents[2]
SCRATCH = Path.home() / 'Downloads/Dialysis Locator/nhfr-work'
OUT = ROOT / 'tools/locator/reports'


def read(path):
    return json.loads(path.read_text())


def norm(value):
    text = unicodedata.normalize('NFKD', str(value or '')).encode('ascii', 'ignore').decode().lower()
    return ' '.join(re.findall(r'[a-z0-9]+', text))


def city(value):
    return ' '.join(t for t in norm(value).split() if t not in {'city', 'of', 'municipality', 'capital'})


def phones(r):
    result = set()
    for part in re.split(r'\s*[/;,]\s*', r.get('phone') or ''):
        p = normalize_phone(part, r.get('c', r.get('m')), r.get('p'))
        for number in p.get('numbers', [p]):
            tel = number.get('tel')
            if tel:
                result.add(tel)
    return result


def pair(a, b, score=None):
    ac, bc = a.get('c', a.get('m', '')), b.get('c', b.get('m', ''))
    aa, ba = a.get('s', a.get('a', '')), b.get('s', b.get('a', ''))
    same_city = bool(city(ac)) and city(ac) == city(bc) and city(a['p']) == city(b['p'])
    shared_phone = bool(phones(a) & phones(b))
    shared = sorted(set(norm(aa).split()) & set(norm(ba).split()))
    # A shared barangay/city alone is not evidence of the same street address.
    street = bool(re.search(r'\b(street|st|road|rd|avenue|ave|highway|hwy|drive|dr|boulevard|blvd|building|bldg)\b', norm(aa)))
    same_address = bool(norm(aa)) and norm(aa) == norm(ba) and street
    distance = None
    if all(r.get(k) is not None for r in (a, b) for k in ('x', 'y')):
        lat1, lat2 = map(math.radians, (a['y'], b['y']))
        h = math.sin((lat2-lat1)/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(math.radians(b['x']-a['x'])/2)**2
        distance = 6371000 * 2 * math.asin(min(1, math.sqrt(h)))
    equal_near = norm(a['n']) == norm(b['n']) and distance is not None and distance < 150
    evidence = [label for flag, label in [(shared_phone, 'same normalized phone'), (same_address, 'same normalized street address'), (equal_near, 'equal normalized names and distance <150 m')] if flag]
    merge = same_city and bool(evidence)
    reason = ('Same city/province; ' + '; '.join(evidence)) if merge else ('Different city/province' if not same_city else 'No qualifying shared phone, street address, or equal-name proximity')
    if equal_near and any(r.get('pr') == 'a' or r.get('q') in ('barangay', 'city_center', 'municipality') for r in (a,b)):
        reason += '; approximate anchors may coincide; confirm before merging'
    aid, bid = a['id'], b['id']
    return dict(pair_id='pair-'+hashlib.sha256('|'.join(sorted((aid,bid))).encode()).hexdigest()[:12], name_a=a['n'], name_b=b['n'], city=ac if same_city else ac+' / '+bc, province=a['p'] if norm(a['p'])==norm(b['p']) else a['p']+' / '+b['p'], record_id_a=aid, source_a=a.get('source_record', a.get('nhfr_code', 'PhilHealth HD/Z Benefits')), record_id_b=bid, source_b=b.get('source_record', b.get('nhfr_code', 'PhilHealth HD/Z Benefits')), similarity_score=round(score if score is not None else SequenceMatcher(None,norm(a['n']),norm(b['n'])).ratio(),6), distance_m='' if distance is None else round(distance,2), shared_phone='yes' if shared_phone else 'no', shared_address_tokens=' | '.join(shared), proposed_treatment='merge' if merge else 'keep separate', reason=reason)


def main():
    records = [r for k in ('yakap','gamot','tbdots') for r in read(ROOT/f'kidney-care/data/{k}/{k}.json')['records']]
    bysource = {r['source_record']:r for r in records}
    summary = read(Path('/tmp/locator-r4-reports/r6-summary.json'))
    rows = []
    for p in summary['possible_duplicates']:
        # The workbook audit is center-pair based; each side may list several program records.
        refs = [re.split(r'\s*/\s*',p[f'Source record(s) {i}']) for i in (1,2)]
        candidates = [pair(bysource[a], bysource[b]) for a,b in product(*refs)]
        row = min(candidates, key=lambda r: (r['proposed_treatment'] != 'merge', -r['similarity_score']))
        row['source_a']=' / '.join(refs[0]); row['source_b']=' / '.join(refs[1])
        row['record_id_a']=' / '.join(bysource[s]['id'] for s in refs[0]); row['record_id_b']=' / '.join(bysource[s]['id'] for s in refs[1])
        row['pair_id']='r6-'+p['Center 1']+'-'+p['Center 2']
        rows.append(row)
    fdc=read(next((ROOT/'kidney-care/data').glob('fdc.*.json')))
    byid={r['id']:r for r in fdc['c']+fdc['z']}
    new=read(SCRATCH/'data/dialysis_new_licensed.json')
    byid.update({r['id']:r for r in new})
    for p in read(ROOT/'data/locator/nhfr/reconciliation.json')['duplicates']:
        rows.append(pair(byid[p['id']],byid[p['existing_id']],p['similarity']))
    assert len(rows)==2681 and len({r['pair_id'] for r in rows})==len(rows)
    rows.sort(key=lambda r:(r['proposed_treatment']!='merge',-r['similarity_score'],r['pair_id']))
    OUT.mkdir(parents=True,exist_ok=True)
    # Downloads is outside this task's writable roots; use the explicitly authorized fallback.
    with (OUT/'possible-duplicates.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    def esc(s):return str(s).replace('|','/').replace('\n',' ')
    lines=['# Possible duplicates: top 30','', 'Review proposals only; no records were merged. Ranked by proposed merge first, then name similarity. Approximate-anchor distances are not building-level evidence.','', '| Name A / Name B | City | Both source records (internal IDs) | Proposed treatment |','|---|---|---|---|']
    for r in rows[:30]:
        lines.append('| '+' | '.join(map(esc,[r['name_a']+' / '+r['name_b'],r['city'],r['source_a']+' ('+r['record_id_a']+') / '+r['source_b']+' ('+r['record_id_b']+')',r['proposed_treatment']]))+' |')
    (OUT/'possible-duplicates-top30.md').write_text('\n'.join(lines)+'\n')
    print(dict(Counter(r['proposed_treatment'] for r in rows)))

if __name__=='__main__':main()
