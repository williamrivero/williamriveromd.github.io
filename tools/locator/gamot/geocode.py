#!/usr/bin/env python3.13
"""Reuse reviewed locator geocodes and cached municipality geometry, offline.

No network requests, personal User-Agent, or writes to shared caches.
Writes only data/locator/gamot/geocodes.json. Municipality centroids are 'a'.
"""
import argparse
import collections
import csv
import hashlib
import json
import re
import unicodedata
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT/'data/locator/gamot'


def norm(value):
    text = unicodedata.normalize('NFKD', value or '').encode('ascii', 'ignore').decode().lower()
    text = re.sub(r'\([^)]*\)', '', text)
    text = re.sub(r'\b(?:city of|municipality of|province of|province|city)\b', '', text)
    return ' '.join(re.findall(r'[a-z0-9]+', text))


def identity(row):
    return hashlib.sha256(json.dumps([row[k] for k in ('n','a','c','p','r')], ensure_ascii=False).encode()).hexdigest()


def centroid(geometry):
    polygons = geometry['coordinates'] if geometry['type'] == 'MultiPolygon' else [geometry['coordinates']]
    area = sx = sy = 0.0
    for polygon in polygons:
        for i, ring in enumerate(polygon):
            cross = [a[0]*b[1]-b[0]*a[1] for a,b in zip(ring,ring[1:])]
            s = sum(cross)
            if not s:
                continue
            cx = sum((a[0]+b[0])*c for a,b,c in zip(ring,ring[1:],cross))/(3*s)
            cy = sum((a[1]+b[1])*c for a,b,c in zip(ring,ring[1:],cross))/(3*s)
            weight = abs(s) * (1 if i == 0 else -1)
            area += weight
            sx += cx*weight
            sy += cy*weight
    return [round(sx/area,6), round(sy/area,6)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cache', type=Path, default=Path.home()/'Downloads/Dialysis Locator/geocoding_cache')
    args = parser.parse_args()
    published = json.loads((DATA/'published-records.json').read_text())
    province_codes = collections.defaultdict(set)
    locality_codes = collections.defaultdict(set)
    precise = collections.defaultdict(list)
    with zipfile.ZipFile(args.cache/'geojson-hires.zip') as archive:
        for filename in archive.namelist():
            if 'provdists-region-' in filename and filename.endswith('.json'):
                for feature in json.loads(archive.read(filename))['features']:
                    props = feature['properties']
                    province_codes[norm(props['adm2_en'])].add(str(props['adm2_psgc']).zfill(10)[:5])
    for filename in ('fdc_geocoded_v2.csv','zben_geocoded.csv'):
        for row in csv.DictReader((ROOT/'data/locator'/filename).open()):
            fdc = 'Facility' in row
            city = row['Municipality'] if fdc else row['municipality']
            province = row['Province / City'] if fdc else row['province']
            code = row['psgc_municipality_code'].zfill(10)
            if code.strip('0'):
                province_codes[norm(province)].add(code[:5])
                locality_codes[(norm(city), norm(province))].add(code)
            if row['precision'] in ('facility','building','street') and row['longitude'] and row['latitude']:
                name = row['Facility'] if fdc else row['name']
                address = row['Street'] if fdc else row['street']
                precise[(norm(name),norm(city),norm(address))].append(dict(
                    x=float(row['longitude']), y=float(row['latitude']), pr='p',
                    method='Exact facility name, city and street match to reviewed locator geocode',
                    source=filename, source_precision=row['precision']))
    # This is the same cached PSGC geometry used by tools/locator/geocoding.
    cities = collections.defaultdict(dict)
    for path in sorted(args.cache.glob('municities-*.json')):
        for feature in json.loads(path.read_text())['features']:
            props = feature['properties']
            code = str(props['adm3_psgc']).zfill(10)
            cities[norm(props['adm3_en'])][code] = dict(
                point=centroid(feature['geometry']), code=code, name=props['adm3_en'],
                level=props['geo_level'], cache_file=path.name, sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    # Explicit source locality aliases; only geocoding uses these, never display.
    aliases = {'sto tomas':'santo tomas','sto domingo':'santo domingo',
               'sta maria':'santa maria','sta cruz':'santa cruz','sta rosa':'santa rosa',
               'sta ana':'santa ana','sta barbara':'santa barbara',
               'sta catalina':'santa catalina','sta rita':'santa rita',
               'sta lucia':'santa lucia','sta teresita':'santa teresita',
               'sta marcela':'santa marcela','sta elena':'santa elena',
               'sta josefa':'santa josefa','sta magdalena':'santa magdalena',
               'baliuag':'baliwag','ozamis':'ozamiz','gen trias':'general trias',
               'gen tinio':'general tinio','gen m alvarez':'general mariano alvarez',
               'gen macarthur':'general macarthur','pres roxas':'president roxas',
               'pres quirino':'president quirino','sto nino':'santo nino',
               'cotabato':'cotabato','western samar':'samar','north cotabato':'cotabato'}
    # Cached Nominatim town/city nodes offer another strictly locality-level fallback.
    cached = collections.defaultdict(list)
    province_evidence = collections.defaultdict(set)
    for path in sorted(args.cache.glob('nominatim_*.json')):
        document = json.loads(path.read_text())
        query = document.get('query','')
        for hit in document.get('results', []):
            ref = str((hit.get('namedetails') or {}).get('ref', ''))
            state = (hit.get('address') or {}).get('state')
            if ref.isdigit() and len(ref) == 10 and state and hit.get('addresstype') in ('city','town','municipality'):
                province_evidence[norm(state)].add(ref[:5])
        pieces = query.split(',')
        if len(pieces) != 3 or norm(pieces[-1]) != 'philippines':
            continue
        for hit in document.get('results',[]):
            if hit.get('addresstype') not in ('city','town','municipality'):
                continue
            if norm(hit.get('name')) != norm(pieces[0]):
                continue
            cached[(norm(pieces[0]),norm(pieces[1]))].append(dict(
                x=round(float(hit['lon']),6), y=round(float(hit['lat']),6), pr='a',
                method='Cached Nominatim town/city representative point',
                source=document.get('url'), osm_type=hit.get('osm_type'), osm_id=hit.get('osm_id'),
                cache_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    for province, codes in province_evidence.items():
        province_codes[province].update(codes)
    result = {}
    for row in published:
        key = identity(row)
        city, province = norm(row['c']), norm(row['p'])
        exact = precise.get((norm(row['n']),city,norm(row['a'])),[])
        if exact and len({(v['x'],v['y']) for v in exact}) == 1:
            result[key] = exact[0]
            continue
        if city == 'magsaysay' and province == 'isabela':
            city = 'delfin albano'
        city = aliases.get(city,city)
        province = aliases.get(province,province)
        if ', manila' in (row['c'] or '').lower():
            city = 'manila'
        candidates = list(cities.get(city,{}).values())
        allowed = province_codes.get(province,set())
        if province == city and 'CITY' in (row['p'] or ''):
            candidates = [v for v in candidates if v['level'] == 'City']
        if allowed:
            candidates = [v for v in candidates if v['code'][:5] in allowed]
        elif province != city:
            candidates = []  # No nationwide unique-name guesses across provinces.
        known = locality_codes.get((city, province), set())
        if len(candidates) > 1 and known:
            candidates = [v for v in candidates if v['code'] in known]
        if len(candidates) == 1:
            v = candidates[0]
            result[key] = dict(x=v['point'][0],y=v['point'][1],pr='a',
                method='Municipality polygon centroid; approximate, not facility location',
                source='https://github.com/faeldon/philippines-json-maps/releases/tag/v1.1.1',
                psgc=v['code'], cache_file=v['cache_file'], cache_sha256=v['sha256'])
        elif cached.get((city,province)):
            result[key] = cached[(city,province)][0]
        else:
            result[key] = dict(x=None,y=None,pr=None,method='No unambiguous cached locality match',source=None)
    (DATA/'geocodes.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(dict(collections.Counter(str(v['pr']) for v in result.values())))
    missing = [(r['c'],r['p']) for r in published if result[identity(r)]['pr'] is None]
    print('Unlocated localities:',sorted(set(missing)))


if __name__ == '__main__':
    main()
