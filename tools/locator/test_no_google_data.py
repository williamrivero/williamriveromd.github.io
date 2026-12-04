import unittest
from check_no_google_data import violations,phone_key,phone_keys
class NoGoogleData(unittest.TestCase):
 def test_official_phone_list_members(self):
  self.assertEqual(phone_keys('5323 8000 / 0945 168 8778 / 0927 420 3053'),{'09451688778','09274203053'})
  self.assertEqual(phone_keys('042 754 2483 / +63 931 173 5174'),{'09311735174'})
  self.assertEqual(phone_keys('Address 0931 173 5174 / 14.6032659520001'),set())
 def test_official_mobile_format_equivalence(self):
  self.assertEqual(phone_key('0917 123 4567'),phone_key('+63 917 123 4567'))
  self.assertNotEqual(phone_key('0917 123 4567'),phone_key('0917 123 4568'))
  for value in ('12345678901','lat 09171234567','14.6032659520001'):
   self.assertIsNone(phone_key(value))
 def test_forbidden_columns(self):
  for key in ('Maps candidate address','Maps latitude/longitude','Maps candidate pin','Maps candidate telephone(s)','Published opening hours','Google Maps listing name'):
   self.assertTrue(violations('{"'+key+'":"lead"}'))
 def test_nhfr_payloads(self):
  import json
  from pathlib import Path
  root=Path(__file__).resolve().parents[2]/'kidney-care/data'
  for kind in ('hospitals','laboratories','blood','ambulance'):
   for p in (root/kind).glob('*.json'):self.assertFalse(violations(p.read_text()),str(p))
  for field in ('google_place_id','google_url','maps_latitude','maps_longitude','maps_url'):
   self.assertTrue(violations(json.dumps({field:'lead'})))
 def test_embedded_values(self):
  self.assertTrue(violations('const address = "private candidate";',{'private candidate'}))
  self.assertTrue(violations('<p>private candidate</p>',{'private candidate'}))
 def test_external_street_view_link(self):
  self.assertFalse(violations('https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=14.6%2C121.0'))
  self.assertTrue(violations('https://www.google.com/maps/@14.6,121.0/data=!1sprivatePanorama'))
 def test_values_and_links(self):
  self.assertTrue(violations('{"a":"private candidate"}',{'private candidate'}))
  self.assertTrue(violations('{"url":"https://maps.app.goo.gl/abc"}'))
  self.assertFalse(violations('{"a":"Official street","source_url":"https://www.philhealth.gov.ph/"}',{'private candidate'}))
if __name__=='__main__':unittest.main()
