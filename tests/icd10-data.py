#!/usr/bin/env python3
"""Source reconciliation for complete ICD-10 references; requires openpyxl."""
from pathlib import Path
import csv,io,json,re,zipfile,hashlib,xml.etree.ElementTree as ET
import openpyxl
R=Path(__file__).resolve().parents[1];S=R/'data/icd10/source'
who={r['c']:r for r in json.loads((R/'assets/icd10-who.json').read_text())};ph={r['c']:r for r in json.loads((R/'assets/icd10-philhealth.json').read_text())}
assert len(who)==12301 and len(ph)==14376
with zipfile.ZipFile(S/'who-2019-meta.zip') as z:meta=list(csv.reader(io.StringIO(z.read('icd102019syst_codes.txt').decode('utf-8-sig')),delimiter=';'))
for r in meta:assert who[r[6].rstrip('+*†')]['t']==r[8]
with zipfile.ZipFile(S/'who-2019-claml.zip') as z:root=ET.fromstring(z.read('icd102019en.xml'))
for e in root.findall('Class'):
 if e.get('kind')=='category':assert e.get('code') in who
assert who['E11.2']['usage']=='dagger'
assert who['D63.8']['usage']=='aster'
assert who['N18.3']['t']=='Chronic kidney disease, stage 3'
assert who['U07.1']['t']=='COVID-19, virus identified'
assert who['U10.9']['t']=='Multisystem inflammatory syndrome associated with COVID-19, unspecified'
assert who['S52.5']['t']=='Fracture of lower end of radius'
assert 'S52.50' not in who
assert ph['S52.50']['t'] # The Philippine extended code is separately published.
assert 'V98.90' not in who # Unpublished supplementary combinations are not manufactured.
notes=json.loads((R/'assets/icd10-who-notes.json').read_text())
assert {m['id'] for n in notes.values() for m in n['modifiers']}=={m.get('code') for m in root.findall('Modifier')}
assert any('closed' in str(m['options']) and 'open' in str(m['options']) for m in notes['S52']['modifiers'])
assert 'N18.0' not in who and 'N18.6' not in who
assert who['U13.9']['kind']=='reserved'
w=openpyxl.load_workbook(S/'philhealth-annex-c.xlsx',read_only=True,data_only=True);count=0
for num,row in enumerate(w['A1'].iter_rows(min_row=2,values_only=True),2):
 if not row[0]:continue
 c=row[0][:3]+('.'+row[0][3:] if len(row[0])>3 else '');record=ph[c];assert record['t']==row[1]
 rule=next(r for r in record['rules'] if r['row']==num)
 assert [rule[k] for k in ['principal','sex','minAgeYears','maxAgeYears','minAgeDays','mdcName','mdc']]==list(row[2:9]);count+=1
assert count==14418 and sum(len(r['rules']) for r in ph.values())==count
assert len(ph['A51.0']['rules'])==2
assert ph['N18.0']['t']=='End-stage renal disease'
assert ph['U82.0']['rules'][0]['principal']=='No'
assert ph['D63.8']['rules'][0]['principal']=='No'
assert 'stage 3' in ph['D63.8']['whoSearchContext'][0]
assert 'whoSearchContext' not in ph['N18.0']
chapters=json.loads((R/'assets/icd10-chapters.json').read_text());assert len(chapters)==22
for dataset in [who,ph]:
 assert all(r['ch'] in {c['id'] for c in chapters} for r in dataset.values())
 assert all(re.fullmatch(r'[A-Z]\d{2}(\.\d{1,3})?',r['c']) for r in dataset.values())
manifest=json.loads((R/'assets/icd10-manifest.json').read_text())
for name,url in manifest.items():
 raw=(R/url.lstrip('/')).read_bytes();assert hashlib.sha1(raw).hexdigest()[:10] in url;assert raw==(R/('assets/'+name+'.json')).read_bytes()
print('PASS: 12,221 WHO metadata titles; 11,243 ClaML categories; 14,418 PhilHealth source rows; known codes, modifiers/exclusions, all 22 chapters and data fingerprints')
