#!/usr/bin/env python3
"""Audit FINAL map coordinates; --fix writes reviewed inputs, then rebuild separately.
Requires Shapely 2 and pyshp. All work is offline. Report destination is explicit.
"""
import argparse, collections, csv, json
from pathlib import Path
from shapely.geometry import Point
from shapely.ops import unary_union, polylabel
from rendered_coordinates import ROOT, boundaries, rendered

def inspect(population, fix=False):
 on_land,find,landparts,tree=boundaries(population)
 counts=collections.Counter();fixed=collections.Counter();unresolved=[];changes=[];anchors={};candidates=[]
 path=ROOT/'data/locator/coordinate-fixes.json'
 overrides=json.loads(path.read_text()) if path.exists() else {}
 for r in rendered():
  if r['x'] is None:continue
  counts.update(r['types']);pt=Point(r['x'],r['y']);match=find(r['c'],r['p'],r['r'])
  if not match:
   unresolved.append(dict(id=r['id'],city=r['c'],province=r['p'],on_land=on_land(pt)));continue
  props,g=match
  detail=Point(*r['detail_coordinates']) if r.get('detail_coordinates') else pt
  valid=on_land(pt) and g.covers(pt) and on_land(detail) and g.covers(detail)
  approximate=r['pr'] in ('a','municipality')
  parts=list(g.geoms) if g.geom_type=='MultiPolygon' else [g]
  largest=max(parts,key=lambda p:p.area)
  # A representative_point on a MultiPolygon can select a tiny remote islet.
  # Keep uncertain municipality anchors on its principal land component instead.
  detached=approximate and valid and not largest.covers(pt)
  if r['id']=='yk-2130':
   component=next((p for p in parts if p.covers(pt)),None)
   candidates.append(dict(id=r['id'],name=r['n'],city=r['c'],old_lon=r['x'],old_lat=r['y'],on_supplied_land=on_land(pt),component_area_degrees2=component.area if component is not None else None,largest_area_degrees2=largest.area,explanation='Approximate Cagayancillo fallback on a detached islet west of Negros; polygon containment passes. No source/compact drift beyond five-decimal rounding. Identification from iPad remains tentative without its selected ID.'))
  if valid and not detached:continue
  code=props['adm3_pcode']
  if code not in anchors:
   safe=unary_union([g.intersection(landparts[i]) for i in tree.query(g)])
   pieces=list(safe.geoms) if hasattr(safe,'geoms') else [safe]
   polygon=max((p for p in pieces if p.geom_type=='Polygon'),key=lambda p:p.area)
   point=polylabel(polygon,tolerance=0.00001)
   xy=[round(point.x,5),round(point.y,5)]
   assert g.covers(Point(*xy)) and on_land(Point(*xy)), ('Rounded fallback invalid',code)
   anchors[code]=xy
  x,y=anchors[code]
  kind='detached_islet_to_principal_land_surface' if detached else 'off_land_point_on_surface' if not on_land(pt) else 'outside_municipality_point_on_surface'
  changes.append(dict(id=r['id'],type=';'.join(r['types']),name=r['n'],old_lat=r['y'],old_lon=r['x'],new_lat=y,new_lon=x,fix_kind=kind,reason='Approximate pole of inaccessibility on principal municipality land polygon',municipality_code=code))
  fixed.update(r['types'])
  if fix:overrides[r['id']]=dict(x=x,y=y,precision='approximate',municipality_code=code,fix_kind=kind)
 if fix:path.write_text(json.dumps(overrides,ensure_ascii=False,indent=2)+'\n')
 return dict(checked=dict(counts),fixed=dict(fixed),unresolved=unresolved,changes=changes,negros_candidate=candidates)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--population',type=Path,required=True);ap.add_argument('--reports',type=Path,required=True);ap.add_argument('--fix',action='store_true');args=ap.parse_args()
 result=inspect(args.population,args.fix);args.reports.mkdir(parents=True,exist_ok=True)
 # Preserve the earlier Round 4 corrections and add an explicit fix-kind column.
 previous=Path.home()/'Downloads/Dialysis Locator/perf/codex/fixed-coordinates.csv'
 history=args.reports/'fixed-coordinates.csv'
 previous=history if history.exists() else previous
 old=list(csv.DictReader(previous.open())) if previous.exists() else []
 for r in old:r.setdefault('fix_kind','prior_round4_municipality_fallback')
 fields=['id','type','name','old_lat','old_lon','new_lat','new_lon','fix_kind','reason','municipality_code']
 with (args.reports/'fixed-coordinates.csv').open('w',newline='') as f:
  events={tuple(str(r.get(k,'')) for k in ('id','old_lat','old_lon','new_lat','new_lon')):r for r in old+result['changes']}
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(events.values())
 (args.reports/'final-coordinate-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps(result,ensure_ascii=False))
if __name__=='__main__':main()
