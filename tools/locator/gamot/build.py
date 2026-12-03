#!/usr/bin/env python3.13
"""Build deterministic GAMOT records and compact index; --check never writes."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from coordinate_fixes import apply_coordinate_fix
from check_address_overrides import load_overrides, apply_address, optional_ids
from compact import outputs, report, obsolete
from build_locator_data import tcase
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT/'data/locator/gamot'
OUTPUT = ROOT/'kidney-care/data/gamot'


def identity(row):
    return hashlib.sha256(json.dumps([row[k] for k in ('n','a','c','p','r')], ensure_ascii=False).encode()).hexdigest()


def ukey(name, city):
    """Lowercase, strip punctuation/legal suffixes, collapse spaces, append city.

    Unicode letters are retained. Punctuation is deleted, not substituted.
    City is lowercased only, per the cross-type contract.
    """
    name = re.sub(r'[^\w\s]|_', '', name.lower())
    name = ' '.join(name.split())
    suffix = r'\s+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|llc)$'
    while re.search(suffix, name):
        name = re.sub(suffix, '', name)
    return name+'|'+city.lower()


def serialize(value):
    return json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n'


def build():
    from philhealth import build as official_build
    if (ROOT / "data/locator/gamot/official-records.json").exists():
        return official_build("gamot")
    source = json.loads((DATA/'source.json').read_text())
    rows = json.loads((DATA/'published-records.json').read_text())
    geocodes = json.loads((DATA/'geocodes.json').read_text())
    assert len(rows) == source['count'] == 3483, 'Source count changed: review before rebuilding'
    assert [r['source_row'] for r in rows] == list(range(1,len(rows)+1))
    occurrences = collections.Counter()
    records = []
    for row in rows:
        assert row['n'] and row['c'] and row['p'] and row['r']
        key = identity(row)
        occurrences[key] += 1
        suffix = '' if occurrences[key] == 1 else '-'+str(occurrences[key])
        point = geocodes[key]
        record = dict(id='gm-'+key[:16]+suffix,
                      **{k:row[k] for k in ('n','a','c','p','r')},
                      x=point['x'], y=point['y'], pr=point['pr'],
                      type='gamot', ukey=ukey(row['n'],row['c']),
                      facility_type=row['facility_type'], phone=row['phone'],
                      email=row.get('email'), sector=row['sector'], accredited_until=row['accredited_until'],
                      source_page=row['source_page'], source_row=row['source_row'])
        assert record['pr'] in ('p','a',None)
        if record['pr'] is None:
            assert record['x'] is None and record['y'] is None
        else:
            assert 116 <= record['x'] <= 127 and 4 <= record['y'] <= 22
        assert all(not isinstance(v,str) or not any(ord(c)<32 for c in v) for v in record.values())
        records.append(record)
    assert len({r['id'] for r in records}) == len(records)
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
    groups = collections.defaultdict(list)
    for record in records:
        groups[record['ukey']].append(record['id'])
    collision_keys = {k for k,v in groups.items() if len(v)>1}
    for record in records:
        record['ukey_ambiguous'] = record['ukey'] in collision_keys
    precision = {k:sum(r['pr']==v for r in records) for k,v in [('p','p'),('a','a'),('null',None)]}
    meta = dict(type='gamot', title='PhilHealth GAMOT providers',
                **{k:source[k] for k in ('source_name','source_url','published','extracted','license_note')},
                coverage='Nationwide official list; complete extraction of 3,483 published rows. Geocoding is partial; city and municipality centroids are approximate.',
                count=len(records), precision_counts=precision,
                source_sha256=source['sha256'],
                ukey_collision_groups=len(collision_keys),
                geocoding_attribution='Municipality centroids derived from Philippines JSON Maps v1.1.1 (MIT); reviewed locator and cached Nominatim points © OpenStreetMap contributors (ODbL 1.0).',
                limitations=['Source headings and spelling retained verbatim, including NCR & Rizal and Batangas under Region IV-B.',
                             'Facility subtype is not separately published; facility_type is null.',
                             'Published facility telephone and email columns retained verbatim.',
                             'Approximate points do not establish a facility location and must not receive distance estimates.',
                             'ukey can collide across branches; do not merge ambiguous keys without address verification.',
                             'No medicine stock, particular medicines, YAKAP status or current accreditation status inferred.'])
    return {**outputs('gamot', records, meta), 'gamot.json':dict(meta=meta,records=records),
            'gamot-index.json':dict(meta=meta,records=[[r['id'],r['n'],r['c'],'gamot',r['p'],r['r'],r['a']] for r in records])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    stale = []
    payloads = build()
    for name, payload in payloads.items():
        path = OUTPUT/name
        text = serialize(payload)
        if args.check:
            if not path.exists() or path.read_text() != text:
                stale.append(str(path.relative_to(ROOT)))
        else:
            OUTPUT.mkdir(parents=True,exist_ok=True)
            path.write_text(text)
        report(name, payload)
    for old in obsolete(OUTPUT, payloads, 'gamot'):
        if args.check: stale.append(str(old.relative_to(ROOT)))
        else: old.unlink()
    if stale:
        raise SystemExit('Stale GAMOT output: '+', '.join(stale))
    print('GAMOT check passed' if args.check else 'GAMOT build complete')


if __name__ == '__main__':
    main()
