#!/usr/bin/env python3
"""Remove the personal credential line and doctor badge from every handout (Dr. Rivero, Dec 1 2026).
Handouts credit renalcarematters.com only. Idempotent; run on downloads/*.html (partials skipped)."""
import re, sys
from pathlib import Path
DL = Path(__file__).resolve().parents[3] / 'downloads'
SUBS = [
    (r'(?:Dr\. )?W\.G\.M\. Rivero MD\s*(?:·|&middot;)\s*FPCP\s*(?:·|&middot;)\s*DPSN\s*(?:(?:·|&middot;)\s*)*', ''),
    (r'(?:Dr\. )?William Gregory M\. Rivero, MD, FPCP, DPSN(?: \(nephrology\))?\s*(?:·|&middot;)\s*', ''),
    (r'<div class="dr-name">.*?</div>', ''),
    (r'<div class="dr-cred">.*?</div>', ''),
    (r'class="dr-badge"', 'class="hero-markwrap"'),
    (r'class="dr-circle"', 'class="hero-mark"'),
    (r'Always consult\s+Dr\. Rivero or your physician', 'Always consult your nephrologist or physician'),
]
def run(paths):
    for p in paths:
        s = p.read_text(); o = s
        for a, b in SUBS: s = re.sub(a, b, s, flags=re.S)
        s = re.sub(r'(<td>)\s*(renalcarematters\.com)', r'\1\2', s)
        if s != o: p.write_text(s); print('fixed', p.name)
        left = re.findall(r'.{0,40}(?:Rivero|FPCP|DPSN).{0,40}', s)
        for l in left: print('  LEFT', p.name, repr(l))
if __name__ == '__main__':
    run([DL / a for a in sys.argv[1:]] or sorted(q for q in DL.glob('*.html') if not q.name.startswith('_')))
