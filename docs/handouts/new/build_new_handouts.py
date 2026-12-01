#!/usr/bin/env python3
"""Build the 15 new companion handouts (December 1, 2026).

    python3 docs/handouts/new/build_new_handouts.py            # write HTML, render PDF, check pages, make thumbnails
    python3 docs/handouts/new/build_new_handouts.py <slug> ... # only these
    python3 docs/handouts/new/build_new_handouts.py --html     # write HTML only
"""
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import DL, ROOT, assemble  # noqa: E402
import part1, part2, part3, part4  # noqa: E402

BUILDERS = [part1.sick_day, part1.red_flag, part1.med_list, part1.fluid_log, part1.av_access,
            part2.pd_log, part2.bp_log, part2.potassium_swaps, part2.contrast_card, part2.travel,
            part3.philhealth, part3.transplant_workup, part3.stones, part3.pregnancy, part3.herbal, part4.holiday_diet]

# Added Dec 1 2026 (diet agent): medicines-at-home handouts (EPO home injection, insulin injection).
import part6  # noqa: E402
BUILDERS += [part6.epo, part6.insulin]

# Added Dec 1 2026 (gap pass): the Top 5 CKD mistakes checklist, rebuilt from the old PDF (it had no HTML source).
import part7  # noqa: E402
BUILDERS += [part7.top5]

# Added Dec 1 2026 (agent B, non-diet handouts): clinical-usefulness pages, figure slots and the new
# "Know your CKD stage" handout. See docs/handouts/clinical_b/hook.py.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'clinical_b'))
import hook as _clinical_b  # noqa: E402
BUILDERS = _clinical_b.wrap(BUILDERS)


def main(argv):
    html_only = '--html' in argv
    want = [a for a in argv if not a.startswith('-')]
    bad = 0
    for b in BUILDERS:
        m, pages, refs = b()
        if want and m['slug'] not in want:
            continue
        html = assemble(m, pages, refs)
        out = DL / (m['slug'] + '.html')
        out.write_text(html, encoding='utf-8')
        n = len(re.findall(r'<div class="page[ "]', html))
        if html_only:
            print('  wrote', out.name, n, 'pages')
            continue
        subprocess.run([sys.executable, str(ROOT / 'build_companion_pdfs.py'), m['slug']], check=True,
                       cwd=ROOT, stdout=subprocess.DEVNULL)
        pdf = out.with_suffix('.pdf')
        info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
        got = int(re.search(r'Pages:\s+(\d+)', info).group(1))
        flag = 'OK ' if got == n else 'BAD'
        bad += got != n
        print('  %s %-48s .page=%d pdf=%d  %d KB' % (flag, m['slug'], n, got, pdf.stat().st_size // 1024))
        thumb = ROOT / 'images' / 'downloads' / (m['slug'] + '.webp')
        thumb.parent.mkdir(parents=True, exist_ok=True)
        tmp = Path('/tmp') / ('thumb-' + m['slug'])
        subprocess.run(['pdftoppm', '-r', '60', '-f', '1', '-l', '1', '-png', '-singlefile', str(pdf), str(tmp)], check=True)
        subprocess.run([sys.executable, '-c', 'from PIL import Image;im=Image.open("%s.png");w=240;'
                        'im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS);im.save("%s",quality=82)' % (tmp, thumb)],
                       check=True)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main(sys.argv[1:])
