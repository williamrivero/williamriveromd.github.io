#!/usr/bin/env python3
"""Build hospital level metadata and Level 3 inquiry cards from recorded NHFR IDs.

Levels are a retained extract of the DOH NHFR Service Capability column;
never infer HD accreditation or an active HD service from the hospital level.
"""
import hashlib,json,argparse,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def build():
    source=json.loads((ROOT/'data/locator/nhfr/hospital-levels.json').read_text())
    directory=ROOT/'kidney-care/data/hospitals'
    manifest=json.loads((directory/'hospitals-first.json').read_text())
    records=[r for name in manifest['details'] for r in json.loads((directory/name).read_text())['records']]
    levels={r['id']:source['levels'][r['id']] for r in records if r['id'] in source['levels']}
    inquiries=[dict(r,hospital_level=levels[r['id']]) for r in records if levels.get(r['id'])=='Level 3']
    assert inquiries and any('SANTO TOMAS HOSPITAL' in r['n'] for r in inquiries)
    def identity(name):
        text=unicodedata.normalize('NFKD',name).encode('ascii','ignore').decode().lower()
        text=' '.join(re.findall('[a-z0-9]+',text))
        return ' '.join(re.sub(r'\b(inc|incorporated|corp|corporation)\b','',text).split())
    kidney=json.loads(next((ROOT/'kidney-care/data').glob('fdc.*.json')).read_text())['c']
    links={}
    for center in kidney:
        matches=[r for r in records if identity(r['n'])==identity(center['n'])]
        # Full branch name must identify exactly one hospital nationally.
        if len(matches)==1 and levels.get(matches[0]['id'])=='Level 3':
            links[center['id']]=matches[0]['id']
    payload=dict(kidney_links=links,meta={k:v for k,v in source.items() if k!='levels'},levels=levels,records=inquiries)
    raw=(json.dumps(payload,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    out=ROOT/'kidney-care/data'/('hospital-inquiries.'+hashlib.sha256(raw).hexdigest()[:12]+'.json')
    return out,raw
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
    out,raw=build()
    if args.check:
        assert out.exists() and out.read_bytes()==raw, 'Rebuild hospital inquiry data'
    else:
        for old in out.parent.glob('hospital-inquiries.*.json'):
            if old!=out:old.unlink()
        out.write_bytes(raw)
    data=json.loads(raw);print(f"{len(data['levels'])} hospital levels; {len(data['records'])} Level 3 inquiry records; {sum(r['x'] is not None and r['y'] is not None for r in data['records'])} mapped")
