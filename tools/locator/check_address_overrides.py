#!/usr/bin/env python3
"""Validate private, confirmed address updates; whitelist published fields."""
import datetime
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

def load_overrides(known_ids, path=None):
    entries = json.loads((path or ROOT / 'data/locator/address-overrides.json').read_text())
    if not isinstance(entries, list):
        raise ValueError('Address overrides must be an array')
    result = {}
    allowed = {'center_id', 'verified_address', 'lat', 'lon', 'precision', 'verified_date', 'verified_by', 'source'}
    for row in entries:
        if not isinstance(row, dict) or set(row) != allowed:
            raise ValueError('Missing or unexpected address override fields')
        cid = row['center_id']
        if cid not in known_ids or cid in result:
            raise ValueError(f'Unknown or duplicate center ID: {cid}')
        for field in ('verified_by', 'verified_address'):
            if not isinstance(row[field], str) or not row[field].strip():
                raise ValueError(f'Missing {field}')
        date = row['verified_date']
        if not isinstance(date, str) or datetime.date.fromisoformat(date).isoformat() != date:
            raise ValueError('Invalid verified_date')
        if row['precision'] != 'building' or row['source'] != 'center-submitted, confirmed by phone':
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
        record.update(y=row['lat'], x=row['lon'], q='building', va=row['verified_address'],
                      s=row['verified_address'], v=row['source'])
        record.pop('ps', None)
        record.pop('k', None)

if __name__ == '__main__':
    import subprocess, sys
    subprocess.run([sys.executable, str(ROOT / 'tools/locator/build_locator_data.py'), '--check'], check=True)
