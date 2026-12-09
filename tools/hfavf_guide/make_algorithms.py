#!/usr/bin/env python3
"""SVG algorithms for the high-flow fistula and heart guide. Every word comes from the guide text (Pinto et al., NDT 2026, FLASH).

Writes images/high-flow-fistula-heart-alg-<name>.svg (light background, Inter, Care Loop credit line).
"""
import base64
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
        mark = base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "rcm-mark-180.png"), "rb").read()).decode()
        tail += (f'<image x="{self.w - 214}" y="{self.h - 31}" width="20" height="20" href="data:image/png;base64,{mark}"/>'
                 f'<text x="{self.w - 32}" y="{self.h - 16}" font-size="12" font-weight="700" fill="{NAVY}" text-anchor="end">© renalcarematters.com</text></svg>\n')
        out = os.path.join(ROOT, "images", f"high-flow-fistula-heart-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)



def flash():
    s = Svg(960, 950, "Assessing a suspected high-flow fistula: FLASH", "A conceptual sequence, not a validated algorithm. Order follows the presentation, not the letters.")
    s.box(130, 100, 700, "Trigger", "New or worse dyspnea, exercise intolerance, unstable sessions, hard-to-manage volume or congestion, or Qa around or above 2 L/min found incidentally.", NAVY, h=96)
    s.arrow(480, 196, 480, 222)
    s.box(130, 226, 700, "Clinical and dialysis context, volume first", "Symptoms, BP, dialysis tolerance, volume status and UF response. Correct overload and anemia, then reassess. Post-dialysis assessment alone does not ensure euvolemia.", AMBER, h=104)
    s.arrow(480, 330, 480, 356)
    s.box(250, 360, 460, "The five domains (complementary)", None, TEAL, h=44)
    cols = [
        (14, "F · Fistula", NAVY, "Qa, location, configuration; serial duplex or dilution, same method."),
        (202, "L · Load", NAVY, "CO, CI, LVOT VTI; Qa/CO measured close in time."),
        (390, "A · Lung water", NAVY, "LUS B-lines and effusions; repeat after UF."),
        (578, "S · Systemic veins", NAVY, "IVC; hepatic, portal and intrarenal Doppler."),
        (766, "H · Heart", NAVY, "LV and RV size and function, TRV, PASP, TAPSE/PASP."),
    ]
    for x, head, col, body in cols:
        s.elbow([(480, 404), (480, 424), (x + 90, 424), (x + 90, 444)], MUTED)
        s.box(x, 448, 180, head, body, col, h=150, size=13)
    s.arrow(480, 598, 480, 626)
    s.box(80, 630, 800, "Integrate into overlapping patterns", "Preserved tolerance despite high flow · predominantly hyperdynamic · cardiac maladaptation · systemic venous- or pulmonary-predominant · multicompartmental. Discordance between lungs and veins is information.", GREEN, h=104)
    s.arrow(480, 734, 480, 758)
    s.box(130, 762, 700, "Reassess", "After ultrafiltration, clinical change or access-flow modification, under comparable conditions.", MUTED, h=72)
    s.render("flash", "Abbreviations: Qa, access blood flow; BP, blood pressure; UF, ultrafiltration; CO, cardiac output; CI, cardiac index; LVOT VTI, left ventricular outflow tract velocity-time integral; LUS, lung ultrasound; IVC, inferior vena cava; LV/RV, left/right ventricle; TRV, tricuspid regurgitation velocity; PASP, pulmonary artery systolic pressure. Source: Pinto et al., Nephrol Dial Transplant 2026.")


def decide():
    s = Svg(960, 910, "High-flow fistula: from assessment to decision", "Qa alone never triggers intervention. Decide with nephrology, cardiology and vascular surgery.")
    s.box(130, 100, 700, "1 · Optimize what is reversible", "Reach objective euvolemia (consider a third weekly session), correct anemia, treat underlying heart disease. Then repeat lung, venous and cardiac assessment.", AMBER, h=100)
    s.arrow(480, 200, 480, 228)
    s.diamond(480, 228, 520, 150, "Substantial Qa + disproportionate systemic flow + persistent cardiac, pulmonary or venous consequences?", NAVY)
    s.elbow([(220, 303), (130, 303), (130, 410)], MUTED, "NO", (138, 296))
    s.box(14, 414, 290, "Keep the access, monitor", "Serial Qa by the same method; repeat echo or LUS if symptoms change. Look for other causes.", GREEN, h=150, size=13.5)
    s.arrow(480, 378, 480, 410, "YES", RED, lx=490, ly=400)
    s.diamond(480, 410, 300, 120, "Is the access still needed?", NAVY)
    s.elbow([(630, 470), (790, 470), (790, 520)], MUTED, "NO", (690, 462))
    s.box(660, 524, 286, "Ligation", "After transplant, another working access, or failed or unsuitable flow reduction. Transplant RCT: LV mass fell 22.1 g at 6 months; outcome benefit untested.", RED, h=170, size=13)
    s.arrow(480, 530, 480, 560, "YES", TEAL, lx=490, ly=552)
    s.box(330, 564, 310, "Flow reduction", "Banding or proximal artery restriction. Aim to lower the burden while keeping a usable access, not a universal Qa target.", TEAL, h=150, size=13.5)
    s.box(130, 740, 700, "2 · Reassess", "Concordant improvement in flow, loading and symptoms supports an access contribution. Persistence despite substantial reduction: look for other mechanisms.", MUTED, h=82)
    s.arrow(485, 714, 485, 740)
    s.render("decide", "Abbreviations: Qa, access blood flow; LV, left ventricle; LUS, lung ultrasound; RCT, randomized controlled trial. Sources: Pinto et al., 2026; Huang et al., 2023; Rao et al., 2019.")


if __name__ == "__main__":
    flash()
    decide()
