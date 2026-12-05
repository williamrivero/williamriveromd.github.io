#!/usr/bin/env python3
"""Wire Journal Club graphics while preserving page alt text and captions.

Primary workflow:
    python3 tools/journal_club/render_editorial_abstracts.py
    python3 tools/journal_club/wire_visual_abstracts.py

Approved editorial vectors take precedence over legacy PNG and calm SVG masters.
This script updates only figure presentation, download URLs and
associated styles. The page cap remains 640 px; the existing full-screen lightbox
uses the desktop companion even when a phone displays the stacked variant.

--src remains available for historical raster imports. Masters retain native
geometry; legacy assets remain fallbacks for entries without an editorial master.
"""
import argparse
import html
import hashlib
import json
import re
import xml.etree.ElementTree as ET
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
    "bicaricu-2-bicarbonate-severe-acidemia": "Visual abstract of the BICARICU-2 trial: in 627 critically ill adults with pH 7.20 or less and stage 2 or 3 acute kidney injury, sodium bicarbonate did not change death by day 90 (62.1% versus 61.7%), with less kidney replacement therapy by day 28 (35% versus 50%) and day-2 fluid-balance medians of 2,805 versus 2,200 mL (a 605 mL difference between medians; the separate Hodges–Lehmann estimate is +954 mL). Verdict: practice-informing.",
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


def graphic(slug: str):
    """Prefer the approved editorial vectors and native raster fallbacks."""
    editorial = VA / f"{slug}-editorial.svg"
    if editorial.exists():
        def url(file):
            return f"/images/journal-club/va/{file.name}?v={hashlib.sha256(file.read_bytes()).hexdigest()[:10]}"
        root = ET.parse(editorial).getroot()
        phone = VA / f"{slug}-editorial-phone.svg"
        mobile = ET.parse(phone).getroot()
        source = (f'<source media="(max-width: 640px)" type="image/svg+xml" '
                  f'srcset="{url(phone)}" width="{mobile.get("width")}" height="{mobile.get("height")}">')
        phone_webp = VA / f"{slug}-phone.webp"
        source += (f'<source media="(max-width: 640px)" type="image/webp" '
                   f'srcset="{url(phone_webp)}" width="{mobile.get("width")}" height="{mobile.get("height")}">')
        source += f'<source type="image/svg+xml" srcset="{url(editorial)}">'
        source += (f'<source type="image/webp" srcset="{url(VA / (slug + "-800.webp"))} 800w, '
                   f'{url(VA / (slug + ".webp"))} {root.get("width")}w" sizes="(max-width: 640px) 100vw, 640px">')
        return url(editorial), source, root.get("width"), root.get("height"), editorial.name
    png = VA / f"{slug}.png"
    if png.exists():
        def versioned(file):
            return f"/images/journal-club/va/{file.name}?v={hashlib.sha256(file.read_bytes()).hexdigest()[:10]}"
        with Image.open(png) as im:
            width, height = im.size
        webp = VA / f"{slug}.webp"
        small = VA / f"{slug}-800.webp"
        sources = []
        for file in (small, webp):
            if file.exists():
                with Image.open(file) as im:
                    sources.append(f"{versioned(file)} {im.width}w")
        source = (f'<source type="image/webp" srcset="{", ".join(sources)}" '
                  f'sizes="(max-width: 640px) 100vw, 640px" width="{width}" height="{height}">') if sources else ""
        return versioned(png), source, str(width), str(height), png.name
    desktop = VA / f"{slug}-calm.svg"
    if not desktop.exists():
        desktop = VA / f"{slug}-fulltext.svg"
    if desktop.exists():
        root = ET.parse(desktop).getroot()
        url = f"/images/journal-club/va/{desktop.name}?v={hashlib.sha256(desktop.read_bytes()).hexdigest()[:10]}"
        mobile = VA / f"{slug}-calm-mobile.svg"
        def raster_url(file):
            return f"/images/journal-club/va/{file.name}?v={hashlib.sha256(file.read_bytes()).hexdigest()[:10]}"
        source = ""
        if mobile.exists():
            m = ET.parse(mobile).getroot()
            source += (f'<source media="(max-width: 640px)" type="image/svg+xml" '
                       f'srcset="{raster_url(mobile)}" width="{m.get("width")}" height="{m.get("height")}">')
            phone_webp = VA / f"{slug}-phone.webp"
            if phone_webp.exists():
                source += (f'<source media="(max-width: 640px)" type="image/webp" '
                           f'srcset="{raster_url(phone_webp)}" width="{m.get("width")}" height="{m.get("height")}">')
        source += f'<source type="image/svg+xml" srcset="{url}">'
        webp = VA / f"{slug}.webp"
        if webp.exists():
            source += f'<source type="image/webp" srcset="{raster_url(webp)}">'
        # The img retains a current JPEG fallback; download/lightbox keep the vector.
        return url, source, root.get("width"), root.get("height"), desktop.name
    v = VER.get(slug, "")
    url = f"/images/journal-club/va/{slug}.jpg{v}"
    source = (f'<source type="image/webp" srcset="/images/journal-club/va/{slug}-800.webp{v} 800w, '
              f'/images/journal-club/va/{slug}.webp{v} 1600w" sizes="(max-width: 860px) 100vw, 820px">')
    return url, source, '1600', '900', f'{slug}.jpg'


