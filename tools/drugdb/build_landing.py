#!/usr/bin/env python3
"""Rebuild the index presentation from the existing generated search data.

The normal full drug generator uses the same index_page() path. This scoped
build preserves clinical dates and does not regenerate clinical content.
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import datetime as dt
import json
from types import SimpleNamespace
import generate_drug_pages as g


def main():
    out = ROOT / 'drugs'
    entries = json.loads((out / 'search-index.json').read_text())
    products = g.load_registry(ROOT / 'data/drugs')
    ctx = SimpleNamespace(products=products)
    groups = g.category_groups(entries)
    g.KEEP_DATES = True
    g._DATA_MAP.update(json.loads((out / 'data-v.json').read_text()))
    page = g.index_page(entries, ctx, len(groups))
    print(g.finalize(out / 'index.html', page, dt.date.today(), False, False))
    (out / 'sw.js').write_text(g.build_sw())
    import patch_theme_modes as theme
    groups_map = json.loads((ROOT / 'assets/theme-dim-groups.json').read_text())
    block = theme.current_block(write=False)
    theme.patch(out / 'index.html', block, False, groups_map)
    theme.patch_sw(block, False, groups_map)
    print(f'{len(entries):,} generics; {len(products):,} product records; {len(groups):,} classes')

if __name__ == '__main__':
    main()
