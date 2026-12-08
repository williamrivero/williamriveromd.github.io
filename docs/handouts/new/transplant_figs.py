#!/usr/bin/env python3
"""Figures for the kidney donation and kidney transplant handouts (December 8, 2026).

Drawn as SVG in code (no AI art, so every word is exact), rendered to PNG with cairosvg, with the approved
Care Loop logo (brand/care-loop-v2/master/rcm-horizontal-color.svg) composited bottom-right. Writes
images/handouts/<name>.png (3072 px wide) and the 174 mm print copy images/handouts/print/<name>.jpg.

    python3 docs/handouts/new/transplant_figs.py
"""
import html as H
import io
from pathlib import Path

import cairosvg
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'images' / 'handouts'
LOGO = ROOT / 'brand' / 'care-loop-v2' / 'master' / 'rcm-horizontal-color.svg'

NAVY, TEAL, GREEN, AMBER, RED = '#0f1e2e', '#1a6b72', '#1f7a4d', '#9a6b00', '#b91c1c'
CARD, CARD2, LINE = '#eef6f7', '#f3f4f6', '#c9d8da'
W, Hh = 1536, 1024
FONT = "Inter, 'Inter Display', Arial, sans-serif"


def esc(s):
    return H.escape(s, quote=False)


def text(x, y, s, size=22, weight=500, fill=NAVY, anchor='start'):
    return ('<text x="%d" y="%d" font-family="%s" font-size="%d" font-weight="%d" fill="%s" text-anchor="%s">%s</text>'
            % (x, y, FONT, size, weight, fill, anchor, esc(s)))


def lines(x, y, rows, size=21, weight=500, fill=NAVY, lh=1.25, anchor='start'):
    return ''.join(text(x, round(y + k * size * lh), r, size, weight, fill, anchor) for k, r in enumerate(rows))


def card(x, y, w, h, fill=CARD, stroke=LINE, r=18):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s" stroke="%s" stroke-width="2"/>' % (x, y, w, h, r, fill, stroke)


def dot(cx, cy, n, color=TEAL, r=22):
    return ('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, color)
            + text(cx, cy + 8, str(n), 22, 800, '#ffffff', 'middle'))


def arrow(x1, y1, x2, y2, color=TEAL):
    return ('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="4" marker-end="url(#ah)"/>'
            % (x1, y1, x2, y2, color))


def svg(body, title, sub=None):
    head = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">'
            '<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="6" refY="5" orient="auto">'
            '<path d="M0,0 L10,5 L0,10 z" fill="%s"/></marker></defs>'
            '<rect width="100%%" height="100%%" fill="#ffffff"/>' % (W, Hh, W, Hh, TEAL))
    t = text(48, 70, title, 40, 800, NAVY)
    if sub:
        t += text(48, 108, sub, 23, 500, TEAL)
    foot = text(W - 300, Hh - 22, '© renalcarematters.com', 17, 500, NAVY).replace('fill="%s"' % NAVY, 'fill="%s" fill-opacity="0.7"' % NAVY)
    return head + t + body + foot + '</svg>'


def render(name, s):
    png = cairosvg.svg2png(bytestring=s.encode(), output_width=W * 2, output_height=Hh * 2)
    im = Image.open(io.BytesIO(png)).convert('RGBA')
    logo = Image.open(io.BytesIO(cairosvg.svg2png(url=str(LOGO), output_width=330))).convert('RGBA')
    im.alpha_composite(logo, (W * 2 - logo.width - 40, 36))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'print').mkdir(exist_ok=True)
    rgb = Image.new('RGB', im.size, '#ffffff')
    rgb.paste(im, mask=im.split()[3])
    rgb.save(OUT / (name + '.png'), optimize=True)
    pr = rgb.resize((2055, round(rgb.height * 2055 / rgb.width)), Image.LANCZOS)
    pr.save(OUT / 'print' / (name + '.jpg'), quality=86, optimize=True, dpi=(300, 300))
    print('wrote', name)


