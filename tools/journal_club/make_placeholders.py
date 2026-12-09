#!/usr/bin/env python3
"""Typeset text-only share cards for the Journal Club pages (images/og/<name>.jpg), used until (and unless) illustrated
art from docs/journal-club/IMAGE-PROMPTS.md is approved. Skips a card whose final art is marked by <name>.final."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
F = "/usr/share/fonts/opentype/inter/Inter-{}.otf"
def font(w, s): return ImageFont.truetype(F.format(w), s)
NAVY, PURPLE, TEAL, MUTED = (15, 30, 46), (75, 50, 128), (26, 107, 114), (90, 104, 122)
CHIP = {"inf": ((219, 234, 254), (29, 78, 216)), "pro": ((254, 243, 199), (113, 63, 18)), "ew": ((254, 226, 226), (153, 27, 27)),
        "chg": ((220, 252, 231), (20, 83, 45)), "hyp": ((237, 233, 254), (76, 29, 149)), "none": None}
def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def card(name, title, verdict, vk, sub):
    out = os.path.join(ROOT, "images", "og", name + ".jpg")
    if os.path.exists(out[:-4] + ".final"): return
    im = Image.new("RGB", (1200, 630), (250, 250, 252)); d = ImageDraw.Draw(im)
    for x in range(1200):   # soft lavender-to-teal band at right
        if x > 760:
            t = (x - 760) / 440
            d.line([(x, 0), (x, 630)], fill=(int(243 - 5 * t), int(239 + 7 * t), int(251 - 4 * t)))
    d.rectangle([0, 0, 1200, 10], fill=PURPLE)
    # motif: magnifier over a kidney outline
    cx, cy = 985, 300
    d.ellipse([cx - 95, cy - 120, cx + 70, cy + 120], outline=TEAL, width=6)
    d.ellipse([cx - 40, cy - 30, cx + 10, cy + 30], fill=(250, 250, 252), outline=TEAL, width=5)
    d.ellipse([cx + 10, cy + 40, cx + 120, cy + 150], outline=PURPLE, width=9)
    d.line([cx + 105, cy + 135, cx + 165, cy + 195], fill=PURPLE, width=14)
    d.text((70, 70), "JOURNAL CLUB", font=font("ExtraBold", 24), fill=PURPLE)
    y = 116; fh = font("ExtraBold", 54)
    lines = wrap(d, title, fh, 660)
    if len(lines) > 4: fh = font("ExtraBold", 46); lines = wrap(d, title, fh, 660)
    for ln in lines[:4]:
        d.text((70, y), ln, font=fh, fill=NAVY); y += int(fh.size * 1.18)
    y += 16
    if CHIP.get(vk):
        bg, fg = CHIP[vk]; f = font("Bold", 22); w = d.textlength(verdict, font=f)
        d.rounded_rectangle([70, y, 70 + w + 36, y + 42], radius=21, fill=bg); d.text((88, y + 9), verdict, font=f, fill=fg); y += 62
    for ln in wrap(d, sub, font("Medium", 24), 660)[:2]:
        d.text((70, y), ln, font=font("Medium", 24), fill=MUTED); y += 34
    if name in ("journal-club-ckm-guideline-2026-kidney", "journal-club-esc-era-2026-cvd-ckd-guideline", "journal-club-ten-myths-egfr"):
        logo = Image.open(os.path.join(ROOT, "brand", "care-loop-v2", "master", "rcm-icon-512.png")).convert("RGBA")
        logo.thumbnail((36, 36), Image.Resampling.LANCZOS)
        im.paste(logo, (70, 558), logo)
        d.text((118, 566), "© renalcarematters.com", font=font("Medium", 22), fill=NAVY)
    else:
        d.text((70, 566), "renalcarematters.com", font=font("SemiBold", 22), fill=NAVY)
        d.text((1000, 592), "© renalcarematters.com", font=font("Medium", 15), fill=NAVY)
    im.save(out, "JPEG", quality=86, optimize=True)
    print("wrote", out, os.path.getsize(out))
card("journal-club", "Journal Club: new kidney research, carefully appraised", "", "none",
     "What each study found, how far to trust it, and what it changes in Philippine practice.")
card("journal-club-lorundrostat-explore-ckd", "Blocking aldosterone at its source in CKD: Explore-CKD", "Promising, not ready", "pro", "Lorundrostat on top of an SGLT2 inhibitor.")
card("journal-club-pre-vs-post-filter-hdf-children", "Pre-filter or post-filter hemodiafiltration for children?", "Practice-informing", "inf", "A randomized crossover trial.")
card("journal-club-dipstick-hemoglobinuria-iga-nephropathy", "Can a urine dipstick flag active IgA nephropathy?", "Practice-informing", "inf", "A multicenter cohort.")
card("journal-club-testosterone-measured-gfr-men", "Does testosterone speed up kidney aging?", "Practice-informing", "inf", "Eleven years of measured GFR in men.")
card("journal-club-cakut-whole-genome-sequencing", "Genome sequencing in congenital kidney anomalies: who to test?", "Practice-informing", "inf", "Whole-genome sequencing in CAKUT.")
card("journal-club-trident-diabetic-nephropathy-classification", "A fifth class of diabetic nephropathy?", "Promising, not ready", "pro", "What the TRIDENT biopsies add.")
card("journal-club-fluconazole-nephrogenic-diabetes-insipidus", "Fluconazole for nephrogenic diabetes insipidus: a negative result", "Practice-informing", "inf", "Congenital AVP resistance.")
card("journal-club-avacopan-advocate-retraction", "Evidence watch: avacopan after the ADVOCATE retraction", "Evidence watch", "ew", "What changed, and what KDIGO says.")
card("journal-club-lupus-nephritis-triple-therapy-debate", "Does every new lupus nephritis case need triple therapy?", "Practice-informing", "inf", "A Point–Counterpoint and the editor's reading.")
card("journal-club-genetic-bias-creatinine-cystatin-egfr", "Genes that move creatinine without touching filtration", "Hypothesis-generating", "hyp", "Genetic bias in estimated GFR.")
card("journal-club-pegcetacoplan-podocyte-vacuolization", "Clear vacuoles on biopsy in patients on pegcetacoplan", "Practice-informing", "inf", "A PEG class effect, and how to avoid misreading it.")
card("journal-club-gut-nitrate-indole-ckd-progression", "A uremic toxin that feeds the bacteria that make it", "Hypothesis-generating", "hyp", "Host nitrate, E. coli indole and CKD in mice.")
card("journal-club-bicaricu-2-bicarbonate-severe-acidemia", "Sodium bicarbonate for severe acidemia with AKI: BICARICU-2", "Practice-informing", "inf", "No survival benefit; read the dialysis signal with care.")
card("journal-club-ckm-guideline-2026-kidney", "Guideline watch: the 2026 CKM guideline, read from the kidney side", "Evidence watch", "ew", "UACR decides the next kidney drug.")
card("journal-club-icraki-intermittent-vs-continuous-rrt", "Intermittent or continuous dialysis for ICU kidney injury: ICRAKI", "Practice-informing", "inf", "A trial stopped early for a mortality signal.")
card("journal-club-find-ckd-finerenone-without-diabetes", "Finerenone in kidney disease without diabetes: FIND-CKD", "Practice-informing", "inf", "Slower eGFR decline; hard outcomes not yet proven.")
card("journal-club-majesty-obinutuzumab-membranous", "Obinutuzumab or tacrolimus for membranous nephropathy: MAJESTY", "Practice-informing", "inf", "More complete remissions; not tested against rituximab.")
card("journal-club-esc-era-2026-cvd-ckd-guideline", "Guideline watch: the 2026 ESC/ERA guideline on CVD and CKD", "Evidence watch", "ew", "Screen every heart patient for CKD; how it compares with KDIGO 2024.")
card("journal-club-ten-myths-egfr", "Ten myths about eGFR, and why dosing equations are not interchangeable", "Practice-informing", "inf", "A narrative review read for the bedside.")
