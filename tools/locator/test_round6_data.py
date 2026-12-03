import collections,json,unittest
from pathlib import Path
from compact import shard_id
ROOT=Path(__file__).resolve().parents[2]
def read(p):return json.loads(p.read_text())
class PhilHealthData(unittest.TestCase):
 def test_delivery_and_links(self):
  fac=read(ROOT/'data/locator/philhealth-facilities.json')['facilities'];byid={f['facility_id']:f for f in fac};seen=set()
  for kind,total in [('yakap',4138),('gamot',3483),('tbdots',2097)]:
   d=ROOT/'kidney-care/data'/kind;full=read(d/(kind+'.json'))['records'];compact=read(d/(kind+'-compact.json'));manifest=read(d/(kind+'-first.json'))
   self.assertEqual(len(full),total);self.assertNotIn('records',manifest)
   rows={r[0]:r for name in manifest['regions'].values() for r in read(d/name)['records']}
   shards={r['id']:r for name in manifest['details'] for r in read(d/name)['records']}
   self.assertEqual(len(rows),total);self.assertEqual(len(shards),total)
   for r in full:
    self.assertNotIn(r['id'],seen);seen.add(r['id']);self.assertEqual(r,shards[r['id']]);row=rows[r['id']]
    f=byid[r['facility_id']];self.assertEqual(row[10],{k:r[k] for k in ('facility_id','types','record_ids')});self.assertEqual(r['types'],f['types']);self.assertIn(r['id'],f['record_ids'][kind])
    self.assertEqual([compact['strings'][i] if i is not None else None for i in row[2:5]],[r['c'],r['p'],r['r']])
    self.assertTrue(r['source_url'].endswith('#page='+str(r['source_page'])))
    self.assertEqual(row[5:7],[(r[k] if r.get('precision')=='barangay' else round(r[k],5)) if r[k] is not None else None for k in ('x','y')])
  self.assertEqual(len(seen),9718);self.assertEqual(len(fac),8782);self.assertEqual(sum(len(f['types'])>1 for f in fac),875)
 def test_public_contacts_have_independent_sources(self):
  for kind in ('yakap','gamot','tbdots'):
   for r in read(ROOT/f'kidney-care/data/{kind}/{kind}.json')['records']:
    if any(r.get(k) for k in ('public_website','public_email','public_phone')):
     self.assertIn(r['public_contact_source_url'],('https://www.wellcare.com.ph/','https://healthserv.com.ph/contact/','http://www.olcmc.com.ph/'))
     self.assertEqual(r['public_contact_source_name'],"Facility's own website")
 def test_copy_counts(self):
  from philhealth import COPY
  counts=read(ROOT/'kidney-care/data/build-counts.json');self.assertEqual(counts['copy']['tbdots'],COPY);self.assertEqual(counts['services']['tbdots']['copy'],COPY)
  self.assertEqual(counts['services']['tbdots']['records'],2097)
  self.assertEqual(counts['philhealth']['unique_facilities'],8782)
if __name__=='__main__':unittest.main()
