#!/usr/bin/env python3
"""Build small page-config counts after the service builders; offline and deterministic."""
import argparse
from collections import Counter
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / 'kidney-care/data'


def read(path):
    return json.loads(path.read_text())


def build():
    services = {}
    for kind in ('yakap', 'gamot', 'tbdots'):
        manifest = read(DATA / kind / f'{kind}-first.json')
        rows = read(DATA / kind / f'{kind}.json')['records']
        identities = {tuple(r[k] for k in ('n', 'a', 'c', 'p', 'r')) for r in rows}
        services[kind] = dict(**manifest['counts'], distinct_published_identities=len(identities),
                              unique_facilities=len({r['facility_id'] for r in rows}),
                              scope='Nationwide published service records; unique_facilities counts linked Centers rows')
    for kind in ('abtc', 'hiv', 'asc', 'cancer'):
        path = DATA / kind / f'{kind}.json'
        if path.exists():
            rows = read(path)['records']
            services[kind] = dict(records=len(rows), by_region=dict(sorted(Counter(r['r'] for r in rows).items())),
                                  unmapped=sum(r.get('x') is None for r in rows),
                                  scope='Nationwide PhilHealth list records (September 30, 2026); pins reuse the same facility where names match, otherwise the town center')
    nhfr = DATA / 'nhfr-counts.json'
    if nhfr.exists(): services.update(read(nhfr)['services'])
    blood = DATA / 'blood/blood-first.json'
    if blood.exists(): services['blood'] = read(blood)['counts']
    # Counts-only startup must not fetch the combined kidney record payload.
    fdc_files = list(DATA.glob('fdc.*.json'))
    assert len(fdc_files) == 1, 'Expected one current FDC input'
    kidney = read(fdc_files[0])
    for kind in ('hd', 'pd', 'kt'):
        rows = kidney['c'] if kind == 'hd' else [r for r in kidney['z']
            if any(p == 'pd' if kind == 'pd' else p.startswith('kt') for p in r['zp'])]
        services[kind] = dict(records=len(rows),
            by_region=dict(sorted(Counter(r['r'] for r in rows).items())),
            unmapped=sum(r.get('x') is None or r.get('y') is None for r in rows),
            scope='Source service records; kidney types overlap and cannot be summed as unique facilities')
    services['tbdots']['copy'] = __import__('philhealth').COPY
    national = read(DATA / 'financial-assistance/manifest.json')
    pins = [f for s in national['shards'] for f in read(DATA / 'financial-assistance' / s['file'])['features']]
    badges = list(national['badges'].values())
    local = read(DATA / 'assist-local/assist-local.json')['records']
    by_subtype = Counter(f['properties']['type'] for f in pins)
    by_subtype.update(r['type'] for r in badges)
    by_subtype.update(r['sub'] for r in local)
    ids = [f['properties']['id'] for f in pins] + [r['id'] for r in badges] + [r['id'] for r in local]
    assert len(set(ids)) == len(ids), 'Assistance office IDs must be unique'
    mapped_local = sum(r['x'] is not None and r['y'] is not None for r in local)
    services['assistance'] = dict(records=len(ids), by_subtype=dict(sorted(by_subtype.items())),
        national_records=len(pins)+len(badges), local_records=len(local),
        standalone_pins=len(pins)+mapped_local, hospital_badges=len(badges),
        lookup_only=len(local)-mapped_local,
        scope='Partial verified office coverage; not a nationwide total or merged map-card count')
    assert services['assistance']['national_records'] == sum(national['counts'].values())
    facilities = read(ROOT/'data/locator/philhealth-facilities.json')['facilities']
    return dict(v=1, services=services, copy={'tbdots':__import__('philhealth').COPY},
                philhealth=dict(records=sum(services[k]['records'] for k in ('yakap','gamot','tbdots')),unique_facilities=len(facilities),multi_badge_facilities=sum(len(f['types'])>1 for f in facilities)),
                note='Build-time source-record counts. Label filtered runtime counts in this view. Do not add service totals to infer unique facilities.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    from check_no_google_data import check
    check()
    content = json.dumps(build(), ensure_ascii=False, indent=2) + '\n'
    for path in (ROOT/'data/locator/build-counts.json', DATA/'build-counts.json'):
        if args.check:
            assert path.read_text() == content, f'Stale counts: {path}'
        else:
            path.write_text(content)
    print('Build-time counts checked' if args.check else 'Build-time counts built')


if __name__ == '__main__':
    main()
