#!/usr/bin/env python3.13
"""Build the reviewed local-assistance pilot, offline and deterministically.

Run with python3.13; --check validates sources and byte-compares generated files.
Full payload: {meta, records, lookup}; index payload: compact [id,name,city,type] rows.
Null published fields must be rendered as “Not published.” by the consuming UI.
"""
import sys
sys.path.insert(0,str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from coordinate_fixes import apply_coordinate_fix
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[3]
DATA=ROOT/'data/locator/assist-local'
OUT=ROOT/'kidney-care/data/assist-local'
NOTICE='Assistance programs may pause during election periods. Call ahead.'
SUBS=('cswdo','mayor','district')

def read(name):
 return json.loads((DATA/name).read_text())

def require(condition,message):
 if not condition:raise ValueError(message)

def build():
 rows=read('records.json');lgus=read('lgus.json');sources=read('sources.json')
 by_lgu={l['psgc']:l for l in lgus}
 require(len(lgus)==len(by_lgu)==63,'Expected all 63 pilot LGUs, without duplicates')
 require(Counter(l['province'] for l in lgus)=={None:17,'Pampanga':22,'Bulacan':24},'Pilot geography mismatch')
 ids=set();office_keys=set()
 required={'id','n','a','c','p','r','x','y','pr','sub','office','elig','svc','svc_url','loc_verified','phone','hours','psgc','source_url','published'}
 for row in rows:
  require(required<=row.keys(),f"Missing fields: {row.get('id')}")
  require(re.fullmatch(r'al-\d{4}',row['id']) is not None,'Unstable ID format')
  require(row['id'] not in ids,'Duplicate office ID');ids.add(row['id'])
  require(row['sub'] in SUBS,'National assistance types must stay separate')
  key=(row['psgc'],row['sub'],row['office']);require(key not in office_keys,'Duplicate office');office_keys.add(key)
  require(row['psgc'] in by_lgu,'Office outside pilot LGU list')
  lgu=by_lgu[row['psgc']]
  require((row['c'],row['p'],row['r'])==(lgu['lgu'],lgu['province'],lgu['region']),'LGU fields mismatch')
  require(row['n']==row['office'] and bool(row['elig']),'Office name and eligibility required')
  require(row['svc'] in ('published','unconfirmed'),'Invalid service status')
  require(bool(row['svc_url'])==(row['svc']=='published'),'Service evidence missing or misleading')
  require(row['source_url'].startswith('https://'),'Official source URL required')
  require(type(row['loc_verified']) is bool,'loc_verified must be boolean')
  require(not row['loc_verified'] or (row['a'] and row.get('location_source_url')),'Location evidence required')
  require((row['x'] is None)==(row['y'] is None),'Coordinates must be paired')
  if row['x'] is None:require(row['pr'] is None,'No precision without coordinates')
  else:
   require(row['loc_verified'] and row['pr']=='p','No unverified or centroid pins')
   require(120<row['x']<122 and 14<row['y']<16,'Coordinates outside pilot bounds')
   require(bool(row.get('geocode_url')),'Pin needs geocode evidence')
  require(not row['phone'] or not re.search(r'(?<!\d)(?:\+63|0)9\d{9}(?!\d)',row['phone']),'Mobile number requires separate office verification; excluded in this pilot')
  require(not any(k in row for k in ('official','photo','party','slogan','email')),'No personal or campaign fields')
 lookup=[]
 for lgu in sorted(lgus,key=lambda l:(l['province'] or '',l['lgu'])):
  offices=[r for r in rows if r['psgc']==lgu['psgc']]
  lookup.append(dict(lgu=lgu['lgu'],province=lgu['province'],psgc=lgu['psgc'],
   offices=[r['id'] for r in offices],coverage='partial' if offices else 'not_verified',
   subtype_coverage={s:('partial' if any(r['sub']==s for r in offices) else 'not_verified') for s in SUBS},
   published_service_count=sum(r['svc']=='published' for r in offices),
   mapped_count=sum(r['x'] is not None for r in offices),
   note='Partial office listing; eligibility remains subject to office assessment.' if offices else 'No office verified in this extract. This does not mean assistance is unavailable.'))
 from phone_normalize import enrich
 for row in rows:
  apply_coordinate_fix(row)
  from nhfr.overlay import apply_pin
  apply_pin(row)
  enrich(row)
 precision={'p':sum(r['pr']=='p' for r in rows),'a':sum(r['pr']=='a' for r in rows),'null':sum(r['pr'] is None for r in rows)}
 covered=sum(bool(l['offices']) for l in lookup)
 meta=dict(type='assist-local',title='Local financial-assistance offices',
  source_name="Official LGU service pages and Citizen's Charters; cached PSGC-derived pilot list; OpenStreetMap",
  source_url=[s['url'] for s in sources],published=None,extracted='2026-12-03',
  license_note='Official factual office/service extracts only; no blanket bulk-reuse license verified and no HTML/PDF snapshots redistributed. OpenStreetMap geocoding: © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright. See source audit for checksums and limitations.',
  coverage=f'Partial pilot: NCR, Pampanga (including Angeles), and Bulacan. {len(rows)} offices in {covered} of 63 LGUs; all 63 have lookup rows. One mapped office; nine lookup-only offices. District-office medical assistance remains unconfirmed.',
  count=len(rows),precision_counts=precision,notice=NOTICE,
  subtype_counts={s:sum(r['sub']==s for r in rows) for s in SUBS},
  coverage_status='partial',pilot_lgu_count=63,lgus_with_offices=covered,
  published_service_count=sum(r['svc']=='published' for r in rows),
  missing_value_label='Not published.',
  published_note='Multiple documents and undated live pages: no single publication date. Exact document dates are null when not published; URL upload dates are not substituted.',
  location_note='loc_verified describes official office-address evidence. Only records with nonnull x,y may be mapped. Do not infer a city-hall pin, distance, or desk entrance from an LGU name.')
 return {'assist-local.json':{'meta':meta,'records':rows,'lookup':lookup},
         'assist-local-index.json':[[r['id'],r['n'],r['c'],'assist-local',r['p'],r['r'],r['a']] for r in rows]}

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args()
 outputs=build();stale=[]
 for name,payload in outputs.items():
  expected=json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False)+'\n';path=OUT/name
  if args.check:
   if not path.exists() or path.read_text()!=expected:stale.append(str(path.relative_to(ROOT)))
  else:
   OUT.mkdir(parents=True,exist_ok=True);path.write_text(expected)
 if stale:raise SystemExit('Stale generated data: '+', '.join(stale))
 print(('Checked' if args.check else 'Built')+f" {len(outputs['assist-local.json']['records'])} offices; 63 lookup rows; 1 precise pin")

if __name__=='__main__':main()
