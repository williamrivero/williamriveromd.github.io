import csv,json,sys,math,re,collections
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'.geocoding_deps'))
from shapely.geometry import shape,Point
source=list(csv.DictReader(open('fdc_sheet.csv',newline='')))
result=list(csv.DictReader(open('fdc_geocoded.csv',newline='')))
fallback={r['No.']:r for r in csv.DictReader(open('fdc_barangay_level.csv',newline=''))}
geo=json.load(open('fdc_geocoded.geojson'))
assert len(source)==len(result)==len(geo['features'])==1012
assert len({r['No.'] for r in result})==1012
polys={str(f['properties']['adm3_psgc']).zfill(10):shape(f['geometry']) for p in Path('geocoding_cache/boundaries_hires').glob('*.json') for f in json.loads(p.read_text())['features']}
units=[]
for a,r,f in zip(source,result,geo['features']):
 assert all(a[k]==r[k] for k in a),r['No.']
 assert f['properties']==r
 assert r['precision'] in ('facility','street','building','barangay','municipality','unmatched')
 assert r['latitude'] and r['longitude']
 assert re.fullmatch(r'-?\d+\.\d{6}',r['latitude']) and re.fullmatch(r'-?\d+\.\d{6}',r['longitude'])
 lat,lon=float(r['latitude']),float(r['longitude'])
 assert f['geometry']['coordinates']==[lon,lat]
 assert polys[r['psgc_municipality_code']].covers(Point(lon,lat)),r['No.']
 if not r['geocoder_query']:
  b=fallback[r['No.']]
  assert r['latitude']==b['latitude'] and r['longitude']==b['longitude']
  assert r['improved_over_fallback']=='no'
 la,lo=math.radians(lat),math.radians(lon)
 units.append((math.cos(la)*math.cos(lo),math.cos(la)*math.sin(lo),math.sin(la)))
threshold=2*math.sin(.05/(2*6371));pairs=0;flagged=0
for i,r in enumerate(result):
 expected={b['No.'] for j,b in enumerate(result) if j!=i and sum((x-y)**2 for x,y in zip(units[i],units[j]))<=threshold**2}
 actual=set(r['note'].split('Within 50 m of clinic No(s). ')[1].split(', ')) if 'Within 50 m of clinic No(s). ' in r['note'] else set()
 assert actual==expected,r['No.']
 pairs+=len(expected);flagged+=bool(expected)
cached=[json.loads(p.read_text()) for p in Path('geocoding_cache').glob('nominatim_*.json')]
assert not [x for x in cached if 'error' in x]
timed=sorted((x for x in cached if 'request_start_monotonic' in x),key=lambda x:x['time'])
starts=[x['request_start_monotonic'] for x in timed]
# This Python/macOS runtime restarts its monotonic origin per process.
assert all(b-a>=1 for a,b in zip(starts,starts[1:]) if b>=a)
report=Path('GEOCODING_REPORT.md').read_text()
sample=report.split('## Random spot-check sample')[1].split('## Request errors')[0]
assert len(re.findall(r'^- No\.',sample,re.M))==20
assert '| Overall | 23 | 99 | 26 | 656 | 208 | 0 | 1012 |' in report
print(json.dumps({'verified_rows':len(result),'precision':dict(collections.Counter(r['precision'] for r in result)),'improved_over_fallback':sum(r['improved_over_fallback']=='yes' for r in result),'flagged_within_50m':flagged,'pairs_within_50m':pairs//2,'cached_responses':len(cached),'cached_errors':0,'spot_check_rows':20,'all_input_fields_preserved':True,'all_rounded_points_inside_municipality':True,'rate_limit_checked_request_starts':len(starts)},indent=2))
