"""Reviewed pairs are scoped by facility and original seven-digit subscriber."""
import copy
import json
from pathlib import Path
import unittest
from compact import outputs
from phone_normalize import enrich, MIGRATIONS, migration_legacy
ROOT = Path(__file__).resolve().parents[2]

class MigrationTests(unittest.TestCase):
    def test_reviewed_scope_and_exclusions(self):
        reviewed = json.loads((ROOT/'data/locator/reviewed-phone-migrations.json').read_text())
        self.assertEqual(len(reviewed['approved']),245)
        self.assertEqual(len(MIGRATIONS),164)
        for item in reviewed['review']:
            self.assertNotIn(item['legacy'],[v['legacy'] for v in MIGRATIONS.get(item['id'],[])])
        for item in reviewed['approved']:
            raw = '+63 02 '+item['legacy']+' loc. 123'
            row = dict(id=item['id'],phone=raw,c='Quezon City',p='Metro Manila')
            enrich(row)
            self.assertEqual(row['phone'],raw)
            self.assertEqual(row['phone_migrations'][0]['tel'],item['tel'])
            self.assertRegex(item['tel'],r'^\+632\d{8}$')
            self.assertEqual(migration_legacy(raw),item['legacy'])
            wrong = dict(row,id='unrelated');enrich(wrong)
            self.assertNotIn('phone_migrations',wrong)
            row['phone']='09171234567';enrich(row)
            self.assertNotIn('phone_migrations',row)
            self.assertEqual(row['phone_overrides'][0]['phone_tel'],'+639171234567')

    def test_active_records_and_compact_metadata(self):
        fdc=json.loads(next((ROOT/'kidney-care/data').glob('fdc.*.json')).read_text())
        records=fdc['c']+fdc['z']
        counts={}
        covered=set()
        for kind in ['hospitals','laboratories','blood','ambulance','yakap','gamot','tbdots']:
            directory=ROOT/'kidney-care/data'/kind
            first=json.loads((directory/(kind+'-first.json')).read_text())
            rr=[r for f in first['details'] for r in json.loads((directory/f).read_text())['records']]
            selected=[]
            for row in rr:
                before=copy.deepcopy(row);enrich(row)
                self.assertEqual(row.get('phone'),before.get('phone'))
                if row.get('phone_migrations'):selected.append(row)
            counts[kind]=len(selected)
            if selected:
                compact=outputs(kind,selected,first['meta'])[kind+'-compact.json']
                for row in compact['rows'] if 'rows' in compact else compact.get('records',[]):
                    self.assertIn('+632',row[8])
                    self.assertTrue(row[11]['phone_migrations'])
            records+=rr
        for row in records:
            enrich(row)
            for migration in row.get('phone_migrations',[]):covered.add((row['id'],migration['legacy']))
        expected={(identity,item['legacy']) for identity,items in MIGRATIONS.items() for item in items}
        self.assertEqual(covered,expected,expected-covered)
        print('Affected optional records:',counts,'approved pairs:',len(covered))

if __name__=='__main__':unittest.main()
