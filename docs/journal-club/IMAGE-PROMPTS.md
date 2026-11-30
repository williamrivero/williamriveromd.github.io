# Journal Club — Image Plan and GPT Prompt Pack

**Section:** `/journal-club/` (landing + 8 appraisals) · **Version:** 1.0 · November 30, 2026
**Produce in:** ChatGPT image generation, one image per turn. **Save to:** `~/Downloads/Journal Club/images/` with the exact file names (PNG).
**Status:** approved for production by Dr. Rivero (November 30, 2026), on one condition: **every illustration is our own and none is derived from the papers.** The images stay off the site until he reviews them; the typeset text-only share cards stay live until then.

## Rights: why these images are original, and what they must never contain

Every image here is **original house art** that illustrates the *topic* (physiology, a clinical setting, a concept). None reproduces anything from the papers. To keep it that way, every prompt below already includes these rules:

- **Work from these prompts and general medical knowledge only.** Do not open, search for, view or use as a reference the papers, their figures, graphical abstracts, supplements, press images or any image found online about them. If an image would only make sense by copying a figure from the paper, leave that element out.

- **Never redraw, trace or "re-style" a figure, chart, table, flowchart, micrograph or graphical abstract from the paper**, even simplified. A redrawn figure can still be a derivative work, and for CC BY-NC-ND papers it is not allowed at all.
- **No data plots of the study's results** (no bars, forest plots or curves with the trial's numbers). Numbers live in the page text, in our own words.
- **No journal names, logos, covers, mastheads or the publisher's colors/trade dress**; no trial logos; no drug brand names, packaging or pill imprints.
- **No real people, no patient photos, no biopsy images from the paper.** People shown are generic illustrated adults/children, not identifiable.
- **Text on cards is our own:** section name, our headline, our verdict label. No quotes from the paper.
- Attribution on every card: **© renalcarematters.com** (bottom right, small, navy).

## House rules (in every prompt)

