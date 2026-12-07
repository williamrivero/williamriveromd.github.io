"""Quick-call payloads work without loading optional formatter or detail chunks."""
import copy
import json
from pathlib import Path
import unittest
from compact import outputs
ROOT = Path(__file__).resolve().parents[2]

class CompactPhoneTests(unittest.TestCase):
    def quick(self, phone, city='', province='', **extra):
        record = dict(id='fixture',n='Facility',c=city,p=province,r='Region',x=None,y=None,pr=None,phone=phone,**extra)
        record['id'] = record.pop('id_override',record['id'])
        before = copy.deepcopy(record)
        result = outputs('hospitals',[record],{})
        row = result['hospitals-compact.json']['records'][0]
        for field in ('phone','public_phone','t'):
            self.assertEqual(record.get(field),before.get(field))
        return row[8] if len(row)>8 else None

    def test_nationwide_complete_and_inferred_numbers(self):
        for phone,city,province,expected in [
            ('(032) 262-0816 loc. 109-110','Danao City','Cebu','+63322620816'),
            ('3032713','Davao City','Davao del Sur','+63823032713'),
            ('7911234','Malolos','Bulacan','+63447911234'),
            ('09171234567','Cebu City','Cebu','+639171234567'),
            ('639171234567.0','Cebu City','Cebu','+639171234567'),
            ('8550 1489 / 045 309 2533','Tarlac','Tarlac','+63453092533'),
            ('88447577.0','Taguig City','City of Taguig','+63288447577'),
            ('(042) 585-8327/','Candelaria','Quezon','+63425858327')]:
            with self.subTest(phone=phone):self.assertIn(expected,self.quick(phone,city,province))
        for kind in ('yakap','gamot'):
            row=dict(id='fixture',n='Facility',c='Cebu City',p='Cebu',r='Region VII',x=None,y=None,pr=None,phone='09171234567')
            self.assertEqual(outputs(kind,[row],{})[kind+'-compact.json']['records'][0][8],'+639171234567')

    def test_official_extra_phone_guard(self):
        self.assertEqual(self.quick('',public_phone='(043)406-2911',public_contact_source_url='http://www.olcmc.com.ph/',public_contact_source_name='Hospital website'),'+63434062911')
        for url,name in [('https://maps.google.com/','Google listing'),('https://example.com/','')]:
            self.assertIsNone(self.quick('',public_phone='(043)406-2911',public_contact_source_url=url,public_contact_source_name=name))

    def test_unresolved_manila_and_reviewed_priority(self):
        reviewed=json.loads((ROOT/'data/locator/reviewed-phone-migrations.json').read_text())
        for item in reviewed['review']:
            self.assertIsNone(self.quick('02 '+item['legacy'],'Quezon City','Metro Manila',id_override=item['id']))
        self.assertEqual(self.quick('3557362.0','Malabon City','City of Malabon'), '+63283557362')
        self.assertIsNone(self.quick('88447577.5','Taguig City','City of Taguig'))
        item=reviewed['approved'][0]
        row=dict(id=item['id'],n='Facility',c='Quezon City',p='Metro Manila',r='NCR',x=None,y=None,pr=None,phone='02 '+item['legacy']+' / 09171234567')
        result=outputs('hospitals',[row],{})['hospitals-compact.json']['records'][0]
        self.assertTrue(result[8].startswith(item['tel']))
        self.assertIn('+639171234567',result[8])
        self.assertTrue(result[11]['phone_migrations'])

if __name__=='__main__':unittest.main()
