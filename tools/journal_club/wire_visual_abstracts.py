#!/usr/bin/env python3
"""Place the Journal Club visual abstracts (Nov 30 2026, Dr. Rivero).

    python3 tools/journal_club/wire_visual_abstracts.py --src "<folder with journal-club-va-<slug>.png>"
    python3 tools/journal_club/wire_visual_abstracts.py            # re-wire from images already in images/journal-club/va/

For each appraisal with a visual abstract:
- images/journal-club/va/<slug>.webp (1600 px), <slug>-800.webp (phones) and <slug>.jpg (fallback and download)
- a "Visual abstract" figure right after the "In plain words" box in the Bottom line section (VA-START/END markers),
  with a lightbox caption, a download link and the line that the summary and design are ours, not the publisher's.
Idempotent. The images are original house art made from our own prompts (docs/journal-club/VISUAL-ABSTRACT-PROMPTS.md);
every number on them was checked against the appraisal before placing.
"""
import argparse
import html
import re
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
JC = ROOT / "journal-club"
VA = ROOT / "images" / "journal-club" / "va"

ALT = {
    "lorundrostat-explore-ckd": "Visual abstract of the Explore-CKD trial: lorundrostat versus placebo in 59 adults with CKD and uncontrolled hypertension lowered office systolic pressure by 7.5 mm Hg and albuminuria by about 26%, with hyperkalemia in 15.5% versus 3.5%. Verdict: promising, not ready.",
    "pre-vs-post-filter-hdf-children": "Visual abstract of the pediatric hemodiafiltration crossover trial: pre-filter HDF gave 36 versus 14 L/m² of convection, lower middle-molecule levels and an 11 mm Hg higher diastolic pressure. Verdict: practice-informing.",
    "dipstick-hemoglobinuria-iga-nephropathy": "Visual abstract of the IgA nephropathy dipstick study: in 441 adults, dipstick blood was more strongly linked to active lesions (odds ratio 2.28) than microscopy (1.36) or proteinuria (1.20). Verdict: practice-informing.",
    "testosterone-measured-gfr-men": "Visual abstract of the Tromsø study: in 800 men aged 50 to 62 with iohexol-measured GFR over 11 years, testosterone and SHBG were not linked to faster GFR decline. Verdict: practice-informing.",
    "cakut-whole-genome-sequencing": "Visual abstract of the 100,000 Genomes CAKUT study: whole-genome sequencing found a monogenic diagnosis in 4.9% of 1,052 people, 11.1% in cystic dysplasia, more often with family history, consanguinity or extra-renal features. Verdict: practice-informing.",
    "trident-diabetic-nephropathy-classification": "Visual abstract of the TRIDENT biopsy cohort: a proposed class 5 of diabetic nephropathy identified the worst outcomes, with a modest gain in prediction (C statistic 0.67 versus 0.65). Verdict: promising, not ready.",
    "fluconazole-nephrogenic-diabetes-insipidus": "Visual abstract of the fluconazole study in congenital nephrogenic diabetes insipidus: in 5 men, urine output and osmolality did not improve despite therapeutic drug levels. Verdict: practice-informing.",
    "lupus-nephritis-triple-therapy-debate": "Visual abstract of the lupus nephritis triple-therapy debate: a Point-Counterpoint with an editorial on whether every newly diagnosed case needs a third drug, with complete renal response of 41% versus 23% for voclosporin at 52 weeks, 30% versus 20% for belimumab at 104 weeks and 46% versus 33% for obinutuzumab at 76 weeks. Verdict: practice-informing.",
    "genetic-bias-creatinine-cystatin-egfr": "Visual abstract of the genome-wide study of eGFR markers: in about 470,000 adults, 52 loci specific to creatinine and 48 to cystatin C shifted the estimate by a mean of 3.8 mL/min/1.73 m2 while explaining 0.5% of population variation, with filtration not measured in the main cohort. Verdict: hypothesis-generating.",
    "pegcetacoplan-podocyte-vacuolization": "Visual abstract of the pegcetacoplan biopsy series: four patients with C3 glomerulonephritis showed the same clear vacuoles in podocytes and tubular cells, seen as early as three months of exposure, with the effect on kidney function not known. Verdict: practice-informing.",
    "gut-nitrate-indole-ckd-progression": "Visual abstract of the gut nitrate and indole mechanism study: bacteria able to use nitrate had a 93-fold growth advantage, both mouse models showed the same self-feeding loop, and human stool made more indole only with nitrate present. Verdict: hypothesis-generating.",
    "avacopan-advocate-retraction": "Visual abstract timeline of avacopan from FDA approval in October 2021 to the ADVOCATE retraction and the European revocation in August 2026; glucocorticoids with rituximab or cyclophosphamide remain the backbone of induction. Evidence watch.",
    "bicaricu-2-bicarbonate-severe-acidemia": "Visual abstract of the BICARICU-2 trial: in 627 critically ill adults with pH 7.20 or less and stage 2 or 3 acute kidney injury, sodium bicarbonate did not change death by day 90 (62.1% versus 61.7%), with less kidney replacement therapy by day 28 (35% versus 50%) and a 954 mL more positive fluid balance at day 2. Verdict: practice-informing.",
    "icraki-intermittent-vs-continuous-rrt": "Visual abstract of the ICRAKI trial: in 535 ventilated or vasopressor-dependent adults with acute kidney injury, starting with intermittent hemodialysis did not show noninferiority to continuous therapy for major adverse kidney events (78.1% versus 71.6%), and death by day 90 was higher (63.3% versus 53.6%, hazard ratio 1.30) in a trial stopped early at 554 of 1,000 planned patients. Verdict: practice-informing.",
    "find-ckd-finerenone-without-diabetes": "Visual abstract of the FIND-CKD trial: in 1,584 adults with albuminuric CKD without diabetes, finerenone slowed eGFR decline by 0.7 mL/min/1.73 m2 per year versus placebo, the kidney composite was not significant (hazard ratio 0.78), and hyperkalemia occurred in 17.0% versus 13.3%. Verdict: practice-informing.",
    "majesty-obinutuzumab-membranous": "Visual abstract of the MAJESTY trial: in 142 adults with primary membranous nephropathy, obinutuzumab gave complete remission at week 104 in 37% versus 6% with a 1-year tacrolimus course, complete or partial remission in 51% versus 13%, and relapse after remission in 12% versus 58% (exploratory). Verdict: practice-informing.",
}