# ------------------------------------------------------------------ 1. Two ways to give a kidney
def two_ways():
    lane = []
    living = [('Private first talk', ['With the transplant team,', 'without the recipient']),
              ('Tests and scans', ['Blood type, crossmatch,', 'kidney, heart, cancer checks']),
              ('Mind and home', ['Psychologist or psychiatrist,', 'social worker home visit']),
              ('Donor advocate', ['A doctor who looks after', 'only you, the donor']),
              ('Ethics committee', ['The hospital committee', 'reviews and decides']),
              ('Surgery and checks', ['Keyhole or open surgery,', 'then a yearly checkup'])]
    deceased = [('Pledge at 18 or older', ['Donor card, a paper signed', 'before 2 witnesses, or license']),
                ('Tell your family', ['They are asked for consent,', 'so say your wish out loud']),
                ('Death is certified', ['By 2 doctors who are not', 'part of the transplant team']),
                ('Family gives consent', ['The procurement team', 'talks with your family']),
                ('Organs are matched', ['Through the national', 'waiting list, by medical need']),
                ('Respect for the body', ['The body is closed and', 'returned for the wake'])]
    x0, y0 = 48, 150
    colw = 700
    for col, (head, color, items) in enumerate([('Living donation', TEAL, living), ('Deceased donation', '#1f3864', deceased)]):
        x = x0 + col * (colw + 40)
        lane.append(card(x, y0, colw, 70, color, color, 16) + text(x + colw // 2, y0 + 46, head, 30, 800, '#ffffff', 'middle'))
        for k, (t, sub) in enumerate(items):
            r, c = divmod(k, 2)
            cx = x + c * (colw // 2 + 8)
            cy = y0 + 96 + r * 196
            cw = colw // 2 - 8
            lane.append(card(cx, cy, cw, 176, CARD if col == 0 else '#eef1f8', LINE))
            lane.append(dot(cx + 38, cy + 44, k + 1, color))
            lane.append(lines(cx + 74, cy + 52, [t], 24, 800, NAVY))
            lane.append(lines(cx + 24, cy + 102, sub, 21, 500, NAVY))
    band = (card(48, 842, W - 96, 110, '#fff7e6', '#e8cf9a', 16)
            + text(80, 886, 'You may say no at any step, for any reason. The team gives a neutral reason to the recipient.', 23, 700, NAVY)
            + text(80, 926, 'Organs are never bought or sold in the Philippines: paying for an organ is a crime.', 23, 700, RED))
    return svg(''.join(lane) + band, 'Two Ways to Give a Kidney', 'Living donation is planned. Deceased donation begins with a pledge and a family conversation.')


# ------------------------------------------------------------------ 2. Transplant journey and check-up rhythm
def journey():
    steps = [('Referral', ['Ask early, even', 'before dialysis']),
             ('Evaluation', ['Tests to check', 'you are ready']),
             ('Donor or list', ['Living donor work-up,', 'or the waiting list']),
             ('Approvals', ['Ethics committee and', 'PhilHealth approval']),
             ('Surgery', ['The new kidney is placed', 'low in the belly']),
             ('Lifelong care', ['Medicines every day,', 'regular blood tests'])]
    b = []
    n = len(steps)
    cw, gap, y = 216, 28, 160
    x = 48
    for k, (t, sub) in enumerate(steps):
        b.append(card(x, y, cw, 220, CARD if k < 5 else '#e7f4ec', LINE))
        b.append(dot(x + cw // 2, y + 46, k + 1, TEAL if k < 5 else GREEN, 26))
        b.append(text(x + cw // 2, y + 112, t, 25, 800, NAVY, 'middle'))
        b.append(lines(x + cw // 2, y + 150, sub, 19, 500, NAVY, anchor='middle'))
        if k < n - 1:
            b.append(arrow(x + cw + 2, y + 110, x + cw + gap - 4, y + 110))
        x += cw + gap
    # check-up rhythm (KDIGO 2009 suggested schedule for blood tests after transplant)
    b.append(text(48, 460, 'How often blood tests are usually done after a transplant', 28, 800, NAVY))
    b.append(text(48, 494, 'A common schedule based on the KDIGO guideline. Your transplant team sets your own schedule.', 20, 500, TEAL))
    rows = [('First month', 'Daily in hospital, then 2 to 3 times a week', 1.0), ('Months 2 to 3', 'Every week', 0.78), ('Months 4 to 6', 'Every 2 weeks', 0.56),
            ('Months 7 to 12', 'Every month', 0.36), ('After the first year', 'Every 2 to 3 months, for life', 0.2)]
    yy = 530
    for k, (lab, freq, frac) in enumerate(rows):
        b.append(text(48, yy + 38, lab, 23, 700, NAVY))
        bw = int(980 * frac)
        b.append('<rect x="330" y="%d" width="%d" height="50" rx="12" fill="%s" fill-opacity="%.2f"/>' % (yy + 6, bw, TEAL, 0.35 + 0.65 * frac))
        b.append(text(345 + bw if frac < 0.5 else 350, yy + 40, freq, 22, 700, NAVY if frac < 0.5 else '#ffffff'))
        yy += 64
    b.append(card(48, 868, W - 96, 96, '#fdecec', '#efb8b8', 16)
             + text(80, 908, 'Call your team the same day for fever, less urine, swelling, pain over the new kidney,', 22, 700, NAVY)
             + text(80, 942, 'vomiting or diarrhea that stops you taking your medicines.', 22, 700, NAVY))
    return svg(''.join(b), 'Your Kidney Transplant Journey', 'From the first referral to lifelong care, step by step.')


if __name__ == '__main__':
    render('fig-kidney-donation-two-ways', two_ways())
    render('fig-kidney-transplant-journey', journey())
