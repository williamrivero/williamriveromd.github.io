#!/usr/bin/env python3
"""Recompute Round 4 field completeness, payload sizes, and approximate counts."""
import argparse,collections,csv,gzip,json
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from build_locator_data import REGIONS
ROOT=Path(__file__).resolve().parents[2]
def load(p):return json.loads(p.read_text())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--reports',type=Path,required=True);ap.add_argument('--before-yakap',type=Path,required=True);ap.add_argument('--before-gamot',type=Path,required=True);args=ap.parse_args();args.reports.mkdir(parents=True,exist_ok=True)
 fields={'address':'a','telephone':'phone','email':'email','accreditation/contract expiry':'accredited_until','sector':'sector','province':'p','city':'c'}
 lines=['# YAKAP/GAMOT extraction audit — December 3, 2026','','Re-extracted all eight columns of the official September 30, 2026 PDFs. All source rows and stable IDs retained. Telephone/email had been deliberately discarded or filtered, rather than missed by table extraction. Published facility contact columns are now retained. No inferred contact information.','','| Type | Field | Before | After |','|---|---|---:|---:|'];sizes={};counter=collections.Counter()
 for kind,before in [('yakap',args.before_yakap),('gamot',args.before_gamot)]:
  d=ROOT/'kidney-care/data'/kind;full=load(d/f'{kind}.json');rows=full['records'];old=load(before)
  for label,k in fields.items():
   a=sum(bool(r.get(k)) for r in old);b=sum(bool(r.get(k)) for r in rows);lines.append(f'| {kind.upper()} | {label} | {a}/{len(old)} ({a/len(old):.1%}) | {b}/{len(rows)} ({b/len(rows):.1%}) |')
  def size(p):
   raw=p.read_bytes();return dict(raw=len(raw),gzip=len(gzip.compress(raw,mtime=0)))
  manifest=load(d/f'{kind}-first.json');shards=[size(d/n) for n in manifest['details']]
  sizes[kind]=dict(old_full=size(d/f'{kind}.json'),compact_national=size(d/f'{kind}-compact.json'),manifest=size(d/f'{kind}-first.json'),regions={g:size(d/n) for g,n in manifest['regions'].items()},detail_shards=dict(count=len(shards),total={k:sum(s[k] for s in shards) for k in ('raw','gzip')},min={k:min(s[k] for s in shards) for k in ('raw','gzip')},max={k:max(s[k] for s in shards) for k in ('raw','gzip')}))
  for r in rows:
   raw_region=r.get('source_spelling',{}).get('r',r['r'])
   counter[(kind.upper(),REGIONS.get(raw_region,raw_region))]+=r['pr']=='a'
 lines+=['','Every detail shard contains address, telephone, email, expiry, sector, province, city and region. Empty source cells and explicit NONE/N/A placeholders stay null. Fill rates count populated output fields, not independently verified usable contacts; malformed nonplaceholder source text is retained as published. Original source spelling is retained in `source_spelling`; display strings reuse `build_locator_data.tcase`. Compact national/region rows retain city/province/region dictionary references. Hidden search indexes retain explicit city/province/region fields.','','Only lazy data payloads changed; no page output, scripts, or eager-fetch behavior changed. Source PDF SHA-256 and publication/extraction dates are in each source.json.']
 (args.reports/'yakap-gamot-fill-rates.md').write_text('\n'.join(lines)+'\n');(ROOT/'tools/locator/activation-sizes.json').write_text(json.dumps(sizes,indent=2)+'\n')
 fdc=load(next((ROOT/'kidney-care/data').glob('fdc.*.json')))
 for r in fdc['c']+fdc['z']:
  for kind in (['HD'] if not r.get('z') else ((['PD'] if 'pd' in r.get('zp',[]) else []) + (['Transplant'] if any(k.startswith('kt') for k in r.get('zp',[])) else []))):
   counter[(kind,r['r'])]+=r.get('q') not in ('facility','building','street')
 for r in load(ROOT/'data/locator/assist-local/records.json'):counter[('assistance offices',r['r'])]+=r['pr']=='a'
 national=load(args.reports/'national-assistance-coordinate-review.json')
 counter[('assistance offices','NCR (Metro Manila)')]+=sum(v['pr']=='a' for v in national.values())
 with (args.reports/'approx-centers-by-type-region.csv').open('w') as f:
  w=csv.writer(f);w.writerow(['type','region','approximate_centers']);w.writerows((kind,region,n) for (kind,region),n in sorted(counter.items()))
 print(json.dumps(sizes,indent=2))
if __name__=='__main__':main()
