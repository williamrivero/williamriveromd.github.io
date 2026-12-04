#!/usr/bin/env python3
"""Reject Google lead fields/links and workbook-exclusive lead values in shipped data.
No denylist of Maps values is persisted. Supply --workbook for a full source-value
comparison; the local /tmp source copy is detected automatically when available.
Names/addresses also published by PhilHealth are legitimate official source data.
"""
import argparse,json,re,csv,io,subprocess,tarfile,hashlib
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
KEYS=re.compile(r'(?i)(?:google maps (?:listing name|candidate address|search|comparison)|maps candidate (?:address|pin|telephone\(s\))|maps latitude(?:/longitude)?|maps longitude|published opening hours|location comparison|address comparison details|maps results returned|maps lookup status|telephone comparison|maps checked at|checked at \(utc\))')
LINKS=re.compile(r'(?i)(?:https?://(?:www\.)?(?:maps\.google\.|google\.[^/\s]+/maps/(?!dir(?:/|\?)|search(?:/|\?)|@\?api=1&map_action=pano&viewpoint=)|maps\.app\.goo\.gl|goo\.gl/maps))')

def phone_key(value):
 if not re.fullmatch(r'[+0-9 ()\-]+',value):return None
 digits=re.sub(r'\D','',value)
 if digits.startswith('63'):digits='0'+digits[2:]
 return digits if re.fullmatch(r'09\d{9}',digits) else None

def phone_keys(value):
 """Whole published numbers, including entries in an official phone list."""
 return {phone_key(part.strip()) for part in re.split(r'[/;,\n]',value)}-{None}

def source_values(workbook):
 import openpyxl
 def table(w,name):
  rows=iter(w[name].values)
  for _ in range(5):next(rows)
  headers=next(rows)
  return [dict(zip(headers,r)) for r in rows if len(r)>1 and r[1]]
 w=openpyxl.load_workbook(workbook,read_only=True,data_only=True)
 forbidden=set();official=set()
 for name in ('YAKAP','GAMOT','TB-DOTS'):
  for row in table(w,name):
   if row.get('Additional email source') and not re.search(r'google|goo\.gl',row['Additional email source'],re.I):
    for key in ('Additional public email(s)','Additional public telephone(s)'):
     if row.get(key):official.add(str(row[key]).strip().casefold())
   for k,v in row.items():
    if v is None:continue
    if k in ('Registered facility name','Registered street address','PhilHealth telephone(s)','PhilHealth email(s)','Municipality','Province or city grouping','Official region grouping'):official.add(str(v).strip().casefold())
    if k and (KEYS.search(k) or k in ('Maps latitude','Maps longitude')) and len(str(v).strip())>=8:forbidden.add(str(v).strip().casefold())
 # Shared strings can be independently official; never treat those as Maps-derived.
 # Pre-round-6 tracked inputs/outputs have independent provenance (official
 # PDFs, PSGC/HDX and reviewed OSM). Matching values are not Google-exclusive.
 # Read immutable Git HEAD, not current files under inspection, to prevent a
 # newly leaked candidate from exempting itself. No lead values are persisted.
 def collect(v):
  if isinstance(v,dict):
   for x in v.values():collect(x)
  elif isinstance(v,list):
   for x in v:collect(x)
  elif v is not None:
   value=str(v).strip().casefold()
   if value in forbidden:official.add(value)
 # Stream one archive instead of launching git once per source file.
 baseline=subprocess.check_output(['git','ls-tree','-r','--name-only','HEAD','data','kidney-care/data'],cwd=ROOT,text=True).splitlines()
 baseline=[n for n in baseline if n.endswith(('.json','.csv'))]
 process=subprocess.Popen(['git','archive','HEAD','--',*baseline],cwd=ROOT,stdout=subprocess.PIPE)
 with tarfile.open(fileobj=process.stdout,mode='r|') as archive:
  for member in archive:
   if not member.isfile() or not member.name.endswith(('.json','.csv')):continue
   raw=archive.extractfile(member).read().decode('utf-8')
   if member.name.endswith('.json'):
    try:collect(json.loads(raw))
    except ValueError:pass
   else:
    for row in csv.reader(io.StringIO(raw)):collect(row)
 assert process.wait()==0,'Cannot read independent source baseline'
 # Independently official NHFR and HDX values may overlap workbook leads.
 # Read the fixed source columns in scratch, never the payload under audit.
 scratch=Path.home()/'Downloads/Dialysis Locator/nhfr-work'
 from build_locator_data import phones
 for name in ('dialysis','transplant','hospitals','laboratories','blood','ambulance'):
  source=scratch/(name+'_new_licensed.csv' if name in ('dialysis','transplant') else name+'_licensed.csv')
  if source.exists():
   for row in csv.DictReader(source.open()):
    for key in ('n','a','c','p','r','barangay','display_name','phone','email','website','zip','building'):
     if row.get(key):official.add(row[key].strip().casefold())
    for value,_ in phones(row.get('phone',''),''):official.add(value.strip().casefold())
    for value in json.loads(row.get('old_names') or '[]'):official.add(value.strip().casefold())
 points=scratch/'barangay_points.json'
 if points.exists():
  for row in json.loads(points.read_text()):
   for k in ('adm4_name','adm3_name','adm2_name','adm1_name'):official.add(row[k].strip().casefold())
 # Formatting a published phone number does not change its provenance. Compare
 # only whole Philippine phone values (never arbitrary numeric strings).
 official_phones={key for v in official for key in phone_keys(v)}
 official.update(v for v in forbidden if phone_key(v) in official_phones)
 return forbidden-official

