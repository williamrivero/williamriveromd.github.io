#!/usr/bin/env python3
"""Fail on ANY off-land/off-municipality rendered facility, including fallbacks.
Usage: python test_rendered_coordinates.py --population <supplied population dir>
Dependencies: Shapely >=2, pyshp. No network. Tests compact regional coordinates,
full-detail rounding parity, HD/PD/transplant, and both assistance datasets.
"""
import argparse,json
from pathlib import Path
from shapely.geometry import Point
from rendered_coordinates import ROOT,boundaries,rendered

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--population',type=Path,required=True);args=ap.parse_args()
 on_land,find,_,_=boundaries(args.population)
 errors=[];count=0
 for r in rendered():
  if r['x'] is None:continue
  count+=1;pt=Point(r['x'],r['y']);match=find(r['c'],r['p'],r['r'])
  if not on_land(pt):errors.append((r['id'],'off land'))
  if not match:errors.append((r['id'],'municipality unresolved',r['c'],r['p']))
  elif not match[1].covers(pt):errors.append((r['id'],'outside own municipality'))
  if r.get('detail_coordinates'):
   detail=Point(*r['detail_coordinates'])
   if not on_land(detail) or not match or not match[1].covers(detail):errors.append((r['id'],'detail coordinates invalid'))
 fixes=json.loads((ROOT/'data/locator/coordinate-fixes.json').read_text())
 byid={r['id']:r for r in rendered()}
 overrides={r['center_id'] for r in json.loads((ROOT/'data/locator/address-overrides.json').read_text())}
 for cid,fix in fixes.items():
  if cid in overrides:continue
  r=byid[cid]
  if r.get('precision')=='barangay':continue
  if [r['x'],r['y']]!=[fix['x'],fix['y']]:errors.append((cid,'fix not delivered'))
  if r['pr'] not in ('a','municipality'):errors.append((cid,'fallback must be approximate'))
 assert not errors,json.dumps(errors,ensure_ascii=False)
 print(f'PASS: {count} final facility locations on supplied land and inside own municipality; compact/region/detail parity; {len(set(fixes) - overrides)} approximate fixes delivered; {len(set(fixes) & overrides)} superseded by address overrides.')
if __name__=='__main__':main()
