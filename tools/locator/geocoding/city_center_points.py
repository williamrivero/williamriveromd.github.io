"""City-center update; reuse side-effect-free helpers from geocode_fdc.py."""
import ast,csv,json,sys,time,hashlib,urllib.request,urllib.parse,urllib.error,re,math,random,collections,difflib,os
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'.geocoding_deps'))
from shapely.geometry import shape,Point
from shapely.ops import unary_union
CACHE=ROOT/'geocoding_cache'
UA='RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com)'
source=ast.parse((ROOT/'geocode_fdc.py').read_text())
exec(compile(ast.Module(body=[n for n in source.body if isinstance(n,ast.FunctionDef)],type_ignores=[]),'geocode_fdc.py','exec'))
last=0;calls=0;errors=[]
rows=list(csv.DictReader(open(ROOT/'fdc_geocoded.csv',newline='')))
original={r['No.']:dict(r) for r in rows}
corrections=list(csv.DictReader(open(ROOT/'location_corrections.csv',newline='')))
byid={r['No.']:r for r in rows}
for c in corrections:
 r=byid[c['No.']]
 assert r['Facility']==c['Facility']
 r['note']+='; '+c['tag']
 if c['action']=='move':
  for k in ('latitude','longitude','precision'):r[k]=c[k]
  r['point_source']='supplied correction'
  r['geocoder_query']='location_corrections.csv, No. '+c['No.']
  r['geocoder_display_name']=c['tag']
polys={};names={}
for p in sorted((CACHE/'boundaries_hires').glob('*.json')):
 for f in json.loads(p.read_text())['features']:
  code=str(f['properties']['adm3_psgc']).zfill(10);g=shape(f['geometry']);polys[code]=g if g.is_valid else g.buffer(0);names[code]=f['properties']
print('Boundary example',next(iter(names.values())),flush=True)

def polygon(code):
 if code in polys:return polys[code]
 if code.startswith('13806'):return unary_union([g for k,g in polys.items() if k.startswith('13806')])

def valid(hit,poly):
 return poly is not None and poly.covers(Point(round(float(hit['lon']),6),round(float(hit['lat']),6)))

def poblacion_search(q):
 global last,calls
 params={'q':q,'format':'jsonv2','limit':5,'countrycodes':'ph','addressdetails':1,'extratags':1,'namedetails':1,'polygon_geojson':1}
 url='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(params)
 path=CACHE/('nominatim_'+hashlib.sha256(url.encode()).hexdigest()+'.json')
 if path.exists():return json.loads(path.read_text()).get('results',[])
 time.sleep(max(0,1.1-(time.monotonic()-last)));last=time.monotonic()
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=40) as res:raw=res.read().decode();status=res.status
  d={'query':q,'url':url,'status':status,'results':json.loads(raw),'raw':raw,'time':time.time(),'request_start_monotonic':last}
 except Exception as e:
  status=getattr(e,'code',None);d={'query':q,'url':url,'status':status,'results':[],'error':str(e),'time':time.time()};errors.append((q,str(e)))
  path.write_text(json.dumps(d))
  if status in (403,429):raise RuntimeError('Nominatim refused requests')
 path.write_text(json.dumps(d));calls+=1
 return d['results']

groups=collections.defaultdict(list)
for r in rows:
 if r['precision']=='municipality':groups[r['psgc_municipality_code']].append(r)
resolved={};unresolved=[]
for i,(code,group) in enumerate(groups.items(),1):
 r=group[0];poly=polygon(code)
 # Boundary name avoids source aliases and Manila district names.
 props=names.get(code,{})
 city=props.get('adm3_en') or r['Municipality']
 city=re.sub(r'\s*\([^)]*\)','',city).strip()
 city=re.sub(r'^City of ','',city,flags=re.I)
 city=re.sub(r'\bSTA\.','Santa',city,flags=re.I)
 city=re.sub(r'\bSTO\.','Santo',city,flags=re.I)
 province=r['Province / City'];base=re.sub(r'\s+City$','',city,flags=re.I)
 if code.startswith('13806'):city=base='Manila';poly=unary_union([g for k,g in polys.items() if k.startswith('13806')])
 found=None
 hall_queries=list(dict.fromkeys([f'{base} City Hall, {province}, Philippines',f'{base} Municipal Hall, {province}, Philippines',f'{base} Municipal Hall, Philippines',f'{base} City Hall, Philippines',f'{base} Town Hall, {province}, Philippines']))
 for q in hall_queries:
  for h in search(q):
   nm=h.get('name','').lower();typ=h.get('type','');tags=h.get('extratags') or {}
   city_words=set(norm(base))-{'city','of'}
   is_hall=(bool(re.search(r'\b(city|municipal|town) hall\b',nm)) or ((typ=='townhall' or tags.get('amenity')=='townhall') and city_words and city_words.issubset(set(norm(nm))))) and not re.search(r'\b(barangay|brgy)\b',nm)
   if is_hall and valid(h,poly):found=(h,'city hall',q);break
  if found:break
 if not found:
  for q in list(dict.fromkeys([f'{city}, {province}, Philippines',f'{base}, Philippines'])):
   for h in search(q):
    if h.get('osm_type')=='node' and h.get('category')=='place' and h.get('type') in ('city','town','municipality') and valid(h,poly):found=(h,'town place node',q);break
   if found:break
 if not found:
  q=f'Poblacion, {city}, {province}, Philippines'
  for h in poblacion_search(q):
   geom=h.get('geojson',{})
   if 'poblacion' not in h.get('name','').lower() or geom.get('type') not in ('Polygon','MultiPolygon'):continue
   g=shape(geom)
   if not g.is_valid:g=g.buffer(0)
   pt=g.representative_point();candidate=dict(h,lat=str(pt.y),lon=str(pt.x))
   if valid(candidate,poly):found=(candidate,'poblacion',q);break
 if found:
  h,kind,q=found;lat=f"{float(h['lat']):.6f}";lon=f"{float(h['lon']):.6f}"
  resolved[code]={'city':city,'province':province,'lat':lat,'lon':lon,'source':kind,'query':q,'display':h.get('display_name',''),'osm_type':h.get('osm_type'),'osm_id':h.get('osm_id')}
  for r in group:
   r.update(latitude=lat,longitude=lon,precision='city_center',point_source=kind,geocoder_query=q,geocoder_display_name=h.get('display_name',''))
   r['note']+=f'; Municipality fallback relocated to {kind} for {city}; rounded point validated inside PSGC {code}; area-level approximation, not clinic location'
 else:unresolved.append((code,city,province));print('UNRESOLVED',city,province,flush=True)
 print(i,'/',len(groups),city,found[1] if found else 'UNRESOLVED','requests',calls,flush=True)
 (CACHE/'city_center_progress.json').write_text(json.dumps({'resolved':resolved,'unresolved':unresolved,'completed':i,'requests':calls},ensure_ascii=False))

