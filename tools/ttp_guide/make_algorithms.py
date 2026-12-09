#!/usr/bin/env python3
"""SVG algorithms for the TTP and thrombotic microangiopathy guide. Every word comes from the guide text (Scully et al., NDT 2026).

Writes images/ttp-thrombotic-microangiopathy-alg-<name>.svg (light background, Inter, Care Loop credit line).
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
        out = os.path.join(ROOT, "images", f"ttp-thrombotic-microangiopathy-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)



def triage():
    s = Svg(960, 900, "Suspected thrombotic microangiopathy: the first hours", "New thrombocytopenia with anemia. Look at the smear today; act on probability, confirm with ADAMTS13.")
    s.box(130, 100, 700, "1 · Confirm a TMA", "Schistocytes on a smear reviewed by a person · high LDH and reticulocytes, low haptoglobin · DAT negative · PT, aPTT and fibrinogen (prolonged PT with low fibrinogen: think DIC) · troponin, ECG, creatinine, urinalysis, neurologic exam.", NAVY, h=118)
    s.arrow(480, 218, 480, 244)
    s.box(130, 248, 700, "2 · Before any plasma", "Citrated sample for ADAMTS13 activity and antibody (freeze and send out if needed) · hepatitis B, hepatitis C, HIV · pregnancy test · no platelet transfusion unless bleeding is life-threatening.", RED, h=100)
    s.arrow(480, 348, 480, 372)
    s.diamond(480, 372, 430, 120, "PLASMIC score 6–7, or high clinical suspicion?", NAVY)
    s.arrow(695, 432, 735, 432, "YES", RED, lx=698, ly=423)
    s.box(740, 360, 200, "Treat as TTP now", "Plasma exchange and steroids within hours; call hematology; rituximab and caplacizumab per access.", RED, h=150, size=13.5)
    s.arrow(265, 432, 225, 432, "NO", MUTED, lx=232, ly=423)
    s.box(20, 356, 200, "Score 0–5", "Look hard for STEC, malignant hypertension, pregnancy, drugs, infection, cancer, autoimmune disease; treat as TTP if unexplained and severe.", AMBER, h=192, size=13)
    s.arrow(480, 492, 480, 540, "ADAMTS13 RESULT", MUTED, lx=490, ly=522)
    s.elbow([(480, 540), (480, 556), (250, 556), (250, 580)], MUTED)
    s.elbow([(480, 556), (710, 556), (710, 580)], MUTED)
    s.box(40, 584, 420, "Below 10%: TTP", "Anti-ADAMTS13 IgG present: immune TTP, follow the acute pathway. No antibody, young or pregnant: test the ADAMTS13 gene for congenital TTP.", RED, h=150, size=13.5)
    s.box(500, 584, 420, "10% or higher: not TTP", "Stool Shiga toxin; blood pressure and fundi; drug, transplant, autoimmune and pregnancy review; kidney-dominant and unexplained: complement-mediated TMA, start a complement inhibitor or plasma as a bridge.", TEAL, h=150, size=13.5)
    s.render("triage", "Abbreviations: TMA, thrombotic microangiopathy; LDH, lactate dehydrogenase; DAT, direct antiglobulin test; PT, prothrombin time; aPTT, activated partial thromboplastin time; DIC, disseminated intravascular coagulation; ECG, electrocardiogram; STEC, Shiga toxin-producing E. coli; IgG, immunoglobulin G. Sources: Scully et al., 2026; Scully et al., 2023; Bendapudi et al., 2017; Goodship et al., 2017.")


def acute():
    s = Svg(960, 880, "Acute immune TTP: four treatments at once", "Start together on day 0; each targets a different step of the physiology.")
    cols = [
        (24, "Plasma exchange", NAVY, "1.5 plasma volumes (about 60 mL/kg) daily × 3 days, then 1.0 plasma volume (about 40 mL/kg) daily until platelets are normal."),
        (254, "Steroids", TEAL, "Methylprednisolone up to 1 g daily for up to 3 days, or prednisolone 1 mg/kg/day; taper with recovery."),
        (484, "Rituximab", GREEN, "375 mg/m² × 4 within 3 days; give right after PEX, at least 4 h before the next; every 3–4 days during daily PEX. Screen hepatitis B first."),
        (714, "Caplacizumab", AMBER, "10 mg IV before the first PEX, then 10 mg SC daily. No aspirin or clopidogrel. Access is limited in the Philippines."),
    ]
    s.box(250, 100, 460, "Day 0 · TTP likely or confirmed", None, RED, h=44)
    for x, head, col, body in cols:
        s.elbow([(480, 144), (480, 166), (x + 111, 166), (x + 111, 188)], MUTED)
        s.box(x, 192, 222, head, body, col, h=200, size=13.5)
    s.box(130, 420, 700, "Supportive care", "Folic acid 5 mg daily · gastroprotection · hepatitis B core antibody positive: antiviral prophylaxis for 6 months after anti-CD20 · thromboprophylaxis once platelets are above 50 × 10⁹/L · psychological support.", MUTED, h=100)
    s.elbow([(480, 520), (480, 532), (560, 532), (560, 546)], MUTED)
    s.diamond(560, 546, 360, 128, "Platelets normal and LDH falling?", NAVY)
    s.arrow(380, 610, 334, 610, "NO", RED, lx=342, ly=600)
    s.box(20, 540, 310, "Refractory or exacerbation", "Hematology review; mycophenolate, obinutuzumab, bortezomib, daratumumab or cyclophosphamide; rarely splenectomy.", RED, h=140, size=13.5)
    s.arrow(560, 674, 560, 702, "YES", GREEN, lx=570, ly=694)
    s.box(130, 706, 700, "Clinical response: stop daily PEX", "Continue caplacizumab until ADAMTS13 activity is above 20%. Without caplacizumab, watch platelets and LDH daily for several days after the last exchange: exacerbations are common.", GREEN, h=96)
    s.render("acute", "Abbreviations: PEX, plasma exchange; IV, intravenous; SC, subcutaneous; LDH, lactate dehydrogenase. Source: Scully et al., Nephrol Dial Transplant 2026 (Table 1, Box 1, Fig. 2).")


def followup():
    s = Svg(960, 700, "After remission: follow the enzyme", "The ADAMTS13 level, not the platelet count, predicts relapse.")
    s.box(250, 100, 460, "Remission · which type?", None, NAVY, h=44)
    s.elbow([(480, 144), (480, 164), (250, 164), (250, 186)], MUTED)
    s.elbow([(480, 164), (710, 164), (710, 186)], MUTED)
    s.box(40, 190, 420, "Immune TTP", "ADAMTS13 every 3–6 months for life. Falls from normal to 15–20%: elective rituximab to prevent clinical relapse. Rituximab reactions or retreatment within 12 months: consider obinutuzumab.", TEAL, h=130, size=13.5)
    s.box(500, 190, 420, "Congenital TTP", "Lifelong ADAMTS13 replacement weekly or every 2 weeks: recombinant ADAMTS13 40 IU/kg where available; regular plasma infusion where it is not (most of the Philippines).", AMBER, h=130, size=13.5)
    s.arrow(250, 320, 420, 380)
    s.arrow(710, 320, 540, 380)
    s.box(130, 384, 700, "Pregnancy", "Check ADAMTS13 before conception; joint hematology–obstetric care; TTP can occur in any trimester, most often the third or postpartum. Congenital TTP is 30–50% of pregnancy-associated cases.", RED, h=110)
    s.arrow(480, 494, 480, 516)
    s.box(130, 520, 700, "Every survivor", "Yearly blood pressure, urine albumin and creatinine; cardiovascular risk care; neurologic and mood follow-up; a wallet card that says \"I have had TTP\".", GREEN, h=96)
    s.render("followup", "Sources: Scully et al., 2026; Cuker et al., 2021; Jestin et al., 2018; Scully et al., 2024; Scully et al., 2014.")


if __name__ == "__main__":
    triage()
    acute()
    followup()
