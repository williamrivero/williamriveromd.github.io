#!/usr/bin/env python3
"""Import official workbook fields only; Maps leads never enter repository data.
Requires openpyxl. Workbook and private reports must remain outside this repository.
"""
import argparse,collections,csv,datetime,json,re,sys,subprocess
from pathlib import Path
import openpyxl
from urllib.parse import urlparse
from rendered_coordinates import boundaries,ROOT
from shapely.geometry import Point
from shapely.ops import unary_union

def dump(path,value):
 path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
def table(w,name):
 rows=iter(w[name].values)
 for _ in range(5):next(rows)
 headers=next(rows)
 return [dict(zip(headers,r)) for r in rows if len(r)>1 and r[1]]
# Manually reviewed facility-owned domains explicitly named by contact-source
# columns. A website found only in a Maps result is never an eligible source.
PUBLIC_SOURCE_DOMAINS={'wellcare.com.ph','healthserv.com.ph','olcmc.com.ph'}
def public_contacts(row,center):
 source=row.get('Additional email source') or center.get('Additional contact source')
 if not source or urlparse(source).netloc.lower().removeprefix('www.') not in PUBLIC_SOURCE_DOMAINS:return {}
 result=dict(public_website=source,public_contact_source_url=source,public_contact_source_name="Facility's own website")
 if row.get('Additional email source')==source and row.get('Additional public email(s)'):result['public_email']=row['Additional public email(s)']
 if center.get('Additional contact source')==source and center.get('Additional public telephone(s)'):result['public_phone']=center['Additional public telephone(s)']
 return result

