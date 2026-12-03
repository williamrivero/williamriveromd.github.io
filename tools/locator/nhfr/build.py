#!/usr/bin/env python3
"""Rebuild sanitized NHFR outputs from prepared scratch JSON/CSV, never raw exports."""
import argparse,csv,hashlib,json,re,sys,gzip,io
from collections import Counter,defaultdict
from difflib import SequenceMatcher
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from compact import outputs,encode,shard_id
from phone_normalize import enrich
from build_locator_data import norm,phones,emails
from nhfr.overlay import better
ROOT=Path(__file__).resolve().parents[3];DATA=ROOT/'kidney-care/data';IN=ROOT/'data/locator/nhfr'
KINDS=('hospitals','laboratories','blood','ambulance')
def read(p):return json.loads(p.read_text())
def group(r):
 s=r.upper()
 if 'CAPITAL' in s:return 'NCR'
 if re.search(r'IX|XIII|XII|XI|REGION X\b|CARAGA|BARMM|BANGSAMORO',s):return 'Mindanao'
 if re.search(r'VI|VII|VIII|NEGROS',s):return 'Visayas'
 return 'Luzon'
def place(s):return re.sub(r'\b(city|of|capital|municipality)\b','',norm(s)).strip()
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--scratch',type=Path,default=Path.home()/'Downloads/Dialysis Locator/nhfr-work');ap.add_argument('--check',action='store_true');args=ap.parse_args();scratch=args.scratch;pending={}
 def put(p,d):pending[p]=encode(d)
 def sanitize(r):
  r=dict(r);r.update(licensing_status='Licensing Status:With License',doh_licensed=True,philhealth_accredited=False,philhealth_label='PhilHealth accreditation not listed',license_label='DOH-licensed (NHFR)')
  r['location_label']='Approximate: barangay center' if r['x'] is not None else 'Location not mapped'
  r['label']=r['location_label'];return r
 counts={}
 for kind in KINDS:
  src=scratch/'data'/kind;manifest=read(src/(kind+'-first.json'))
  rr=[sanitize(r) for fn in manifest['details'] for r in read(src/fn)['records']];rr.sort(key=lambda r:r['id'])
  payloads=outputs(kind,rr,manifest['meta']);national=payloads[kind+'-compact.json'];strings=national['strings'];lookup={s:i for i,s in enumerate(strings)}
  byid={r['id']:r for r in rr}
  # Preserve polygon-checked double precision even for narrow barangays.
  for row in national['records']:row[5:7]=[byid[row[0]]['x'],byid[row[0]]['y']]
  regions={};groups=defaultdict(list)
  buckets=defaultdict(list)
  for row in national['records']:
   region=byid[row[0]]['r'];buckets[region if kind in ('hospitals','laboratories') else group(region)].append(row)
  for i,(region,rows) in enumerate(sorted(buckets.items())):
   local=sorted({strings[row[j]] for row in rows for j in (2,3,4) if row[j] is not None});ix={s:i for i,s in enumerate(local)}
   entries=[]
   for row in rows:
    row=list(row)
    for j in (2,3,4):row[j]=ix[strings[row[j]]] if row[j] is not None else None
    entries.append(row)
   payload=dict(v=1,type=kind,strings=local,records=entries)
   name=f'{kind}-compact-region-{i:02d}.{hashlib.sha256(encode(payload)).hexdigest()[:10]}.json';regions[region]=name;put(DATA/kind/name,payload)
   groups[group(region) if kind in ('hospitals','laboratories') else region].append(region)
  c=dict(national['counts'],unmapped=sum(r['x'] is None for r in rr),unmapped_note='Included in records and search/list results; null coordinates are never map pins.')
  counts[kind]=c
  first=dict(v=1,type=kind,meta=manifest['meta'],counts=c,regions=regions,activation_groups=dict(groups),details=national['details'])
  put(DATA/kind/(kind+'-first.json'),first);put(DATA/kind/f'{kind}-first.{hashlib.sha256(encode(first)).hexdigest()[:10]}.json',first)
  national.update(regions=regions,counts=c,activation_groups=dict(groups));put(DATA/kind/(kind+'-compact.json'),national)
  for name in national['details']:put(DATA/kind/name,payloads[name])
  put(DATA/kind/(kind+'-index.json'),dict(records=[[r['id'],r['n'],r['c'],kind,r['p'],r['r'],r['a'],r['old_names'],r['barangay'],r['zip']] for r in rr]))
 report=io.StringIO();writer=csv.writer(report);writer.writerow(['region',*KINDS])
 for region in sorted({r for c in counts.values() for r in c['by_region']}):writer.writerow([region,*[counts[k]['by_region'].get(region,0) for k in KINDS]])
 pending[ROOT/'tools/locator/nhfr/counts-per-region.csv']=report.getvalue().encode()
 put(DATA/'nhfr-counts.json',dict(v=1,services=counts,source='DOH NHFR',export_date='2026-12-03'))
 held=[];updates={};summary={};new={};pins={}
 for kind in ('dialysis','transplant'):
  matches=list(csv.DictReader((scratch/(kind+'_matches.csv')).open()))
  held.extend(dict(r,layer=kind) for r in matches if r['confidence']=='low')
  uu=read(scratch/'data'/(kind+'_license_updates.json'))
  accepted=[r for r in uu if r['confidence'] in ('high','medium') and r['licensing_status']=='Licensing Status:With License']
  updates.update({r['center_id']:r for r in accepted})
  summary[kind]=dict(published_matches=len(accepted),confidence=dict(Counter(r['confidence'] for r in accepted)),held=sum(r['confidence']=='low' for r in matches),excluded_unlicensed_matches=sum(r['publish']=='False' for r in matches))
 heldids={r['center_id'] for r in held}
 points=read(scratch/'barangay_points.json');pointbycode={p['adm4_pcode']:p for p in points}
 invalid_moves={}
 from shapely.geometry import Point,shape
 municipal_geometries=read(scratch/'municipality_geometries.json')
 def valid_move(r):
  p=pointbycode.get(r['barangay_pcode'])
  clean=lambda s:place(re.sub(r'(?i)\bprovince\b','',s))
  if p and clean(r['province']) not in (clean(p['adm2_name']),clean(p['adm3_name'])) and clean(r['province']) != clean(r['city']) and not shape(municipal_geometries[p['adm3_pcode']]).covers(Point(r['old_x'],r['old_y'])):
   invalid_moves[r['id']]=dict(r,reason='Barangay crosswalk province differs from source province');return False
  return True
 for kind in ('hd','pd','transplant','yakap','gamot','tbdots','assistance'):
  for r in read(scratch/'data'/('pins_moved_'+kind+'.json')):
   if r['id'] not in heldids and valid_move(r):pins[r['id']]=r
 # Existing source identities and prepared geographic matches, independent of already-built NHFR records.
 fdc=read(next(DATA.glob('fdc.*.json')));existing=[r for r in fdc['c']+fdc['z'] if not r['id'].startswith('nhfr-')]
 locations={r['center_id']:r for kind in ('dialysis','transplant') for r in read(scratch/'data'/(kind+'_license_updates.json'))}
 points=read(scratch/'barangay_points.json');bycity=defaultdict(list)
 for p in points:bycity[place(p['adm3_name'])].append(p)
 for r in existing:
  loc=locations.get(r['id']) or pins.get(r['id']) or {};r['barangay']=loc.get('barangay','');r['city']=loc.get('city',r['m'])
  if not r['barangay']:
   address=' '+norm(r.get('s',''))+' '
   candidates=[p for p in bycity[place(r['m'])] if ' '+norm(p['adm4_name'])+' ' in address]
   if len(candidates)==1:r['barangay']=candidates[0]['adm4_name']
 duplicates=[];checks=[]
 for kind in ('dialysis','transplant'):
  added=[]
  for raw in read(scratch/'data'/(kind+'_new_licensed.json')):
   r=sanitize(raw);candidates=[o for o in existing if place(o.get('city',o.get('m','')))==place(r['c']) and o.get('barangay') and place(o['barangay'])==place(r['barangay'])]
   names=[norm(r['n'])]+[norm(n) for n in r['old_names']]
   duplicate=None;ratio=0
   for o in candidates:
    score=max(SequenceMatcher(None,norm(o['n']),n).ratio() for n in names)
    if score>ratio:ratio=score
    if score>=.90:duplicate=o;break
   checks.append(dict(id=r['id'],same_barangay_candidates=len(candidates),best_similarity=round(ratio,4),duplicate=duplicate['id'] if duplicate else None))
   if duplicate:
    duplicates.append(dict(id=r['id'],name=r['n'],existing_id=duplicate['id'],existing_name=duplicate['n'],barangay=r['barangay'],similarity=ratio));continue
   r.update(label='DOH-licensed; PhilHealth accreditation not listed',m=r['c'],s=r['a'],q=r['precision'] or 'unmapped',t=phones(r.get('phone',''),''),e=emails(r.get('email','')),g='G' if r['ownership']=='Government' else 'P')
   r.pop('a',None) # a is PhilHealth accreditation expiry in the shared FDC schema.
   if kind=='transplant':r.update(z=1,zp=['kt'],h=1)
   else:r['type']='hd'
   added.append(r);existing.append(dict(r,city=r['c']))
  for record in added:enrich(record)
  new[kind]=added;summary[kind].update(new_source=len(read(scratch/'data'/(kind+'_new_licensed.json'))),new_published=len(added),new_unmapped=sum(r['x'] is None for r in added))
 put(DATA/'nhfr-kidney-index.json',dict(records=[[r['center_id'],r['our_name'],r['city'],'hd' if r['type']=='dialysis' else 'transplant',r['old_names'],r['barangay'],r['zip']] for r in updates.values()]+[[r['id'],r['n'],r['c'],'hd' if kind=='dialysis' else 'transplant',r['old_names'],r['barangay'],r['zip']] for kind in new for r in new[kind]]))
 # Revisit address-only records omitted by the scratch municipality crosswalk.
 from rendered_coordinates import boundaries,rendered
 from nhfr.barangay import AddressCenters
 _,find,_,_=boundaries(scratch.parent/'population')
 resolver=AddressCenters(points,find,municipal_geometries)
 previous=read(IN/'pins.json') if (IN/'pins.json').exists() else {}
 candidates=[dict(r,c=r['m'],a=r.get('s','')) for r in fdc['c']+fdc['z']]
 for kind in ('yakap','gamot','tbdots','assist-local'):
  candidates.extend(read(DATA/kind/(kind+'.json'))['records'])
 # Financial assistance uses GeoJSON rather than the shared record schema.
 manifest=read(DATA/'financial-assistance/manifest.json')
 assistance={r['id']:r for r in rendered() if r['types']==['financial-assistance']}
 for shard in manifest['shards']:
  for feature in read(DATA/'financial-assistance'/shard['file'])['features']:
   p=feature['properties'];candidates.append(dict(assistance[p['id']],address=p['address'],precision=p['precision']))
 fallback={}
 for raw in candidates:
  r=dict(raw);old=previous.get(r['id'],{})
  if old.get('method')=='Unique published address phrase within boundary-checked municipality' and r.get('precision',r.get('q'))=='barangay':
   r.update(x=old['old_x'],y=old['old_y'],precision=old['old_precision'],q=old['old_precision'])
  if r['id'] in pins or r['id'] in heldids:continue
  move=resolver.resolve(r)
  if move:pins[r['id']]=move;fallback[r['id']]=move
 put(IN/'address-pin-moves.json',fallback)
 put(IN/'pins.json',pins);put(IN/'integration.json',dict(updates=updates,new_hd=new['dialysis'],new_transplant=new['transplant']))
 moved={}
 current={r['id']:r for r in fdc['c']+fdc['z']}
 for kind in ('yakap','gamot','tbdots'):current.update({r['id']:r for r in read(DATA/kind/(kind+'.json'))['records']})
 for kind in ('hd','pd','transplant','yakap','gamot','tbdots','assistance'):
  src=read(scratch/'data'/('pins_moved_'+kind+'.json'));kept=[r for r in src if r['id'] not in heldids and r['id'] not in invalid_moves and r['id'] in current and not better(current[r['id']])]
  moved[kind]=dict(requested=len(src),moved=len(kept),skipped_better=sum(r['id'] in current and better(current[r['id']]) for r in src),skipped_held=sum(r['id'] in heldids for r in src),skipped_wrong_municipality=sum(r['id'] in invalid_moves for r in src),skipped_missing=sum(r['id'] not in current for r in src))
 put(IN/'reconciliation.json',dict(services=summary,duplicates=duplicates,duplicate_checks=checks,rejected_moves=list(invalid_moves.values()),pins=moved,duplicate_rule='Normalized current/old name similarity >=0.90 in the same city and barangay; existing and previously accepted new centers checked. Barangay resolved from NHFR matches, move crosswalk, or unique address phrase.'))
 water=[]
 for r in csv.DictReader((scratch/'dialysis_water_labs_about.csv').open()):
  water.append(dict(nhfr_code=r['Health Facility Code'],name=r['Facility Name'],address=', '.join(filter(None,[r['Street Name and #'],r['Barangay Name'],r['City/Municipality Name'],r['Province Name']])),region=r['Region Name'],phone=r['Landline Number'],email=r['Email Address'],license_validity=r['License Validity Date'],license_label='DOH-licensed (NHFR)'))
 put(DATA/'nhfr-water-labs-about.json',dict(source='https://nhfr.doh.gov.ph/VActivefacilitiesList',export_date='2026-12-03',note='Laboratories for chemical analysis of dialysis water. About list only.',records=water))
 # Held review is intentionally outside the repository and published payloads.
 review=Path('/tmp/locator-r4-reports/review-low-confidence.csv')
 if not args.check:
  review.parent.mkdir(parents=True,exist_ok=True)
  with review.open('w',newline='') as f:
   w=csv.DictWriter(f,list(dict.fromkeys(k for r in held for k in r)));w.writeheader();w.writerows(held)
 for p,b in pending.items():
  if args.check:assert p.exists() and p.read_bytes()==b,f'Stale: {p}'
  else:p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
 print('NHFR checked' if args.check else 'NHFR built',json.dumps(summary), 'held review:',review)
if __name__=='__main__':main()
