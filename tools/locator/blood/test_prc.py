import json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from blood.build import build,SOURCE,OUT
class Directory(unittest.TestCase):
 def test_identity_and_location(self):
  payloads=build();first=payloads['blood-first.json'];records=[r for name in first['details'] for r in payloads[name]['records']];byid={r['id']:r for r in records}
  self.assertEqual(len(records),133);self.assertEqual(len(byid),133)
  entries=json.loads((SOURCE/'prc-directory.json').read_text());self.assertEqual(len(entries),97)
  self.assertEqual(sorted(e['id'] for e in entries),sorted(i for r in records for i in r.get('prc_entries',[])))
  for original in json.loads((SOURCE/'nhfr-base.json').read_text()):
   r=byid[original['id']]
   for key in ('x','y','precision','a','nhfr_code','licensing_status'):self.assertEqual(r[key],original[key])
  new=[r for r in records if r['source_kind']=='prc'];self.assertEqual(len(new),30)
  for r in new:
   self.assertIsNone(r['x']);self.assertIsNone(r['y']);self.assertFalse(r['doh_licensed']);self.assertNotIn('licensing_status',r)
  self.assertEqual(first['counts']['unmapped'],30)
  self.assertEqual(sum(first['counts']['by_activation_region'].values()),133)
  for name,payload in payloads.items():self.assertEqual((OUT/name).read_bytes(),__import__('compact').encode(payload))
 def test_contacts_and_provenance(self):
  text=(SOURCE/'prc-directory.json').read_text();self.assertNotIn('google.com',text);self.assertNotIn('christine.lanorio',text);self.assertNotIn('Latitude',text)
  rows=json.loads(text)
  self.assertTrue(any(r['category']=='Blood Station' for r in rows))
  self.assertTrue(all(r['source_url'].startswith('https://redcross.org.ph/') for r in rows))
  self.assertNotEqual(rows[1]['nhfr_match'],rows[0]['nhfr_match'])
  self.assertEqual(rows[45]['nhfr_match'],rows[47]['nhfr_match'])
  self.assertIsNone(rows[96]['nhfr_match'])
  self.assertEqual(rows[23]['nhfr_match'],rows[24]['nhfr_match'])
  self.assertTrue(rows[29]['nhfr_match'].endswith('044568'))
  self.assertTrue(rows[30]['nhfr_match'].endswith('055816'))
if __name__=='__main__':unittest.main()