Light background (white #ffffff, off-white #fafafa, light lavender #f3effb, light teal #eef6f7); Inter typography; palette navy #0f1e2e, Journal Club purple #4B3280, teal #1a6b72, amber #b8860b, clinical red #b91c1c, renal green #1f7a4d. Semi-realistic illustrated style (the site's GPT-rendered look), **not flat vector or clip-art**. American English. Verdict chip colors: Practice-changing green, Practice-informing blue (#1d4ed8), Promising, not ready amber, Hypothesis-generating violet, Evidence watch red.

Card layout for all OG cards (1200 × 630): left 58% text panel on white with a thin purple top rule; eyebrow "JOURNAL CLUB" in purple caps; headline in bold navy (2–3 lines); verdict chip under it; small "renalcarematters.com" line at the bottom left; right 42% an illustration on a soft lavender-to-teal panel with rounded inner corner. Attribution "© renalcarematters.com" bottom right.

| # | File | Size | Page |
|---|---|---|---|
| OG0 | `journal-club.png` | 1200 × 630 | Landing |
| OG1 | `journal-club-lorundrostat-explore-ckd.png` | 1200 × 630 | Lorundrostat |
| OG2 | `journal-club-pre-vs-post-filter-hdf-children.png` | 1200 × 630 | Pediatric HDF |
| OG3 | `journal-club-dipstick-hemoglobinuria-iga-nephropathy.png` | 1200 × 630 | IgAN dipstick |
| OG4 | `journal-club-testosterone-measured-gfr-men.png` | 1200 × 630 | Testosterone and GFR |
| OG5 | `journal-club-cakut-whole-genome-sequencing.png` | 1200 × 630 | CAKUT WGS |
| OG6 | `journal-club-trident-diabetic-nephropathy-classification.png` | 1200 × 630 | TRIDENT class 5 |
| OG7 | `journal-club-fluconazole-nephrogenic-diabetes-insipidus.png` | 1200 × 630 | Fluconazole NDI |
| OG8 | `journal-club-avacopan-advocate-retraction.png` | 1200 × 630 | Avacopan watch |
| F1 | `journal-club-lorundrostat-01-aldosterone-pathway.png` | 1792 × 1024 | Lorundrostat, "Physiology first" |

The landing hero needs no image: it uses the animated section hero like the other section landing pages.

---

## OG0 · Landing share card
```
FILE NAME: journal-club.png · 1200 × 630
PROMPT: Social share card, layout as in the house rules. Eyebrow "RENALCAREMATTERS". Headline "Journal Club" in large bold navy, subtitle in teal "New kidney research, carefully appraised". Under it a row of five small rounded verdict chips in their colors: "Practice-changing", "Practice-informing", "Promising, not ready", "Hypothesis-generating", "Evidence watch". Right panel: a semi-realistic illustration of an open blank notebook and a magnifying glass resting over a stylized kidney outline drawn in soft teal ink, a reading lamp glow, warm and scholarly. Attribution "© renalcarematters.com".
NEGATIVE: journal covers, logos or titles of real journals, readable paper text, people, dark background, flat clip-art, misspellings.
QUALITY CHECK: five chips spelled exactly; no real journal names; attribution present.
```

## OG1 · Lorundrostat (Promising, not ready)
```
FILE NAME: journal-club-lorundrostat-explore-ckd.png · 1200 × 630
PROMPT: Card layout. Headline "Blocking aldosterone at its source in CKD". Amber chip "Promising, not ready". Right panel: semi-realistic illustration of a single adrenal gland sitting on top of a kidney, the outer adrenal cortex glowing softly, with a small closed padlock icon over the cortex (meaning the hormone-making step is switched off) and a gentle downward blood-pressure arrow beside it. Attribution.
NEGATIVE: pills, brand names, trial logos, charts or numbers, dark background, misspellings.
QUALITY CHECK: adrenal on top of kidney; padlock on the adrenal cortex; no numbers; attribution present.
```

## OG2 · Pre- vs post-filter HDF in children (Practice-informing)
```
FILE NAME: journal-club-pre-vs-post-filter-hdf-children.png · 1200 × 630
PROMPT: Card layout. Headline "Pre-filter or post-filter HDF for children?". Blue chip "Practice-informing". Right panel: semi-realistic illustration of a vertical dialyzer cartridge with blood entering the bottom cap (red) and leaving the top cap (blue), and two short green replacement-fluid lines: one joining the red line just before the filter, one joining the blue line just after it, with a small "OR" badge between them. A child-sized teddy bear sits at the foot of the panel. Attribution.
NEGATIVE: blood lines entering the side of the cartridge, green line entering a side port, real children's faces, numbers, dark background.
QUALITY CHECK: blood enters bottom (red) and leaves top (blue); green lines join blood lines, never side ports; "OR" badge; attribution present.
```

## OG3 · Dipstick hemoglobinuria in IgA nephropathy (Practice-informing)
```
FILE NAME: journal-club-dipstick-hemoglobinuria-iga-nephropathy.png · 1200 × 630
PROMPT: Card layout. Headline "Can a urine dipstick flag active IgA nephropathy?". Blue chip "Practice-informing". Right panel: semi-realistic illustration of a generic urine dipstick held over a clear specimen cup, its blood pad turned a soft green, beside a stylized glomerulus with a faint amber glow in its center (activity). Attribution.
NEGATIVE: brand names on the strip, color charts copied from a product, biopsy micrographs, numbers, dark background.
QUALITY CHECK: unbranded strip; no numbers; attribution present.
```

## OG4 · Testosterone and measured GFR (Practice-informing)
```
FILE NAME: journal-club-testosterone-measured-gfr-men.png · 1200 × 630
PROMPT: Card layout. Headline "Does testosterone speed up kidney aging?". Blue chip "Practice-informing". Right panel: semi-realistic illustration of an hourglass whose sand is shaped like a small pair of kidneys, beside a generic IV syringe and a lab tube labeled only "iohexol" (meaning measured GFR). Calm, scientific. Attribution.
NEGATIVE: muscular bodybuilder imagery, testosterone product packaging, charts or numbers, dark background, misspellings ("iohexol" exact).
QUALITY CHECK: "iohexol" spelled exactly; no numbers; attribution present.
```

## OG5 · CAKUT whole-genome sequencing (Practice-informing)
```
FILE NAME: journal-club-cakut-whole-genome-sequencing.png · 1200 × 630
PROMPT: Card layout. Headline "Genome sequencing in congenital kidney anomalies: who to test?". Blue chip "Practice-informing". Right panel: semi-realistic illustration of a DNA double helix curving around a small developing (fetal-shaped) kidney, with three tiny family-tree circles and squares below it. Attribution.
NEGATIVE: real pedigrees or variant names, sequencing chromatograms, numbers, dark background.
QUALITY CHECK: helix and kidney; generic pedigree symbols only; attribution present.
```

## OG6 · TRIDENT, proposed diabetic nephropathy class 5 (Promising, not ready)
```
FILE NAME: journal-club-trident-diabetic-nephropathy-classification.png · 1200 × 630
PROMPT: Card layout. Headline "A fifth class of diabetic nephropathy?". Amber chip "Promising, not ready". Right panel: semi-realistic painterly illustration of four glomeruli in a row showing increasing (generic, stylized) scarring, and a fifth glomerulus outlined with a dashed circle and a small question mark. Original illustration only. Attribution.
NEGATIVE: any reproduction or tracing of biopsy images, real micrographs, stain photos, class tables, numbers, dark background.
QUALITY CHECK: clearly illustrated (not photographic); fifth glomerulus dashed with "?"; attribution present.
```

## OG7 · Fluconazole for congenital nephrogenic diabetes insipidus (Practice-informing)
```
FILE NAME: journal-club-fluconazole-nephrogenic-diabetes-insipidus.png · 1200 × 630
PROMPT: Card layout. Headline "Fluconazole for nephrogenic diabetes insipidus: a negative result". Blue chip "Practice-informing". Right panel: semi-realistic illustration of a collecting duct cell with its water channels (aquaporin-2) drawn as small closed gates on the urine side, a large glass of water beside it, and a soft gray "no change" equals sign. Attribution.
NEGATIVE: pills or brand names, charts or numbers, dark background, misspellings.
QUALITY CHECK: closed water channels on the urine side; no numbers; attribution present.
```

## OG8 · Avacopan, evidence watch
```
FILE NAME: journal-club-avacopan-advocate-retraction.png · 1200 × 630
PROMPT: Card layout. Headline "Evidence watch: avacopan after a retracted trial". Red chip "Evidence watch". Right panel: semi-realistic illustration of a stack of blank research pages with the top page diagonally stamped "RETRACTED" in red ink, and a small magnifying glass beside it. No journal names, no trial names on the pages. Attribution.
NEGATIVE: journal names or logos, readable article text, drug packaging, people, dark background.
QUALITY CHECK: only the word "RETRACTED" readable on the pages; attribution present.
```

## F1 · The aldosterone pathway and where each drug acts (lorundrostat page, "Physiology first")
```
FILE NAME: journal-club-lorundrostat-01-aldosterone-pathway.png · 1792 × 1024
IMAGE TYPE: Biomedical mechanism figure, original (replaces the text pathway strip marked "Illustrated figure to come")
PROMPT: Clean publication-grade mechanism figure on white, Inter labels. Left to right: "Angiotensin II" (from the liver–kidney–lung system, small inset) → adrenal gland cortex, zona glomerulosa, with the enzyme "Aldosterone synthase (CYP11B2)" → "Aldosterone" → kidney collecting duct principal cell with the "Mineralocorticoid receptor" → effects "Sodium retention, potassium loss, fibrosis". Three drug tags: "ACE inhibitor / ARB" acting upstream on angiotensin II; "Aldosterone synthase inhibitor (lorundrostat)" blocking CYP11B2 in the adrenal; "Mineralocorticoid receptor antagonist (spironolactone, eplerenone, finerenone)" blocking the receptor. A small side note: "Cortisol enzyme (CYP11B1) is nearly identical: selectivity matters." Footer: "Original illustration. Not drawn from the trial's figures." Attribution "© renalcarematters.com".
NEGATIVE: copying the paper's figures or graphical abstract, numbers, brand names, dark background, flat clip-art, misspellings (CYP11B2, CYP11B1, eplerenone, finerenone exact).
QUALITY CHECK: three drug tags at the right steps; enzyme names exact; footer and attribution present.
```
