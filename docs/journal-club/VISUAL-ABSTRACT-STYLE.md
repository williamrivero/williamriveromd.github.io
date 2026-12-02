# Journal Club visual abstract style (renalcarematters.com)

The single style standard for every Journal Club visual abstract, for Claude and Codex alike
(mirrors Dr. Rivero's `jc-visual-abstract` skill, approved December 2, 2026). It works with his infographic house
rules; where they differ, the house rules win.

Every Journal Club appraisal carries one visual abstract. They must look like one set, calm and readable like the
visual abstracts on nephrology journal sites (Kidney International, JASN, CJASN, AJKD), while being our own design.

## Look

- **Background:** white #ffffff or off-white #fafafa. Panels may use soft gray #f3f4f6 or light teal #eef6f7 sparingly.
  Never navy, charcoal or black fills, never gradients or gloss.
- **Font:** one clean sans-serif only: Inter (or Manrope, Nunito Sans, IBM Plex Sans, DM Sans). No serif, condensed or
  decorative faces.
- **Color:** navy #0f1e2e for text and rules only; clinical teal #1a6b72 as the single accent (header rule, headings).
  Green #1f7a4d, amber #b8860b and red #b91c1c only as small markers for benefit, caution and harm, never as large
  fills. No purple.
- **Header:** a thin teal rule or slim band, a small uppercase kicker ("Journal Club" and the date), then the question as
  the title in sentence case, regular to semibold, about 22 to 26 px. No heavy color block.
- **Body:** three tidy panels separated by hairlines or light rounded panels: **Who and how** (population, design,
  intervention), **What they found** (two or three key results), **What it means** (one or two plain sentences,
  calibrated to the evidence). Small uppercase section labels in muted color.
- **Numbers:** key figures about 1.4x body size, semibold, never giant display numbers. Body text 15 to 16 px regular.
  Short phrases, mobile-readable, generous white space, no microtext.
- **Footer:** the citation (authors, journal, year, volume, pages, DOI) and "Our summary and design. Not the publisher's
  visual abstract." in small gray text.
- **Attribution:** "© renalcarematters.com" on every abstract, small (about 10 to 11 px equivalent), navy or dark teal
  at about 70% opacity, bottom-right, clear of content.

## Content rules

- Every word and number comes from the appraisal page itself, which was checked against the full paper. Never add a
  claim, number or interpretation that is not on the page.
- Calibrate verbs to the evidence: observational = "associated with"; a neutral trial with low power says so.
- If the appraisal is from the abstract only, say "Appraised from the abstract"; if from the full article, say so. The
  abstract, the landing tile and the page must agree.
- The figure may use bare acronyms if the figcaption's `<dl class="fig-abbrevs">` defines every one.
- American English.

## Legal

- Paraphrase only. Never copy, redraw or trace a journal's figure, table layout, visual abstract, logo or cover. Never
  quote more than one short phrase per source.
- No patient-identifiable content.

## On the page

- Prefer an editable SVG produced by the repo's visual-abstract generator (keep the generator as the single template;
  never hand-style one abstract differently), plus a WebP companion.
- The figure sits in `figure.jc-fig.jc-va`, capped at 640 px and centered (finalize.py rule), and opens full screen in
  the image lightbox.
- Give it a `<figcaption>` with `<p class="fig-desc">` (plain-language description) and `<dl class="fig-abbrevs">` for
  every acronym in the image. Alt text matches the content.
- Run `python3 tools/journal_club/finalize.py` and `python3 tools/journal_club/build_landing.py` afterward.

## Before delivering

- Compare it beside two existing abstracts: same header, panels, type sizes and colors?
- Light background, one font, teal accent, markers small, attribution bottom-right?
- Every number traceable to the appraisal page?
- Readable at phone width and in the lightbox?
- Preview images saved for Dr. Rivero; nothing pushed before his approval.
