"""Address-only fallback rejects ambiguity and preserves better location evidence."""
import json,unittest
from pathlib import Path
from shapely.geometry import box
from nhfr.barangay import AddressCenters
from nhfr.overlay import apply_pin
ROOT=Path(__file__).resolve().parents[2]
class BarangayPins(unittest.TestCase):
 def setUp(self):
  self.point=dict(adm3_pcode='city',adm4_name='San Perfecto',adm4_pcode='bar',x=121.01,y=14.61,inside_barangay=True)
  self.resolver=AddressCenters([self.point],lambda *a:({'adm3_pcode':'city'},box(121,14.6,121.1,14.7)),{})
  self.record=dict(id='example',c='San Juan',p='San Juan City',a='9 San Perfecto St., Brgy. San Perfecto,',x=121.02,y=14.62,pr='a')
 def test_street_address_does_not_imply_street_precision(self):
  self.assertEqual(self.resolver.resolve(self.record)['precision'],'barangay')
 def test_better_and_unmapped_pins(self):
  for fields in [dict(pr='p'),dict(precision='street'),dict(q='facility'),dict(q='osm'),dict(precision='center-confirmed'),dict(source_kind='osm'),dict(source_kind='center-confirmed'),dict(x=None,y=None)]:
   self.assertIsNone(self.resolver.resolve(dict(self.record,**fields)))
 def test_wrong_municipality_and_ambiguous_address(self):
  self.assertIsNone(self.resolver.resolve(dict(self.record,x=120)))
  self.resolver.bycity['city'].append(dict(self.point,adm4_pcode='other'))
  self.assertIsNone(self.resolver.resolve(self.record))
 def test_replacement_outside_municipality_or_unchecked_land(self):
  for fields in [dict(x=120),dict(inside_barangay=False)]:
   self.resolver.bycity['city']=[dict(self.point,**fields)]
   self.assertIsNone(self.resolver.resolve(self.record))
 def test_other_municipality_barangay_is_not_a_candidate(self):
  self.resolver.bycity['city']=[]
  self.resolver.bycity['other']=[self.point]
  self.assertIsNone(self.resolver.resolve(self.record))
 def test_numeric_barangay_requires_explicit_prefix(self):
  self.resolver.bycity['city']=[dict(self.point,adm4_name='9')]
  self.assertIsNone(self.resolver.resolve(dict(self.record,a='9 Main Street')))
  self.assertIsNotNone(self.resolver.resolve(dict(self.record,a='Main Street, Brgy. 9')))
 def test_overlay_preserves_better_pins(self):
  from unittest.mock import patch
  move=self.resolver.resolve(self.record)
  with patch('nhfr.overlay.load',return_value={'example':move}):
   for fields in [dict(pr='p'),dict(precision='street'),dict(q='osm'),dict(source_kind='center-confirmed')]:
    record=dict(self.record,**fields);before=dict(record)
    self.assertFalse(apply_pin(record));self.assertEqual(record,before)
   record=dict(self.record)
   self.assertTrue(apply_pin(record));self.assertEqual(record['precision'],'barangay')
   self.assertEqual(record['label'],'Approximate: barangay center')
 def test_san_perfecto_separate_records(self):
  records=[]
  for kind,cid in [('yakap','yk-1487'),('tbdots','tb-0895')]:
   r=next(r for r in json.loads((ROOT/f'kidney-care/data/{kind}/{kind}.json').read_text())['records'] if r['id']==cid)
   self.assertEqual(r['precision'],'barangay');self.assertEqual(r['location_label'],'Approximate: barangay center')
   self.assertEqual(r['barangay'],'San Perfecto');records.append(r)
  self.assertNotEqual(records[0]['facility_id'],records[1]['facility_id'])
if __name__=='__main__':unittest.main()
