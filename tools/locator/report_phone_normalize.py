"""Audit current manifest-selected payloads, without rebuilding or mutating the site."""
import json,re,sys
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'tools/locator'))
from phone_normalize import normalize_phone, split_phone_numbers, resolve_area_code

def cohorts():
 root=ROOT/'kidney-care/data';groups={}
 for kind in ('yakap','gamot','tbdots','hospitals','laboratories','blood','ambulance'):
  p=root/kind/(kind+'-first.json')
  if p.exists():
   manifest=json.loads(p.read_text());groups[kind]=[(r,str(p.parent/name)) for name in manifest['details'] for r in json.loads((p.parent/name).read_text())['records']]
 p=root/'assist-local/assist-local.json'
 if p.exists():groups['assist-local']=[(r,str(p)) for r in json.loads(p.read_text())['records']]
 for p in sorted((root/'financial-assistance').glob('*.json')):
  d=json.loads(p.read_text())
  for f in (d.get('features',[]) if isinstance(d,dict) else []):groups.setdefault('financial-assistance',[]).append((f['properties'],str(p)))
 paths=list(root.glob('fdc.*.json'))
 if len(paths)!=1:raise ValueError('Expected one active fdc payload; select its manifest explicitly')
 p=paths[0];d=json.loads(p.read_text());groups['HD/PD']=[(r,str(p)) for r in d['c']];groups['transplant/PD Z']=[(r,str(p)) for r in d['z']]
 return groups

def phones(r):
 # Prefer published source fields to already-rendered t pairs. Do not count both.
 for f in ('phone','public_phone','telephone'):
  if r.get(f):return split_phone_numbers(r[f])
 return [part for v in r.get('t',[]) for part in split_phone_numbers(v[0])]

