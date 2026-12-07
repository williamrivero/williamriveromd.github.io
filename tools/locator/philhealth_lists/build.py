#!/usr/bin/env python3.13
"""Build map data for the extra PhilHealth lists (abtc, hiv, asc); --check never writes.

Pins, best first (no network, no geocoder):
1. The same facility (same normalized name and city) already on the map from the PhilHealth YAKAP,
   GAMOT or TB-DOTS lists or the DOH NHFR hospital list: its pin is reused.
2. Otherwise the municipality land interior point already used for PhilHealth records in that
   province and city/municipality (approximate; never a facility entrance).
3. Otherwise no pin: the record stays searchable in Centers.
"""
import argparse, glob, json, re, sys, unicodedata
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from build_locator_data import tcase

ROOT = Path(__file__).resolve().parents[3]
KINDS = {'abtc': 'ab', 'hiv': 'hv', 'asc': 'as', 'cancer': 'cn'}
TITLES = {'abtc': 'PhilHealth Animal Bite Package providers', 'hiv': 'DOH-designated HIV treatment hubs (PhilHealth list)',
          'asc': 'PhilHealth-accredited ambulatory surgical clinics',
          'cancer': 'PhilHealth cancer screening test providers and cancer treatment facilities'}
# The cancer choice combines two PhilHealth lists; a treatment facility also on the screening list becomes one record.
PARTS = {'cancer': (('cts', 'cs'), ('ctf', 'ct'))}


def load_rows(kind):
    if kind not in PARTS:
        src = ROOT / 'data/locator' / kind
        source = json.loads((src / 'source.json').read_text())
        rows = json.loads((src / 'published-records.json').read_text())
        for r in rows:
            r['_id'] = f"{KINDS[kind]}-{r['source_row']:04d}"; r['_url'] = source['source_url']
        return rows, source
    rows, sources, seen = [], [], {}
    for part, prefix in PARTS[kind]:
        src = ROOT / 'data/locator' / part
        source = json.loads((src / 'source.json').read_text()); sources.append(source)
        for r in json.loads((src / 'published-records.json').read_text()):
            r = dict(r, _id=f"{prefix}-{r['source_row']:04d}", _url=source['source_url'], treatment=part == 'ctf')
            key = (norm(r['n']), norm(r['c']))
            if key in seen:
                seen[key]['treatment'] = seen[key]['treatment'] or r['treatment']
                seen[key]['_also'] = r['_id']
                continue
            seen[key] = r; rows.append(r)
    source = dict(sources[0], source_name=' and '.join(x['source_name'] for x in sources),
                  source_urls=[x['source_url'] for x in sources])
    return rows, source


def norm(s):
    s = unicodedata.normalize('NFKD', s or '').encode('ascii', 'ignore').decode().upper()
    s = re.sub(r'\([^)]*\)', ' ', s)
    s = re.sub(r'\bSTA\.?\s', 'SANTA ', s); s = re.sub(r'\bSTO\.?\s', 'SANTO ', s)
    s = re.sub(r'\b(CITY|OF|MUNICIPALITY|PROVINCE|THE|INC|INCORPORATED|CORP|CORPORATION|CO)\b', ' ', s)
    return re.sub(r'[^A-Z0-9]', '', s)


def lookups():
    facility, muni = {}, {}
    for kind in ('tbdots', 'gamot', 'yakap'):
        for r in json.loads((ROOT / f'data/locator/{kind}/official-records.json').read_text()):
            if r.get('x') is None:
                continue
            key = (norm(r['n']), norm(r['c']))
            if r.get('pr') == 'p' or key not in facility:
                facility[key] = dict(x=r['x'], y=r['y'], pr=r.get('pr'), via=r['id'])
            if r.get('pr') == 'a':
                muni.setdefault((norm(r['p']), norm(r['c'])), (r['x'], r['y']))
                muni.setdefault(('', norm(r['c'])), (r['x'], r['y']))
    for f in sorted(glob.glob(str(ROOT / 'kidney-care/data/hospitals/hospitals-compact-region-*.json'))):
        d = json.loads(Path(f).read_text())
        for row in d['records']:
            if row[5] is None:
                continue
            key = (norm(row[1]), norm(d['strings'][row[2]]))
            facility.setdefault(key, dict(x=row[5], y=row[6], pr=row[7], via=row[0]))
    return facility, muni


