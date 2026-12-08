"""Vector figure for the intermittent fasting handout (section 2): the fuel switch across a fast, insulin, and the
kidney consequences. Drawn as inline SVG so every word renders exactly (Dr. Rivero asked Dec 8 2026: "add image to
better visualize")."""

HRS = [0, 4, 12, 18, 24, 48, 72]
XS = [70, 200, 420, 560, 660, 830, 960]


def X(h):
    for (h0, x0), (h1, x1) in zip(zip(HRS, XS), zip(HRS[1:], XS[1:])):
        if h0 <= h <= h1:
            return x0 + (x1 - x0) * (h - h0) / (h1 - h0)
    return XS[-1]


# share of fuel (meal sugar, liver glycogen, fat/ketones, muscle protein) at each hour; simplified teaching values
SH = {0: (.80, .08, .12, 0), 4: (.35, .45, .20, 0), 12: (.04, .50, .46, 0), 18: (0, .22, .74, .04),
      24: (0, .10, .82, .08), 48: (0, .02, .80, .18), 72: (0, 0, .80, .20)}
COL = ['#C9A84C', '#C55A11', '#2E6B3E', '#C00000']
TOP, BOT = 74, 250


def _bands():
    out = []
    for k in range(4):
        up, lo = [], []
        for h in HRS:
            s = SH[h]
            a = sum(s[:k]); b = a + s[k]
            up.append((X(h), BOT - (BOT - TOP) * b))
            lo.append((X(h), BOT - (BOT - TOP) * a))
        pts = up + lo[::-1]
        out.append('<polygon points="%s" fill="%s" fill-opacity="0.78"/>' % (' '.join('%.0f,%.0f' % p for p in pts), COL[k]))
    return ''.join(out)


