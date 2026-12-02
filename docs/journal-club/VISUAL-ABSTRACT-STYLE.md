# Journal Club visual abstracts — approved Landmark Trials style

Approved by Dr. Rivero on December 2, 2026. This document replaces earlier visual-abstract style instructions. The sole visual references are the Nephrology Visual Atlas **Landmark Trials** plates, LM1–LM8: https://renalcarematters.com/guides/nephrology-atlas-illustrations#lm1 . Do not use other site art, earlier handoffs, templates, or journal artwork as style references.

## Canvas and composition

- Export every master at **1659 × 948 pixels**, aspect ratio **1.75:1**. LM1–LM6 share this size. LM7 (1536 × 1024) and LM8 (1672 × 941) were also studied but do not change the chosen master size.
- White/off-white canvas. Outer margins **20–30 px** (1.21–1.81% of width), column gutters **15 px** (0.90%). Three principal columns, approximately **530 px** (31.95%) each, with rounded corners of **10–12 px** and **1 px** outlines.
- Teal eyebrow at approximately y=13; bold navy title at y=36; teal subtitle at y=105. Main panels start at **y=143**, header bars end at **y=184**, panel bases end at **y=790**. Use the approved samples' geometry.
- Three columns usually carry the question/design, selected results, and appraisal limitations. For multiple trials, parallel trial panels are acceptable, as in the approved BPROAD/ESPRIT sample. Preserve correct treatment-to-result associations and the source's units, denominators, time points, confidence intervals, and primary/secondary distinctions.
- Column-base lesson strips are pale teal, approximately **y=710–780**. The full-width verdict/lesson strip occupies **y=807–882**. Keep all main-panel text above the column-base strips. Do not fill gaps with invented claims or graphs.

## Typography at the master size

Use clean Arial / Arial Bold for deterministic text rendering, matching the approved samples' sans-serif appearance. Font sizes are pixel sizes; percentages below refer to the **1659 px canvas width**, not height. Text may wrap; wording may not be rewritten to fit.

| Element | Pixels | Share of canvas width |
|---|---:|---:|
| Teal eyebrow | 18 | 1.09% |
| Navy main title | 52–64; approved default 59 | 3.13–3.86%; default 3.56% |
| Teal subtitle | 23–27; default 24 | 1.39–1.63%; default 1.45% |
| White panel/trial title on navy | 24–29; default 25 | 1.45–1.75%; default 1.51% |
| Internal labels | 14–19, bold | 0.84–1.15% |
| Body | 16–19 in approved samples | 0.96–1.15% |
| Column-base lesson | 16, bold | 0.96% |
| Verdict | 21, bold teal | 1.27% |
| Full-width lesson | 19, bold navy | 1.15% |
| Citation and credits | 14 | 0.84% |

LM reference raster estimates were 14–17 px for dense body copy, 14–16 px for internal labels, and 52–64 px for large titles. The approved samples use 16–19 px body copy for readability. Do not repeat the oversized first-generation type or icons. Fit titles by selecting a shorter **verbatim** trial name or phrase from the appraisal, not by compressing or inventing wording. If content does not fit above a 16 px body floor, select fewer complete source statements; never clip text, omit a qualifier from a selected statement, or shrink it into unreadable type.

## Palette

| Role | Color |
|---|---|
| Main navy, body, headers | `#06134B` |
| Teal labels and lesson outlines | `#007F8A` |
| Supporting deep teal | `#005E70` |
| Background | `#FEFEFE` / `#FDFDFD` |
| Population/neutral blue tint | `#F3F7FD` |
| Panel border | `#8DA2CF` |
| Pale result tint | `#F6F8F0` |
| Result green | `#225C18` |
| Pale lesson tint | `#F0F8FA` |
| Caution amber, where needed | approximately `#B65C00` |

These are representative sampled/visually estimated raster colors, not recovered original design tokens. Keep the dominant navy/teal LM2/LM6 treatment consistent across all 26.

## Pictograms and result treatment

Use the original house-generated artwork from the approved samples, derived using only LM2 and LM6 as attached style references. Compact filled people groups; navy outlined clipboards and targets; filled trophy silhouettes; teal lightbulbs; related simple filled medical symbols where needed. Restrained soft shading only. No sketch texture, decorative characters, unrelated illustration styles, journal logos, journal covers, or copied figures.

Panel icons are **28–44 px**, approved default **42 px** (2.53% width); bottom/lesson icons **45–70 px**, approved default **49 px** (2.95%). Outlined icon strokes are approximately **2–4 px** at native scale. Icons sit in the narrow left gutter; panel text begins approximately **77 px** from the panel left. Preserve source artwork proportions when resizing.

Use thin-outlined pale green result boxes and pale blue population/certainty boxes as in the samples. Exact treatment headers and source cells may be rearranged into labeled blocks. Do not reconstruct journal tables/figures, fabricate Kaplan–Meier curves, calculate extra effects, or translate rates into risks. Mechanistic and case-report pages use their own source statements, not invented comparative results.

## Exact content and verdict

The current local appraisal page `journal-club/<slug>.html` is the sole content authority. Every visible clinical word, phrase, number, punctuation mark, unit, dose, outcome, and citation must be selected unchanged from that page. Use exact source capitalization and punctuation; allow only layout whitespace and line breaks. Do not silently normalize spelling, hyphens, minus signs, decimal precision, or claim strength. No newly written clinical summary, inferred dose, rounded number, or added interpretation. Mandatory credits below are the sole fixed-text exception.

Select short exact source fragments and preserve the context that gives each number its meaning. Distinguish association from causation, surrogates from clinical benefit, primary from secondary outcomes, and a nonsignificant result from proof of no effect. In multi-trial appraisals, avoid head-to-head rankings or mixing populations, follow-up periods, comparators, or units.

Read the verdict from the appraisal hero's `.vd`, never the reader's verdict recorder. Display it **unchanged**, including `Practice-informing`, `Promising, not ready`, `Hypothesis-generating`, or `Evidence watch` as applicable. Keep the LM lesson treatment; do not substitute a new lesson or verdict. An Evidence watch page must not present retracted trial numbers as dependable efficacy evidence.

## Credits and exports

Place citations in small navy text at the lower left, approximately y=894–935. Multiple citations may use the page's exact DOI strings when full source citations do not fit. Credits stay small and unobtrusive at the **lower right on white**, right edge approximately x=1634, baselines within the final 40 px of the canvas:

`Our summary and design. Not the publisher's visual abstract.`

`© renalcarematters.com`

Use those strings exactly, including the straight apostrophe. No journal branding or publisher copyright line in the artwork. Produce **PNG + WebP** companions with the identical **1659 × 948** dimensions, RGB/sRGB; WebP quality 95. Use `<appraisal-slug>.png` and `<appraisal-slug>.webp`.

## Review and verification

Keep a content manifest mapping every selected fragment to its source appraisal and source hash. Verify exact source presence with whitespace-only normalization, numeric strings and treatment associations, hero-verdict equality, title/body/icon scale, image dimensions, readable citations, credits, and absence of overlaps or clipping. Inspect all final plates, not only the contact sheet. Create a contact sheet with all **26** appraisals in a fixed order and labeled by source slug.

For this approved production pass, save the review package and contact sheet in `~/Downloads/Codex Handoffs Dec 2/jc-landmark-fresh/`. The style approval authorizes creation of the 26 review assets, not publication. Do not wire them into pages, run site-wide patchers, commit, push, deploy, or publish before Dr. Rivero checks the complete set and separately authorizes the next step.