def expiry(v):
 if isinstance(v,datetime.datetime):return v.strftime('%m/%d/%Y')
 return v

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('workbook',type=Path);ap.add_argument('--reports',type=Path,default=Path('/tmp/locator-r4-reports'));ap.add_argument('--population',type=Path,default=Path.home()/'Downloads/Dialysis Locator/population');args=ap.parse_args()
 args.reports.mkdir(parents=True,exist_ok=True)
 w=openpyxl.load_workbook(args.workbook,read_only=True,data_only=True)
 method=list(w['Sources and method'].values) # Read before any provider sheet.
 centers=table(w,'Centers');audit=table(w,'Duplicate audit')
 links={};facilities=[];center_rows={}
 for c in centers:
  refs=re.split(r'\s*/\s*',c['Source record IDs']);types=sorted({{'YAKAP':'yakap','GAMOT':'gamot','TB-DOTS':'tbdots'}[r.rsplit('-',1)[0]] for r in refs})
  f=dict(facility_id='ph-'+c['Center ID'].split('-')[-1],types=types,source_record_ids=refs,record_ids={})
  facilities.append(f)
  for ref in refs:links[ref]=f;center_rows[ref]=c
 old={k:json.loads(subprocess.check_output(['git','show',f'HEAD:kidney-care/data/{k}/{k}.json'],cwd=ROOT,text=True))['records'] for k in ('yakap','gamot')}
 bynum={'yakap':{r.get('source_number',int(r['id'].split('-')[-1])):r for r in old['yakap']},'gamot':{r['source_row']:r for r in old['gamot']}}
 fields={'n':'Registered facility name','r':'Official region grouping','p':'Province or city grouping','c':'Municipality','a':'Registered street address','phone':'PhilHealth telephone(s)','email':'PhilHealth email(s)','accredited_until':'Accreditation expiry','sector':'Sector','source_page':'Official PDF page'}
 on_land,find,landparts,tree=boundaries(args.population);anchors={}
 diffs=[];summary={};private=[];priority=[];contradictions=[];idmap={};allrecords={}
 overrides=json.loads((ROOT/'data/locator/address-overrides.json').read_text())
 for kind,sheet,expected in [('yakap','YAKAP',4138),('gamot','GAMOT',3483),('tbdots','TB-DOTS',2097)]:
  rows=table(w,sheet);assert len(rows)==expected
  records=[];changed=set();fieldcounts=collections.Counter()
  for number,row in enumerate(rows,1):
   ref=row['Record ID'];prev=bynum.get(kind,{}).get(number);r=dict(prev or {})
   # Existing built output includes display casing/overrides; compare official source spelling.
   prior=dict(prev or {});prior.update(prior.get('source_spelling',{}))
   for key,col in fields.items():
    v=row[col]
    if key=='accredited_until':
     v=expiry(v);before=prior.get(key)
     try:
      if before and datetime.datetime.strptime(before,'%m/%d/%Y')>datetime.datetime.strptime(v,'%m/%d/%Y'):v=before
     except (ValueError,TypeError):pass
    if key=='sector':v={'Private':'P','Government':'G','Public':'G'}.get(v,v)
    r[key]=v
    before=prior.get(key)
    if key=='accredited_until' and before:
     try:before=datetime.datetime.strptime(before,'%m/%d/%Y').strftime('%m/%d/%Y')
     except ValueError:pass
    if prev and before!=v:
     changed.add(number);fieldcounts[key]+=1;diffs.append(dict(program=kind,record=ref,field=key,before=prior.get(key),after=v))
   r.update(id=prev['id'] if prev else 'tb-'+str(number).zfill(4),type=kind,source_row=number,source_number=number,source_record=ref,source_url='https://www.philhealth.gov.ph/partners/providers/facilities/accredited/'+{'yakap':'YAKAP.pdf','gamot':'GAMOT.pdf','tbdots':'DOTS_093026.pdf'}[kind]+'#page='+str(r['source_page']))
   r.pop('source_spelling',None);r.setdefault('category',None);r.setdefault('facility_type',None)
   f=links[ref];r.update(facility_id=f['facility_id'],types=f['types']);f['record_ids'].setdefault(kind,[]).append(r['id']);idmap[ref]=r['id']
   match=find(r['c'],r['p'],r['r'])
   if not prev:r.update(x=None,y=None,pr=None)
   if match:
    g=match[1];pt=Point(r['x'],r['y']) if r.get('x') is not None else None
    if pt is None or not g.covers(pt) or not on_land(pt):
     code=match[0]['adm3_pcode']
     if code not in anchors:
      parts=[landparts[i].intersection(g) for i in tree.query(g) if landparts[i].intersects(g)]
      inside=unary_union(parts).buffer(-0.00002)
      if inside.is_empty:inside=unary_union(parts)
      p=inside.representative_point();anchors[code]=(round(p.x,5),round(p.y,5))
     r.update(x=anchors[code][0],y=anchors[code][1],pr='a')
   else:r.update(x=None,y=None,pr=None)
   for ov in overrides:
    if ov['center_id']==r['id'] and match and not match[1].covers(Point(ov['lon'],ov['lat'])):contradictions.append(dict(id=r['id'],municipality=r['c'],override=ov))
   r.update(public_contacts(row,center_rows[ref]))
   records.append(r)
   if row.get('Address comparison details') or row.get('Google Maps comparison'):
    private.append(dict(record_id=ref,location_comparison=row.get('Google Maps comparison'),address_comparison_details=row.get('Address comparison details')))
   if r['pr']!='p':priority.append(dict(record_id=ref,facility=r['n'],municipality=r['c'],priority='Review independent OSM sources' if row.get('Maps latitude') else 'No candidate lead'))
  summary[kind]=dict(records=len(records),new=len(records)-len(bynum.get(kind,{})),changed=len(changed),removed=len(set(bynum.get(kind,{}))-set(range(1,len(rows)+1))),field_differences=dict(fieldcounts),before_approximate=sum(r.get('pr')!='p' for r in old.get(kind,[])),by_region=dict(collections.Counter(r['r'] for r in records)))
  dump(ROOT/f'data/locator/{kind}/official-records.json',records);allrecords[kind]=records
 for records in allrecords.values():
  for r in records:r['record_ids']=links[r['source_record']]['record_ids']
 for kind,records in allrecords.items():dump(ROOT/f'data/locator/{kind}/official-records.json',records)
 possible=[{k:a[k] for k in ('Audit finding','Center 1','Center 2','Source record(s) 1','Source record(s) 2','Treatment')} for a in audit if 'possible' in str(a['Audit finding']).lower() or 'separate' in str(a['Treatment']).lower()]
 dump(ROOT/'data/locator/philhealth-facilities.json',dict(v=1,facilities=facilities))
 dump(args.reports/'r6-summary.json',dict(programs=summary,multi_badge_facilities=sum(len(f['types'])>1 for f in facilities),unique_facilities=len(facilities),possible_duplicates=possible,override_contradictions=[{k:v for k,v in a.items() if k!='override'} for a in contradictions]))
 dump(args.reports/'r6-field-differences.json',diffs)
 for name,rows in [('philhealth-maps-manual-check.csv',private),('r6-approximate-priority.csv',priority)]:
  with (args.reports/name).open('w') as out:
   writer=csv.DictWriter(out,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
 text=['# Round 6 PhilHealth differences','Official workbook values compared with prior published source spelling. Newer accreditation dates retained.',json.dumps(summary,indent=2),'## Per-field differences','| Program | Record | Field | Before | After |','|---|---|---|---|---|']
 text += ['| '+' | '.join(str(d[k] or '').replace('|','/').replace('\n',' ') for k in ('program','record','field','before','after'))+' |' for d in diffs]
 text+=['## Possible duplicates kept separate',json.dumps(possible,indent=2),'## Municipality contradictions with OSM overrides',json.dumps([{k:v for k,v in a.items() if k!='override'} for a in contradictions],indent=2)]
 (args.reports/'r6-philhealth-diff.md').write_text('\n'.join(text)+'\n')
 print(json.dumps(summary,indent=2));print('Override contradictions:',len(contradictions))
if __name__=='__main__':main()