# Alt text for entries placed on a packet branch, one file per slug (tools/journal_club/va_alt/<slug>.txt), so
# branches that add visual abstracts merge without touching this dict (Dec 1 2026).
_ALT_DIR = Path(__file__).resolve().parent / "va_alt"
if _ALT_DIR.is_dir():
    for _p in sorted(_ALT_DIR.glob("*.txt")):
        ALT.setdefault(_p.stem, _p.read_text(encoding="utf-8").strip())


def make_images(src_png: Path, slug: str):
    VA.mkdir(parents=True, exist_ok=True)
    im = Image.open(src_png).convert("RGB")
    if im.size != (1600, 900):
        im = im.resize((1600, 900), Image.LANCZOS)
    im.save(VA / f"{slug}.webp", "WEBP", quality=86, method=6)
    im.save(VA / f"{slug}.jpg", "JPEG", quality=86, optimize=True, progressive=True)
    im.resize((800, 450), Image.LANCZOS).save(VA / f"{slug}-800.webp", "WEBP", quality=84, method=6)


# Images replaced after first publish keep their file name, so the address carries a version: /images/ is cached 30 days
# (Nov 30 2026: the four December addendum entries first went live with placeholder art).
VER = {s: "?v=2" for s in ("lupus-nephritis-triple-therapy-debate", "genetic-bias-creatinine-cystatin-egfr",
                            "pegcetacoplan-podocyte-vacuolization", "gut-nitrate-indole-ckd-progression")}