# Recalculate derived distances and proximity notes for the final coordinates.
for r in rows:
 r.setdefault('point_source','')
 if r['precision']=='city_center' or any(c['No.']==r['No.'] and c['action']=='move' for c in corrections):
  p=polygon(r['psgc_municipality_code'])
  if p is not None:r['distance_to_municipality_centroid_km']=f"{hav((float(r['latitude']),float(r['longitude'])),(p.centroid.y,p.centroid.x)):.3f}"
# Preserve all other row fields, including original proximity notes, per the handoff.
fields=list(original[rows[0]['No.']])+['point_source']
with open(ROOT/'fdc_geocoded_v2.csv','w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)
features=[{'type':'Feature','geometry':{'type':'Point','coordinates':[float(r['longitude']),float(r['latitude'])]} if r['latitude'] else None,'properties':r} for r in rows]
(ROOT/'fdc_geocoded_v2.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False))
counts=collections.Counter(r['precision'] for r in rows)
report=['# City-center update report','',f'Input and output: {len(rows):,} clinics. Input municipality rows: 208 across 130 PSGC codes. Applied corrections first; {sum(len(g) for g in groups.values())} remaining municipality rows across {len(groups)} areas were candidates. Relocated {sum(r["precision"]=="city_center" for r in rows)} rows in {len(resolved)} areas.','', '## Counts by precision','','| Precision | Rows |','|---|---:|']
report += [f'| {k} | {v} |' for k,v in sorted(counts.items())]
report += ['','## Relocated cities and municipalities','','Coordinates are latitude, longitude. One line per distinct original point within each PSGC area. Distances use the existing great-circle helper.','','| City / municipality | Province / city | PSGC | Clinic rows | Old point | New point | Moved km | Source |','|---|---|---|---:|---|---|---:|---|']
for code,d in resolved.items():
 oldpoints=collections.Counter((original[r['No.']]['latitude'],original[r['No.']]['longitude']) for r in groups[code])
 for old,n in oldpoints.items():
  dist=hav(tuple(map(float,old)),(float(d['lat']),float(d['lon'])))
  report.append(f'| {d["city"]} | {d["province"]} | {code} | {n} | {old[0]}, {old[1]} | {d["lat"]}, {d["lon"]} | {dist:.3f} | {d["source"]} |')
report+=['','## Unresolved areas','']+([f'- {city}, {prov} ({code}); original municipality coordinates retained.' for code,city,prov in unresolved] or ['None.'])
report+=['','## Six supplied corrections','']
for c in corrections:
 r=byid[c['No.']];assert c['tag'] in r['note']
 report.append(f'- No. {c["No."]}, {c["Facility"]}: {c["action"]}; final {r["precision"]} at {r["latitude"]}, {r["longitude"]}. Tag appended verbatim: {c["tag"]}')
report+=['','## Validation and method','','Reused search, hav, and other helper definitions from geocode_fdc.py without running its original batch. Reused geocoding_cache and the same PSGC high-resolution boundaries. Nominatim requests were sequential, at least 1.1 seconds apart, with User-Agent '+UA+'. Every response is cached by URL, including empty/error responses. Hall searches precede place-node searches, followed by a Poblacion polygon representative point. Only city/town/municipality place nodes qualify for the node fallback. All relocated city-center points pass municipality coverage validation after six-decimal rounding. Manila district codes use the same Manila polygon union convention as the original helper. Supplied move corrections are applied exactly even if boundary validation differs.','', 'Rows at barangay level or better are unchanged except the explicitly supplied corrections and the added point_source column. Existing proximity notes are historical from v1 and were preserved; they were not recomputed. City centers are area-level approximations, not verified clinic locations. Distance-to-centroid fields were recomputed for relocated and corrected rows.','',f'New Nominatim requests this run: {calls}. Cached responses reused whenever available.','', 'Boundary source: https://github.com/faeldon/philippines-json-maps (same release v1.1.1, PSGC 2026-3q files as v1). OpenStreetMap attribution: https://www.openstreetmap.org/copyright . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ .','', '## Request errors','']+([f'- {q}: {e}' for q,e in errors] or ['None.'])
(ROOT/'CITY_CENTER_REPORT.md').write_text('\n'.join(report)+'\n')
print('DONE',dict(counts),flush=True)
