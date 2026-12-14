#!/usr/bin/env python3
"""Hospital dialysis services listed in the DOH 2025 licensed-hospitals list (eFOI release).

append(clinics) adds data/locator/doh-2025-hospital-dialysis.json to the HD layer; build_locator_data.py
calls it after supplied-centers.json. `--apply-current` appends to the current kidney-care/data/fdc.*.json
without a full rebuild (build_locator_data.py drifts on a clean tree), writes the new fingerprinted file
and removes the old one. Run tools/locator/build_kidney_lazy.py afterwards and swap the fdc name in
kidney-care/map/index.html + paratus/kidney-care.html.
"""
import hashlib, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'data/locator/doh-2025-hospital-dialysis.json'
OUT = ROOT / 'kidney-care/data'
PRECISIONS = ("facility", "building", "street", "barangay", "city_center", "municipality", "unmapped")


def records():
    doc = json.loads(SRC.read_text(encoding='utf-8'))
    out = []
    for c in doc['centers']:
        assert c['id'].startswith('doh25-') and c['doh_2025']['year'] == 2025, c['id']
        assert c['q'] in PRECISIONS, c['id']
        if c.get('x') is not None:
            assert 4 < c['y'] < 22 and 116 < c['x'] < 127, c['id']
        out.append(dict(c))
    return out


STATIONS = ROOT / 'data/locator/doh-2025-station-counts.json'


def apply_stations(clinics):
    """Station counts from the DOH 2025 list for Finder HD records that are the same hospital."""
    by_id = {c['id']: c for c in clinics}
    for s in json.loads(STATIONS.read_text(encoding='utf-8'))['centers']:
        c = by_id[s['id']]
        assert isinstance(s['stations'], int) and s['stations'] > 0 and not c.get('supplied_by'), s['id']
        c['doh_2025_stations'] = {'stations': s['stations'], 'year': 2025}
    # Newer station counts reported for supplied units keep their own number; carry the note naming both sources.
    for s in json.loads((ROOT / 'data/locator/supplied-centers.json').read_text(encoding='utf-8'))['centers']:
        if s.get('stations_note') and s['id'] in by_id:
            by_id[s['id']]['stations_note'] = s['stations_note']
    return clinics


def append(clinics):
    apply_stations(clinics)
    ids = {c['id'] for c in clinics}
    for c in records():
        assert c['id'] not in ids, c['id']
        clinics.append(c)
    return clinics


def apply_current():
    sys.path.insert(0, str(ROOT / 'tools/locator'))
    from phone_normalize import enrich
    files = sorted(OUT.glob('fdc.*.json'))
    assert len(files) == 1, files
    data = json.loads(files[0].read_text(encoding='utf-8'))
    clinics = [c for c in data['c'] if not c['id'].startswith('doh25-')]
    new = records()
    for r in new:
        enrich(r)
    clinics += new
    apply_stations(clinics)
    meta = data['meta']
    meta['count'] = len(clinics)
    meta['precision'] = dict(__import__('collections').Counter(c['q'] for c in clinics))
    meta['nhfr']['unmapped'] = sum(c.get('x') is None for c in clinics + data['z'])
    src = json.loads(SRC.read_text(encoding='utf-8'))['source']
    meta['doh_2025'] = dict(src, count=len(new))
    stable = json.dumps({"meta": {k: v for k, v in meta.items() if k != "built"}, "c": clinics, "z": data['z']},
                        ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    name = f"fdc.{hashlib.sha1(stable.encode()).hexdigest()[:10]}.json"
    text = json.dumps({"meta": meta, "c": clinics, "z": data['z']}, ensure_ascii=False, separators=(",", ":"))
    for p in files:
        if p.name != name:
            p.unlink()
    (OUT / name).write_text(text, encoding='utf-8')
    print(f'{files[0].name} -> {name}: {len(clinics)} HD records ({len(new)} DOH 2025 hospital services)')


if __name__ == '__main__':
    if '--apply-current' in sys.argv:
        apply_current()
    else:
        print(len(records()), 'records')
