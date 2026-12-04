#!/usr/bin/env python3
"""Build opt-in assistance shards. Offline by default; --geocode fills disk cache.

Nominatim requests are serial, spaced >=1.1 s, with the required User-Agent.
Every HTTP response (including errors) is cached; failures are never retried
automatically. No locality centroid is published as an office/hospital point.
"""
import sys
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from coordinate_fixes import reviewed_fixes
import argparse
import hashlib
import json
import math
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / 'kidney-care/data/financial-assistance'
CACHE = HERE / 'cache/nominatim'
UA = 'RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com)'
SNAPSHOT = '2026-12-02'
NCR = 'https://ncr.dswd.gov.ph/wp-content/uploads/2026/01/FO-NCR-CITIZENS-CHARTER-2025-2nd-Edition.pdf'
PCSO = 'https://www.pcso.gov.ph/pcsofiles/transparency/02/Annual%20Report%202025%20%2820260901%29.pdf#page=148'
MAP = 'https://www.pcso.gov.ph/ProgramsAndServices/CAD/MedicalAccessProgram.aspx'
last_request = 0


def geocode(query, online):
    global last_request
    CACHE.mkdir(parents=True, exist_ok=True)
    url = 'https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode({
        'q': query + ', Philippines', 'format': 'jsonv2', 'countrycodes': 'ph',
        'limit': 3, 'addressdetails': 1})
    path = CACHE / (hashlib.sha256(url.encode()).hexdigest() + '.json')
    if path.exists():
        result = json.loads(path.read_text())
    elif online:
        time.sleep(max(0, 1.1 - (time.monotonic() - last_request)))
        last_request = time.monotonic()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': UA}), timeout=20) as response:
                body = response.read().decode()
                result = {'url': url, 'snapshot': SNAPSHOT, 'status': response.status, 'body': body}
        except urllib.error.HTTPError as error:
            result = {'url': url, 'snapshot': SNAPSHOT, 'status': error.code, 'body': error.read().decode(errors='replace')}
        except (urllib.error.URLError, TimeoutError) as error:
            result = {'url': url, 'snapshot': SNAPSHOT, 'error': str(error), 'body': '[]'}
        path.write_text(json.dumps(result, ensure_ascii=False) + '\n')
    else:
        return []
    return json.loads(result['body']) if result.get('status') == 200 else []


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(',', ':')) + '\n')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--geocode', action='store_true')
    args = parser.parse_args()
    records = json.loads((HERE / 'records.json').read_text())
    clinics = json.loads(next((ROOT / 'kidney-care/data').glob('fdc.*.json')).read_text())
    byid = {c['id']: c for c in clinics['c'] + clinics['z']}
    approved_path=ROOT/'data/locator/financial-assistance/approved-points.json'
    approved={p['id']:p for p in json.loads(approved_path.read_text())} if approved_path.exists() else {}
    shards, badges, excluded = {}, {}, []
    counts = dict(dswd=0, pcso=0, malasakit=0)
    for row in records:
        row = dict(row)
        row['source'] = PCSO if row['type'] == 'pcso' else NCR
        row['url'] = MAP if row['type'] == 'pcso' else row['source']
        row['snapshot'] = SNAPSHOT
        match = row.get('match')
        if match:
            assert row['type'] == 'malasakit' and match in byid
            del row['queries']
            badges[match] = row
            counts[row['type']] += 1
            continue
        found = None
        for query in row['queries']:
            for candidate in geocode(query, args.geocode):
                if [candidate.get('osm_type'), candidate.get('osm_id')] != row.get('approved_osm'):
                    continue
                # A road is explicitly approximate; administrative/locality points are excluded.
                kind = candidate.get('addresstype')
                road = candidate.get('category') == 'highway' and candidate.get('type') != 'bus_stop'
                if not road and kind not in ('building', 'amenity', 'office', 'hospital', 'commercial', 'government'):
                    continue
                if not (4 < float(candidate['lat']) < 22 and 116 < float(candidate['lon']) < 127):
                    continue
                found = candidate
                break
            if found:
                break
        if not found and row['id'] in approved:
            point=approved[row['id']]
            found=dict(lon=point['x'],lat=point['y'],category='highway' if 'street' in point['precision'].lower() else 'office',**point['geocode'])
        if not found:
            excluded.append({'id': row['id'], 'name': row['name'], 'reason': 'No acceptable cached geocode'})
            continue
        x, y = round(float(found['lon']), 6), round(float(found['lat']), 6)
        row['precision'] = 'Approximate street location' if found.get('category') == 'highway' else 'Mapped building or grounds; entrance not verified'
        row['geocode'] = {'osm_type': found.get('osm_type'), 'osm_id': found.get('osm_id'), 'display_name': found.get('display_name')}
        del row['queries']
        del row['approved_osm']
        fallback=reviewed_fixes().get(row['id'])
        if fallback:
            x,y=fallback['x'],fallback['y']
            row['precision']='Approximate municipality land interior point; office entrance not verified'
        from nhfr.overlay import apply_pin
        location=dict(row,x=x,y=y)
        if apply_pin(location):
            x,y=location.pop('x'),location.pop('y')
            row.update(location)
        from phone_normalize import enrich
        enrich(row)
        key = f'{math.floor(x)}-{math.floor(y)}'
        feature = {'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [x, y]}, 'properties': row}
        shards.setdefault(key, []).append(feature)
        counts[row['type']] += 1
        print(row['id'], row['name'], row['precision'], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    index = []
    for key, features in sorted(shards.items()):
        payload = {'type': 'FeatureCollection', 'features': features}
        digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode()).hexdigest()[:12]
        filename = f'{key}.{digest}.json'
        write(OUT / filename, payload)
        xs = [f['geometry']['coordinates'][0] for f in features]
        ys = [f['geometry']['coordinates'][1] for f in features]
        index.append({'file': filename, 'bounds': [min(xs), min(ys), max(xs), max(ys)], 'count': len(features)})
    manifest = {'snapshot': SNAPSHOT, 'counts': counts, 'badges': badges, 'shards': index,
                'coverage': 'Coverage: DSWD and Malasakit — NCR only (partial). PCSO — Benguet only. Unresolved locations omitted.',
                'sources': [{'name': 'DSWD NCR Citizen’s Charter 2025, 2nd edition', 'url': NCR},
                            {'name': 'PCSO 2025 Annual Report, office directory', 'url': PCSO}]}
    write(OUT / 'manifest.json', manifest)
    write(HERE / 'excluded.json', excluded)
    keep = {s['file'] for s in index} | {'manifest.json'}
    for path in OUT.glob('*.json'):
        if path.name not in keep and not path.name.startswith('assistance-index.'):
            path.unlink()
    print(json.dumps({'counts': counts, 'shards': len(shards), 'excluded': len(excluded)}))


if __name__ == '__main__':
    main()
