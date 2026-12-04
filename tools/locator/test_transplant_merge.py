"""Check the reviewed cross-source identity without conflating St. Luke's branches."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[2]
payload = json.loads(next((root / 'kidney-care/data').glob('fdc.*.json')).read_text())
records = payload['z']
qc = [r for r in records if 'LUKE' in r['n'].upper() and r['m'].lower() == 'quezon city']
assert len(qc) == 1, 'Quezon City must have one St. Luke’s transplant record'
record = qc[0]
assert record['id'] == '4011b86d'
assert record['nhfr_code'] == 'DOH000000000054604'
assert record['display_name'] == "ST. LUKE'S MEDICAL CENTER-QUEZON CITY"
assert record['philhealth_accredited'] and record['doh_licensed']
assert record['philhealth_label'] == 'PhilHealth-contracted'
assert record['zp'] == ['kt']
assert (record['y'], record['x'], record['q']) == (14.623077, 121.023178, 'facility')
assert record['phone'] == '723-0101'
assert ['qps@stlukes.com.ph', 1] in record['e']
assert "ST. LUKE'S MEDICAL CENTER" in record['old_names']
assert any(r['id'] == 'nhfr-DOH000000000051928' and r['m'] == 'CITY OF TAGUIG' for r in records)
assert not any(r['id'] == 'nhfr-DOH000000000054604' for r in records)
assert payload['meta']['z']['count'] == len(records)
assert payload['meta']['z']['transplant'] == sum(any(p.startswith('kt') for p in r['zp']) for r in records)
manifest = json.loads((root / 'kidney-care/data/kidney-lazy-manifest.json').read_text())
live = json.loads((root / 'kidney-care/data' / manifest['layers']['kt']['file']).read_text())
assert next(r for r in live['z'] if r['id'] == record['id']) == record
assert not any(r['id'] == 'nhfr-DOH000000000054604' for r in live['z'])
assert manifest['source'] == next((root / 'kidney-care/data').glob('fdc.*.json')).name
print('PASS: St. Luke’s Quezon City merged; services, contacts, provenance, pin and Global City preserved.')
