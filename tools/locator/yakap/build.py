#!/usr/bin/env python3.13
"""Build the YAKAP full dataset and compact index; --check never writes."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from coordinate_fixes import apply_coordinate_fix
from check_address_overrides import load_overrides, apply_address, optional_ids
from compact import outputs, report, obsolete
from build_locator_data import tcase
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'data/locator/yakap'
OUTPUT=ROOT/'kidney-care/data/yakap'

def encoded(data):
    return (json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n').encode()

def build():
    from philhealth import build as official_build
    if (ROOT / "data/locator/yakap/official-records.json").exists():
        return official_build("yakap")
    records=json.loads((SOURCE/'records.json').read_text())
    source=json.loads((SOURCE/'source.json').read_text())
    assert len(records)==source['count']==4138, 'Reconcile a changed official list before updating this assertion.'
    assert len({r['id'] for r in records})==len(records)
    required={'id','n','a','c','p','r','x','y','pr','type','category','sector','phone','email','accredited_until','source_page'}
    for r in records:
        assert required <= r.keys()
        assert re.fullmatch(r'yk-\d{4,}',r['id']) and r['type']=='yakap'
        assert r['n'] and r['c'] and r['p'] and r['r']
        assert r['sector'] in ('G','P') and r['category'] is None
        assert r['pr'] in ('p','a',None)
        assert (r['x'] is None)==(r['y'] is None)==(r['pr'] is None)
        if r['x'] is not None:assert 116 <= r['x'] <= 127 and 4 <= r['y'] <= 22
        assert 1 <= r['source_page'] <= source['pages']
    addresses = load_overrides(optional_ids() | set(json.loads((ROOT/'data/locator/id_map.json').read_text()).values()))
    for record in records:
        apply_coordinate_fix(record)
        record['source_spelling'] = {k:record[k] for k in ('n','a','c','p','r','phone','email')}
        for k in ('n','a','c','p','r'):
            record[k] = tcase(record[k]) if record[k] is not None else None
    for record in records:
        apply_address(record, addresses)
        for k in ('phone','email'):
            if str(record.get(k) or '').strip().lower() in ('none','n/a','na','-'):
                record[k] = None
    counts=Counter(r['pr'] for r in records)
    meta=dict(type='yakap',title='YAKAP primary care providers',source_name='PhilHealth — List of Accredited YAKAP Clinics for CY 2026',
        source_url=source['url'],published=source['published'],extracted=source['extracted'],
        license_note='PhilHealth permits reproduction of information for educational or informative purposes: https://www.philhealth.gov.ph/disclaimer/ . Approximate geocoding uses MIT-licensed PSGC boundaries from faeldon/philippines-json-maps.',
        coverage='Nationwide; all 4,138 entries in the September 30, 2026 official list. Geocoding coverage is partial; unlocated records remain searchable.',
        count=len(records),precision_counts={'p':counts['p'],'a':counts['a'],'null':counts[None]})
    return {**outputs('yakap', records, meta), 'yakap.json':{'meta':meta,'records':records},'yakap-index.json':{'meta':meta,'records':[[r['id'],r['n'],r['c'],'yakap',r['p'],r['r'],r['a']] for r in records]}}

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args()
    stale=[]
    payloads = build()
    for name,data in payloads.items():
        path=OUTPUT/name;content=encoded(data)
        if args.check:
            if not path.exists() or path.read_bytes()!=content:stale.append(str(path.relative_to(ROOT)))
        else:OUTPUT.mkdir(parents=True,exist_ok=True);path.write_bytes(content)
        report(name, data)
    for old in obsolete(OUTPUT, payloads, 'yakap'):
        if args.check: stale.append(str(old.relative_to(ROOT)))
        else: old.unlink()
    if stale:raise SystemExit('Stale generated files: '+', '.join(stale))
    print('YAKAP data checks passed.' if args.check else 'YAKAP data built.')
if __name__=='__main__':main()
