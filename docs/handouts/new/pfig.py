"""Print figures for the expanded older handouts (December 18, 2026).

pfig(slug, name, alt, cap, w) renders images/handouts/print/<slug>-<name>.jpg as a captioned figure, or '' when the
file is not there yet (so a handout builds as text-only until the Codex art is placed)."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def pfig(slug, name, alt, cap, w=120):
    if not (ROOT / 'images' / 'handouts' / 'print' / ('%s-%s.jpg' % (slug, name))).is_file():
        return ''
    return ('<figure class="nh-figblk" style="margin:1.5mm 0 2mm"><img src="../images/handouts/print/%s-%s.jpg" alt="%s" '
            'style="display:block;width:%dmm;height:auto;margin:0 auto;border-radius:2mm">'
            '<figcaption class="nh-small" style="margin:1mm 2mm 0">%s</figcaption></figure>' % (slug, name, alt, w, cap))


def tbl(head, rows, widths=None):
    w = widths or [None] * len(head)
    th = ''.join('<th%s>%s</th>' % (' style="width:%s"' % x if x else '', h) for h, x in zip(head, w))
    body = ''.join('<tr%s>%s</tr>' % (' class="alt"' if k % 2 else '',
                                      ''.join(('<td class="lbl">%s</td>' if j == 0 else '<td>%s</td>') % c for j, c in enumerate(r)))
                   for k, r in enumerate(rows))
    return '<table class="nh-tbl">%s%s</table>' % ('<tr>%s</tr>' % th, body)
