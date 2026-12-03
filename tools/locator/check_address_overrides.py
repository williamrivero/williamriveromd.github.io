#!/usr/bin/env python3
"""Validate private, confirmed address updates; whitelist published fields."""
import datetime
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def optional_ids():
    """Derive optional IDs from source identities, without generated outputs."""
    import hashlib
    from collections import Counter
    ids = {r['id'] for r in json.loads((ROOT/'data/locator/yakap/records.json').read_text())}
    occurrences = Counter()
    for r in json.loads((ROOT/'data/locator/gamot/published-records.json').read_text()):
        key = hashlib.sha256(json.dumps([r[k] for k in ('n','a','c','p','r')], ensure_ascii=False).encode()).hexdigest()
        occurrences[key] += 1
        ids.add('gm-'+key[:16]+('' if occurrences[key] == 1 else '-'+str(occurrences[key])))
    p = ROOT / "data/locator/tbdots/official-records.json"
    if p.exists(): ids.update(r["id"] for r in json.loads(p.read_text()))
    return ids

def load_overrides(known_ids, path=None):
    entries = json.loads((path or ROOT / 'data/locator/address-overrides.json').read_text())
    if not isinstance(entries, list):
        raise ValueError('Address overrides must be an array')
    result = {}
    allowed = {'center_id', 'verified_address', 'lat', 'lon', 'precision', 'verified_date', 'verified_by', 'source', 'label', 'source_kind', 'attribution'}
    for row in entries:
        if not isinstance(row, dict) or set(row) - allowed or not (allowed - {'verified_by', 'attribution'}) <= set(row):
            raise ValueError('Missing or unexpected address override fields')
        cid = row['center_id']
        if cid not in known_ids or cid in result:
            raise ValueError(f'Unknown or duplicate center ID: {cid}')
        for field in ('verified_address', 'label', 'source') + (('verified_by',) if row['source_kind'] != 'osm' else ('attribution',)):
            if not isinstance(row.get(field), str) or not row[field].strip():
                raise ValueError(f'Missing {field}')
        date = row['verified_date']
        if not isinstance(date, str) or datetime.date.fromisoformat(date).isoformat() != date:
            raise ValueError('Invalid verified_date')
        if row['source_kind'] not in ('nhfr', 'osm', 'web', 'center-confirmed'):
            raise ValueError('Invalid source_kind')
        if row['precision'] not in ('building', 'street'):
            raise ValueError('Invalid precision or source')
        for field, low, high in [('lat', 4, 22), ('lon', 116, 127)]:
            value = row[field]
            if type(value) not in (int, float) or not math.isfinite(value) or not low < value < high:
                raise ValueError(f'Invalid {field}: outside Philippines bbox')
        result[cid] = row
    return result

def apply_address(record, overrides):
    row = overrides.get(record['id'])
    if row:
        optional = record.get('type') in ('yakap', 'gamot', 'tbdots')
        if not optional and row['source_kind'] not in ('nhfr', 'center-confirmed'):
            raise ValueError(f"Address override {record['id']}: {row['source_kind']} candidate cannot be published for HD/PD/transplant; requires nhfr or center-confirmed pin for drive-time areas")
        if optional:
            record.update(x=row['lon'], y=row['lat'], pr='p', a=row['verified_address'],
                          precision=row['precision'], label=row['label'], source_kind=row['source_kind'],
                          checked=row['verified_date'], source=row['source'])
            if row.get('attribution'): record['attribution'] = row['attribution']
            return
        record.update(y=row['lat'], x=row['lon'], q='building', va=row['verified_address'],
                      s=row['verified_address'], v=row['source'],
                      label=row['label'], source_kind=row['source_kind'], checked=row['verified_date'])
        record.pop('ps', None)
        record.pop('k', None)

if __name__ == '__main__':
    import subprocess, sys
    subprocess.run([sys.executable, str(ROOT / 'tools/locator/build_locator_data.py'), '--check'], check=True)
