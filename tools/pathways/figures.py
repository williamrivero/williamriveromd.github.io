"""One figure for each pathway of Kidney Pathways for Doctors, drawn as flat SVG on a 360-wide grid so that its words
stay readable on a phone. Colors are the --f-* tokens in assets/kidney-pathways.css, so every appearance mode works.
Words inside a drawing carry class "t" and number dots class "n"; the small copies on the first page hide both.

F[key] = title, alt (what the picture shows), h (height), art, key [(short label, explanation)], end (closing line)
"""


def dot(n, x, y):
    return f'<g class="n"><circle cx="{x}" cy="{y}" r="13" fill="var(--f-navy)" stroke="var(--f-bg)" stroke-width="3"/><text x="{x}" y="{y + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="var(--f-on)">{n}</text></g>'


def t(x, y, s, size=13.5, w=600, a="start", c="ink"):
    return f'<text class="t" x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{a}" fill="var(--f-{c})">{s}</text>'


def p(d, stroke="ink", w=3, fill="none", extra=""):
    fill = fill if fill == "none" else f"var(--f-{fill})"
    st = "" if stroke is None else f'stroke="var(--f-{stroke})" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'
    return f'<path d="{d}" fill="{fill}" {st} {extra}/>'


def c(x, y, r, fill, stroke=None, w=3):
    s = f' stroke="var(--f-{stroke})" stroke-width="{w}"' if stroke else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="var(--f-{fill})"{s}/>'


