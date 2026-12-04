import sys,os,csv,json,time,hashlib,urllib.request,urllib.parse,urllib.error,re,math,random,collections,difflib
from pathlib import Path
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT);sys.path.insert(0,str(ROOT/'.geocoding_deps'))
from shapely.geometry import shape,Point
from shapely.ops import unary_union
CACHE=ROOT/'geocoding_cache';CACHE.mkdir(exist_ok=True)
UA='RenalCareMatters-DialysisGeocoding/1.0 (admin@renalcarematters.com)'
def fetch(url,path):
 if path.exists():return json.loads(path.read_text())
 req=urllib.request.Request(url,headers={'User-Agent':UA})
 with urllib.request.urlopen(req,timeout=60) as r: data=r.read()
 tmp=path.with_suffix('.tmp');tmp.write_bytes(data);tmp.replace(path)
 return json.loads(data)
rows=list(csv.DictReader(open('fdc_sheet.csv',newline='')));fb={r['No.']:r for r in csv.DictReader(open('fdc_barangay_level.csv',newline=''))}
polys={}
for boundary_path in sorted((CACHE/'boundaries_hires').glob('*.json')):
 d=json.loads(boundary_path.read_text())
 for f in d['features']:
  p=f['properties'];polys[str(p['adm3_psgc']).zfill(10)]=shape(f['geometry'])
print('Boundaries loaded',len(polys),flush=True)
# Manila districts may use submunicipality PSGC codes; their municipality is Manila.
manila=[g for k,g in polys.items() if k.startswith('13806')]
last=0;calls=0;errors=[];rejections=[];audit=[]
def search(q):
 global last,calls
 params={'q':q,'format':'jsonv2','limit':5,'countrycodes':'ph','addressdetails':1,'extratags':1,'namedetails':1}
 url='https://nominatim.openstreetmap.org/search?'+urllib.parse.urlencode(params)
 path=CACHE/('nominatim_'+hashlib.sha256(url.encode()).hexdigest()+'.json')
 if path.exists():
  d=json.loads(path.read_text())
  if 'error' in d:errors.append((q,d['error']))
  return d.get('results',[])
 time.sleep(max(0,1.1-(time.monotonic()-last)));last=time.monotonic()
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=40) as res:
   raw=res.read().decode();status=res.status
  results=json.loads(raw);d={'query':q,'url':url,'status':status,'results':results,'raw':raw,'time':time.time(),'request_start_monotonic':last}
 except Exception as e:
  status=getattr(e,'code',None);raw=e.read().decode(errors='replace') if hasattr(e,'read') else ''
  d={'query':q,'url':url,'status':status,'error':str(e),'raw':raw,'results':[],'time':time.time(),'request_start_monotonic':last};errors.append((q,str(e)))
  if status in (403,429):
   path.write_text(json.dumps(d));raise RuntimeError('Service refused requests; stopped to respect policy: '+str(e))
 path.write_text(json.dumps(d));calls+=1
 return d['results']
def norm(s):return re.findall(r'[a-z0-9]+',s.lower())
def nameok(a,b):
 generic={'inc','corporation','corp','center','centre','dialysis','hemodialysis','clinic','medical','and','the','co','health','care','laboratory','diagnostic','hospital'}
 aa=set(norm(a))-generic;bb=set(norm(b))-generic
 return bool(aa and bb and (len(aa&bb)/len(aa)>=.6 or difflib.SequenceMatcher(None,' '.join(sorted(aa)),' '.join(sorted(bb))).ratio()>=.8))
def streetmatch(source,hit):
 import unicodedata
 def words(t):
  t=unicodedata.normalize('NFKD',t).encode('ascii','ignore').decode().lower()
  stop={'street','st','avenue','ave','av','road','rd','boulevard','blvd','highway','hwy','drive','dr','extension','ext','extn','national','mahar','city','brgy','barangay','poblacion','philippines','zone','purok','sitio'}
  return {x for x in re.findall(r'[a-z]+',t) if len(x)>1 and x not in stop}
 road=hit.get('address',{}).get('road','')
 if not road and hit.get('category')=='highway':road=hit.get('name','')
 a,b=words(source),words(road)
 road_ok=bool(b and len(a&b)/len(b)>=.5)
 if hit.get('addresstype') in ('house','building') or hit.get('category')=='building':
  # Named buildings must be explicitly present in the source, or have a matching road address.
  building_ok=nameok(source,hit.get('name',''))
  return road_ok or building_ok
 return road_ok
def hav(a,b):
 la,lo,lb,lob=map(math.radians,[a[0],a[1],b[0],b[1]]);return 6371*2*math.asin(min(1,math.sqrt(math.sin((lb-la)/2)**2+math.cos(la)*math.cos(lb)*math.sin((lob-lo)/2)**2)))
