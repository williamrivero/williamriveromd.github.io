"""Official NHFR metadata and reviewed approximate points; precise pins always win."""
import json
from functools import lru_cache
from pathlib import Path
DATA=Path(__file__).resolve().parents[3]/'data/locator/nhfr'
@lru_cache(None)
def load(name):
 p=DATA/(name+'.json')
 return json.loads(p.read_text()) if p.exists() else {}
def better(r):
 return r.get('q') in ('facility','building','street','osm','center-confirmed') or r.get('pr')=='p' or r.get('precision') in ('facility','building','street','osm','center-confirmed') or r.get('source_kind') in ('osm','center-confirmed')
def apply_pin(r, clinic=False):
 p=load('pins').get(r['id'])
 if not p or better(r):return False
 r.update(x=p['x'],y=p['y'],precision='barangay',location_label='Approximate: barangay center',barangay=p['barangay'],barangay_pcode=p['barangay_pcode'])
 if clinic:
  r.update(q='barangay',ps='Approximate: barangay center');r.pop('v',None)
 else:r.update(pr='a',label='Approximate: barangay center')
 return True
def apply_license(r):
 u=load('integration').get('updates',{}).get(r['id'])
 r['philhealth_accredited']=True
 r['philhealth_label']='PhilHealth-contracted' if r.get('z') else 'PhilHealth-accredited'
 if not u:return
 r.update({k:u[k] for k in ('licensing_status','license_validity','nhfr_code','old_names','barangay','zip','display_name')})
 r.update(doh_licensed=True,license_label='DOH-licensed (NHFR)')
def integrate(clinics,zfac):
 for r in clinics+zfac:apply_license(r);apply_pin(r,True)
 data=load('integration')
 clinics.extend(data.get('new_hd',[]))
 byid={r['id']:r for r in zfac}
 for source in data.get('new_transplant',[]):
  merge=load('reviewed-merges').get(source['id'])
  if not merge:
   zfac.append(source);continue
  target=byid[merge['target']]
  normalize=lambda value:' '.join(value.lower().split())
  assert normalize(target['m'])==normalize(source['m'])==normalize(merge['city']), 'Reviewed merge city changed'
  # Preserve the PhilHealth identity, packages and finer pin. Add the NHFR
  # identity and contacts without copying its unaccredited status or area pin.
  for key in ('nhfr_code','licensing_status','license_validity','license_label','doh_licensed','barangay','zip','display_name'):
   if source.get(key):target[key]=source[key]
  target['old_names']=list(dict.fromkeys(target.get('old_names',[])+[target['n'],source['n']]+source.get('old_names',[])))
  target['zp']=list(dict.fromkeys(target['zp']+source['zp']))
  if source.get('phone') and not target.get('phone'):target['phone']=source['phone']
  for key in ('t','e'):
   target[key]=[list(value) for value in dict.fromkeys(tuple(value) for value in target.get(key,[])+source.get(key,[]))]