def update_figure(markup: str, slug: str) -> str:
    # Work only on presentation attributes: preserve current alt, caption and glossary.
    url, source, width, height, name = graphic(slug)
    img = re.search(r'<img\b[^>]*>', markup).group()
    fallback = VA / f"{slug}.jpg"
    fallback_url = f"/images/journal-club/va/{fallback.name}?v={hashlib.sha256(fallback.read_bytes()).hexdigest()[:10]}" if fallback.exists() else url
    for attr, value in [('src', fallback_url), ('width', width), ('height', height)]:
        img = re.sub(r'\b' + attr + r'="[^"]*"', lambda m: f'{attr}="{value}"', img)
    img = re.sub(r'\sdata-lightbox-src="[^"]*"', '', img)
    img = img[:-1] + f' data-lightbox-src="{url}">'
    markup = re.sub(r'<picture>.*?</picture>', lambda m: '<picture>' + source + img + '</picture>', markup, flags=re.S)
    markup = re.sub(r'(<a class="jc-va-dl" href=")[^"]*', lambda m: m.group(1) + url, markup)
    markup = re.sub(r'(download=")[^"]*', lambda m: m.group(1) + 'renalcarematters-visual-abstract-' + name, markup)
    return markup


def figure(slug: str) -> str:
    # Preserve independently corrected page alt text rather than restoring an older dictionary entry.
    page = JC / f'{slug}.html'
    if page.exists():
        found = re.search(r'<figure class="jc-fig jc-va".*?</figure>', page.read_text(), re.S)
        if found:
            return update_figure(found.group(), slug)
    alt = html.escape(ALT[slug], quote=True)
    url, source, width, height, name = graphic(slug)
    return (
        '<figure class="jc-fig jc-va" id="visual-abstract">\n'
        '    <p class="lbl jc-va-lbl">Visual abstract</p>\n'
        f'    <picture>{source}<img src="{url}" width="{width}" height="{height}" loading="lazy" decoding="async" alt="{alt}" data-lightbox-src="{url}"></picture>\n'
        '    <figcaption><p class="fig-desc">The study on one page: the question, who was studied, what was found, how far to trust it, and what it means. '
        'Our summary and design, made for this site from the facts of the study; not the publisher\'s visual abstract. '
        'Free to share for teaching with credit to renalcarematters.com.</p>'
        f' <a class="jc-va-dl" href="{url}" download="renalcarematters-visual-abstract-{name}">Download the visual abstract</a></figcaption>\n'
        '  </figure>'
    )


CSS = ('<style id="jc-va-css">.jc-va{margin:18px 0 6px}.jc-va .jc-va-lbl{margin:0 0 8px;font:600 11.5px/1.4 Inter,system-ui,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#1a6b72}html[data-theme~="dark"] .jc-va .jc-va-lbl{color:#c9b6f2}'
       # the image is held to the text column by CSS, not only by the srcset sizes: with the WebP source unused (the JPEG
# fallback, a blocked or broken WebP, a saved page) a 1600-wide image would otherwise run past the page width
       '.jc-va picture{display:block}.jc-va img{display:block;width:100%;max-width:100%;height:auto}'
       '.jc-va-dl{display:inline-block;margin-top:6px;font:600 13.5px Inter,system-ui,sans-serif;color:#1a6b72;text-decoration:underline;text-underline-offset:3px}'
       'html[data-theme~="dark"] .jc-va-dl{color:#8fd3d6}@media print{.jc-va-dl{display:none}}</style>')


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
    existing = re.search(r'<figure class="jc-fig jc-va".*?</figure>', s, re.S)
    if existing:
        s = s[:existing.start()] + update_figure(existing.group(), slug) + s[existing.end():]
    else:
        plain = re.search(r'<div class="box plain"(?:\s[^>]*)?>', s)
        if not plain:
            raise ValueError(f'Missing In plain words box: {slug}')
        i = plain.start()
        j = s.index("</div>", i) + len("</div>")
        s = s[:j] + "\n\n  <!-- VA-START -->\n" + figure(slug) + "\n<!-- VA-END -->" + s[j:]
    if '<style id="jc-va-css">' in s:
        s = re.sub(r'<style id="jc-va-css">.*?</style>', lambda m: CSS, s, count=1, flags=re.S)
    else:
        s = s.replace("</head>", CSS + "\n</head>", 1)
    s = s.replace('/assets/image-lightbox.js"', '/assets/image-lightbox.js?v=20261202-calm"')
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
    content = Path(__file__).parent / 'visual_abstracts/content.json'
    slugs = json.loads(content.read_text()) if content.exists() else ALT
    for slug in slugs:
        page = JC / f"{slug}.html"
        if not page.exists():
            continue
        if any((VA / f"{slug}{suffix}").exists() for suffix in ("-calm.svg", "-fulltext.svg", ".webp")):
            n += wire(page, slug)
        elif "<!-- VA-START -->" in page.read_text(encoding="utf-8"):
            # a page already carrying a visual abstract keeps its styling current even where the image files are not
            # checked out (sparse worktree), so a CSS fix reaches every page on the next run
            n += refresh_css(page)
    print(f"visual abstracts wired: {n} page(s) changed")


if __name__ == "__main__":
    main()
