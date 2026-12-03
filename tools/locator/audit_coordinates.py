#!/usr/bin/env python3
"""Offline Round 4 coordinate audit. Requires shapely and pyshp; no network.
HDX admin3 municipality polygons + PSA/HDX province/HUC land polygons.
Uncertain municipality matches are reported, never guessed.
"""
import argparse, collections, csv, importlib.util, json, sys
from pathlib import Path
from shapely.geometry import Point, shape
from shapely.ops import unary_union
from shapely.prepared import prep
from shapely.strtree import STRtree
import shapefile
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).parent/'yakap'))
from geocode import norm, REGIONS

def load(p): return json.loads(p.read_text())
def write(p,v): p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--population',type=Path,required=True);ap.add_argument('--reports',type=Path,required=True);args=ap.parse_args();args.reports.mkdir(parents=True,exist_ok=True)
 areas=load(args.population/'areas_full.geojson')['features'];landparts=[shape(f['geometry']).buffer(0) for f in areas];tree=STRtree(landparts)
 def on_land(pt):return any(landparts[i].covers(pt) for i in tree.query(pt))
 safe_cache={}
 municipalities=[]
 for sr in shapefile.Reader(str(args.population/'cod_ab/phl_admin3.shp')).iterShapeRecords():
  p=sr.record.as_dict();g=shape(sr.shape.__geo_interface__);g=g if g.is_valid else g.buffer(0)
  municipalities.append((p,g))
 city_index=collections.defaultdict(list)
 for p,g in municipalities:
  for name in {norm(p[k]) for k in ('adm3_name','adm3_name1','adm3_name2','adm3_name3') if p[k]}:city_index[name].append((p,g))
 def find(city,province,region=None):
  aliases={'BALIUAG':'BALIWAG','OZAMIS':'OZAMIZ'}
  n=norm(city or '');n=aliases.get(n,n);pn=norm(province or '')
  if pn=='MANILA':n='MANILA'
  alias_names={'ESPIRITU':'BANNA','CAGAYANDETAWITAWI':'MAPUN'}
  if pn=='ISABELA' and n=='MAGSAYSAY':n='DELFINALBANO'
  n=alias_names.get(n,n)
  candidates=city_index[n]
  allowed=REGIONS.get((region or '').upper())
  if pn=='BATANGAS':allowed={4}
  if pn=='SULU':allowed={9,19}
  if pn=='BASILAN':allowed={9,19}
  if n=='COTABATO':allowed={19}
  if allowed:
   candidates=[(p,g) for p,g in candidates if int(p['adm1_pcode'][2:]) in allowed]
  if pn==n and len(candidates)>1:
   cities=[(p,g) for p,g in candidates if 'city' in p['adm3_name'].lower()]
   if len(cities)==1:candidates=cities
  good=[(p,g) for p,g in candidates if pn in {norm(p['adm2_name']),norm(p['adm3_name'])} or (not pn and p['adm1_pcode']=='PH13')]
  return good[0] if len(good)==1 else candidates[0] if len(candidates)==1 else None
 fixes=[];unresolved=[];counts=collections.Counter();checked=collections.Counter()
 def audit(r,kind):
  if r.get('x') is None:return False
  checked[kind]+=1;pt=Point(r['x'],r['y']);match=find(r.get('c'),r.get('p'),r.get('r'));onland=on_land(pt)
  if not match:
   unresolved.append(dict(id=r['id'],type=kind,city=r.get('c'),province=r.get('p'),on_land=onland));return False
  p,g=match
  if onland and g.covers(pt):return False
  # Intersect with the more detailed national land mask; ensure the fallback
  # remains on land AND inside its municipality, even for coastal polygons.
  code=p['adm3_pcode']
  if code not in safe_cache:
   center=g.centroid
   if g.covers(center) and on_land(center):
    safe_cache[code]=g
   elif on_land(g.representative_point()):
    safe_cache[code]=g
   else:
    pieces=[g.intersection(landparts[i]) for i in tree.query(g)]
    safe=unary_union(pieces);safe_cache[code]=safe if not safe.is_empty else g
  safe=safe_cache[code]
  new=safe.centroid
  if not safe.covers(new) or not on_land(new):new=safe.representative_point()
  assert g.covers(new) and on_land(new), 'Fallback must be inside municipality and on land'
  oldx,oldy=r['x'],r['y'];r.update(x=round(new.x,7),y=round(new.y,7),pr='a')
  if not safe.covers(Point(r['x'],r['y'])):r.update(x=new.x,y=new.y)
  reason=('Outside land boundary; ' if not onland else '')+('outside stated municipality polygon; ' if not g.covers(pt) else '')+'municipality land centroid/interior fallback (approximate)'
  fixes.append([r['id'],kind,r.get('n'),oldy,oldx,r['y'],r['x'],reason]);counts[kind]+=1;return True
 yp=ROOT/'data/locator/yakap/records.json';yr=load(yp)
 for r in yr:audit(r,'yakap')
 write(yp,yr)
 spec=importlib.util.spec_from_file_location('gamot_build',ROOT/'tools/locator/gamot/build.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 gp=ROOT/'data/locator/gamot/geocodes.json';geos=load(gp)
 for row in load(ROOT/'data/locator/gamot/published-records.json'):
  key=mod.identity(row);r=dict(row,id='gm-'+key[:16],**{k:geos[key][k] for k in ('x','y','pr')})
  if audit(r,'gamot'):
   geos[key].update({k:r[k] for k in ('x','y','pr')});geos[key]['method']='HDX municipality land centroid/interior fallback; approximate; Round 4 polygon audit'
 write(gp,geos)
 lp=ROOT/'data/locator/assist-local/records.json';local=load(lp)
 for r in local:
  if audit(r,'assist-local'):r['coordinate_audit']='Municipality fallback; approximate'
 write(lp,local)
 # National offices have a separate GeoJSON schema and verified cached points.
 manifest=load(ROOT/'kidney-care/data/financial-assistance/manifest.json')
 national_overrides={}
 for shard in manifest['shards']:
  for f in load(ROOT/'kidney-care/data/financial-assistance'/shard['file'])['features']:
   p=f['properties'];x,y=f['geometry']['coordinates']
   # Explicit cities in the source address; Baclaran Victory Market is Paranaque.
   text=p['address'].lower().replace('metro manila','');city='Parañaque' if p['id']=='dswd-3' else None
   for candidate in ('Quezon City','Manila','Las Piñas','Navotas','Malabon','Parañaque','Valenzuela','Baguio City','Marikina','Caloocan','Mandaluyong','Pasay','Muntinlupa','Pasig','San Juan City','Taguig'):
    if candidate.lower() in text and city is None:city=candidate
   r=dict(id=p['id'],n=p['name'],c=city,p=None,r='NATIONAL CAPITAL REGION & RIZAL' if p['id']!='pcso-3' else 'CORDILLERA ADMINISTRATIVE REGION',x=x,y=y,pr='p')
   if audit(r,'financial-assistance'):
    national_overrides[r['id']]={k:r[k] for k in ('x','y','pr')}
 write(args.reports/'national-assistance-coordinate-review.json',national_overrides)
 with (args.reports/'fixed-coordinates.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['id','type','name','old_lat','old_lon','new_lat','new_lon','reason']);w.writerows(fixes)
 write(args.reports/'coordinate-audit.json',dict(checked=checked,fixed=counts,unresolved=unresolved,method='HDX admin3 exact normalized city/province; outside polygon OR off land. Polygon containment is stricter than the 25 km distance threshold. No tokens or network.'))
 print(json.dumps(dict(checked=checked,fixed=counts,unresolved=len(unresolved))))
if __name__=='__main__':main()
