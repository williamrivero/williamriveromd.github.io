#!/usr/bin/env python3
"""SVG algorithms for the intradialytic hypotension guide. Every word comes from the guide text (Beige et al., NDT 2026).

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
        out = os.path.join(ROOT, "images", f"intradialytic-hypotension-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)



def acute():
    s = Svg(960, 880, "Acute intradialytic hypotension", "Unexpected BP fall within minutes, usually in a patient who started the session normally.")
    s.box(180, 100, 600, "1 · Rescue (every phenotype)", "Stop or reduce UF · Trendelenburg (supine, legs raised) · 100–250 mL isotonic saline or online dialysate bolus, repeat if needed · alternative: 10–20 mL NaCl 5.85% or 50 mL glucose 40%.", RED, h=104)
    s.arrow(480, 204, 480, 232)
    s.diamond(480, 232, 470, 128, "First or severe event, anaphylactoid pattern, suspected cardiac event, or persisting hypotension?", NAVY)
    s.arrow(715, 296, 760, 296, "YES", RED, lx=718, ly=287)
    s.box(764, 240, 176, "End the session", "Continue rescue; treat the cause.", RED, h=110)
    s.arrow(480, 360, 480, 392, "NO / AFTER RESCUE", MUTED, lx=490, ly=382)
    s.box(250, 396, 460, "2 · Rapid bedside phenotyping", None, NAVY, h=44)
    cols = [
        (24, "Meal?", TEAL, "Ate before or during HD? Postprandial splanchnic pooling: small meals, none just before or in the chair."),
        (254, "Autonomic or cardiac?", AMBER, "No heart-rate rise or bradycardia with yawning or vomiting: autonomic imbalance. Chest pain, dyspnea or arrhythmia: ECG, consider echo, cardiac work-up."),
        (484, "Allergic features?", RED, "Early, abrupt, itch, flushing, wheeze: material incompatibility: stop the session and follow the reaction pathway."),
        (714, "Refractory?", MUTED, "Refractory or disproportionate: think adrenal insufficiency, especially after prior glucocorticoids."),
    ]
    for x, head, col, body in cols:
        s.elbow([(480, 440), (480, 462), (x + 111, 462), (x + 111, 484)], MUTED)
        s.box(x, 488, 222, head, body, col, h=176, size=13.5)
    s.box(130, 690, 700, "3 · After the event", "Recurrent events, or saline needed just to finish the prescribed UF: start the chronic work-up (volume assessment, lower UF stress, phenotype).", GREEN, h=96)
    s.render("acute", "Abbreviations: BP, blood pressure; UF, ultrafiltration; NaCl, sodium chloride; HD, hemodialysis; ECG, electrocardiogram. Source: Beige et al., Nephrol Dial Transplant 2026 (Box 1, Fig. 1).")


def allergy():
    s = Svg(960, 790, "Suspected dialyzer or material reaction", "Clue: hypotension that is abrupt, early, disproportionate to UF, or with allergic-type symptoms.")
    s.box(280, 100, 400, "Stop the session. Treat by presentation.", None, RED, h=48)
    s.elbow([(480, 148), (480, 168), (250, 168), (250, 190)], MUTED)
    s.elbow([(480, 168), (710, 168), (710, 190)], MUTED)
    s.box(40, 194, 420, "Anaphylaxis", "Airway, breathing or circulatory compromise (usually with skin signs), or hypotension on re-exposure to a known culprit: adrenaline 0.5 mg IM, repeat after 5 min if needed; refractory: 0.05 mg IV boluses under monitoring. Antihistamine and glucocorticoid are adjuncts only. Consider not returning the circuit blood.", RED, h=184, size=13.5)
    s.box(500, 194, 420, "Isolated hypotension or skin-limited", "Acute IDH measures, H1-antihistamine with or without a glucocorticoid. Observe closely; low threshold for adrenaline if symptoms progress.", AMBER, h=184, size=13.5)
    s.arrow(250, 378, 420, 428)
    s.arrow(710, 378, 540, 428)
    s.box(130, 432, 700, "Document and confirm", "Serum tryptase 30 min–2 h after onset and ≥24 h after resolution; eosinophil count. Record dialyzer brand, membrane, sterilization method, lot, and whether new or reprocessed.", NAVY, h=100)
    s.arrow(480, 532, 480, 556)
    s.box(130, 560, 700, "Substitute, never rechallenge a type I pattern", "Switch dialyzer (and bloodlines if needed), e.g. polysulfone or polyethersulfone to cellulose triacetate or PMMA; avoid EtO-sterilized supplies if EtO sensitization is suspected. ACE inhibitor with AN69: change the drug or the membrane. BAT or LTT later where available.", TEAL, h=130, size=13.5)
    s.render("allergy", "Abbreviations: UF, ultrafiltration; IM, intramuscular; IV, intravenous; IDH, intradialytic hypotension; PMMA, polymethylmethacrylate; EtO, ethylene oxide; ACE, angiotensin-converting enzyme; BAT, basophil activation test; LTT, lymphocyte transformation test. Source: Beige et al., 2026 (Box 1, Fig. 2).")


def chronic():
    s = Svg(960, 910, "Chronic or recurrent intradialytic hypotension", "Predictable drops across sessions, often with low pre-dialysis BP; include repeated asymptomatic nadirs below 90 mmHg.")
    s.box(130, 100, 700, "Step 1 · Objective volume assessment", "Bioimpedance (overload >2.5 L or >15%), lung ultrasound (>15 B-lines), absolute blood volume (<65 mL/kg critical), RBV slope (steep = UF outruns refill), echo. IDWG, edema and recovery time cannot separate the types.", NAVY, h=118)
    s.arrow(480, 218, 480, 244)
    s.box(130, 248, 700, "Step 2 · Reduce UF stress (all types)", "UF rate below 10–13 mL/kg/h; longer or more frequent sessions; no catch-up UF early in the session; consider frequent or nocturnal HD or PD if targets cannot be met safely.", TEAL, h=100)
    s.arrow(480, 348, 480, 372)
    s.box(250, 376, 460, "Step 3 · Which phenotype?", None, NAVY, h=44)
    cols = [
        (24, "True hypovolemia", AMBER, "Little overload, low absolute blood volume, late drop, recent loss of body mass. Raise target weight toward objective euvolemia; relax the UF goal; stop repeated rescue boli."),
        (330, "UF–refill mismatch", TEAL, "Overload with low blood volume, edema despite hypotension, steep RBV fall. Slower UF; dialysate 0.5 °C below body temperature (≥35.5 °C); avoid dialysate Na ≤138 mmol/L; UF + conductivity biofeedback; treat malnutrition and inflammation."),
        (636, "Limited cardiac reserve", RED, "Low BP despite overload, flat RBV. Echo and ECG; treat heart failure, valves, ischemia, arrhythmia; accept some overload; longer or more frequent sessions, or PD."),
    ]
    for x, head, col, body in cols:
        s.elbow([(480, 420), (480, 442), (x + 150, 442), (x + 150, 464)], MUTED)
        s.box(x, 468, 300, head, body, col, h=212, size=13.5)
    s.box(80, 704, 800, "Modifiers for every type", "Review antihypertensive timing and dose (short-acting vasodilators); no meals before or during HD, especially with autonomic neuropathy; screen for adrenal insufficiency if refractory; intradialytic exercise. Midodrine and albumin infusion are not routine.", MUTED, h=110)
    s.render("chronic", "Abbreviations: BP, blood pressure; RBV, relative blood volume; UF, ultrafiltration; IDWG, interdialytic weight gain; HD, hemodialysis; PD, peritoneal dialysis; Na, sodium; ECG, electrocardiogram. Source: Beige et al., 2026 (Box 2, Fig. 1).")


if __name__ == "__main__":
    acute()
    allergy()
    chronic()