def main():
 output=ROOT/'tools/locator'; rows=[];examples=[];unresolved=[];places=Counter();all_normalized=[]
 for kind,records in cohorts().items():
  count=Counter();reasons=Counter()
  for r,path in records:
   city=r.get('c') or r.get('m') or r.get('city');province=r.get('p') or r.get('province')
   if not resolve_area_code(city,province):places[(str(province or ''),str(city or ''))]+=1
   for raw in phones(r):
    value=normalize_phone(raw,city,province);count['total']+=1
    count['locals']+=bool(value['local']);count['coded']+=value['added']
    count['mobile']+=bool(value['tel'] and re.fullmatch(r'\+639\d{9}',value['tel']))
    count['respaced']+=bool(value['tel'] and raw.lstrip().startswith('+63'))
    count['resolved']+=bool(value['tel'])
    if not value['tel']:
     count['unresolved']+=1
     digits=re.sub(r'\D','',value['display'])
     reason='unknown or ambiguous geography' if re.fullmatch(r'[2-9]\d{6,7}',digits) and not resolve_area_code(city,province) else 'subscriber length incompatible with resolved area code' if re.fullmatch(r'[2-9]\d{6,7}',digits) else 'malformed, unsupported, short service number, or incomplete published number'
     reasons[reason]+=1
     unresolved.append({'type':kind,'name':r.get('n') or r.get('name'),'city':city,'province':province,'original':raw,'reason':reason})
    all_normalized.append({'type':kind,'id':r.get('id') or r.get('i'),'name':r.get('n') or r.get('name'),'city':city,'province':province,**value})
    if value['local'] and value['tel'] and len(examples)<5:
     examples.append({'type':kind,'name':r.get('n') or r.get('name'),'city':city,'province':province,'path':str(Path(path).relative_to(ROOT)),**value})
  rows.append((kind,count,reasons))
 assert not any(p or c for p,c in places), 'Nonempty source locations must resolve: '+str(places)
 lines=['# Round 7 area-code report','','Audit date: December 3, 2026. Current manifest-selected payloads in `kidney-care/data/*`; no build or site payload mutation. Counts are published number occurrences, not unique subscriptions. Historical orphan detail shards are excluded. Published phone fields take precedence over rendered `t` pairs.','','| Type | Numbers | Landline codes added | Mobiles normalized | Already-+63 respaced | Resolved | Unresolved | With locals |','|---|---:|---:|---:|---:|---:|---:|---:|']
 for kind,c,_ in rows:lines.append('| '+kind+' | '+' | '.join(str(c[k]) for k in ('total','coded','mobile','respaced','resolved','unresolved','locals'))+' |')
 totals=sum((c for _,c,_ in rows),Counter());lines.append('| Total | '+' | '.join(str(totals[k]) for k in ('total','coded','mobile','respaced','resolved','unresolved','locals'))+' |')
 lines+=['','Already-+63 is an overlapping subset of resolved numbers (including mobiles); other resolved numbers are published domestic or country-coded landlines. “Codes added” counts inference only, not respacing existing codes. Locals are counted even where the main number cannot resolve.','','## Unresolved reasons by type','']
 for kind,_,reasons in rows:
  lines.append(f'- {kind}: '+('; '.join(f'{reason}: {n}' for reason,n in reasons.items()) or 'none')+'.')
 lines+=['','## Geographic validation','','Reference: 82 province units, 1,642 city/municipality rows, HUCs/ICCs included by their own PSGC keys, plus the Special Geographic Area. Municipality PSGC/name lookup precedes province fallback. Cavite and Laguna require a known municipality; their province-level area_code is null. All reference municipalities have one default code, but carrier exchanges can cross geographic boundaries; explicit published codes take precedence.','','Every nonempty source province/municipality pair resolves. The following records publish neither location field and cannot supply an inferred code:','', '| Province | Municipality | Records |','|---|---|---:|']
 for (p,c),n in sorted(places.items()):lines.append(f'| {p or "(missing)"} | {c or "(missing)"} | {n} |')
 lines+=['','## Source conflicts and decisions','','- Rizal: the former table held unknown towns. NTC MC 4-6-98 explicitly covers the province under code 2; all Rizal municipalities now default to 02. No invented split.','- Bacoor: the 1996 NTC allocation and 2018 BSP directory say Cavite 046; the later NTC 2019 advisory reproduced in the Globe Business brief includes Bacoor in 02. Use the newer 02 allocation for compatible eight-digit local numbers. Explicit 046 seven-digit published numbers remain 046; incompatible bare seven-digit Bacoor numbers stay unresolved.','- Meycauayan: the BSP 2018 directory says 02; NTC’s Bulacan allocation is 044 and the current provincial government publishes +63(44) for Meycauayan. Correct the former 02 override to 044. Do not convert an eight-digit bare number to 044.','- Obando: an older PLDT manual lists 02; NTC’s province allocation is 044. Use 044; explicit 02 contacts remain authoritative.','- Davao de Oro: secondary pages disagree between 084 and 087. Use its parent Davao del Norte NTC allocation 084, corroborated by the provincial judiciary contact in Nabunturan. This is administrative inheritance, not a claim that every operator was individually surveyed.','- New provinces (Zamboanga Sibugay, Dinagat Islands, Davao Occidental, Maguindanao del Norte/Sur) inherit their parent NTC allocation, respectively 062, 086, 082, 064. The SGA inherits Cotabato 064. These inherited mappings are labeled in the JSON basis field.','- PSGC: the PSA download/API is access-restricted in this session. Identifiers and names come from a pinned 2026-Q2 transcription of PSA data; it supplies geography only, never area codes. This is not claimed as a direct fresh PSA verification.','- NTC, PLDT, Globe, and Converge searches were performed. Converge did not yield a complete official allocation list. The Globe-authored migration PDF, hosted by a customer, reproduces the NTC advisory; its hosting limitation is disclosed. No Google Maps data was obtained or used.','','## Artifacts and scope','','`r7-local-examples.md` contains five actual contacts. `reports/r7-phone-normalized.json` contains every derived value and unresolved reason list for review; source payloads remain unchanged. The Python build helper now emits international display, main-number tel, local, and display text for downstream builds. UI integration requires the existing UI owner to use displayText and per-number results. No existing UI files were edited.','','The requested Downloads destinations are outside this session’s writable roots. Reports and the readable CSV are staged at `tools/locator/r7-area-code-report.md`, `tools/locator/r7-local-examples.md`, and `tools/locator/reference/ph-area-codes.csv`; they were not copied into Downloads.']
 (output/'r7-area-code-report.md').write_text('\n'.join(lines)+'\n')
 ex=['# Round 7 real local-number examples','','Current manifest-selected source payloads; published text retained.','']
 for e in examples:
  ex += [f'## {e["name"]} ({e["type"]})',f'- Location: {e["city"]}, {e["province"]}',f'- Published: `{e["original"]}`',f'- Display: `{e["displayText"]}`',f'- Dial: `tel:{e["tel"]}`',f'- Source: `{e["path"]}`','']
 ex+=['| Type | Number occurrences with locals |','|---|---:|']+[f'| {k} | {c["locals"]} |' for k,c,_ in rows]
 (output/'r7-local-examples.md').write_text('\n'.join(ex)+'\n')
 (output/'reports').mkdir(exist_ok=True)
 (output/'reports/r7-phone-normalized.json').write_text(json.dumps({'counts':{k:dict(c) for k,c,_ in rows},'numbers':all_normalized,'unresolved':unresolved},ensure_ascii=False,separators=(',',':'))+'\n')
 print('\n'.join(lines[:19]));print('Unresolved place pairs:',len(places));print('Examples:',len(examples))
if __name__=='__main__':main()
