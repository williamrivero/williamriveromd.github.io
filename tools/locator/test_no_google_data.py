import unittest
from check_no_google_data import violations
class NoGoogleData(unittest.TestCase):
 def test_forbidden_columns(self):
  for key in ('Maps candidate address','Maps latitude/longitude','Maps candidate pin','Maps candidate telephone(s)','Published opening hours','Google Maps listing name'):
   self.assertTrue(violations('{"'+key+'":"lead"}'))
 def test_embedded_values(self):
  self.assertTrue(violations('const address = "private candidate";',{'private candidate'}))
  self.assertTrue(violations('<p>private candidate</p>',{'private candidate'}))
 def test_values_and_links(self):
  self.assertTrue(violations('{"a":"private candidate"}',{'private candidate'}))
  self.assertTrue(violations('{"url":"https://maps.app.goo.gl/abc"}'))
  self.assertFalse(violations('{"a":"Official street","source_url":"https://www.philhealth.gov.ph/"}',{'private candidate'}))
if __name__=='__main__':unittest.main()
