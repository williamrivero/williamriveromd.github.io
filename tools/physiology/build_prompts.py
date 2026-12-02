#!/usr/bin/env python3
"""Write the Normal Kidney Physiology image prompt pack (for Codex / the GPT image model) from figures.py.

  python3 tools/physiology/build_prompts.py                 # -> docs/physiology/IMAGE-PROMPTS.md
  python3 tools/physiology/build_prompts.py --out FILE.md   # also write a copy elsewhere
"""
import argparse, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = ROOT / 'tools' / 'physiology'
sys.path.insert(0, str(HERE))
import course as C
import figures as FG

SKILL = {'mechanism': 'williamriveromd-biomedical-mechanism-figure', 'simple': 'williamriveromd-simple-figure',
         'infographic': 'williamriveromd-infographic-skill', 'sigil': 'williamriveromd-organ-crosstalk-sigil-graphic'}
NEG_HERO = ('NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody '
            'background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, '
            'no stock-photo poses, nothing placed inside the upper-left title-safe zone.')
NEG_FIG = ('NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, '
           'no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.')
NEG_OG = 'NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.'
QA_HERO = ['Circle 85–90% of the canvas, fully visible, white margin all round', 'Upper-left of the circle is quiet negative space',
           'One dominant subject; anatomy faithful', 'No text, numbers, logo or watermark anywhere', 'Light, bright, calm; gold flow threads only where described']
QA_FIG = ['Every listed label present, spelled exactly, in Inter', 'No other words or numbers', 'Arrows point the way the caption says',
          'Readable on a phone (labels not tiny)', '"© renalcarematters.com" small at bottom-right', 'White or off-white background']

def mod(n):
    return [m for m in C.MODULES if m[0] == n][0]

def page(n):
    return C.file_for(n, mod(n)[1])[:-5]

def block(title, rows):
    return f'### {title}\n\n' + '\n'.join(f'- **{k}:** {v}' for k, v in rows) + '\n'

