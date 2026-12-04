"""Build the reviewed reference from a pinned PSA PSGC transcription.

Input /tmp/locator-psgc-areas.json: Tenasia/ph-psgc tag 2026-Q2, areas/*.json.
No coordinates or map-provider data are used. See SOURCES.md for allocation evidence.
"""
import argparse,csv,json,re,unicodedata,urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def key(v):
 s=unicodedata.normalize('NFD',v).encode('ascii','ignore').decode().lower()
 s=re.sub(r'\bgen\.?(?=\s)','general',s)
 return re.sub(r'\s+',' ',re.sub(r'\b(city|of|municipality|province)\b','',s)).strip()
p=ROOT/'data/locator/ph-area-codes.json';old=json.loads(p.read_text())
ntc='https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/39837'
ncr='https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/10/42486'
migration='https://www.royalcargo.com/wp-content/uploads/2019/09/GLOBE.pdf'
psa='https://psa.gov.ph/classification/psgc'
mirror='https://github.com/Tenasia/ph-psgc/tree/2026-Q2/psgc'
provs={k:v for k,v in old['provinces'].items()}
provs.update({'mountain':['074'],'bulacan':['044'],'rizal':['02'],'cavite':['02','046'],'laguna':['02','049'],
 'zamboanga sibugay':['062'],'dinagat islands':['086'],'davao occidental':['082'], 'davao de oro':['084'],
 'maguindanao del norte':['064'],'maguindanao del sur':['064'],'special geographic area':['064']})
ind=dict(zip(['baguio','angeles','olongapo','lucena','puerto princesa','iloilo','bacolod','cebu','lapu-lapu','mandaue','tacloban','isabela','zamboanga','cagayan de oro','iligan','davao','general santos','butuan','dagupan','santiago','naga','ormoc','cotabato'],
 ['074','045','047','042','048','033','034','032','032','032','053','062','062','088','063','082','083','085','075','078','054','053','064']))
for c in old['cities']:
 if c.startswith('metro manila|'):ind[key(c.split('|')[1])]='02'
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--psgc-json',type=Path,default=Path('/tmp/locator-psgc-areas.json'),help='Pinned PSA transcription cache; fetched from 2026-Q2 if absent')
args=parser.parse_args()
if args.psgc_json.exists(): areas=json.loads(args.psgc_json.read_text())
else:
 base='https://raw.githubusercontent.com/Tenasia/ph-psgc/2026-Q2/psgc'
 index=json.load(urllib.request.urlopen(base+'/index.json',timeout=30))
 items=[(r,i) for r in index['regions'] for k in ('provinces','independent') for i in r[k]]
 def fetch(item):
  r,i=item
  with urllib.request.urlopen(base+'/areas/'+i['code']+'.json',timeout=30) as response: a=json.load(response)
  return dict(region=r['name'],**a)
 with ThreadPoolExecutor(max_workers=8) as pool: areas=list(pool.map(fetch,items))
assert sum(a['kind']=='province' and a['name']!='Special Geographic Area' for a in areas)==82
assert sum(len(a['cities']) for a in areas)==1642
records={};cities={};psgc={}
for a in areas:
 independent=a['kind']!='province';name=a['name'];pkey=key(name)
 if independent:
  code=ind[pkey];province='Metro Manila' if a['region'].startswith('National Capital') else name
 else:
  codes=provs[pkey];code=codes[0] if len(codes)==1 else None;province=name
 sources=[ntc]
 if code=='02':sources=[ncr,migration]
 if pkey=='davao de oro':sources += ['https://davaodeoro.gov.ph/judiciary/']
 if pkey=='bulacan':sources += ['https://bulacan.gov.ph/cities-and-municipalities/meycauayan-city/']
 if pkey in ('davao occidental','dinagat islands','zamboanga sibugay','maguindanao del norte','maguindanao del sur','special geographic area'):
  basis='Inherited NTC allocation of parent province; administrative division did not establish a new telephone code.'
 else:basis='NTC allocation; municipality overrides follow the 2019 NTC advisory reproduced in the Globe brief.'
 # Split provinces have no province-level code: unknown municipality must stay unresolved.
 records[a['code']]={'psgc':a['code'],'province':province,'municipality':name if independent else None,'area_code':code,'landline_digits':8 if code=='02' else 7 if code else None,'sources':sources,'checked_date':'2026-12-03','basis':basis}
 if code:psgc[a['code']]=code
 for c in a['cities']:
  ck=key(c['name']);cc=code
  if pkey=='cavite':cc='02' if ck=='bacoor' else '046'
  if pkey=='laguna':cc='02' if ck=='san pedro' else '049'
  assert cc,(name,c['name'])
  cs=list(sources)
  if cc=='02':cs=[ncr,migration]
  records[c['code']]={'psgc':c['code'],'province':province,'municipality':c['name'],'area_code':cc,'landline_digits':8 if cc=='02' else 7,'sources':cs,'checked_date':'2026-12-03'}
  cities[key(province)+'|'+ck]=cc;psgc[c['code']]=cc
aliases={'mountain province':'mountain','western samar':'samar','samar (western samar)':'samar','north cotabato':'cotabato',
 'compostela valley':'davao de oro','davao de oro (compostela valley)':'davao de oro','maguindanao':'maguindanao del norte',
 'maguindanao (excluding cotabato city)':'maguindanao del norte','ncr':'metro manila','national capital region':'metro manila'}
# Historical alternate spellings used by source lists, not additional jurisdictions.
for alias,target in [('binan','binan'),('baliuag','baliwag')]:
 for k,v in list(cities.items()):
  if k.endswith('|'+target):cities[k.rsplit('|',1)[0]+'|'+alias]=v
for alias,target in aliases.items():
 if target in provs:provs[alias]=provs[target]
result={'version':2,'checked_date':'2026-12-03','source_url':ntc,'sources':old['sources']+[{'url':ncr,'title':'NTC MC 4-6-98, code 2 covers Metro Manila, San Pedro and Rizal'},{'url':migration,'title':'Globe Business September 2019 brief reproducing NTC migration advisories (third-party hosted primary document)'},{'url':psa,'title':'PSA PSGC geographic identities'},{'url':mirror,'title':'Pinned PSA 2026-Q2 transcription; identifiers only, no dialing allocations'}],
 'notes':['82 provinces; Special Geographic Area is an additional non-province unit. All 1,642 municipalities/cities have individual PSGC allocation rows.',
 'Province rows for Cavite and Laguna intentionally have null area_code; municipality is required.',
 'PSGC keys are strings. Geographic records are a pinned PSA transcription, not a fresh PSA API response.',
 'Municipal defaults describe the NTC allocation, not every carrier exchange; incompatible subscriber lengths remain unresolved. Explicit published codes always win.'],
 'records':records,'provinces':provs,'cities':cities,'independent':ind,'psgc':psgc,'aliases':aliases}
result['sources']=list({r['url']:r for r in result['sources']}.values())
p.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
out=ROOT/'tools/locator/reference';out.mkdir(exist_ok=True)
with (out/'ph-area-codes.csv').open('w') as f:
 fields=['psgc','province','municipality','area_code','landline_digits','sources','checked_date'];w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
 for r in records.values():w.writerow({k:' | '.join(r[k]) if k=='sources' else r.get(k) for k in fields})
print('Province units:',sum(a['kind']=='province' and a['name']!='Special Geographic Area' for a in areas),'municipalities/cities:',sum(len(a['cities']) for a in areas),'PSGC records:',len(records))
