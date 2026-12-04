"""Read actual map payloads and validate against the supplied offline boundaries."""
import collections, json, sys
from pathlib import Path
from shapely.geometry import Point, shape
from shapely import prepare
from shapely.ops import unary_union
from shapely.strtree import STRtree
import shapefile
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(Path(__file__).parent/'yakap'))
from geocode import norm, REGIONS

def load(p): return json.loads(p.read_text())

def boundaries(population):
 areas=load(population/'areas_full.geojson')['features'];landparts=[shape(f['geometry']).buffer(0) for f in areas];tree=STRtree(landparts);prepare(landparts)
 del areas
 def on_land(pt):return any(landparts[i].covers(pt) for i in tree.query(pt))
 municipalities=[]
 for sr in shapefile.Reader(str(population/'cod_ab/phl_admin3.shp')).iterShapeRecords():
  p=sr.record.as_dict();g=shape(sr.shape.__geo_interface__);g=g if g.is_valid else g.buffer(0)
  prepare(g)
  municipalities.append((p,g))
 city_index=collections.defaultdict(list)
 for p,g in municipalities:
  for name in {norm(p[k]) for k in ('adm3_name','adm3_name1','adm3_name2','adm3_name3') if p[k]}:city_index[name].append((p,g))
 def find(city,province,region=None):
  aliases={'BALIUAG':'BALIWAG','OZAMIS':'OZAMIZ','POZORUBIO':'POZORRUBIO','ZARAGOSA':'ZARAGOZA','GENERALMALVAREZ':'GENERALMARIANOALVAREZ'}
  n=norm(city or '');n=aliases.get(n,n);pn=norm(province or '')
  if pn=='MANILA':n='MANILA'
  alias_names={'ESPIRITU':'BANNA','CAGAYANDETAWITAWI':'MAPUN'}
  if pn=='ISABELA' and n=='MAGSAYSAY':n='DELFINALBANO'
  n=alias_names.get(n,n)
  candidates=city_index[n]
  region=(region or '').upper()
  allowed=REGIONS.get(region)
  if not allowed:
   for label,codes in REGIONS.items():
    if region.startswith(label+' ('):allowed=codes;break
   if region.startswith('NCR'):allowed={13}
   if region.startswith('CAR ('):allowed={14}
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
 return on_land, find, landparts, tree

def rendered():
 """Include the coordinates actually drawn, not just higher-precision sources."""
 d=ROOT/'kidney-care/data'
 fdc=load(next(d.glob('fdc.*.json')))
 for r in fdc['c']+fdc['z']:
  types=['hd'] if not r.get('z') else (['pd'] if 'pd' in r.get('zp',[]) else [])+(['transplant'] if any(k.startswith('kt') for k in r.get('zp',[])) else [])
  yield dict(r,c=r['m'],pr=r['q'],types=types)
 for kind in ('yakap','gamot','tbdots','hospitals','laboratories','blood','ambulance'):
  compact=load(d/kind/(kind+'-compact.json'));strings=compact['strings']
  first=load(d/kind/(kind+'-first.json'))
  assert first['regions']==compact['regions'] and first['details']==compact['details'], ('First manifest drift',kind)
  regions=[load(d/kind/name) for name in first['regions'].values()]
  region_rows={r[0]:(r,part['strings']) for part in regions for r in part['records']}
  details={r['id']:r for name in compact['details'] for r in load(d/kind/name)['records']}
  for r in compact['records']:
   regional,rs=region_rows[r[0]]
   assert r[:2]+r[5:]==regional[:2]+regional[5:] and [strings[i] if i is not None else None for i in r[2:5]]==[rs[i] if i is not None else None for i in regional[2:5]], ('Region/national coordinate drift',r[0])
   detail=details[r[0]]
   assert r[5:7]==[(detail[k] if detail.get('precision')=='barangay' else round(detail[k],5)) if detail[k] is not None else None for k in ('x','y')], ('Detail/compact drift',r[0])
   yield dict(id=r[0],n=r[1],c=strings[r[2]],p=strings[r[3]],r=strings[r[4]],x=r[5],y=r[6],pr=r[7],precision=detail.get('precision'),barangay_pcode=detail.get('barangay_pcode'),types=[kind],detail_coordinates=[detail['x'],detail['y']])
 for r in load(d/'assist-local/assist-local.json')['records']:
  yield dict(r,types=['assist-local'])
 manifest=load(d/'financial-assistance/manifest.json')
 for shard in manifest['shards']:
  for f in load(d/'financial-assistance'/shard['file'])['features']:
   p=f['properties'];x,y=f['geometry']['coordinates'];text=p['address'].lower().replace('metro manila','')
   city='Parañaque' if p['id']=='dswd-3' else None
   for candidate in ('Quezon City','Manila','Las Piñas','Navotas','Malabon','Parañaque','Valenzuela','Baguio City','Marikina','Caloocan','Mandaluyong','Pasay','Muntinlupa','Pasig','San Juan City','Taguig'):
    if candidate.lower() in text and city is None:city=candidate
   yield dict(id=p['id'],n=p['name'],c=city,p=None,r=None,x=x,y=y,pr=p['precision'],types=['financial-assistance'])
