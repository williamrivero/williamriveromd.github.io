#!/usr/bin/env python3
"""Fill the HERBS block of assets/ckd-ingredients.js from drugs/rx-check-data.json (the Rx Check herb list).

The Label Scanner's ingredient check and Rx Check share one herb list and one set of citations, so a fix made
for Rx Check reaches the scanner on the next run. Label-only tweaks (aliases that would misfire on a food
label, herbs that are ordinary foods in packaged products) live in LABEL_TWEAKS below.

    python3 tools/nutrition/build_ingredients.py          # write
    python3 tools/nutrition/build_ingredients.py --check  # exit 1 if the asset is stale
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'drugs' / 'rx-check-data.json'
OUT = ROOT / 'assets' / 'ckd-ingredients.js'

# Herbs left out of label matching: ordinary food ingredients on a pack, where the Rx Check concern is the
# concentrated remedy or the supplement dose, not a flavoring.
SKIP = {'vitamin-c', 'ampalaya', 'garlic'}
# Aliases dropped (too common on food labels) or replaced, per herb id.
LABEL_TWEAKS = {
    'protein': {'aka': ['creatine', 'creatine monohydrate']},
    'bayabas': {'aka': ['guava leaf', 'guava leaves', 'bayabas leaf', 'dahon ng bayabas']},
    'roselle': {'aka': ['roselle', 'hibiscus tea', 'hibiscus sabdariffa', 'hibiscus extract', 'sorrel', 'bissap']},
    'star-fruit': {'aka': ['star fruit', 'starfruit', 'balimbing', 'carambola', 'averrhoa carambola']},
    'heavy-metal': {'aka': ['chinese patent medicine', 'cinnabar', 'realgar', 'zhu sha']},
}

def main():
    d = json.loads(SRC.read_text())
    srcmap = d.get('herbSrc', {})
    herbs = []
    for h in d['herbs']:
        if h['id'] in SKIP:
            continue
        aka = LABEL_TWEAKS.get(h['id'], {}).get('aka', h['aka'])
        refs = {k: srcmap[k] for k in h.get('src', []) if k in srcmap}
        for k, v in refs.items():
            if v.get('u', '').startswith('/'):
                v = dict(v, u='https://renalcarematters.com' + v['u'])
                refs[k] = v
        herbs.append({'id': h['id'], 'n': h['n'], 'aka': aka, 'l': h['l'], 'sh': h.get('sh', ''), 't': h['t'],
                      'src': [k for k in h.get('src', []) if k in srcmap], 'refs': refs})
    block = ('  var HERBS = ' + json.dumps(herbs, ensure_ascii=False, separators=(',', ':')) + ';\n'
             '  var HERB_REFS = {};\n')
    s = OUT.read_text()
    new = re.sub(r'(// ─── HERBS[^\n]*\n)(.*?)(  // ─── /HERBS ───)', lambda m: m.group(1) + block + m.group(3), s, flags=re.S)
    if '--check' in sys.argv:
        print('stale' if new != s else 'ok'); sys.exit(1 if new != s else 0)
    OUT.write_text(new)
    print(f'{len(herbs)} herbs written to {OUT.relative_to(ROOT)}')

if __name__ == '__main__':
    main()
