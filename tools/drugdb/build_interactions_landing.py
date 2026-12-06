#!/usr/bin/env python3
"""Scoped presentation rebuild; preserve clinical data and review dates."""
import datetime as dt
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import generate_drug_pages as g

def main():
    import patch_site_nav as nav
    (ROOT/'assets'/nav.asset_name()).write_bytes(nav.SRC.read_bytes())
    out=ROOT/'drugs'
    data=json.loads((out/'interactions.json').read_text())
    g.KEEP_DATES=True
    g._DATA_MAP.update(json.loads((out/'data-v.json').read_text()))
    page=g.interactions_page(len(data['owners']),len(data['rows']))
    print(g.finalize(out/'interactions.html',page,dt.date.today(),False,False))
    import patch_theme_modes as theme
    groups=json.loads((ROOT/'assets/theme-dim-groups.json').read_text())
    block=theme.current_block(write=False)
    theme.patch(out/'interactions.html',block,False,groups)
    (out/'sw.js').write_text(g.build_sw())
    theme.patch_sw(block,False,groups)
    print(len(data['owners']), 'reviewed drug lists;', len(data['rows']), 'source rows')

if __name__=='__main__':main()
