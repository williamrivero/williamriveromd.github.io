#!/usr/bin/env python3.13
"""Build the TB-DOTS full dataset and compact index; --check never writes."""
import sys
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1]))
from coordinate_fixes import apply_coordinate_fix
from check_address_overrides import load_overrides, apply_address, optional_ids
from compact import outputs, report, obsolete
from build_locator_data import tcase
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[3]
SOURCE=ROOT/'data/locator/tbdots'
OUTPUT=ROOT/'kidney-care/data/tbdots'

def encoded(data):
    return (json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n').encode()

def build():
    from philhealth import build as official_build
    return official_build("tbdots")

def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--check',action='store_true');args=parser.parse_args()
    stale=[]
    payloads = build()
    for name,data in payloads.items():
        path=OUTPUT/name;content=encoded(data)
        if args.check:
            if not path.exists() or path.read_bytes()!=content:stale.append(str(path.relative_to(ROOT)))
        else:OUTPUT.mkdir(parents=True,exist_ok=True);path.write_bytes(content)
        report(name, data)
    for old in obsolete(OUTPUT, payloads, 'tbdots'):
        if args.check: stale.append(str(old.relative_to(ROOT)))
        else: old.unlink()
    if stale:raise SystemExit('Stale generated files: '+', '.join(stale))
    print('TB-DOTS data checks passed.' if args.check else 'TB-DOTS data built.')
if __name__=='__main__':main()
