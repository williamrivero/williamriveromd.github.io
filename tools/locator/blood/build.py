"""Combine the reviewed PRC directory with the retained official NHFR blood snapshot."""
import copy,hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'tools/locator'))
from compact import outputs,encode
SOURCE=ROOT/'data/locator/blood';OUT=ROOT/'kidney-care/data/blood'
def build():
 records=copy.deepcopy(json.loads((SOURCE/'nhfr-base.json').read_text()))

 for r in records:
  r['source_url']='https://nhfr.doh.gov.ph/VActivefacilitiesList'
  r['_meta']=dict(source_name='DOH NHFR',source_url=r['source_url'],export_date='2026-12-03')
 byid={r['id']:r for r in records};entries=json.loads((SOURCE/'prc-directory.json').read_text())
 for entry in entries:
  target=entry['nhfr_match']
  if target:
   r=byid[target]
   # A directory chapter can have an older address. Retain NHFR geography,
   # coordinates and licensing rather than moving its pin to another address.
  else:
   r=dict(id=entry['id'],n='Philippine Red Cross — '+entry['name'],display_name='Philippine Red Cross — '+entry['name'],c=entry['city'],p=entry['province'],r=entry['region'],a=entry['address'],x=None,y=None,pr='a',precision='unmapped',location_label='Location not mapped',label='Listed by Philippine Red Cross',type='blood',phone='',email='',ownership='Private',old_names=[],barangay='',zip='',source_kind='prc',source_url=entry['source_url'],source=entry['source_url'],checked=entry['checked'],philhealth_accredited=False,philhealth_label='PhilHealth accreditation not listed',doh_licensed=False,_meta=dict(source_name='Philippine Red Cross blood bank directory',source_url=entry['source_url'],export_date='',published=''))
   records.append(r);byid[r['id']]=r
  r.setdefault('prc_entries',[]).append(entry['id'])
  r.setdefault('prc_categories',[])
  if entry['category'] not in r['prc_categories']:r['prc_categories'].append(entry['category'])
  r['prc_source_url']=entry['source_url'];r['prc_checked']=entry['checked']
  r['old_names']=list(dict.fromkeys(r['old_names']+[entry['name']]))
  for field in ('phone','email'):
   r[field]='; '.join(dict.fromkeys(v.strip() for v in (r.get(field,'')+'; '+entry[field]).split(';') if v.strip()))
 for r in records:
  r['e']=[[v.strip(),1] for v in r.get('email','').split(';') if v.strip()]
 records.sort(key=lambda r:r['id'])
 meta=dict(type='blood',count=len(records),source='DOH NHFR and Philippine Red Cross',source_url='https://redcross.org.ph/give-blood/#blood-bank',export_date='2026-12-04',source_note='NHFR license metadata applies only to NHFR-matched records. PRC directory listing does not establish a DOH license or current blood stock.',prc_entries=len(entries),prc_matched_entries=sum(bool(e['nhfr_match']) for e in entries),prc_new_records=sum(not e['nhfr_match'] for e in entries))
 payloads=outputs('blood',records,meta);national=payloads['blood-compact.json']
 # Preserve the full-precision independently sourced NHFR area points.
 for row in national['records']:row[5:7]=[byid[row[0]]['x'],byid[row[0]]['y']]
 for name,payload in payloads.items():
  if 'records' in payload and payload.get('v')==1:
   for row in payload['records']:row[5:7]=[byid[row[0]]['x'],byid[row[0]]['y']]
 # Re-fingerprint region payloads after restoring full precision.
 regions={}
 for group in ('NCR','Luzon','Visayas','Mindanao'):
  old=national['regions'][group];part=payloads.pop(old);name=f'blood-compact-{group}.{hashlib.sha256(encode(part)).hexdigest()[:10]}.json';payloads[name]=part;regions[group]=name
 counts=dict(national['counts'],unmapped=sum(r['x'] is None for r in records),unmapped_note='Unmapped entries remain searchable and listed; they have no map pin.')
 for name in ('blood-first.json','blood-compact.json'):payloads[name].update(regions=regions,counts=counts,activation_groups={g:[g] for g in regions})
 groups={g:sorted({byid[row[0]]['r'] for row in payloads[regions[g]]['records']}) for g in regions}
 for name in ('blood-first.json','blood-compact.json'):payloads[name]['activation_groups']=groups
 first=payloads['blood-first.json'];payloads[f'blood-first.{hashlib.sha256(encode(first)).hexdigest()[:10]}.json']=first
 payloads['blood-index.json']=dict(records=[[r['id'],r['n'],r['c'],'blood',r['p'],r['r'],r['a'],r['old_names'],r['barangay'],r['zip']] for r in records])
 return payloads

def sync(check=False):
 for name,payload in build().items():
  path=OUT/name;content=encode(payload)
  if check:assert path.exists() and path.read_bytes()==content,f'Stale blood directory: {path}'
  else:path.write_bytes(content)
if __name__=='__main__':sync('--check' in sys.argv)
