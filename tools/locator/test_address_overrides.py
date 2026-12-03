import copy
import json
import tempfile
import unittest
from pathlib import Path
from check_address_overrides import ROOT, apply_address, load_overrides

class AddressOverrides(unittest.TestCase):
    def test_schema_and_privacy(self):
        row = dict(center_id='test', verified_address='Verified street', lat=14.6, lon=121,
                   precision='building', verified_date='2026-12-03', verified_by='PRIVATE_VERIFIER_SENTINEL',
                   source='center-submitted, confirmed by phone', label='the center, confirmed by phone',
                   source_kind='center-confirmed')
        def validate(rows):
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'input.json'; path.write_text(json.dumps(rows))
                return load_overrides({'test'}, path)
        valid=validate([row]); record={'id':'test','q':'municipality'}; apply_address(record,valid)
        self.assertEqual(record['q'],'building'); self.assertEqual(record['s'],row['verified_address'])
        self.assertNotIn('PRIVATE_VERIFIER_SENTINEL',json.dumps(record))
        self.assertEqual(record['checked'], row['verified_date'])
        self.assertEqual(record['label'], row['label'])
        for kind in ('nhfr', 'osm', 'web', 'center-confirmed'):
            overrides = validate([dict(row, source_kind=kind, attribution='© OpenStreetMap contributors (ODbL)')])
            for identity in ('hd-fixture', 'pd-fixture', 'kt-fixture'):
                candidate = {'id': identity, 'q': 'municipality'}
                fixture = {identity: overrides['test']}
                if kind in ('osm', 'web'):
                    with self.assertRaisesRegex(ValueError, 'cannot be published.*requires nhfr or center-confirmed'):
                        apply_address(candidate, fixture)
                    self.assertEqual(candidate['q'], 'municipality')
                else:
                    apply_address(candidate, fixture)
                    self.assertEqual(candidate['source_kind'], kind)
        osm = {k:v for k,v in row.items() if k != 'verified_by'}
        osm.update(source_kind='osm', attribution='© OpenStreetMap contributors (ODbL)', precision='street')
        overrides = validate([osm])
        for kind in ('yakap', 'gamot'):
            record = dict(id='test', type=kind, pr='a', a='Old address')
            apply_address(record, overrides)
            self.assertEqual(record['pr'], 'p')
            self.assertEqual(record['a'], osm['verified_address'])
            self.assertEqual(record['precision'], 'street')
            self.assertNotIn('verified_by', record)
        with self.assertRaises(ValueError): validate([dict(osm, sender='private')])
        bad=[]
        for key in ('verified_date','verified_by','label','source_kind'):
            value=copy.copy(row);value.pop(key);bad.append([value])
        for key,value in [('label',42),('label',''),('source_kind','unknown'),('precision','facility'),('lat',0),('lon',130),('center_id','unknown'),('verified_date','yesterday'),('sender_email','PRIVATE_SENDER_SENTINEL')]:
            bad.append([dict(row,**{key:value})])
        bad.append([row,row])
        for rows in bad:
            with self.assertRaises((ValueError,TypeError)): validate(rows)
        for path in list((ROOT/'kidney-care/data').rglob('*')) + [ROOT/'kidney-care/index.html']:
            if path.is_file():
                data=path.read_bytes()
                for forbidden in (b'"verified_by"',b'"sender_name"',b'"sender_phone"',b'"sender_email"',b'PRIVATE_VERIFIER_SENTINEL',b'PRIVATE_SENDER_SENTINEL'):
                    self.assertNotIn(forbidden,data,str(path))

if __name__=='__main__': unittest.main()
