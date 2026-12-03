#!/usr/bin/env python3
"""Measure current builder outputs in raw and reproducible gzip bytes, offline."""
import gzip,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def size(path):
 raw=path.read_bytes();return dict(raw=len(raw),gzip=len(gzip.compress(raw,mtime=0)))
def main():
 data=ROOT/'kidney-care/data';result={}
 for kind in ('yakap','gamot','tbdots','hospitals','laboratories','blood','ambulance'):
  d=data/kind;manifest=json.loads((d/f'{kind}-first.json').read_text());shards=[size(d/n) for n in manifest['details']]
  result[kind]=dict(old_full=size(d/f'{kind}.json') if (d/f'{kind}.json').exists() else None,compact_national=size(d/f'{kind}-compact.json'),manifest=size(d/f'{kind}-first.json'),regions={g:size(d/n) for g,n in manifest['regions'].items()},detail_shards=dict(count=len(shards),total={k:sum(s[k] for s in shards) for k in ('raw','gzip')},min={k:min(s[k] for s in shards) for k in ('raw','gzip')},max={k:max(s[k] for s in shards) for k in ('raw','gzip')}))
 for kind in ('hospitals','laboratories','blood','ambulance'):
  entry=result[kind];entry['bytes_before_activation']=0
  entry['first_load_gzip']={g:entry['manifest']['gzip']+v['gzip'] for g,v in entry['regions'].items()}
 result['build-counts']=size(data/'build-counts.json')
 fdc=next(data.glob('fdc.*.json'))
 result['hd-pd-transplant']=dict(file=fdc.name,shared_payload=size(fdc))
 result['assist-local']=dict(full=size(data/'assist-local/assist-local.json'))
 d=data/'financial-assistance';manifest=json.loads((d/'manifest.json').read_text());shards=[size(d/s['file']) for s in manifest['shards']]
 result['financial-assistance']=dict(manifest=size(d/'manifest.json'),shards=dict(count=len(shards),total={k:sum(s[k] for s in shards) for k in ('raw','gzip')}))
 (ROOT/'tools/locator/activation-sizes.json').write_text(json.dumps(result,indent=2)+'\n')
 print('Updated tools/locator/activation-sizes.json from current final payloads')
if __name__=='__main__':main()
