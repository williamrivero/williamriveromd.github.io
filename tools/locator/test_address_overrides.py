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
                   source='center-submitted, confirmed by phone')
        def validate(rows):
            with tempfile.TemporaryDirectory() as folder:
                path=Path(folder)/'input.json'; path.write_text(json.dumps(rows))
                return load_overrides({'test'}, path)
        valid=validate([row]); record={'id':'test','q':'municipality'}; apply_address(record,valid)
        self.assertEqual(record['q'],'building'); self.assertEqual(record['s'],row['verified_address'])
        self.assertNotIn('PRIVATE_VERIFIER_SENTINEL',json.dumps(record))
        bad=[]
        for key in ('verified_date','verified_by'):
            value=copy.copy(row);value.pop(key);bad.append([value])
        for key,value in [('precision','facility'),('lat',0),('lon',130),('center_id','unknown'),('verified_date','yesterday'),('sender_email','PRIVATE_SENDER_SENTINEL')]:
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
