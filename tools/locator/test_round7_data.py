#!/usr/bin/env python3
"""NHFR licensing holds, shard routing, regional budgets, nulls, and search delivery."""
import csv,gzip,hashlib,json,unittest
from pathlib import Path
from compact import shard_id
ROOT=Path(__file__).resolve().parents[2];DATA=ROOT/'kidney-care/data'
def read(p):return json.loads(p.read_text())
class NHFR(unittest.TestCase):
 def test_regions_details_search_and_budget(self):
  counts=read(DATA/'nhfr-counts.json')['services']
  for kind,total in [('hospitals',1358),('laboratories',4427),('blood',133),('ambulance',160)]:
   d=DATA/kind;first=read(d/(kind+'-first.json'));self.assertNotIn('records',first);self.assertEqual(first['counts']['records'],total)
   details={}
   for i,fn in enumerate(first['details']):
    self.assertIn(hashlib.sha256((d/fn).read_bytes()).hexdigest()[:10],fn)
    for r in read(d/fn)['records']:
     self.assertEqual(shard_id(r['id']),i);self.assertNotIn(r['id'],details);details[r['id']]=r
     self.assertFalse(r['philhealth_accredited'])
     if r.get('source_kind')=='prc':
      self.assertFalse(r['doh_licensed']);self.assertNotIn('licensing_status',r)
     else:
      self.assertTrue(r['doh_licensed']);self.assertEqual(r['licensing_status'],'Licensing Status:With License')
     self.assertEqual(r['location_label'],'Location not mapped' if r['x'] is None else 'Approximate: barangay center')
   self.assertEqual(len(details),total);seen=set()
   for region,fn in first['regions'].items():
    raw=(d/fn).read_bytes();self.assertIn(hashlib.sha256(raw).hexdigest()[:10],fn)
    self.assertLessEqual(len(gzip.compress(raw))+len(gzip.compress((d/(kind+'-first.json')).read_bytes())),100*1024)
    part=json.loads(raw);ss=part['strings']
    for row in part['records']:
     r=details[row[0]];self.assertNotIn(row[0],seen);seen.add(row[0])
     self.assertEqual([ss[i] if i is not None else None for i in row[2:5]],[r['c'],r['p'],r['r']]);self.assertEqual(row[5:7],[r['x'],r['y']])
     self.assertEqual(row[11],{k:r.get(k) for k in ('display_name','barangay','zip','old_names','type','precision','label')})
   self.assertEqual(len(seen),total);self.assertEqual(first['counts']['unmapped'],sum(r['x'] is None for r in details.values()))
   for row in read(d/(kind+'-index.json'))['records']:
    r=details[row[0]];self.assertEqual(row[7:],[r['old_names'],r['barangay'],r['zip']])
 def test_reconciliation(self):
  d=read(ROOT/'data/locator/nhfr/integration.json');summary=read(ROOT/'data/locator/nhfr/reconciliation.json')
  self.assertEqual(len(d['updates']),839);self.assertTrue(all(r['confidence'] in ('high','medium') for r in d['updates'].values()))
  self.assertEqual(summary['services']['dialysis']['held'],49);self.assertEqual(summary['services']['transplant']['held'],2)
  self.assertEqual(len(d['new_hd'])+sum(x['id'].startswith('nhfr-') for x in summary['duplicates']),310)
  self.assertEqual(len(d['new_transplant']),20)
  fdc=read(next(DATA.glob('fdc.*.json')));byid={r['id']:r for r in fdc['c']+fdc['z']}
  review=Path('/tmp/locator-r4-reports/review-low-confidence.csv')
  if review.exists():
   with review.open() as f:held=list(csv.DictReader(f))
   self.assertEqual(len(held),51)
   for u in held:
    self.assertNotIn(u['center_id'],d['updates']);self.assertNotIn('nhfr_code',byid[u['center_id']])
  for cid,u in d['updates'].items():
   self.assertEqual(byid[cid]['nhfr_code'],u['nhfr_code']);self.assertTrue(byid[cid]['philhealth_accredited'])
  from phone_normalize import enrich
  merges=read(ROOT/'data/locator/nhfr/reviewed-merges.json')
  for r in d['new_hd']+d['new_transplant']:
   if r['id'] in merges:
    self.assertNotIn(r['id'],byid)
    target=byid[merges[r['id']]['target']]
    self.assertEqual(target['nhfr_code'],r['nhfr_code']);self.assertTrue(target['philhealth_accredited'])
    continue
   expected=dict(r);enrich(expected)
   self.assertEqual(byid[r['id']],expected);self.assertFalse(r['philhealth_accredited']);self.assertEqual(r['label'],'DOH-licensed; PhilHealth accreditation not listed')
  self.assertEqual(len(read(DATA/'nhfr-water-labs-about.json')['records']),6)
 def test_precise_pins_survive(self):
  from nhfr.overlay import apply_pin,load
  cid=next(iter(load('pins')))
  for fields in [dict(q='building'),dict(q='street'),dict(pr='p'),dict(source_kind='osm'),dict(source_kind='center-confirmed')]:
   r=dict(id=cid,x=120,y=14,**fields);self.assertFalse(apply_pin(r,'q' in fields));self.assertEqual((r['x'],r['y']),(120,14))
if __name__=='__main__':unittest.main()