def r(x, y, w, h, fill, rx=0, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="var(--f-{fill})" {extra}/>'


def tuft(x, y, s=1.0):
    """The capillary loops of one glomerulus."""
    d = "M-30 -6 C-34 -30 -8 -34 -6 -14 C-4 -36 24 -34 20 -12 C40 -16 38 14 18 10 C26 30 -2 36 -4 14 C-14 34 -38 22 -26 6 C-34 6 -34 -2 -30 -6Z"
    return f'<g transform="translate({x} {y}) scale({s})">{p(d, "artery", 7, "tuft")}{p("M-14 -4 C-6 4 6 4 14 -4", "artery", 5)}</g>'


F = {}

# 1. New low eGFR or albuminuria: one nephron, three places to look
tub = "M137 92 C158 92 154 58 174 58 C196 58 186 116 208 116 C226 116 218 74 236 84 L236 206 C236 230 264 230 264 206 L264 128 C264 106 290 106 290 128 L290 284"
F["new"] = dict(
    title="Where does the urine point?", h=300,
    alt="One nephron with three numbered places: the filter, the tubule and the outflow.",
    art=p("M18 40 C44 40 50 58 62 72", "artery", 13) + p("M18 142 C44 142 52 124 62 110", "artery", 9)
    + c(94, 92, 47, "wash", "tissue", 9) + tuft(94, 92) + p(tub, "tissue", 24) + p(tub, "wash", 12)
    + "".join(c(x, y, 4.5, "artery") for x, y in ((139, 78), (133, 118), (150, 96), (120, 128), (172, 68)))
    + "".join(r(x, y, 9, 16, "tuft", 4) for x, y in ((231.5, 130), (231.5, 160), (259.5, 176)))
    + p("M281 206 l9 -10 l10 9 l-3 13 l-13 1z", None, 0, "gold")
    + dot(1, 94, 30) + dot(2, 246, 252) + dot(3, 330, 206)
    + t(94, 166, "Filter", a="middle") + t(246, 282, "Tubule", a="middle") + t(306, 238, "Outflow", 13),
    key=[("Filter", "Albumin, misshapen red cells or red cell casts. Think of glomerular disease. With a rising creatinine, call nephrology today."),
         ("Tubule", "White cells, casts, or a bland urine with little albumin. Think of drugs, infection, low flow and hypertension."),
         ("Outflow", "Blood with no protein. Think of stones, infection or a tumor, and get an ultrasound.")],
    end=None)

# 2. CKD follow-up: where the protective drugs act
F["follow"] = dict(
    title="Where the protective drugs act", h=300,
    alt="A glomerulus with a narrowed incoming arteriole and a widened outgoing arteriole, so the pressure inside falls.",
    art=r(0, 214, 360, 86, "wash2") + p("M0 96 L74 96", "artery", 34) + p("M70 96 L112 104", "artery", 14)
    + p("M238 104 L360 84", "artery", 26) + c(176, 116, 74, "wash", "tissue", 11) + tuft(176, 114, 1.55)
    + p("M176 194 L176 300", "tissue", 36) + p("M176 190 L176 300", "wash", 20)
    + p("M88 58 L88 78 M81 71 L88 79 L95 71", "teal", 4) + p("M88 136 L88 116 M81 123 L88 115 L95 123", "teal", 4)
    + p("M290 78 L290 58 M283 65 L290 57 L297 65", "teal", 4) + p("M290 114 L290 134 M283 127 L290 135 L297 127", "teal", 4)
    + "".join(p(f"M{x} {y} q12 -9 24 0 t24 0 t24 0", "scar", 3) for x, y in ((22, 244), (40, 270), (232, 244), (250, 270)))
    + dot(1, 60, 48) + dot(2, 318, 48) + dot(3, 296, 226)
    + t(12, 146, "Way in", c="ink") + t(348, 158, "Way out", a="end") + t(176, 30, "Pressure inside falls", a="middle") + t(26, 232, "Tissue around it"),
    key=[("SGLT2 inhibitor", "Tightens the way in, so less pressure reaches the filter."),
         ("ACE inhibitor or ARB", "Relaxes the way out, so pressure leaves the filter. A small early fall in eGFR is expected from 1 and 2."),
         ("Finerenone", "Blocks the mineralocorticoid signal that drives inflammation and scarring in the tissue.")],
    end="GLP-1 receptor agonists and statins act mostly outside this picture.")

# 3. When to refer: the slope decides the speed
F["refer"] = dict(
    title="The steeper the fall, the faster the call", h=300,
    alt="Four lines of kidney function over time, from a fall over days to a nearly flat line.",
    art=r(46, 24, 300, 226, "paper", 6) + "".join(p(f"M46 {y} H346", "line", 1.5) for y in (80, 137, 193))
    + p("M46 24 V250 H346", "ink", 3) + p("M46 48 C200 52 270 56 340 62", "calm", 6) + p("M46 48 C170 62 260 98 340 142", "teal", 6)
    + p("M46 48 C110 70 160 140 214 226", "gold", 6) + p("M46 48 C62 80 78 150 92 234", "artery", 7)
    + c(92, 234, 7, "artery") + c(214, 226, 7, "gold") + c(340, 142, 7, "teal") + c(340, 62, 7, "calm")
    + dot(1, 104, 208) + dot(2, 220, 198) + dot(3, 318, 160) + dot(4, 306, 84)
    + t(196, 280, "Time", a="middle") + f'<g transform="translate(26 137) rotate(-90)">{t(0, 0, "Kidney function", a="middle")}</g>',
    key=[("Falling over days", "Call today."), ("Falling over weeks to months, or heavy albuminuria", "Refer within weeks."),
         ("Slow fall, but eGFR below 30 or a 5-year risk of 3% to 5%", "Plan a referral, even if stable."), ("Nearly flat, with little albumin", "Can stay with you.")],
    end="The lines are drawn to show the idea. They are not patient data.")

# 4. AKI: before, inside, after
kid = "M172 42 C104 30 72 86 78 144 C84 206 124 236 170 220 C202 208 192 176 172 164 C156 152 156 118 172 104 C194 88 206 50 172 42Z"
F["aki"] = dict(
    title="Before, inside or after the kidney?", h=300,
    alt="A kidney cut open, with its artery, its inner tissue and its ureter and bladder numbered one to three.",
    art=p("M360 98 H262 C232 98 214 116 176 122", "artery", 20) + p("M360 98 H262 C232 98 214 116 176 122", "tuft", 7)
    + p(kid, "tissue", 6, "flesh") + "".join(p(d, None, 0, "tissue") for d in ("M104 92 L148 108 L122 128Z", "M96 140 L146 134 L128 162Z", "M112 192 L150 158 L150 196Z", "M136 62 L166 98 L128 88Z"))
    + p("M150 112 C176 118 176 152 150 160 C172 140 172 130 150 112Z", "wash", 9, "wash")
    + p("M166 138 C214 140 206 190 214 222", "tissue", 17) + p("M166 138 C214 140 206 190 214 222", "wash", 8)
    + p("M176 236 C176 214 280 214 280 236 C280 274 256 288 228 288 C200 288 176 274 176 236Z", "tissue", 6, "wash") + p("M184 250 C210 242 246 258 272 250 C268 272 250 282 228 282 C206 282 188 272 184 250Z", None, 0, "gold")
    + p("M330 66 L306 66 M314 58 L305 66 L314 74", "ink", 4)
    + dot(1, 272, 98) + dot(2, 92, 62) + dot(3, 304, 232)
    + t(272, 138, "Blood flow", a="middle") + t(64, 34, "Tissue", a="middle") + t(304, 264, "Outflow", 13),
    key=[("Before: blood flow", "Dry, bleeding, septic or in heart failure. Urine is bland. Correct the volume and the pressure."),
         ("Inside: tissue", "Muddy casts mean tubular injury. White cells suggest interstitial nephritis. Red cell casts mean glomerulonephritis: call today."),
         ("After: outflow", "Prostate, stone, tumor or full bladder. Scan the bladder now and get an ultrasound within 24 hours.")],
    end=None)


# 5. High potassium: the ECG
def beat(x, y, kind):
    if kind == "normal":
        return f"L{x + 8} {y} q6 -10 12 0 h8 l3 5 l6 -46 l6 52 l3 -11 h9 q10 -18 20 0 h7"
    if kind == "peak":
        return f"L{x + 8} {y} q6 -8 12 0 h8 l3 5 l6 -42 l6 48 l3 -11 h7 l10 -44 l10 44 h9"
    if kind == "wide":
        return f"L{x + 14} {y} q8 6 12 -12 q8 -34 16 -8 q6 40 16 26 q6 -10 12 -38 q8 -16 14 24 q2 8 4 8"
    return f"q22 -52 44 0 q22 44 44 0"


def strip(x, y, kind, col):
    step = 88 if kind in ("wide", "sine") else 82
    d = f"M{x} {y} " + "".join(beat(x + i * step, y, kind) for i in range(2))
    grid = "".join(f"M{x + i} {y - 58}V{y + 38}" for i in range(12, 150, 14)) + "".join(f"M{x} {y - 58 + i}H{x + 152}" for i in range(12, 96, 14))
    return (f'<clipPath id="ec{kind}"><rect x="{x}" y="{y - 60}" width="152" height="112"/></clipPath><g clip-path="url(#ec{kind})">'
            + r(x, y - 58, 152, 96, "paper", 6) + p(grid, "line", 1) + p(d, col, 3.6) + "</g>")


F["potassium"] = dict(
    title="What a high potassium does to the ECG", h=300,
    alt="Four ECG strips: normal, tall peaked T wave, wide QRS with a lost P wave, and a sine wave.",
    art=strip(18, 86, "normal", "teal") + strip(190, 86, "peak", "gold") + strip(18, 226, "wide", "artery") + strip(190, 226, "sine", "artery")
    + dot(1, 32, 28) + dot(2, 204, 28) + dot(3, 32, 168) + dot(4, 204, 168)
    + t(18, 146, "Normal") + t(190, 146, "Peaked T wave") + t(18, 286, "Wide QRS, no P wave") + t(190, 286, "Sine wave"),
    key=[("Normal", "Does not make a potassium of 6.5 safe."), ("Peaked T wave", "Repolarization is faster."),
         ("Wide QRS, no P wave", "Sodium channels are shutting down and conduction is slow. Give calcium now."), ("Sine wave", "Cardiac arrest is near. Give calcium and call for help.")],
    end="The changes can skip steps, and they do not track the number closely. Strips are drawn, not recorded.")

# 6. Preparing for kidney failure: the stairs
F["prepare"] = dict(
    title="What to do at each step down", h=300,
    alt="Stairs going down from an eGFR of 30, to 20 to 15, to 10 to 5, with an arm, a pair of kidneys and a dialysis machine on the steps.",
    art=p("M0 128 H124 V188 H240 V244 H360 V300 H0Z", None, 0, "wash2") + p("M0 128 H124 V188 H240 V244 H360", "tissue", 6)
    # arm with its vein
    + p("M10 104 C40 88 66 88 92 92 C104 86 116 88 114 96 C120 98 118 106 112 107 C112 114 104 116 96 113 C66 114 40 118 10 122Z", "tissue", 3, "skin") + p("M18 110 C46 98 66 104 92 102 M50 103 C58 96 66 96 74 97", "vein", 4)
    # two kidneys
    + p("M170 124 C150 120 142 138 144 154 C146 174 160 182 172 176 C182 170 176 160 170 156 C166 150 166 146 170 142 C178 136 182 126 170 124Z", "tissue", 3, "flesh")
    + p("M202 124 C222 120 230 138 228 154 C226 174 212 182 200 176 C190 170 196 160 202 156 C206 150 206 146 202 142 C194 136 190 126 202 124Z", "teal", 3, "tealwash")
    # machine
    + r(272, 158, 56, 74, "navy", 8) + r(280, 167, 40, 24, "tealwash", 4) + p("M284 181 l7 0 l4 -8 l5 13 l4 -5 h10", "teal", 2.5) + c(290, 210, 7, "artery") + c(310, 210, 7, "vein") + r(268, 232, 64, 8, "ink", 3)
    + p("M328 176 C350 178 346 206 338 236", "artery", 4)
    + dot(1, 24, 150) + dot(2, 150, 210) + dot(3, 264, 266)
    + t(44, 155, "eGFR 30", 14, 700) + t(170, 215, "20 to 15", 14, 700) + t(284, 271, "10 to 5", 14, 700),
    key=[("eGFR below 30", "Refer. Save the arm veins. Calculate the Kidney Failure Risk Equation and teach all four options."),
         ("eGFR 20 to 15, or a 2-year risk above 40%", "Start transplant work-up and plan the access. A fistula needs months to mature. A PD catheter goes in 2 to 4 weeks before use."),
         ("eGFR about 10 to 5", "Start dialysis for symptoms, fluid or malnutrition, and not for the number alone.")],
    end="Conservative care is a real option at every step.")

# 7. Clearance: the calendar around surgery
X0, W = 112, 34
days = ["-4", "-3", "-2", "-1", "0", "+1", "+2"]


def bar(y, on, maybe=(), dash=None):
    s = ""
    for a, b in on:
        s += r(X0 + a * W + 1, y, (b - a) * W - 2, 20, "teal", 5)
    for a, b in maybe:
        s += r(X0 + a * W + 1, y, (b - a) * W - 2, 20, "tealwash", 5, 'stroke="var(--f-teal)" stroke-width="2" stroke-dasharray="4 4"')
    return s


F["clearance"] = dict(
    title="The days around elective surgery", h=300,
    alt="A calendar from four days before to two days after surgery, showing when each drug is taken and when it is paused.",
    art=r(X0 + 4 * W, 10, W, 250, "redwash", 6) + "".join(p(f"M{X0 + i * W} 40 V260", "line", 1.2) for i in range(8)) + p("M8 40 H352", "ink", 2)
    + bar(54, [(0, 1)], [(5.5, 7)]) + bar(94, [(0, 1)], [(1, 3), (5, 7)]) + bar(134, [(0, 1)], [(1, 2), (5.5, 7)]) + bar(174, [(0, 7)])
    + p(f"M{X0 + 5} 224 H{X0 + 4 * W - 6}", None) + "".join(p(f"M{X0 + (i + .5) * W} 212 c-9 12 -9 20 0 20 c9 0 9 -8 0 -20z", None, 0, "artery") for i in (0, 4, 5, 6))
    + "".join(t(X0 + (i + .5) * W, 30, d, 14, 700, "middle") for i, d in enumerate(days))
    + t(8, 30, "Day", 13.5, 700) + t(8, 69, "SGLT2 inhib.") + t(8, 109, "ACEi or ARB") + t(8, 149, "Metformin") + t(8, 183, "Beta-blocker,") + t(8, 199, "statin") + t(8, 228, "Creatinine")
    + '<g class="n">' + r(8, 274, 20, 14, "teal", 4) + t(34, 286, "Take") + r(84, 274, 20, 14, "tealwash", 4, 'stroke="var(--f-teal)" stroke-width="2" stroke-dasharray="4 4"') + t(110, 286, "It depends") + r(196, 274, 20, 14, "paper", 4, 'stroke="var(--f-line)" stroke-width="2"') + t(222, 286, "Paused") + '</g>',
    key=[("SGLT2 inhibitor", "Last dose 4 days before, so that 3 full days are clear. Ertugliflozin needs 4. Restart when eating normally."),
         ("ACE inhibitor or ARB", "KDIGO: consider stopping 48 to 72 hours before. AHA/ACC: 24 hours, in selected patients. Restart within 48 hours if stable."),
         ("Metformin", "In CKD, stop 48 to 72 hours before. Restart when eating, with creatinine back to baseline."),
         ("Beta-blocker, statin", "No gap."), ("Creatinine", "Before surgery, then daily for 48 to 72 hours if the risk is high.")],
    end="NSAIDs stay off before and after.")

# 8. Renal diet: one plate
F["diet"] = dict(
    title="One plate, five decisions", h=300,
    alt="A plate with rice, fish and vegetables, a small dish of dipping sauce, and a pack of instant noodles, numbered one to five.",
    art=c(162, 156, 122, "paper", "line", 5) + c(162, 156, 96, "wash", "line", 2)
    # rice
    + p("M78 142 C74 96 110 72 142 84 C166 92 166 136 156 148 C130 158 100 156 78 142Z", "line", 2.5, "rice") + "".join(p(f"M{x} {y} l7 -4", "line", 2.5) for x, y in ((92, 128), (106, 108), (120, 130), (130, 104), (140, 128), (112, 94), (100, 140)))
    # fish
    + p("M84 196 C110 164 176 164 208 194 L238 174 C232 192 232 200 240 218 L208 202 C176 230 112 228 84 196Z", "vein", 3, "fish") + c(106, 192, 4, "ink") + p("M128 178 C120 190 120 202 128 214 M150 184 q8 8 0 16 M170 184 q8 8 0 16", "vein", 2.5)
    # vegetables
    + "".join(c(x, y, q, "green") for x, y, q in ((184, 104, 15), (204, 94, 16), (222, 112, 16), (204, 122, 15), (232, 132, 12))) + "".join(p(f"M{x} {y} v12", "greend", 3) for x, y in ((190, 106), (208, 100), (222, 116))) + r(178, 134, 40, 9, "gold", 4, 'transform="rotate(8 198 138)"')
    # sauce dish
    + c(316, 74, 32, "paper", "line", 4) + c(316, 74, 21, "sauce")
    # noodle pack
    + p("M276 188 h72 v84 h-72z", None, 0, "gold") + p("M276 188 l6 6 l6 -6 l6 6 l6 -6 l6 6 l6 -6 l6 6 l6 -6 l6 6 l6 -6 l6 6 l6 -6 M276 272 h72", "sauce", 3) + c(312, 234, 20, "paper") + p("M300 232 q6 -8 12 0 t12 0 M300 240 q6 -8 12 0 t12 0", "sauce", 3)
    + dot(1, 92, 78) + dot(2, 88, 222) + dot(3, 236, 82) + dot(4, 316, 26) + dot(5, 288, 180),
    key=[("Rice", "Keep it. It supplies the calories that spare muscle. In diabetes, set the portion."),
         ("Fish, chicken, egg", "Set the amount by stage: about 0.8 g/kg of protein a day before dialysis, 1.0 to 1.2 on dialysis."),
         ("Vegetables and fruit", "Limit only if potassium is high."),
         ("Patis, toyo, bagoong", "Cut these first. This is where most of the salt can come off."),
         ("Instant and processed food", "Cut next. It adds salt and well-absorbed phosphate.")],
    end="The plate shows decisions, not portions.")


def svg(k, mini=False):
    f = F[k]
    lab = 'aria-hidden="true" focusable="false"' if mini else f'role="img" aria-label="{f["alt"]}"'
    a = f["art"].replace('id="ec', 'id="mec').replace("url(#ec", "url(#mec") if mini else f["art"]
    return f'<svg viewBox="0 0 360 {f["h"]}" {lab}{" class=kp-mini" if mini else ""}>{a}</svg>'
