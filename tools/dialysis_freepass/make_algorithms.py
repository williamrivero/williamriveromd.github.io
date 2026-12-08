#!/usr/bin/env python3
"""SVG algorithms for the dialysis free-pass guide. Every word comes from the guide text.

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
        out = os.path.join(ROOT, "images", f"dialysis-not-a-free-pass-alg-{name}.svg")
        open(out, "w").write(head + "".join(self.o) + tail)
        print("wrote", out)


def morning_weight():
    s = Svg(900, 740, "Your morning weight check", "Every morning: after you urinate, before you eat. Write it down.")
    s.box(300, 100, 300, None, "Weigh yourself and compare with yesterday and with the limit your team gave you.", TEAL, h=74)
    s.arrow(450, 174, 450, 204)
    s.diamond(450, 204, 360, 118, "Breathless lying flat or at rest, chest pain, slow or irregular heartbeat, sudden weakness?", RED)
    s.arrow(630, 263, 680, 263, "YES", RED, lx=636, ly=254)
    s.box(684, 210, 190, "Get help now", "Go to the emergency room or call your unit right away.", RED, h=110)
    s.arrow(450, 322, 450, 352, "NO", MUTED, lx=458, ly=342)
    s.diamond(450, 352, 360, 118, "Weight up by more than your limit, swelling, muscle weakness or tingling?", AMBER)
    s.arrow(630, 411, 680, 411, "YES", AMBER, lx=636, ly=402)
    s.box(684, 352, 190, "Call your unit today", "Cut salt, sabaw and drinks today. Do not wait for the next session.", AMBER, h=130)
    s.arrow(450, 470, 450, 500, "NO", MUTED, lx=458, ly=490)
    s.box(200, 500, 500, "On track", "Keep the plan: protein at each meal, salt low, fluid within your limit. Is a long gap coming (Friday to Monday)? Make the next days your strictest.", GREEN, h=118)
    s.box(200, 640, 500, None, "Bring your weight log to every session.", MUTED, h=44)
    s.render("morning-weight", "Your own limit comes from your dialysis team. This chart does not set one.")


def fiesta_day():
    s = Svg(900, 840, "Before a fiesta or family party", "Monday-Wednesday-Friday schedule. On Tuesday-Thursday-Saturday, shift everything one day.")
    s.diamond(450, 100, 400, 128, "Does the party fall on Friday night, Saturday or Sunday (the long gap)?", NAVY)
    s.arrow(250, 164, 170, 164, None)
    s.text_left = None
    s.o.append(f'<text x="196" y="154" font-size="13" font-weight="800" fill="{AMBER}">YES</text>')
    s.box(28, 240, 300, "Long gap: strictest days", "Ask the family to move the big celebration to a Monday or Wednesday. If you go: smallest sabaw, no fruit platters or buko juice, little salty food.", AMBER, h=170)
    s.elbow([(170, 164), (170, 236)], AMBER)
    s.o.append(f'<text x="700" y="154" font-size="13" font-weight="800" fill="{GREEN}">NO</text>')
    s.elbow([(650, 164), (730, 164), (730, 236)], GREEN)
    s.box(572, 240, 300, "After an early-week session", "This is the safest window for a planned special meal.", GREEN, h=110)
    s.arrow(178, 410, 400, 452)
    s.arrow(722, 350, 500, 452)
    s.box(200, 456, 500, "At home, before you go", "Decide your plate: one meat, rice, one vegetable, a little dessert. Eat a proper meal first so you do not arrive hungry. Put your binder in your pocket.", TEAL, h=118)
    s.arrow(450, 574, 450, 600)
    s.box(200, 604, 500, "At the party", "A palm-sized piece of lechon, little sauce. A few spoonfuls of broth. Count every glass. Sit away from the lechon table.", TEAL, h=100)
    s.box(200, 716, 500, None, "Never skip or shorten a session for a party. Never eat balimbing.", RED, h=62)
    s.render("fiesta-day", "Portions and limits come from your own dialysis team and dietitian.")


def monday_review():
    s = Svg(960, 860, "Monday pre-dialysis review", "First session of the week, after the long gap: review weight, potassium, phosphate and nutrition together.")
    s.box(330, 98, 300, None, "Pre-dialysis weight, potassium, phosphate; appetite, weight trend, albumin.", NAVY, h=74)
    cols = [
        (24, "IDWG high", AMBER, "Ask about salt (patis, toyo, bagoong, sinigang mix, processed meats), sabaw and drinks. Check glucose if diabetic. Compare long-gap and short-gap IDWG separately."),
        (258, "Potassium high", RED, "Review the whole ledger before blaming fruit: intake (buko juice, saging, lite salt), shift (acidosis, insulin deficiency, tissue breakdown), removal (missed or shortened session, high dialysate potassium, constipation), drugs (RAS inhibitors, MRAs, beta-blockers, trimethoprim, NSAIDs)."),
        (492, "Phosphate high", AMBER, "Choose by source, not by cutting protein: additive phosphate in processed meats, instant noodles and colas. Binder with each meal and phosphate-containing snack."),
        (726, "Wasting signs", TEAL, "Falling weight, appetite or albumin: retire the low-protein diet; 1.0–1.2 g/kg/day in household portions; refer to a renal dietitian early."),
    ]
    for x, head, col, body in cols:
        s.elbow([(480, 172), (480, 196), (x + 105, 196), (x + 105, 222)], MUTED)
        s.box(x, 226, 210, head, body, col, h=300, size=13.5)
    s.box(130, 556, 700, "Then set the week with the patient", "1 Validate, then reframe. 2 Raise protein. 3 Name the load carriers. 4 Set the week: special meals after a Monday or Wednesday session, strictest across the long gap, morning weights, no skipped or shortened sessions.", GREEN, h=118)
    s.box(130, 690, 700, None, "PD: check for hypokalemia before advising any potassium restriction. Star fruit is contraindicated.", MUTED, h=62)
    s.render("monday-review", "Abbreviations: IDWG, interdialytic weight gain; RAS, renin-angiotensin system; MRA, mineralocorticoid receptor antagonist; NSAID, nonsteroidal anti-inflammatory drug; PD, peritoneal dialysis.")


if __name__ == "__main__":
    morning_weight()
    fiesta_day()
    monday_review()