def build():
    L = []
    L.append('# Normal Kidney Physiology — image prompt pack\n')
    L.append('Course: `guides/normal-kidney-physiology.html` (home), Module 0 = `guides/kidney-physiology.html` (the existing guided tour, '
             'unchanged), Modules 1–12 = `guides/normal-kidney-physiology-NN-<slug>.html`, tool = `guides/calc-kidney-balance-explorer.html`.\n')
    L.append('Generated from `tools/physiology/figures.py` by `tools/physiology/build_prompts.py`. Edit the data file, not this page.\n')
    L.append('## For Codex: how to produce and deliver\n')
    L.append('1. Generate each image below with your image tool (GPT image model). Paste the **whole prompt block** for that image, including the series '
             'look and the format rules; they are part of the prompt.\n'
             '2. Save every result as **PNG** with the **exact file name** shown, into `~/Downloads/Physiology/images/` (flat folder, no subfolders).\n'
             '3. Check each image against its QA list before saving. Regenerate when any label is misspelled, any extra word appears, or the anatomy '
             'contradicts the description. Do not fix text by hand-painting.\n'
             '4. Order: Part A heroes, then Part B figures, then Part C share-card art. Tiles (Part D) need no generation.\n'
             '5. When done, run `python3 tools/physiology/build_images.py --status` from the repo to list anything missing, then '
             '`python3 tools/physiology/build_images.py` and `python3 tools/physiology/build_course.py --pipeline`.\n')
    L.append('Every figure carries `© renalcarematters.com` (bottom-right). Heroes and share-card art carry no text at all; the share-card title '
             'and attribution are typeset afterwards by `build_images.py`, so no title can be misspelled.\n')
    L.append('## Design intent\n')
    L.append('One bespoke visual language across the whole course, so a learner recognizes "Normal Kidney Physiology" at a glance: luminous, '
             'translucent glass-like anatomy on light porcelain backgrounds, flow drawn as thin threads of warm gold light, indigo and teal '
             'structure, and Filipino people and places when people appear. The heroes aim for quiet awe (the moment of seeing what has always '
             'been inside you); the figures aim for clarity (each one teaches exactly one idea from its section, using only words from the module). '
             'Every figure has a plain-language caption and an abbreviation list on the page, which the image lightbox shows.\n')
    L.append('**Series look (prepend to every prompt):** ' + FG.SERIES + '\n')
    total = len(FG.HEROES) + len(FG.FIGS) + len(FG.OG)
    L.append(f'**Totals:** {len(FG.HEROES)} heroes · {len(FG.FIGS)} teaching figures · {len(FG.OG)} share-card art pieces = **{total} images to generate**; '
             f'{len(FG.HEROES)} tiles and {len(FG.OG)} share cards are then built locally.\n')

    # index table
    L.append('## Index\n')
    L.append('| # | File | Type | Where it appears |\n|---|---|---|---|')
    i = 0
    for n, h in FG.HEROES.items():
        i += 1; L.append(f'| A{n} | `{page(n)}-vignette-hero.png` | Hero vignette ({h["arch"]}) | Module {n} hero |')
    for f in FG.FIGS:
        L.append(f'| B{f["n"]}·{f["key"]} | `{page(f["n"])}-{f["key"]}.png` | Figure ({f["skill"]}) | Module {f["n"]}, section `#{f["section"]}` |')
    for k in FG.OG:
        stem = k if isinstance(k, str) else page(k)
        L.append(f'| C | `{stem}-og-art.png` | Share-card art | link previews for `{stem}` |')
    L.append('')

    L.append('## Part A — Hero vignettes (2048 × 2048, wordless)\n')
    L.append('Skill: `williamriveromd-hero-vignette` (v3). Archetypes rotate so no two neighboring modules share one; people appear in '
             'Modules 5, 11 and 12 only, each a different cast.\n')
    for n, h in FG.HEROES.items():
        m = mod(n)
        L.append(f'### A{n} · Module {n} · {m[3]}\n')
        L.append(f'- **File:** `{page(n)}-vignette-hero.png` · 2048 × 2048 · archetype {h["arch"]}')
        L.append(f'- **Module question:** {m[4]}')
        L.append(f'- **Alt text on the page:** {h["alt"]}\n')
        L.append('```text\n' + FG.SERIES + '\n\n' + FG.HERO_RULES + '\n\nSUBJECT: ' + h['prompt'] + '\n\n' + NEG_HERO + '\n```')
        L.append('QA: ' + ' · '.join(QA_HERO) + '\n')

    L.append('## Part B — Teaching figures (1792 × 1024)\n')
    L.append('Each figure teaches one idea from one section. Labels are the only words allowed. The page caption (below each prompt) is what '
             'the learner reads next to the figure, so the drawing must agree with it.\n')
    for f in FG.FIGS:
        m = mod(f['n'])
        L.append(f'### B{f["n"]}·{f["key"]} · Module {f["n"]} · {m[3]}\n')
        L.append(f'- **File:** `{page(f["n"])}-{f["key"]}.png` · 1792 × 1024 · skill `{SKILL[f["skill"]]}`')
        L.append(f'- **Placed in:** section `#{f["section"]}`')
        L.append(f'- **Caption on the page:** {f["desc"]}')
        if f['abbr']:
            L.append('- **Abbreviations on the page:** ' + '; '.join(f'{k} = {v}' for k, v in f['abbr'].items()))
        L.append('')
        labels = '\n'.join(f'  - "{x}"' for x in f['labels'])
        L.append('```text\n' + FG.SERIES + '\n\n' + FG.FIG_RULES + '\n\nCONTENT: ' + f['prompt'] + '\n\nLABELS (exact, and no other words):\n' + labels + '\n\n' + NEG_FIG + '\n```')
        L.append('QA: ' + ' · '.join(QA_FIG) + '\n')

    L.append('## Part C — Share-card art (1200 × 630, wordless)\n')
    L.append('`build_images.py` lays a soft panel over the left side and typesets the course eyebrow, the module title, the module question and '
             '`renalcarematters.com` in Inter, then saves `images/og/<page>-og.jpg` (≤ 300 KB, so Messenger, Viber and WhatsApp show the card). '
             'Until the art arrives, a typeset placeholder card is already live.\n')
    for k, txt in FG.OG.items():
        stem = k if isinstance(k, str) else page(k)
        head = 'Course home' if stem == C.COURSE_SLUG else ('Kidney Balance Explorer' if stem.startswith('calc') else f'Module {k} · {mod(k)[3]}')
        L.append(f'### C · {head}\n')
        L.append(f'- **File:** `{stem}-og-art.png` · 1200 × 630\n')
        L.append('```text\n' + FG.SERIES + '\n\n' + FG.OG_RULES + '\n\nSUBJECT: ' + txt + '\n\n' + NEG_OG + '\n```\n')

    L.append('## Part D — Module tiles\n')
    L.append('The module cards prefer dedicated `images/<page>-concept-tile.webp` artwork (640 × 360), including Module 0. '
             'These topic-specific illustrations are independent of the vignette heroes. See `MODULE-TILE-PROMPTS.json` '
             'for their prompts and `build_module_tiles.py --src <folder>` to optimize module-00.png through module-12.png. '
             'The older `<page>-tile.webp` hero crops remain a fallback.\n')
    return '\n'.join(L) + '\n'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out')
    a = ap.parse_args()
    md = build()
    p = ROOT / 'docs' / 'physiology' / 'IMAGE-PROMPTS.md'
    p.write_text(md, encoding='utf-8')
    print('wrote', p.relative_to(ROOT), f'({len(md)//1024} KB)')
    if a.out:
        pathlib.Path(a.out).expanduser().write_text(md, encoding='utf-8'); print('wrote', a.out)

if __name__ == '__main__':
    main()