rank={'unmatched':0,'municipality':1,'barangay':2,'building':3,'street':3,'facility':4}
out=[]
for ix,r in enumerate(rows):
 f=fb[r['No.']];code=f['psgc_municipality_code'];poly=polys.get(code);notes=[]
 if poly is None and code.startswith('13806') and manila:poly=unary_union(manila);notes.append('Manila city union used for district code')
 if poly is not None and not poly.is_valid:poly=poly.buffer(0)
 baseprec=f['precision'] if f['precision'] in rank else ('barangay' if 'district' in f['precision'] else 'municipality')
 if f['precision']=='submunicipality':notes.append('Offline baseline was a Manila district point; district precision conservatively normalized to municipality')
 best=None
 if poly is not None and f['latitude'] and f['longitude']:
  pt=Point(float(f['longitude']),float(f['latitude']))
  if poly.covers(pt):best=(float(f['latitude']),float(f['longitude']),baseprec,'',f['municipality_matched']+'; '+f['barangay_matched']);notes.append('Retained supplied offline fallback unless improved')
  else:rejections.append((r['No.'],'offline fallback',f['latitude'],f['longitude'],'outside municipality polygon'))
 else:notes.append('No matching municipality polygon available')
 loc=', '.join(dict.fromkeys([r['Municipality'],r['Province / City'],'Philippines']))
 queries=[('facility',r['Facility']+', '+loc),('street',r['Street']+', '+loc)]
 # Extract named buildings rather than treating their centroid as a street address.
 for part in re.split(r'[,;]',r['Street']):
  if re.search(r'\b(mall|building|bldg|plaza|tower|hospital|arcade|square)\b',part,re.I):queries.append(('building',part.strip()+', '+loc))
 if rank.get(baseprec,0)<2 or best is None:
  m=re.search(r'\b(?:BRGY\.?|BARANGAY)\s+([^,;]+)',r['Street'],re.I)
  if m:queries.append(('barangay','Barangay '+m.group(1).strip()+', '+loc))
  queries.append(('municipality',loc))
 for level,q in queries:
  if best and rank[level]<=rank[best[2]]:continue
  if poly is None:break
  for hit in search(q):
   typ=hit.get('type','');cat=hit.get('category','');addr=hit.get('addresstype','');name=hit.get('name','')
   allowed=False
   if level=='facility':allowed=(typ in ('clinic','hospital','doctors','dialysis','healthcare') or cat=='healthcare' or hit.get('extratags',{}).get('healthcare') in ('dialysis','clinic','hospital')) and nameok(r['Facility'],name)
   elif level=='street':allowed=addr in ('house','building','road','street') or cat=='highway' and typ in ('residential','tertiary','secondary','primary','service','unclassified','pedestrian','living_street')
   elif level=='building':allowed=(addr in ('building','house') or cat=='building' or typ in ('mall','hospital','commercial','retail')) and nameok(q.split(',')[0],name)
   elif level=='barangay':allowed=addr in ('suburb','quarter','village','neighbourhood','barangay') or hit.get('place_rank') in (19,20,21,22)
   else:allowed=addr in ('city','town','municipality','administrative') and hit.get('place_rank',99)<=18
   if level=='street' and allowed:allowed=streetmatch(r['Street'],hit)
   if not allowed:continue
   lat,lon=float(hit['lat']),float(hit['lon'])
   if not poly.covers(Point(lon,lat)):
    rejections.append((r['No.'],q,lat,lon,hit.get('display_name','')));continue
   best=(lat,lon,level,q,hit.get('display_name',''));break
  if best and best[2]==level:break
 if best:
  lat,lon,prec,q,display=best;cent=poly.centroid;dist=hav((lat,lon),(cent.y,cent.x))
  # Verify the coordinates that will actually be written after rounding.
  if not poly.covers(Point(round(lon,6),round(lat,6))):best=None;notes.append('Rounded point failed polygon validation')
 if not best:lat=lon=dist=None;prec='unmatched';q=display=''
 record=dict(r,latitude=f'{lat:.6f}' if lat is not None else '',longitude=f'{lon:.6f}' if lon is not None else '',precision=prec,geocoder_query=q,geocoder_display_name=display,distance_to_municipality_centroid_km=f'{dist:.3f}' if dist is not None else '',note='; '.join(notes),improved_over_fallback='yes' if rank[prec]>rank[baseprec] else 'no',psgc_municipality_code=code)
 out.append(record)
 (CACHE/'progress.json').write_text(json.dumps({'completed':len(out),'total':len(rows),'requests_this_run':calls,'precision':dict(collections.Counter(x['precision'] for x in out))}))
 if ix%10==0:print('Progress',ix+1,'/',len(rows),'requests',calls,collections.Counter(x['precision'] for x in out),flush=True)
