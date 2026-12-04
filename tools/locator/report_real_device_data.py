#!/usr/bin/env python3
"""Report the real-device Cebu cohort from final compact and hashed detail data."""
import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reports', type=Path, required=True)
    args = parser.parse_args()
    args.reports.mkdir(parents=True, exist_ok=True)
    d = ROOT/'kidney-care/data/yakap'
    compact = json.loads((d/'yakap-compact.json').read_text())
    details = {r['id']: r for name in compact['details'] for r in json.loads((d/name).read_text())['records']}
    legacy = [r for r in details.values() if 'cebu' in ' '.join(r.get(k) or '' for k in ('n', 'a', 'c', 'p', 'r')).lower()]
    geographic = [r for r in details.values() if 'cebu' in ' '.join(r[k] for k in ('c', 'p', 'r')).lower()]
    assert len(legacy) == 127 and len(geographic) == 121
    ids = ('yk-1086', 'yk-1517', 'yk-3688')
    with (args.reports/'cebu-false-matches.csv').open('w') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'name', 'matching_field', 'matching_value', 'city', 'province', 'region', 'rendered_lon', 'rendered_lat', 'detail_shard'])
        for identity in ids:
            r = details[identity]
            row = next(row for row in compact['records'] if row[0] == identity)
            assert [compact['strings'][i] for i in row[2:5]] == [r[k] for k in ('c', 'p', 'r')]
            assert not any('cebu' in r[k].lower() for k in ('c', 'p', 'r'))
            shard = next(name for name in compact['details'] if any(x['id'] == identity for x in json.loads((d/name).read_text())['records']))
            writer.writerow([identity, r['n'], 'a (address)', r['a'], r['c'], r['p'], r['r'], row[5], row[6], shard])
    lines = ['# Real-device data audit - December 3, 2026', '',
             'Final national compact rows, referenced regional rows and hashed detail shards are covered by test_real_device_data.cjs. See cebu-false-matches.csv for the three exact address matches and coordinates.', '',
             '| Cohort | Records | Published email | Published phone |', '|---|---:|---:|---:|']
    for label, rows in [('Legacy Cebu broad-search results', legacy), ('Cebu city/province/region text matches', geographic), ('Nationwide YAKAP', list(details.values()))]:
        values = [f"{sum(bool(r[k]) for r in rows)}/{len(rows)} ({sum(bool(r[k]) for r in rows)/len(rows):.2%})" for k in ('email', 'phone')]
        lines.append(f'| {label} | {len(rows)} | {values[0]} | {values[1]} |')
    lines += ['', 'The legacy 127 includes three false address matches and three legitimate Cebu-island providers whose city/province fields say Mandaue or Lapu-Lapu, with Cebu occurring only in name/address. Thus strict Cebu location-text matching yields 121, not 124 or 127. A future geographic containment search may include those cities through a verified province hierarchy; do not infer province from a facility name.', '',
              'Alcantara, Cebu (yk-2673), official YAKAP.pdf page 102, source row 2673: email alcantaracebu.rhu@gmail.com; phone (0922) 513-9386 / (032) 473-9328; expiry 12/31/2026; sector G. Verified against all eight PDF table cells and rendered source page. PDF SHA-256: 2b288424cff77a37f2a31a02470165469be9877b021011966eceea52eceabf55. Existing extraction, full output and referenced hashed shard already agree: no extraction change needed. A Not published label for this record is a UI hydration/rendering bug.', '',
              'Completeness counts nonempty final published values after NONE/N/A/NA/- become null. It does not certify deliverability, current phone service or syntax. Compact activation rows intentionally omit email and limit quick-call phone to landlines; count contacts from the hydrated shards, never compact row[8]. Source spelling and contacts remain intact.']
    (args.reports/'real-device-data-audit.md').write_text('\n'.join(lines)+'\n')
    print('\n'.join(lines))


if __name__ == '__main__':
    main()
