# RCM Evidence Posters v1

Approved by Dr. William Gregory Rivero on December 3, 2026, from the PISCES
preview in `approved-pisces-preview.png`. This is the reusable visual-abstract
identity for Renal Care Matters Journal Club. Claude, Codex and other assistants
should use this specification and the checked-in renderer for future entries.
Do not infer the style from an old three-column image or recreate it from memory.

## Reuse request

> Create the visual abstract for [study] in RCM Evidence Posters v1. Read
> tools/journal_club/visual_abstracts/STYLE.md and README.md, use the approved
> PISCES reference, and extend the existing editorial renderer. Preserve the
> finding, its limitation and the appraisal verdict. Export desktop and phone
> SVGs with PNG, WebP and JPEG companions, validate them, then wire the page.

This instruction works for either Claude or Codex. Passing this file plus the
approved PNG and the source facts to another assistant is sufficient to describe
the identity; passing the repository also gives it the exact rendering system.

## What readers must remember

One finding and the boundary on what it means. A forceful visual hierarchy must
never turn observational evidence into causation, a surrogate into a clinical
benefit, a neutral underpowered trial into proof of equivalence, or a single case
into a probability of success. Confidence comes from clear typography and precise
claims. The verdict label and certainty rating are separate concepts.

## Fixed identity

| Token | Value |
| --- | --- |
| Ink / verdict band | `#101C2B` |
| Main accent | `#007E83` |
| Canvas | `#F4F0E6` |
| Limitation / evidence alert | `#C9442F` |
| Secondary text | `#45515D` |
| Verdict-band label | `#61D4D0` |
| Display face | Anton, bundled as RCM Display |
| Text face | Inter, bundled as RCM Sans, 400/500/700/900 |
| Desktop composition | 1600 px wide, content-driven height, 42 px margins |
| Phone composition | 720 px wide, content-driven height, 30 px margins |

The shared renderer uses bundled Inter Bold for the en dash glyph only inside
Anton display text, measuring that glyph with the same font used in its SVG
`tspan`. All other characters retain Anton; entries must not override fonts.
This fixes the hyphen-like display dash without changing PISCES typography.

The approved raster is the visual target; the deterministic SVG masters are the
production implementation. Embedded font subsets and the same font files for
measurement/rasterization make the artwork portable. Font licenses are included.

Use an uppercase masthead, a thin ink rule, a teal topic label, an emphatic trial
identifier and a vertical accent rule beside the finding. The headline is the
largest text on the page. Desktop finding headlines use approximately 81 px
Anton; main results can use 104–126 px. Body copy is regular or medium Inter;
labels are bold. Most desktop body text is 24–27 px; citations are 21 px.
Do not make all text bold. Let the data and the headline dominate.

The final navy band carries the exact current appraisal label and its practical
meaning. Place the source citation, independence statement and site credit on
ivory below the band. The red THE LIMIT marker belongs directly before the band,
with a specific methodological boundary in readable text.

No rounded-card grids, trophies, clipboard/lightbulb clip art, pale boxed columns,
decorative anatomy, photographic backgrounds, gradients, shadows or 3D effects.
Do not add visual certainty badges without an outcome-specific source rating.

## Flexible composition

Use one dominant graphic appropriate to the evidence, with study context to its
right on desktop and below on phones. Supporting outcomes occupy a compact strip.
Choose from the existing renderer's graphic types:

- `bars`: absolute comparisons with common zero and one labeled linear scale.
- `dual-bars`: two distinct endpoints; show each label and preserve comparable scales.
- `forest`: exact estimate and confidence interval, logarithmic scale and a line at 1.
- `hero`: a directly labeled key number with its denominator, unit, timing and context.
- `dots`: a clearly labeled proportion; disclose any rounding.
- `timeline` / `alert`: dated milestones; say when spacing is not proportional.
- `mechanism`: a conceptual directional diagram, labeled as animal/laboratory evidence.
- `debate`: two clinical positions; do not invent a pooled treatment effect.

Comparators must be named. Do not imply random allocation in cohorts or parallel
assignment in crossover studies. Do not rank differently scaled odds ratios or
drugs from separate trials. Preserve whether quantities count people or repeated
events. Always specify the outcome and timeframe beside a prominent number.

## Authoring and release

1. Read the current appraisal page and source paper. Verify facts before adding
   them to `content.json`; use `layout.json` for page-sourced confidence intervals.
2. Add the exact slug to `editorial.json`. Write two short, finding-led headline
   lines, select a graphic and state the principal limitation. Keep the actual
   appraisal verdict in the page as the source of truth.
3. Run the current commands in README.md. Inspect the full-size desktop and phone
   artwork, not just a contact sheet. Verify text fit, labels, chart scales,
   numerical fidelity, source, and clinical qualifications.
4. Wire with `wire_visual_abstracts.py`. Preserve the rest of the appraisal,
   existing alt text, captions, glossary, 640 px image cap and lightbox behavior.
   If factual content changes, separately reconcile the alt text and caption.
5. Run vector/raster checks and ensure every referenced image URL carries its
   current content hash. Include mobile, lightbox, fallback and download paths.
6. Follow the repository's publication workflow. Re-read remote changes before
   pushing; do not overwrite other work. Verify the published HTML and at least
   representative live image bytes after deployment.

Hash-versioned image URLs make returning browsers request fresh artwork after
the updated HTML loads. A CDN purge cannot clear visitors' browser caches. New
editorial SVG filenames also separate this identity from historical assets.
Keep the current browser cache policy unless a separate task changes it.

## Reference generation brief

The approved preview used a landscape medical evidence poster, Swiss editorial
composition, oversized heavy condensed headline, asymmetric layout, warm ivory,
almost-black navy, saturated teal and restrained vermilion. Its central PISCES
comparison showed 0.31 versus 0.61 serious cardiovascular events per 1,000
patient-days, with a common zero origin and proportional bar lengths. The
headline paired fewer cardiovascular events with no clear overall mortality
reduction. A limitation strip named one trial and the studied formulation/dose;
the full-width navy band stated PRACTICE-INFORMING and a qualified practical
implication. Preserve that visual grammar, adapting the graphic to each study.