# Pairwise 50 m coincidence flags, including legitimate colocations.
for i,a in enumerate(out):
 if not a['latitude']:continue
 near=[]
 for j,b in enumerate(out):
  if i!=j and b['latitude'] and hav((float(a['latitude']),float(a['longitude'])),(float(b['latitude']),float(b['longitude'])))<=.05:near.append(b['No.'])
 if near:a['note']+='; Within 50 m of clinic No(s). '+', '.join(near)
with open('fdc_geocoded.csv','w',newline='') as h:
 w=csv.DictWriter(h,fieldnames=list(out[0]));w.writeheader();w.writerows(out)
features=[{'type':'Feature','geometry':{'type':'Point','coordinates':[float(r['longitude']),float(r['latitude'])]} if r['latitude'] else None,'properties':r} for r in out]
Path('fdc_geocoded.geojson').write_text(json.dumps({'type':'FeatureCollection','features':features},ensure_ascii=False))
levels=['facility','street','building','barangay','municipality','unmatched'];counts=collections.Counter(r['precision'] for r in out)
report=['# Geocoding report','',f'Input: {len(rows)} clinics. All input columns preserved. Improved over fallback: {sum(r["improved_over_fallback"]=="yes" for r in out)}.','', '## Precision counts','', '| Region | '+' | '.join(levels)+' | Total |','|---|'+'---:|'*7]
for region in ['Overall']+sorted(set(r['Region (standard)'] for r in out)):
 subset=out if region=='Overall' else [r for r in out if r['Region (standard)']==region];c=collections.Counter(r['precision'] for r in subset)
 report.append('| '+region+' | '+' | '.join(str(c[k]) for k in levels)+f' | {len(subset)} |')
report+=['','## Method and limitations','','Nominatim searches used one thread and a minimum 1.1-second interval between request starts, with User-Agent '+UA+'. Every response, including empty/error responses, is cached by request URL in geocoding_cache. Cached requests are never repeated on restart. Facility names and healthcare types were screened; address searches required address/street-level results and a matching road or building name. Points were checked against the PSGC municipality polygon associated with the supplied fallback code, including after six-decimal rounding. Municipality centroids are geometric polygon centroids; distances are great-circle distances.','', 'Boundaries: https://github.com/faeldon/philippines-json-maps, release v1.1.1, PSGC 2026-3q, geojson-hires.zip, provdists (10% vertex retention; archive SHA-256 verified against release SHA256SUMS). These are generalized boundaries, not survey boundaries, and cannot guarantee 100 m accuracy near borders. Offline barangay/district/municipality points represent areas, not verified clinic positions. Street results may represent a whole road rather than a street number. The supplied fallback was retained where no strictly finer accepted result was found. Manila district precision is documented in row notes.','', 'OpenStreetMap contributors, ODbL: https://www.openstreetmap.org/copyright . Nominatim policy: https://operations.osmfoundation.org/policies/nominatim/ . Boundary files and raw search responses are retained locally for audit.','',f'Clinics with another point within 50 m: {sum("Within 50 m" in r["note"] for r in out)}. Other clinic IDs are listed in each row note.','', '## Unmatched rows','']
report += [f'- {r["No."]}: {r["Facility"]} — {r["Municipality"]}; {r["note"]}' for r in out if r['precision']=='unmatched'] or ['None.']
report+=['','## Validation rejections','',f'{len(rejections)} rejected candidates.','']
report += [f'- No. {n}: ({lat}, {lon}), query/source: {q}; outside municipality polygon. {display}' for n,q,lat,lon,display in rejections]
report+=['','## Random spot-check sample','', 'Seed 20261202; facility and street matches only.','']
pool=[r for r in out if r['precision'] in ('facility','street')]
for r in random.Random(20261202).sample(pool,min(20,len(pool))):report.append(f'- No. {r["No."]}: **{r["Facility"]}** ({r["precision"]}; {r["latitude"]}, {r["longitude"]}) — {r["geocoder_display_name"]}; query: {r["geocoder_query"]}')
report+=['','## Request errors','']+([f'- {q}: {e}' for q,e in errors] or ['None.'])
report += ['', '## Cache audit', '', f'Unique cached Nominatim responses: {len(list(CACHE.glob("nominatim_*.json")))}. Municipality polygon files: {len(list((CACHE/"boundaries_hires").glob("*.json")))}. All processing and outputs stayed within this folder. No paid APIs were used.']
Path('GEOCODING_REPORT.md').write_text('\n'.join(report)+'\n')
print('DONE',dict(counts),flush=True)
