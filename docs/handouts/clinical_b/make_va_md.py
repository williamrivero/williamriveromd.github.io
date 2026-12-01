#!/usr/bin/env python3
"""Write docs/handouts/image-prompts/VISUAL-ABSTRACTS-OTHER.md from va_specs.py."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).parent))
from va_specs import VA, fname, ALL_FIGS
OUT = Path(__file__).resolve().parents[1] / 'image-prompts' / 'VISUAL-ABSTRACTS-OTHER.md'
SPEC = {
 'col': dict(ar='3:2 landscape', px='1536 × 1024; deliver a 2× upscale, 3072 × 2048', placed='full column, 174 × 116 mm (about 448 dpi from the 2× file)',
             where='placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide',
             label='text at least 25 px tall at 1536 px wide (9 pt at 174 mm)'),
 'page': dict(ar='2:3 portrait', px='1024 × 1536; deliver a 2× upscale, 2048 × 3072', placed='full-page figure, 150 × 225 mm (about 347 dpi)',
              where='new handout: its own full-page figure page, inserted as page 2',
              label='text at least 23 px tall at 1024 px wide (9 pt at 150 mm)'),
}
def howto_or_custom(k, v, s):
    if v['figtype'] == 'howto':
        body = ('Flat, clean step-by-step how-to infographic on a white (#ffffff) background, %s, Inter font throughout. Top: navy (#0f1e2e) title "%s". '
                'Then %d numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:\n%s\n'
                'Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. '
                'Attribution "© renalcarematters.com" small, navy, 70%% opacity, bottom-right.'
                % (s['ar'], v['title'], len(v['steps']), '\n'.join('   %d. "%s"' % (i + 1, t) for i, t in enumerate(v['steps']))))
        it = 'How-to figure (filling in the log, tracker, form or checklist)'
    else:
        body = ('%s, on a white (#ffffff) background, %s, Inter font throughout. Top: navy (#0f1e2e) title "%s". %s '
                'Attribution "© renalcarematters.com" small, navy, 70%% opacity, bottom-right.' % ('Patient-education figure', s['ar'], v['title'], v['custom']))
        it = 'Patient-education figure (blood pressure)'
    return ['## %d. %s' % (k, v['title']), '', 'FILE NAME: images/handouts/%s' % v['file'],
            'HANDOUT / PLACEMENT: `%s` (%s)' % (v['slug'], s['where'].replace('right after the contents box on page 1', 'after the visual abstract').replace('inserted as page 2', 'inserted after the visual abstract page')),
            'IMAGE TYPE: %s' % it, 'ASPECT RATIO: %s' % s['ar'], 'PIXEL DIMENSIONS: %s' % s['px'], 'PLACED SIZE: %s' % s['placed'], '',
            'PROMPT:', body, 'Print scale: placed at %s; minimum label size 9 pt at that width (%s); no microtext.' % (s['placed'], s['label']), '',
            'NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.', '',
            'QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.', '', '---', '']


L = ['# Visual abstracts for the non-diet handouts, December 1, 2026 (Codex handoff)', '',
     '**Codex: generate each image, save the PNG with the exact FILE NAME into `~/Downloads/Visual Abstracts Other Dec 1/images/`; spell-check every word against the prompt and regenerate on any typo.**', '',
     'Placement: copy each PNG to `images/handouts/<FILE NAME>`, then rebuild that handout:', '',
     '- engine handouts: `python3 docs/handouts/clinical_b/apply_engine.py <slug>` then `python3 docs/handouts/engine/build.py --pdf <slug>` (the figure block is in the source already; the engine drops it while the file is missing and shows it once it exists);',
     '- new handouts: `python3 docs/handouts/new/build_new_handouts.py <slug>` (adds a figure page, image 174 mm wide, after page 1 when the file exists, renumbers footers and contents, checks pages, refreshes the thumbnail).', '',
     'House rules for every image: light background only (white #ffffff or off-white #fafafa; cards #f3f4f6 or #eef6f7), Inter font for every word, American English, navy #0f1e2e text, teal #1a6b72 headings, green #1f7a4d "do", amber #b8860b "ask your team", red #b91c1c "avoid", flat rounded cards with simple line icons (no photographs of real people needed), no paragraph text, attribution `© renalcarematters.com` small, navy, 70% opacity, bottom-right. Never `williamriveromd.com`. Labels ≥ 9 pt at the placed width; ≥ 250 dpi; never upscale smaller art. **Use only the words and numbers given below: they are printed in the handout. Do not add numbers, doses or targets.**', '',
     'Layout of every visual abstract (one-glance summary): (1) title bar; (2) one-line key message; (3) a row (landscape) or grid (portrait) of icon blocks, each an icon plus its label; (4) three side-by-side cards "DO" (green check), "AVOID" (red cross), "ASK YOUR TEAM" (amber question mark), each holding its one line; (5) a bottom-line strip in light teal (#eef6f7) with navy text.', '', '---', '']
for k, v in enumerate(ALL_FIGS, 1):
    s = SPEC[v['kind']]
    if v['figtype'] != 'va':
        L += howto_or_custom(k, v, s)
        continue
    blocks = '\n'.join('   - "%s" (icon: %s)' % b for b in v['blocks'])
    L += ['## %d. %s' % (k, v['title']), '',
          'FILE NAME: images/handouts/%s' % v['file'],
          'HANDOUT / PLACEMENT: `%s` (%s)' % (v['slug'], s['where']),
          'IMAGE TYPE: Visual abstract (one-glance summary panel)',
          'ASPECT RATIO: %s' % s['ar'], 'PIXEL DIMENSIONS: %s' % s['px'], 'PLACED SIZE: %s' % s['placed'], '',
          'PROMPT:',
          'Flat, clean visual-abstract infographic on a white (#ffffff) background, %s, Inter font throughout, light rounded cards, simple teal line icons. ' % s['ar']
          + 'Top: a navy (#0f1e2e) title bar text "%s". Under it, one line in teal (#1a6b72): "%s". ' % (v['title'], v['key'])
          + 'Then %d icon blocks %s, each a rounded #eef6f7 card with a line icon and this navy label:' % (len(v['blocks']), 'in one row (wrap to two rows if needed)' if v['kind'] == 'col' else 'in a two-column grid'),
          blocks,
          'Then three cards side by side: green (#1f7a4d) check "DO: %s"; red (#b91c1c) cross "AVOID: %s"; amber (#b8860b) question mark "ASK YOUR TEAM: %s".' % (v['do'], v['avoid'], v['ask']),
          'Bottom: a full-width light teal (#eef6f7) strip with navy text "%s". Attribution "© renalcarematters.com" small, navy, 70%% opacity, bottom-right.' % v['bottom'],
          'Print scale: placed at %s; minimum label size 9 pt at that width (%s); no microtext.' % (s['placed'], s['label']), '',
          'NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.', '',
          'QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.', '', '---', '']
L.insert(4, '%d figures in total: one visual abstract per handout (25, including the new Know Your CKD Stage), a how-to figure for every log, tracker, form and checklist (11), and three blood pressure figures (posture, devices, device check).' % len(ALL_FIGS))
L.insert(5, '')
OUT.write_text('\n'.join(L))
print('wrote', OUT, len(ALL_FIGS), 'prompts')