def figure(slug: str) -> str:
    alt = html.escape(ALT[slug], quote=True)
    v = VER.get(slug, "")
    return (
        '<!-- VA-START -->\n'
        '  <figure class="jc-fig jc-va" id="visual-abstract">\n'
        '    <p class="lbl jc-va-lbl">Visual abstract</p>\n'
        f'    <picture><source type="image/webp" srcset="/images/journal-club/va/{slug}-800.webp{v} 800w, /images/journal-club/va/{slug}.webp{v} 1600w" sizes="(max-width: 860px) 100vw, 820px">'
        f'<img src="/images/journal-club/va/{slug}.jpg{v}" width="1600" height="900" loading="lazy" decoding="async" alt="{alt}"></picture>\n'
        '    <figcaption><p class="fig-desc">The study on one page: the question, who was studied, what was found, how far to trust it, and what it means. '
        'Our summary and design, made for this site from the facts of the study; not the publisher\'s visual abstract. '
        'Free to share for teaching with credit to renalcarematters.com.</p>'
        f' <a class="jc-va-dl" href="/images/journal-club/va/{slug}.jpg{v}" download="renalcarematters-visual-abstract-{slug}.jpg">Download the visual abstract</a></figcaption>\n'
        '  </figure>\n'
        '  <!-- VA-END -->'
    )


CSS = ('<style id="jc-va-css">.jc-va{margin:18px 0 6px}.jc-va .jc-va-lbl{margin:0 0 8px;font:800 12px/1.3 Inter,system-ui,sans-serif;letter-spacing:.09em;text-transform:uppercase;color:var(--purple,#4B3280)}html[data-theme~="dark"] .jc-va .jc-va-lbl{color:#c9b6f2}'
       # the image is held to the text column by CSS, not only by the srcset sizes: with the WebP source unused (the JPEG
# fallback, a blocked or broken WebP, a saved page) a 1600-wide image would otherwise run past the page width
       '.jc-va picture{display:block}.jc-va img{display:block;width:100%;max-width:100%;height:auto}'
       '.jc-va-dl{display:inline-block;margin-top:6px;font:700 13.5px Inter,system-ui,sans-serif;color:var(--purple,#4B3280);text-decoration:underline;text-underline-offset:3px}'
       'html[data-theme~="dark"] .jc-va-dl{color:#c9b6f2}@media print{.jc-va-dl{display:none}}</style>')


def refresh_css(page: Path) -> bool:
    """Rewrite only the <style id="jc-va-css"> block, for pages whose image files are not on disk."""
    s = page.read_text(encoding="utf-8")
    o = s
    if '<style id="jc-va-css">' in s:
        s = re.sub(r'<style id="jc-va-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    else:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    if s != o:
        page.write_text(s, encoding="utf-8")
    return s != o


def wire(page: Path, slug: str) -> bool:
    s = page.read_text(encoding="utf-8")
    o = s
    s = re.sub(r"\s*<!-- VA-START -->.*?<!-- VA-END -->", "", s, flags=re.S)
    i = s.index('<div class="box plain">')
    j = s.index("</div>", i) + len("</div>")
    s = s[:j] + "\n\n  " + figure(slug) + s[j:]
    if '<style id="jc-va-css">' in s:
        s = re.sub(r'<style id="jc-va-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    else:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    if s != o:
        page.write_text(s, encoding="utf-8")
    return s != o


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", help="folder with journal-club-va-<slug>.png")
    a = ap.parse_args()
    if a.src:
        for p in sorted(Path(a.src).glob("journal-club-va-*.png")):
            slug = p.stem[len("journal-club-va-"):]
            if slug in ALT:
                make_images(p, slug)
                print("images:", slug)
    n = 0
    for slug in ALT:
        page = JC / f"{slug}.html"
        if not page.exists():
            continue
        if (VA / f"{slug}.webp").exists():
            n += wire(page, slug)
        elif "<!-- VA-START -->" in page.read_text(encoding="utf-8"):
            # a page already carrying a visual abstract keeps its styling current even where the image files are not
            # checked out (sparse worktree), so a CSS fix reaches every page on the next run
            n += refresh_css(page)
    print(f"visual abstracts wired: {n} page(s) changed")


if __name__ == "__main__":
    main()
