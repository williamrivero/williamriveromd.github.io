#!/usr/bin/env python3
"""Validate PDF-field delivery, stable IDs, and compact geography without a browser."""
import importlib.util,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(Path(__file__).parent))
from build_locator_data import tcase
from compact import shard_id
class DataContract(unittest.TestCase):
 def test_delivery(self):
  for kind in ('yakap','gamot'):
   d=ROOT/'kidney-care/data'/kind
   full=json.loads((d/f'{kind}.json').read_text());compact=json.loads((d/f'{kind}-compact.json').read_text());strings=compact['strings'];byid={r[0]:r for r in compact['records']}
   shards=[json.loads((d/name).read_text())['records'] for name in compact['details']]
   details={r['id']:r for shard in shards for r in shard}
   self.assertEqual(len(details),len(full['records']))
   for r in full['records']:
    self.assertEqual(details[r['id']],r)
    self.assertIn(r,shards[shard_id(r['id'])])
    for k in ('a','phone','email','accredited_until','sector','p','c','r'):self.assertIn(k,r)
    for k in ('n','a','c','p','r'):
     if k == 'a' and r.get('source_kind'): continue
     self.assertEqual(r[k],tcase(r['source_spelling'][k]) if r['source_spelling'][k] is not None else None)
    self.assertEqual([strings[i] if i is not None else None for i in byid[r['id']][2:5]],[r['c'],r['p'],r['r']])
if __name__=='__main__':unittest.main()
