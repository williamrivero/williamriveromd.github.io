#!/usr/bin/env python3
"""Build hospital level metadata and Level 3 inquiry cards from recorded NHFR IDs.

Levels are a retained extract of the DOH NHFR Service Capability column;
never infer HD accreditation or an active HD service from the hospital level.
"""
import hashlib,json,argparse,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
DOH_ROWS=ROOT/'data/locator/doh-2025-hospital-dialysis-rows.json'
def hd_kind(c):
    if c['id'].startswith('doh25-'): return 'doh'
    if c['id'].startswith('nhfr-'): return 'nhfr'
    if c.get('supplied_by'): return 'reported'
    return 'philhealth'
def hospital_dialysis(records,kidney,identity,city):
    """Hospital NHFR id -> DOH 2025 dialysis listing and the Finder dialysis records that are the same hospital.

    s: station counts in the DOH 2025 licensed-hospitals list (one value; two when its rows disagree), [] when the list
    names dialysis without a count. l: [id, name, city, kind] Finder hemodialysis listings at this hospital (same name and
    city, or linked by NHFR code). o: same name in another city (its own unit). Only rows matched to an NHFR hospital.
    """
    by_id={r['id']:r for r in records}
    rows=json.loads(DOH_ROWS.read_text(encoding='utf-8'))['rows']
    out={}
    for r in rows:
        h=r['hospital_id']
        if not h or h not in by_id or (r.get('remarks') or '').lower().startswith('delisting'): continue
        e=out.setdefault(h,{'s':[], 'e':'s'})
        if r['stations'] and r['stations'] not in e['s']: e['s'].append(r['stations'])
        if r['evidence']=='named': e['e']='n'
    stations={(s['hospital'],s['city']):s['id'] for s in json.loads((ROOT/'data/locator/doh-2025-station-counts.json').read_text())['centers']}
    row_hospital={(r['name'],r['city']):r['hospital_id'] for r in rows}
    linked={}
    for key,cid in stations.items():
        if row_hospital.get(key): linked.setdefault(row_hospital[key],set()).add(cid)
    name_index={}
    for r in records: name_index.setdefault(identity(r['n']),[]).append(r)
    for c in kidney:
        if c.get('facility_id') in out: linked.setdefault(c['facility_id'],set()).add(c['id']); continue
        same=name_index.get(identity(c['n']),[])
        if len(same)==1 and same[0]['id'] in out:
            h=same[0]
            if city(c.get('m') or c.get('c'))==city(h['c']): linked.setdefault(h['id'],set()).add(c['id'])
            else: out[h['id']].setdefault('o',[]).append([c['id'],c.get('display_name') or c['n'],c.get('m') or c.get('c') or '',hd_kind(c)])
    by_kid={c['id']:c for c in kidney}
    for h,ids in linked.items():
        out[h]['l']=[[i,by_kid[i].get('display_name') or by_kid[i]['n'],by_kid[i].get('m') or by_kid[i].get('c') or '',hd_kind(by_kid[i])] for i in sorted(ids) if i in by_kid]
    for h,e in out.items():
        e['n']=by_id[h].get('display_name') or by_id[h]['n']
        e['c']=by_id[h]['c']
        e['s'].sort()
        for k in ('l','o'):
            if k in e: e[k].sort()
    return dict(sorted(out.items()))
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
    def city(name):
        text=unicodedata.normalize('NFKD',name or '').encode('ascii','ignore').decode().lower()
        text=re.sub(r'\(.*?\)|\bcity of\b|\bcity\b|\bmunicipality of\b','',text)
        return ' '.join(re.findall('[a-z0-9]+',text.replace('sta.','santa').replace('sto.','santo')))
    links={}
    for center in kidney:
        matches=[r for r in records if identity(r['n'])==identity(center['n'])]
        # Full branch name must identify exactly one hospital nationally, in the same city: a unit with the
        # hospital's name elsewhere (Makati Medical Center's Cubao unit, St. Luke's BF Homes) keeps its own card.
        if len(matches)==1 and levels.get(matches[0]['id'])=='Level 3' and city(center.get('m') or center.get('c'))==city(matches[0]['c']):
            links[center['id']]=matches[0]['id']
    dialysis=hospital_dialysis(records,kidney,identity,city)
    payload=dict(kidney_links=links,meta={k:v for k,v in source.items() if k!='levels'},levels=levels,records=inquiries,dialysis=dialysis)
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
    data=json.loads(raw);print(f"{len(data['dialysis'])} hospitals with DOH 2025 dialysis listings; {len(data['levels'])} hospital levels; {len(data['records'])} Level 3 inquiry records; {sum(r['x'] is not None and r['y'] is not None for r in data['records'])} mapped")
