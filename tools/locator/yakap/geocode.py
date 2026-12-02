#!/usr/bin/env python3.13
"""Offline approximate geocoding using the existing locator PSGC boundary cache.
Requires shapely only for this preparation step. No network requests.
"""
import argparse, collections, csv, hashlib, json, re, unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]

def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().upper()
    s=re.sub(r'\([^)]*\)','',s)
    s=re.sub(r'\bGEN\.?(?=\s)','GENERAL',s);s=re.sub(r'\bPRES\.?(?=\s)','PRESIDENT',s)
    s=re.sub(r'\bSTA\.?\s','SANTA ',s);s=re.sub(r'\bSTO\.?\s','SANTO ',s)
    s=re.sub(r'\b(CITY|OF|MUNICIPALITY|PROVINCE)\b',' ',s)
    return re.sub(r'[^A-Z0-9]','',s)

REGIONS={'CORDILLERA ADMINISTRATIVE REGION':{14},'NATIONAL CAPITAL REGION & RIZAL':{13,4},'REGION IV-A':{4},'REGION IV-B':{17},'CARAGA REGION':{16},'BANGSAMORO AUTONOMOUS REGION OF MUSLIM MINDANAO':{19}}
for label,number in [('I',1),('II',2),('III',3),('V',5),('VI',6),('VII',7),('VIII',8),('IX',9),('X',10),('XI',11),('XII',12)]:
    REGIONS['REGION '+label]={number,18} if number in (6,7) else {number}

def main():
    from shapely.geometry import shape, Point
    ap=argparse.ArgumentParser();ap.add_argument('--cache',type=Path,default=Path.home()/'Downloads/Dialysis Locator/geocoding_cache');args=ap.parse_args()
    provinces=collections.defaultdict(set)
    for row in csv.DictReader((ROOT/'data/locator/fdc_geocoded_v2.csv').open()):
        code=row['psgc_municipality_code'];provinces[code[:5]].add(norm(row['Province / City']))
    cities=collections.defaultdict(list);polys={};digest=hashlib.sha256()
    for path in sorted((args.cache/'boundaries_hires').glob('*.json')):
        raw=path.read_bytes();digest.update(raw)
        for f in json.loads(raw)['features']:
            p=f['properties'];code=str(p['adm3_psgc']).zfill(10)
            g=shape(f['geometry']);g=g if g.is_valid else g.buffer(0)
            polys[code]=g
            names={norm(p['adm3_en'])}
            # Parentheses contain official aliases such as OPON; retain as match keys.
            names.update(norm(a) for a in re.findall(r'\(([^)]*)\)',p['adm3_en']))
            for name in names: cities[name].append((code,g,p))
    records=json.loads((ROOT/'data/locator/yakap/records.json').read_text());audit={};missing=[];record_locations={}
    for row in records:
        row.update(x=None,y=None,pr=None)
        keys={norm(row['c'])}|{norm(a) for a in re.findall(r'\(([^)]*)\)',row['c'])}
        aliases={'OZAMIS':'OZAMIZ','BALIUAG':'BALIWAG'}
        keys|={aliases[k] for k in list(keys) if k in aliases}
        candidates=list({c[0]:c for k in keys for c in cities[k]}.values())
        allowed=REGIONS[row['r']]
        if row['r']=='NATIONAL CAPITAL REGION & RIZAL':allowed={4} if norm(row['p'])=='RIZAL' else {13}
        if row['p']=='BATANGAS':allowed={4}
        if row['p']=='SULU':allowed={9,19}
        candidates=[c for c in candidates if int(c[2]['adm1_psgc'])//100000000 in allowed]
        explicit={'QUEZON CITY':{'13813'},'SAN JUAN CITY':{'13814'},'MAGUINDANAO DEL NORTE':{'19087'},'MAGUINDANAO DEL SUR':{'19088'},'SULU':{'09066'},'BASILAN':{'19007','09901'}}
        if row['p'] in explicit:candidates=[c for c in candidates if c[0][:5] in explicit[row['p']]]
        good=[c for c in candidates if norm(row['p']) in provinces[c[0][:5]] or row['p'] in explicit]
        if not good and len(candidates)==1 and (norm(row['p'])==norm(row['c']) or not provinces[candidates[0][0][:5]]):good=candidates
        # Manila's source municipalities are districts; its headings establish the city.
        if row['p']=='CITY OF MANILA':
            from shapely.ops import unary_union
            gs=[g for code,g in polys.items() if code.startswith('13806')]
            if gs:good=[('1380600000',unary_union(gs),{'adm3_en':'Manila'})]
        if len(good)!=1:
            missing.append((row['c'],row['p']));continue
        code,g,p=good[0];pt=g.centroid;method='municipality polygon centroid'
        if not g.covers(pt):pt=g.representative_point();method='municipality polygon interior point (centroid outside boundary)'
        x,y=round(pt.x,6),round(pt.y,6)
        if not g.covers(Point(x,y)):continue
        row.update(x=x,y=y,pr='a')
        record_locations[row['id']]=code
        audit[code]=dict(city=p['adm3_en'],x=x,y=y,method=method)
    out=ROOT/'data/locator/yakap'
    (out/'records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    (out/'geocoding.json').write_text(json.dumps(dict(source='https://github.com/faeldon/philippines-json-maps',
        release='v1.1.1; PSGC 2026-3q',license='MIT',cache_sha256=digest.hexdigest(),
        method='Offline exact normalized city plus province matching; existing FDC PSGC province crosswalk; no facility-location inference.',
        network_requests=0,province_crosswalk='data/locator/fdc_geocoded_v2.csv',
        province_crosswalk_sha256=hashlib.sha256((ROOT/'data/locator/fdc_geocoded_v2.csv').read_bytes()).hexdigest(),
        record_locations=record_locations,locations=audit,unmatched=[dict(c=c,p=p,count=n) for (c,p),n in collections.Counter(missing).items()]),ensure_ascii=False,indent=2)+'\n')
    print('Precision',dict(collections.Counter(r['pr'] for r in records)))
    print('Unmatched',collections.Counter(missing))
if __name__=='__main__':main()
