#!/usr/bin/env python3
"""ATTR work-up algorithm figure for al-amyloidosis-kidneys (SVG -> PNG -> WebP). Same style as make_figs.py."""
import os, sys, textwrap, cairosvg
from PIL import Image
REPO = sys.argv[1]
SRC = os.path.join(REPO, 'image-prompts', 'al-amyloidosis-kidneys-svg')
NAVY, TEAL, GREEN, AMBER, RED = '#0f1e2e', '#1a6b72', '#1f7a4d', '#b8860b', '#b23b3b'
FONT = "Inter, 'Inter Display', sans-serif"
def T(x, y, s, size=28, w=600, fill=NAVY, anchor='start'):
    return '<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s">%s</text>' % (x, y, FONT, size, w, fill, anchor, s)
def lines(x, y, rows, size=22, w=500, fill='#334155', lh=1.38, anchor='start'):
    return ''.join(T(x, y + i * size * lh, r, size, w, fill, anchor) for i, r in enumerate(rows))
def box(x, y, w, h, fill, stroke, r=22, sw=2.5):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, r, fill, stroke, sw)
def arrow(x1, y1, x2, y2, c=TEAL, sw=4):
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%d" marker-end="url(#ah)"/>' % (x1, y1, x2, y2, c, sw)
DEFS = '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="%s"/></marker></defs>' % TEAL
W, H = 1024, 1600
b = T(64, 96, 'Working up ATTR when the kidneys are involved', 38, 700) + T(64, 140, 'Clinician pathway (after Gillmore 2016, ACC 2023, ASH 2026)', 24, 500, '#475569')
steps = [
 ('Suspect it', 'Older adult with HFpEF and thick walls, AF, aortic stenosis, bilateral carpal tunnel, lumbar stenosis or biceps rupture, often with albuminuria or falling eGFR', TEAL, '#e6f2ef'),
 ('Look for a clone first', 'Serum + urine immunofixation and serum free light chains together. In CKD, use the kidney-adjusted ratio range', RED, '#fbe9e9'),
 ('Bone scintigraphy with SPECT', 'No clone + grade 2-3 myocardial uptake = cardiac ATTR without biopsy. Grade 0-1 with high suspicion: CMR or tissue', AMBER, '#fdf3df'),
 ('TTR gene test for everyone', 'Wild-type vs variant; variant means cascade counseling and testing of relatives', '#6f4bb8', '#efe9fa'),
 ('Stage and set the kidney baseline', 'NAC stage (NT-proBNP &gt; 3000 ng/L, eGFR &lt; 45). UACR plus creatinine and cystatin C eGFR; repeat UACR by 12 months', GREEN, '#e8f5ec'),
]
for i, (h, d, c, bg) in enumerate(steps):
    y = 186 + i * 230
    bw = 864 if i != 1 else 600
    b += box(80, y, bw, 190, bg, c)
    b += '<circle cx="146" cy="%d" r="32" fill="%s"/>' % (y + 95, c) + T(146, y + 106, str(i + 1), 30, 700, '#ffffff', 'middle')
    b += T(204, y + 58, h, 29, 700) + lines(204, y + 98, textwrap.wrap(d, 60 if i != 1 else 38), 21, 500, '#334155')
    if i < 4: b += arrow(380, y + 194, 380, y + 226)
# side branch from step 2
y2 = 186 + 230
b += arrow(684, y2 + 95, 712, y2 + 95, RED)
b += box(716, y2 - 6, 248, 202, '#ffffff', RED, 18, 3)
b += T(840, y2 + 34, 'Clone found', 24, 700, RED, 'middle')
b += lines(840, y2 + 70, ['Scan cannot', 'type the amyloid.', 'Tissue biopsy with', 'mass spectrometry;', 'hematology now'], 20, 600, NAVY, anchor='middle')
b += box(64, 1352, 896, 150, '#f8fafc', '#cbd5e1', 18)
b += lines(512, 1396, ['Cortical kidney biopsies can miss papillary wild-type ATTR.', 'Nephrotic-range proteinuria in ATTR: look for AL, a TTR variant,', 'or a second kidney disease.'], 22, 600, NAVY, anchor='middle')
b += T(512, 1560, '© renalcarematters.com', 20, 500, '#6b7280', 'middle')
s = '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">%s<rect width="100%%" height="100%%" fill="#ffffff"/>%s</svg>' % (W, H, W, H, DEFS, b)
name = 'al-amyloidosis-kidneys-12-attr-workup'
open(os.path.join(SRC, name + '.svg'), 'w').write(s)
png = os.path.join(REPO, 'images', name + '.png')
cairosvg.svg2png(bytestring=s.encode(), write_to=png)
im = Image.open(png).convert('RGB'); im.save(png[:-4] + '.webp', 'WEBP', quality=88, method=6)
im.resize((800, int(800 * H / W))).save(os.path.join(REPO, 'images', 'resp', name + '-800.webp'), 'WEBP', quality=86, method=6)
print(im.size)
