#!/usr/bin/env python3
"""SVG algorithms for the pregnancy-on-dialysis guide. Every word comes from the guide text.

Writes images/pregnancy-on-dialysis-alg-<name>.svg (light background, Inter, Care Loop credit line).
"""
import html
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAVY, TEAL, GREEN, AMBER, RED, INK, MUTED = "#1f3864", "#1a6b72", "#2e6b3e", "#b45309", "#b91c1c", "#1e2a38", "#5a687a"
SOFT = {NAVY: "#eef2f9", TEAL: "#e8f4f4", GREEN: "#ecf6ee", AMBER: "#fdf4e3", RED: "#fdecec", MUTED: "#f3f5f8"}
CW = 7.4  # average character width at 14 px Inter (for wrapping)


def wrap(text, width_px, size=14):
    maxc = int(width_px / (CW * size / 14))
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if len(t) <= maxc:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


class Svg:
    def __init__(self, w, h, title, sub):
        self.w, self.h, self.o = w, h, []
        self.title, self.sub = title, sub

    def box(self, x, y, w, head, body, color, h=None, size=14):
        lines = wrap(body, w - 28, size) if body else []
        hh = 30 if head else 0
        h = h or (hh + 16 + len(lines) * (size + 5) + 8)
        self.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{SOFT.get(color, "#fff")}" stroke="{color}" stroke-width="2"/>')
        ty = y + 24
        if head:
            self.o.append(f'<text x="{x + 14}" y="{ty}" font-size="15" font-weight="800" fill="{color}">{html.escape(head)}</text>')
            ty += 26
        for ln in lines:
            self.o.append(f'<text x="{x + 14}" y="{ty}" font-size="{size}" fill="{INK}">{html.escape(ln)}</text>')
            ty += size + 5
        return h

    def diamond(self, cx, y, w, h, text, color=NAVY):
        pts = f"{cx},{y} {cx + w / 2},{y + h / 2} {cx},{y + h} {cx - w / 2},{y + h / 2}"
        self.o.append(f'<polygon points="{pts}" fill="#fff" stroke="{color}" stroke-width="2.5"/>')
        lines = wrap(text, w * 0.62, 14)
        ty = y + h / 2 - (len(lines) - 1) * 9.5 + 5
        for ln in lines:
            self.o.append(f'<text x="{cx}" y="{ty}" font-size="14" font-weight="700" fill="{color}" text-anchor="middle">{html.escape(ln)}</text>')
            ty += 19

    def arrow(self, x1, y1, x2, y2, label=None, color=MUTED, lx=None, ly=None):
        self.o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="2.2" marker-end="url(#ah)"/>')
        if label:
            lx = lx if lx is not None else (x1 + x2) / 2 + 6
            ly = ly if ly is not None else (y1 + y2) / 2 - 4
            self.o.append(f'<text x="{lx}" y="{ly}" font-size="13" font-weight="800" fill="{color}">{label}</text>')

    def elbow(self, pts, color=MUTED, label=None, lpos=None):
        d = "M" + " L".join(f"{x},{y}" for x, y in pts)
        self.o.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2.2" marker-end="url(#ah)"/>')
        if label and lpos:
            self.o.append(f'<text x="{lpos[0]}" y="{lpos[1]}" font-size="13" font-weight="800" fill="{color}">{label}</text>')

    def render(self, name, foot):
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
                f'font-family="Inter, Manrope, Arial, sans-serif" role="img">'
                f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{MUTED}"/></marker></defs>'
                f'<rect width="{self.w}" height="{self.h}" fill="#ffffff"/>'
                f'<rect width="{self.w}" height="8" fill="{TEAL}"/>'
                f'<text x="32" y="50" font-size="24" font-weight="800" fill="{NAVY}">{html.escape(self.title)}</text>'
                f'<text x="32" y="76" font-size="15" fill="{MUTED}">{html.escape(self.sub)}</text>')
        fl = wrap(foot, self.w - 64, 12)
        tail = "".join(f'<text x="32" y="{self.h - 40 - 17 * (len(fl) - 1 - i)}" font-size="12" fill="{MUTED}">{html.escape(t)}</text>'
                       for i, t in enumerate(fl))
        tail += (f'<text x="{self.w - 32}" y="{self.h - 16}" font-size="12" font-weight="700" fill="{NAVY}" text-anchor="end">© renalcarematters.com</text></svg>\n')
        out = os.path.join(ROOT, "images", f"pregnancy-on-dialysis-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)


def positive_test():
    s = Svg(900, 900, "Positive pregnancy test on dialysis", "The first two weeks: confirm, stop, intensify, then steer by BUN.")
    s.box(250, 100, 400, "1  Confirm", "Serial serum hCG 48 h apart (rapid rise) plus ultrasound for a gestational sac. Urine tests and a missed period are unreliable.", NAVY, h=110)
    s.arrow(450, 210, 450, 236)
    s.box(40, 240, 400, "2  Stop this week", "ACE inhibitor, ARB, MRA, SGLT2 inhibitor, sevelamer, cinacalcet, mycophenolate and other teratogens. Start folic acid 5 mg.", RED, h=132)
    s.box(460, 240, 400, "3  Build the team", "Perinatologist, renal dietitian, social worker (PhilHealth covers 156 sessions a year), delivery hospital with dialysis and NICU.", TEAL, h=132)
    s.arrow(240, 372, 400, 410)
    s.arrow(660, 372, 500, 410)
    s.box(150, 414, 600, "4  Intensify", "HD more than 36 h/week (for example 6 × 6 h), or titrate to residual function. Dialysate K about 3 mEq/L, Ca about 1.5 mmol/L, HCO3 25-30 mmol/L, add phosphate. PD: smaller fills, more exchanges; plan HD.", GREEN, h=132)
    s.arrow(450, 546, 450, 574)
    s.diamond(450, 574, 420, 130, "Weekly: predialysis BUN 35 mg/dL or more, or polyhydramnios?", AMBER)
    s.arrow(660, 639, 700, 639, "YES", AMBER, lx=664, ly=630)
    s.box(704, 584, 176, "Add hours", "Longer or extra sessions; recheck BUN.", AMBER, h=110)
    s.arrow(450, 704, 450, 730, "NO", MUTED, lx=458, ly=722)
    s.box(150, 734, 600, "Keep going", "Raise dry weight 0.3-0.5 kg/week from the 2nd trimester; post-HD BP below 140/90; Hb 100-110 g/L; aspirin 150 mg to 36 weeks.", GREEN, h=96)
    s.render("positive-test", "Based on Ní Catháin et al. (2026) and Wiles et al. (2019). BUN, blood urea nitrogen; HD, hemodialysis; PD, peritoneal dialysis; NICU, neonatal intensive care unit.")


def preeclampsia():
    s = Svg(900, 860, "Suspected preeclampsia on dialysis", "Hypertension and proteinuria were already there: look elsewhere.")
    s.box(200, 100, 500, "Triggers", "New headache, visual change, epigastric or right upper quadrant pain, BP rising despite dialysis, fetal growth slowing.", NAVY, h=110)
    s.arrow(450, 210, 450, 236)
    s.box(40, 240, 260, "Laboratory", "Platelets, liver enzymes, LDH and smear for hemolysis.", TEAL, h=120)
    s.box(320, 240, 260, "Ultrasound", "Uterine artery Doppler, fetal growth, liquor volume.", TEAL, h=120)
    s.box(600, 240, 260, "Angiogenic markers", "sFlt-1/PlGF ratio where available; most useful in the 3rd trimester.", TEAL, h=120)
    s.box(200, 384, 500, None, "Do not use urine protein-to-creatinine ratio. Do not biopsy to tell preeclampsia from kidney disease.", RED, h=66)
    s.arrow(450, 450, 450, 476)
    s.diamond(450, 476, 420, 130, "Any criterion positive (or HELLP features)?", AMBER)
    s.arrow(660, 541, 700, 541, "YES", AMBER, lx=664, ly=532)
    s.box(704, 470, 176, "Admit", "Tertiary center; obstetrics, neonatology, nephrology; plan delivery.", RED, h=150)
    s.arrow(450, 606, 450, 632, "NO", MUTED, lx=458, ly=624)
    s.box(150, 636, 600, "Continue surveillance", "Weekly review; growth scans every 2 weeks from 24 weeks, weekly from 34; repeat markers if symptoms recur.", GREEN, h=96)
    s.box(150, 748, 600, None, "Magnesium sulfate: omit or reduce dose; treat toxicity with dialysis.", AMBER, h=56)
    s.render("preeclampsia", "Based on Ní Catháin et al. (2026) and Melamed et al. (2024). BP, blood pressure; LDH, lactate dehydrogenase; HELLP, hemolysis, elevated liver enzymes, low platelets.")


if __name__ == "__main__":
    positive_test()
    preeclampsia()