def violations(text,forbidden=(),value_pattern=None):
 errors=[]
 try:
  obj=json.loads(text)
 except (ValueError,TypeError):obj=None
 def walk(v):
  if isinstance(v,dict):
   for k,x in v.items():
    if KEYS.search(k) or re.search(r'(?i)^(google[_ -]|maps[_ -](?:url|place|lat|lon|address|phone))', k):errors.append('forbidden column: '+k)
    walk(x)
  elif isinstance(v,list):
   for x in v:walk(x)
  elif isinstance(v,(str,int,float)) and str(v).strip().casefold() in forbidden:errors.append('workbook-exclusive Maps value: '+str(v))
 if obj is not None:walk(obj)
 else:
  if KEYS.search(text):errors.append('forbidden column text')
  # Inspect JavaScript string literals and HTML text nodes as well as tables.
  for token in re.findall(r'"(?:[^"\\]|\\.)*"|\'(?:[^\'\\]|\\.)*\'|>[^<>]*<',text):
   value=token[1:-1].strip()
   if token.startswith('"'):
    try:value=json.loads(token).strip()
    except ValueError:pass
   if value.casefold() in forbidden:errors.append('embedded workbook-exclusive Maps value '+hashlib.sha256(value.casefold().encode()).hexdigest())
  for row in csv.reader(io.StringIO(text)):
   for cell in row:
    if cell.strip().casefold() in forbidden:errors.append('workbook-exclusive Maps value')
 if LINKS.search(text):errors.append('Google Maps listing link')
 return errors

def check(workbook=None,paths=None,schema_only=False):
 workbook=workbook or Path('/tmp/PhilHealth_Centers_Nationwide.xlsx')
 if not schema_only and not workbook.exists():raise FileNotFoundError('Full Google value audit requires the private source workbook; supply --workbook or explicitly use --schema-only for a field/link audit only')
 forbidden=source_values(workbook) if workbook.exists() and not schema_only else set()
 if paths is None:
  names=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
  shipped={ROOT/n for n in names if not n.startswith(('tools/','.github/','.agents/','.codex/')) and Path(n).suffix in ('.json','.csv','.html','.js','.css','.geojson') and (ROOT/n).is_file()}
  shipped.update(p for p in (ROOT/'_site').rglob('*') if p.is_file() and p.suffix in ('.json','.csv','.html','.js','.css','.geojson'))
  paths=sorted(shipped)

 errors=[]
 for p in paths:
  found=violations(p.read_text(),forbidden)
  # Existing explanatory site prose can independently name a hospital that is
  # also returned as a Maps listing. Exempt only the identical preexisting
  # value in this exact immutable file, never a forbidden field or link.
  if any(e.startswith('embedded workbook-exclusive') for e in found) and p.is_relative_to(ROOT):
   old=subprocess.run(['git','show','HEAD:'+str(p.relative_to(ROOT))],cwd=ROOT,capture_output=True,text=True)
   if old.returncode==0:
    prior={e for e in violations(old.stdout,forbidden) if e.startswith('embedded workbook-exclusive')}
    found=[e for e in found if e not in prior]
  for e in found:errors.append((str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p))+': '+e)
 if errors:raise AssertionError('Google lead data in published paths: '+', '.join(errors[:30]))
 print('PASS: no Google lead fields, listing links, or workbook-exclusive values in',len(paths),'files; value audit', 'enabled' if forbidden else 'unavailable (no workbook)')
if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--workbook',type=Path);ap.add_argument('--schema-only',action='store_true');args=ap.parse_args();check(args.workbook,schema_only=args.schema_only)
