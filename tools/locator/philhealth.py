"""Shared PhilHealth service build; official-only ingestion is in import_philhealth.py."""
import json
from pathlib import Path
from collections import Counter
from compact import outputs
from coordinate_fixes import apply_coordinate_fix
from check_address_overrides import load_overrides, apply_address, optional_ids
from build_locator_data import tcase
ROOT=Path(__file__).resolve().parents[2]
COPY='TB screening and treatment through PhilHealth TB-DOTS. TB checks are part of transplant evaluation, and people on dialysis are at higher risk of TB.'

def build(kind):
 d=ROOT/'data/locator'/kind
 records=json.loads((d/'official-records.json').read_text())
 known=optional_ids()|{r['id'] for r in records}|set(json.loads((ROOT/'data/locator/id_map.json').read_text()).values())
 addresses=load_overrides(known)
 for r in records:
  apply_coordinate_fix(r)
  r['source_spelling']={k:r.get(k) for k in ('n','a','c','p','r','phone','email')}
  for k in ('n','a','c','p','r'):r[k]=tcase(r[k]) if r.get(k) else None
  apply_address(r,addresses)
  from nhfr.overlay import apply_pin
  apply_pin(r)
  for k in ('phone','email'):
   if str(r.get(k) or '').strip().lower() in ('none','n/a','na','-'):r[k]=None
 from phone_normalize import enrich
 for r in records:enrich(r)
 counts=Counter(r['pr'] for r in records)
 meta=dict(type=kind,title='PhilHealth '+{'yakap':'YAKAP','gamot':'GAMOT','tbdots':'TB-DOTS'}[kind]+' providers',source_name='PhilHealth accredited provider list',source_url='https://www.philhealth.gov.ph/partners/providers/facilities/accredited/'+{'yakap':'YAKAP.pdf','gamot':'GAMOT.pdf','tbdots':'DOTS_093026.pdf'}[kind],published='2026-09-30',extracted='2026-12-03',count=len(records),precision_counts={str(k) if k is not None else 'null':v for k,v in counts.items()},coverage='Nationwide official source records; approximate pins are municipality land interior points, not facility entrances.',license_note='PhilHealth educational reproduction; boundary attribution and address provenance retained per record.')
 if kind=='tbdots':meta['copy']=COPY
 return {**outputs(kind,records,meta),kind+'.json':dict(meta=meta,records=records),kind+'-index.json':dict(meta=meta,records=[[r['id'],r['n'],r['c'],kind,r['p'],r['r'],r['a'],r.get('old_names',[]),r.get('barangay',''),r.get('zip','')] for r in records])}
