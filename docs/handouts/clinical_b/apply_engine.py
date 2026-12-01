#!/usr/bin/env python3
"""Insert agent B's clinical-usefulness blocks into the engine sources (docs/handouts/src/<slug>.html).

Idempotent: everything sits between <!-- B-ADD-START --> / <!-- B-ADD-END --> (end of <main>) and
<!-- B-FIG-START --> / <!-- B-FIG-END --> (start of <main>, figure slots that the engine keeps only once the
art exists, data-if-exists). References are appended to the meta "refs" list (deduplicated).
Run after convert.py / content_edits_*.py, then: python3 docs/handouts/engine/build.py --pdf <slug>

    python3 docs/handouts/clinical_b/apply_engine.py            # all engine slugs in content.C
    python3 docs/handouts/clinical_b/apply_engine.py <slug> ...
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as CT  # noqa: E402
import render as RD  # noqa: E402
from refs_b import RB  # noqa: E402

SRC = HERE.parent / 'src'
# where the figure slots go (default: start of <main>, after the contents box); chosen so no page is left half empty
FIG_AT = {'ckd-anemia-kdigo-2026-handout': 'before-pagebreak', 'ckd-anemia-kdigo-2026-reference': 'end'}
ENGINE = [s for s in CT.C if (SRC / (s + '.html')).is_file()]


def apply(slug):
    p = SRC / (slug + '.html')
    s = p.read_text()
    s = re.sub(r'\n?<!-- B-ADD-START -->.*?<!-- B-ADD-END -->\n?', '\n', s, flags=re.S)
    s = re.sub(r'\n?<!-- B-FIG-START -->.*?<!-- B-FIG-END -->\n?', '\n', s, flags=re.S)
    blocks = RD.fl_blocks(slug)
    figs = RD.fig_blocks_fl(slug)
    s = s.replace('</main>', '<!-- B-ADD-START -->\n' + '\n'.join(blocks) + '\n<!-- B-ADD-END -->\n</main>', 1)
    if figs:
        blk = '\n<!-- B-FIG-START -->\n' + '\n'.join(figs) + '\n<!-- B-FIG-END -->\n'
        where = FIG_AT.get(slug, 'start')
        if where == 'before-pagebreak' and '<div class="fl-pagebreak"></div>' in s:
            s = s.replace('<div class="fl-pagebreak"></div>', blk + '<div class="fl-pagebreak"></div>', 1)
        elif where == 'end':
            s = s.replace('<!-- B-ADD-START -->', blk + '<!-- B-ADD-START -->', 1)
        else:
            s = s.replace('<main>', '<main>' + blk, 1)
    m = re.search(r'(?s)<script type="application/json" id="meta">(.*?)</script>', s)
    meta = json.loads(m.group(1))
    refs = meta.setdefault('refs', [])
    for k in CT.C[slug].get('refs', []):
        if RB[k] not in refs:
            refs.append(RB[k])
    s = s.replace(m.group(1), '\n' + json.dumps(meta, ensure_ascii=False, indent=1) + '\n')
    p.write_text(s)
    print('  B blocks ->', slug, len(blocks), 'blocks,', len(figs), 'figure slots')


if __name__ == '__main__':
    want = sys.argv[1:] or ENGINE
    for w in want:
        apply(w)