def build(kind):
    rows, source = load_rows(kind)
    facility, muni = lookups()
    from phone_normalize import enrich
    out, how = [], Counter()
    for r in rows:
        rec = dict(id=r['_id'], type=kind, n=r['n'], a=r['a'], c=r['c'], p=r['p'], r=r['r'],
                   phone=r.get('phone'), email=r.get('email'), sector=r.get('sector'),
                   accredited_until=r.get('accredited_until'), source_page=r['source_page'], source_row=r['source_row'],
                   source_url=r['_url'] + '#page=' + str(r['source_page']))
        if kind == 'cancer':
            rec.update(tests=r.get('tests') or [], treatment=r['treatment'])
        hit = facility.get((norm(r['n']), norm(r['c'])))
        if hit:
            rec.update(x=hit['x'], y=hit['y'], pr=hit['pr']); how['same facility'] += 1
        else:
            pt = muni.get((norm(r['p']), norm(r['c']))) or muni.get(('', norm(r['c'])))
            if pt:
                rec.update(x=pt[0], y=pt[1], pr='a'); how['municipality point'] += 1
            else:
                rec.update(x=None, y=None, pr=None); how['no pin'] += 1
        rec['source_spelling'] = {k: rec.get(k) for k in ('n', 'a', 'c', 'p', 'r', 'phone', 'email')}
        for k in ('n', 'a', 'c', 'p', 'r'):
            rec[k] = tcase(rec[k]) if rec.get(k) else None
        for k in ('phone', 'email'):
            if str(rec.get(k) or '').strip().lower() in ('none', 'n/a', 'na', '-'):
                rec[k] = None
        enrich(rec)
        out.append(rec)
    meta = dict(type=kind, title=TITLES[kind], source_name=source['source_name'], source_url=source['source_url'],
                published=source['published'], extracted=source['extracted'], count=len(out),
                pin_methods=dict(how), precision_counts={str(k): v for k, v in Counter(r['pr'] for r in out).items()},
                coverage='Nationwide official source records. Pins reuse the same facility already on the map where names match; others are municipality land interior points, not facility entrances.',
                license_note=source['license_note'])
    index = [[r['id'], r['n'], r['c'], kind, r['p'], r['r'], r['a'] or '', [], '', ''] for r in out]
    return {kind + '.json': dict(meta=meta, records=out), kind + '-index.json': dict(meta=dict(type=kind, count=len(index)), records=index)}, how


def main():
    ap = argparse.ArgumentParser(description=__doc__); ap.add_argument('kinds', nargs='*', default=list(KINDS)); ap.add_argument('--check', action='store_true')
    args = ap.parse_args(); stale = []
    for kind in args.kinds:
        if not all((ROOT / 'data/locator' / k / 'published-records.json').exists() for k in ([x for x, _ in PARTS[kind]] if kind in PARTS else [kind])):
            print(f'{kind}: no extracted records yet; skipped'); continue
        payloads, how = build(kind)
        for name, data in payloads.items():
            path = ROOT / 'kidney-care/data' / kind / name
            content = (json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n').encode()
            if args.check:
                if not path.exists() or path.read_bytes() != content: stale.append(str(path.relative_to(ROOT)))
            else:
                path.parent.mkdir(parents=True, exist_ok=True); path.write_bytes(content)
        print(kind, data['meta']['count'], dict(how))
    if stale: raise SystemExit('Stale generated files: ' + ', '.join(stale))


if __name__ == '__main__':
    main()