def svg(kidney=False):
    t = []
    a = t.append
    H = 452 if kidney else 316
    a(('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 %d" width="100%%" font-family="DM Sans, Inter, Arial, sans-serif" role="img" ' % H) + 'aria-label="Timeline of a fast: the body first burns sugar from the meal, then the liver sugar store, then switches to stored fat and ketones after about 12 to 18 hours, and breaks down muscle in fasts of days. Insulin falls early.">')
    a('<rect x="0" y="0" width="1000" height="%d" fill="#fff"/>' % H)
    a('<text x="70" y="26" font-size="17" font-weight="700" fill="#1F3864">What your body burns for fuel, hour by hour</text>')
    a('<text x="70" y="44" font-size="12.5" fill="#555">Hours since your last meal. Simplified: the fuels shift slowly, not all at once.</text>')
    a('<line x1="640" y1="40" x2="670" y2="40" stroke="#1F3864" stroke-width="3.5"/><text x="676" y="44" font-size="13" font-weight="700" fill="#1F3864">Insulin: falls as you fast</text>')
    a(_bands())
    # band labels
    a('<text x="92" y="%d" font-size="14" font-weight="700" fill="#5a4300">Sugar from</text><text x="92" y="%d" font-size="14" font-weight="700" fill="#5a4300">your meal</text>' % (200, 216))
    a('<text x="292" y="148" font-size="14" font-weight="700" fill="#fff">Liver sugar store</text><text x="292" y="164" font-size="12.5" fill="#fff">(glycogen)</text>')
    a('<text x="640" y="140" font-size="15" font-weight="700" fill="#fff">Stored fat → ketones</text><text x="640" y="157" font-size="12.5" fill="#fff">the “metabolic switch”</text>')
    a('<text x="845" y="104" font-size="13" font-weight="700" fill="#fff">Muscle</text><text x="845" y="119" font-size="13" font-weight="700" fill="#fff">protein</text>')
    # insulin line
    ins = [(0, 1.0), (2, .9), (4, .55), (8, .3), (12, .18), (18, .12), (24, .1), (48, .08), (72, .08)]
    pts = ' '.join('%.0f,%.0f' % (X(h), BOT - (BOT - TOP) * v) for h, v in ins)
    a('<polyline points="%s" fill="none" stroke="#1F3864" stroke-width="3.5" stroke-linejoin="round"/>' % pts)
    # markers
    for h, lab in ((12, 'Overnight 12:12'), (16, '16:8 fast')):
        x = X(h)
        a('<line x1="%.0f" y1="%d" x2="%.0f" y2="%d" stroke="#1F3864" stroke-width="1.6" stroke-dasharray="5,4"/>' % (x, TOP - 20, x, BOT + 4))
    a('<text x="%.0f" y="%d" font-size="12" font-weight="700" fill="#1F3864" text-anchor="end">Overnight 12:12 ▸</text>' % (X(12) - 4, TOP - 8))
    a('<text x="%.0f" y="%d" font-size="12" font-weight="700" fill="#1F3864">◂ 16:8</text>' % (X(16) + 4, TOP - 8))
    # axis
    a('<line x1="70" y1="%d" x2="960" y2="%d" stroke="#333" stroke-width="1.2"/>' % (BOT, BOT))
    for h in HRS:
        a('<line x1="%.0f" y1="%d" x2="%.0f" y2="%d" stroke="#333"/><text x="%.0f" y="%d" font-size="13" text-anchor="middle" fill="#333">%s</text>'
          % (X(h), BOT, X(h), BOT + 5, X(h), BOT + 20, '%d h' % h if h < 24 else ('1 day' if h == 24 else '%d days' % (h // 24))))
    # phase strip
    ph = [(0, 4, 'Fed', '#e8eef6'), (4, 12, 'Between meals', '#f6ece4'), (12, 24, 'Switch to fat', '#e6f0e8'), (24, 72, 'Long fast: muscle at risk', '#f8e5e5')]
    for h0, h1, lab, c in ph:
        a('<rect x="%.0f" y="%d" width="%.0f" height="24" fill="%s" stroke="#fff"/>' % (X(h0), BOT + 28, X(h1) - X(h0), c))
        a('<text x="%.0f" y="%d" font-size="12.5" font-weight="700" text-anchor="middle" fill="#1F3864">%s</text>' % ((X(h0) + X(h1)) / 2, BOT + 45, lab))
    # kidney row
    y = BOT + 66
    if not kidney:
        boxes = []
    if kidney:
        a('<text x="70" y="%d" font-size="15" font-weight="700" fill="#1A6B72">What a fast asks of the kidneys</text>' % (y + 4))
    boxes = [('#C00000', 'Potassium', ['Low insulin lets potassium', 'leave the cells. On dialysis,', 'it rises after about 16 hours.']),
             ('#C55A11', 'Uric acid', ['Ketones block uric acid', 'from leaving in the urine:', 'gout attacks can follow.']),
             ('#1F6FC0', 'Water', ['Keep drinking while you fast,', 'unless you have a fluid limit.', 'Dry urine helps stones form.'])] if kidney else []
    w = 283
    for i, (c, head, lines) in enumerate(boxes):
        x = 70 + i * (w + 20)
        a('<rect x="%d" y="%d" width="%d" height="92" rx="8" fill="%s" fill-opacity="0.08" stroke="%s" stroke-width="1.4"/>' % (x, y + 14, w, c, c))
        a('<rect x="%d" y="%d" width="6" height="92" rx="3" fill="%s"/>' % (x, y + 14, c))
        a('<text x="%d" y="%d" font-size="15" font-weight="700" fill="%s">%s</text>' % (x + 16, y + 36, c, head))
        for j, ln in enumerate(lines):
            a('<text x="%d" y="%d" font-size="13.5" fill="#222">%s</text>' % (x + 16, y + 56 + j * 17, ln))
    a('<text x="960" y="%d" font-size="10.5" fill="#1F3864" text-anchor="end">© renalcarematters.com</text>' % (H - 4))
    a('</svg>')
    return ''.join(t)


if __name__ == '__main__':
    import sys
    open(sys.argv[1], 'w').write(svg(len(sys.argv) > 2))
