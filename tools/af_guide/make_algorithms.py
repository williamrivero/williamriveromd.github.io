#!/usr/bin/env python3
"""SVG algorithms for the AF anticoagulation in CKD guide. Every word comes from the guide text (ESC/ERA 2026; Schneppe et al. 2026).

Writes images/dialysis-not-a-free-pass-alg-<name>.svg (light background, Inter, Care Loop credit line).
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
        out = os.path.join(ROOT, "images", f"af-anticoagulation-ckd-dialysis-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)



def egfr():
    s = Svg(960, 940, "Anticoagulation for AF by kidney function", "2026 ESC/ERA guideline positions. Dose every DOAC to Cockcroft–Gault CrCl, age and weight.")
    s.diamond(480, 98, 520, 120, "Mechanical valve, moderate-to-severe mitral stenosis, or antiphospholipid syndrome?", NAVY)
    s.arrow(740, 158, 790, 158, "YES", RED, lx=744, ly=149)
    s.box(794, 116, 146, "VKA", "Warfarin with INR monitoring.", RED, h=90)
    s.arrow(480, 218, 480, 248, "NO", MUTED, lx=490, ly=240)
    s.box(280, 252, 400, "Where is the eGFR?", None, NAVY, h=44)
    cols = [
        (24, "eGFR ≥30", GREEN, "Anticoagulate by CHA2DS2-VA (≥2 recommended, 1 considered). DOAC recommended over VKA."),
        (254, "eGFR 15–29", TEAL, "Scores unreliable: assume high stroke and bleeding risk. If anticoagulating, factor Xa inhibitor over VKA."),
        (484, "eGFR <15, no dialysis", AMBER, "No RCT. Individualize. Options: apixaban 2.5 mg twice daily or VKA."),
        (714, "On dialysis", AMBER, "No outcome trial. Shared decision. If treating, apixaban 2.5 mg twice daily over VKA. Withholding is reasonable for some."),
    ]
    for x, head, col, body in cols:
        s.elbow([(480, 296), (480, 318), (x + 111, 318), (x + 111, 340)], MUTED)
        s.box(x, 344, 222, head, body, col, h=210, size=13.5)
    s.box(80, 584, 800, "For every patient", "No antiplatelet add-on without a compelling, time-limited reason. Stop NSAIDs. Control blood pressure. Treat anemia. Recheck kidney function regularly and with acute illness, and re-dose. Revisit the decision after any bleed and at dialysis start.", NAVY, h=128)
    s.box(80, 734, 800, "Avoid", "Dabigatran below CrCl 30 and on dialysis. Edoxaban and rivaroxaban below CrCl 15 (European labeling).", RED, h=84)
    s.render("egfr", "Abbreviations: AF, atrial fibrillation; VKA, vitamin K antagonist; DOAC, direct oral anticoagulant; CrCl, creatinine clearance; RCT, randomized controlled trial; NSAID, nonsteroidal anti-inflammatory drug. Source: Damman et al., Nephrol Dial Transplant 2026 (Fig. 17), paraphrased.")


def dialysis():
    s = Svg(960, 940, "AF on dialysis: to anticoagulate or not", "A structured conversation. Proposed by Schneppe et al., 2026; the score is not yet validated.")
    s.box(130, 100, 700, "Step 1 · VKA-only indication?", "Mechanical valve, moderate-to-severe mitral stenosis or antiphospholipid syndrome: VKA. Otherwise continue.", NAVY, h=86)
    s.arrow(480, 186, 480, 212)
    s.box(130, 216, 700, "Step 2 · Dialysis Risk Score", "+3 prior ischemic stroke or TIA · +1 age 75 or older · +1 diabetes · −1 clinically relevant GI bleeding in the past 12 months.", TEAL, h=96)
    s.elbow([(480, 312), (480, 334), (250, 334), (250, 356)], MUTED)
    s.elbow([(480, 334), (710, 334), (710, 356)], MUTED)
    s.box(40, 360, 420, "Score 2 or more", "Offer anticoagulation. Prefer apixaban (ESC/ERA: 2.5 mg twice daily) over VKA. Avoid dabigatran.", GREEN, h=130)
    s.box(500, 360, 420, "Score below 2", "Withholding anticoagulation is a reasonable choice. Reassess when risks change.", AMBER, h=130)
    s.arrow(250, 490, 420, 528)
    s.arrow(710, 490, 540, 528)
    s.box(80, 532, 800, "Step 3 · Weigh what the score misses", "Prior intracranial hemorrhage, frailty and falls, life expectancy and competing death, need for antiplatelet therapy, AF provoked at dialysis start, transplant plans, and above all the patient's values.", NAVY, h=118)
    s.arrow(480, 650, 480, 676)
    s.box(80, 680, 800, "Step 4 · Make it safe and revisit", "No antiplatelet add-on. Agree circuit heparin and post-needle hemostasis with the unit. LAAO is not a default. Review after any bleed, change in goals, or new trial results (2027–2029).", GREEN, h=118)
    s.render("dialysis", "Abbreviations: AF, atrial fibrillation; VKA, vitamin K antagonist; TIA, transient ischemic attack; GI, gastrointestinal; LAAO, left atrial appendage occlusion. Sources: Schneppe et al., Nephrol Dial Transplant 2026 (Fig. 1); Damman et al., 2026.")


def rhythm():
    s = Svg(960, 740, "Rate and rhythm in CKD and dialysis", "Follow the 2024 ESC AF guideline, with these kidney-specific cautions.")
    cols = [
        (24, "Rate control", TEAL, "Beta-blocker first: metoprolol, carvedilol, bisoprolol need no renal adjustment; titrate atenolol carefully. Verapamil or diltiazem only if LVEF above 40%. Digoxin: about 75% renal; reduce dose and check levels."),
        (330, "Rhythm drugs", AMBER, "Amiodarone: no renal adjustment, not dialyzable, but thyroid, liver and lung toxicity. Flecainide: reduce below GFR 35; avoid with structural heart disease. Sotalol: avoid in advanced CKD. Dronedarone: creatinine rises about 0.1 mg/dL."),
        (636, "Procedures", NAVY, "Cardioversion works as often, but recurrence is up to 6 times higher. Ablation: recurrence rises as eGFR falls; consider it on KRT when AF makes dialysis hemodynamically unstable."),
    ]
    for x, head, col, body in cols:
        s.box(x, 100, 300, head, body, col, h=240, size=13.5)
    s.box(80, 366, 800, "The dialysis session is a trigger", "Paroxysms cluster during HD with large UF volumes or a low potassium bath. Limit the UF rate, avoid very low dialysate potassium, check magnesium, and watch the QT interval.", RED, h=110)
    s.box(80, 498, 800, "Whatever the rhythm strategy", "Stroke prevention follows the anticoagulation decision, not the rhythm. Sinus rhythm after cardioversion or ablation does not by itself justify stopping anticoagulation.", GREEN, h=100)
    s.render("rhythm", "Abbreviations: LVEF, left ventricular ejection fraction; GFR, glomerular filtration rate; KRT, kidney replacement therapy; HD, hemodialysis; UF, ultrafiltration. Sources: Damman et al., 2026 (Sections 9.1.3–9.1.4); Schneppe et al., 2026; Van Gelder et al., 2024.")


if __name__ == "__main__":
    egfr()
    dialysis()
    rhythm()
