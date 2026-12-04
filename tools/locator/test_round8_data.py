#!/usr/bin/env python3
"""Contract checks for additive lazy payloads and conservative review proposals."""
import csv
import json
import unittest
from pathlib import Path
from build_kidney_lazy import build, OUT
from report_possible_duplicates import pair


class Round8Data(unittest.TestCase):
    def test_lazy_payloads_preserve_source_records(self):
        source=json.loads(next(OUT.glob('fdc.*.json')).read_text())
        emitted=build()
        manifest=emitted['kidney-lazy-manifest.json']
        counts=json.loads((OUT/'build-counts.json').read_text())['services']
        for kind, entry in manifest['layers'].items():
            payload=json.loads((OUT/entry['file']).read_text())
            self.assertEqual(payload,emitted[entry['file']])
            expected=source['c'] if kind=='hd' else [r for r in source['z'] if any(p=='pd' if kind=='pd' else p.startswith('kt') for p in r['zp'])]
            self.assertEqual(payload['c']+payload['z'],expected)
            self.assertEqual(entry['records'],len(expected))
            self.assertEqual(counts[kind]['records'],len(expected))

    def test_proposals_require_explicit_evidence(self):
        a=dict(id='a',n='Sample Center',c='Angeles City',p='Pampanga',a='Barangay One',phone='',x=120.6,y=15.1)
        b=dict(a,id='b',n='Another Center')
        self.assertEqual(pair(a,b)['proposed_treatment'],'keep separate')
        b['a']=a['a']='12 First Street'
        self.assertEqual(pair(a,b)['proposed_treatment'],'merge')
        b['c']='San Fernando'
        self.assertEqual(pair(a,b)['proposed_treatment'],'keep separate')
        b=dict(a,id='b',a='Different address',phone='+63 917 123 4567',n='Another Center')
        a['phone']='09171234567'
        self.assertEqual(pair(a,b)['shared_phone'],'yes')
        self.assertEqual(pair(a,b)['proposed_treatment'],'merge')
        a['phone']=b['phone']=''
        b['n']=a['n'];b['x']=120.6001
        self.assertEqual(pair(a,b)['proposed_treatment'],'merge')
        b['x']=121
        self.assertEqual(pair(a,b)['proposed_treatment'],'keep separate')
        b['x']=None
        self.assertEqual(pair(a,b)['distance_m'],'')
        self.assertEqual(pair(a,b)['proposed_treatment'],'keep separate')

    def test_review_queue_complete_unique_and_sorted(self):
        with (Path(__file__).parent/'reports/possible-duplicates.csv').open() as f:
            rows=list(csv.DictReader(f))
        self.assertEqual(len(rows),2681)
        self.assertEqual(len({r['pair_id'] for r in rows}),2681)
        self.assertEqual(sum(r['pair_id'].startswith('r6-') for r in rows),2660)
        key=lambda r:(r['proposed_treatment']!='merge',-float(r['similarity_score']),r['pair_id'])
        self.assertEqual(rows,sorted(rows,key=key))


if __name__=='__main__':unittest.main()
