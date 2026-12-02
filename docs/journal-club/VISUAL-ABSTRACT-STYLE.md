# Journal Club visual abstract style (renalcarematters.com)

The single style standard for every Journal Club visual abstract, for Claude and Codex alike. Approved by
Dr. Rivero on December 2, 2026 (the "v3" AJKD-structure samples, with clearer typography). It works with his infographic
house rules (light backgrounds, one sans-serif font, © renalcarematters.com bottom-right).

Reference: the structure of AJKD visual abstracts (examples Dr. Rivero supplied: Yi et al. 2023, Ng et al. 2020, kept
only in his local handoff folder). Take LAYOUT and how the pictograms WORK from them; never copy AJKD's branding, logo,
wave band, wording or any specific abstract.

## Two patterns, chosen by study design

**Randomized trial**
1. Header strip: kicker ("Journal Club · Visual abstract", or "Full-text update · date"), the study question as the
   title, and a small verdict badge in the verdict label's color (Practice-changing green, Practice-informing blue,
   Promising, not ready amber, Hypothesis-generating violet, Evidence watch red).
2. Three columns under header bars with numbered badges: **1 Participants | 2 Intervention | 3 Outcome**; the middle
   column softly tinted.
   - Participants: design pictogram + design in bold; people pictogram + N in bold; age/sex bullets when the page gives them.
   - Intervention: "Participants randomly assigned to:", a fork arrow in the accent color splitting into the two arms,
     each arm with its own pictogram and label; calendar pictogram + follow-up.
   - Outcome: the primary outcome in one bold line, then results as tiles with paired mini bars drawn to scale, or a
     small forest plot of hazard ratios with confidence intervals (dashed line = no effect).
3. A slim **Trust** row with small check (strength) and caution (limitation) markers.
4. A full-width **Conclusion · What it means** box with a colored outline.
5. Footer: citation, "Our summary and design. Not the publisher's visual abstract.", © renalcarematters.com bottom-right.

**Observational / modeling / other non-randomized**
Same header, trust row, conclusion and footer. Columns become **1 Setting & Participants | 2 Analysis / Model | 3 Results**:
design, setting, N and dates with pictograms; labeled sub-bars ("Outcome =", "Exposure =" with a small timeline arrow,
"Adjusted for" or "Model inputs" as a small grid of labeled pictograms); results as a compact table or tiles, with an
optional call-out tile for one standout result. Never draw randomization for a non-randomized study.

## Color

- Light background (white / off-white). The Journal Club section's own purple-teal palette: purple for the header strip,
  kicker, numbered badges and section labels; teal for results and numbers.
- Pictograms, arrows and the treatment arm in a complementary warm accent (coral/amber) so they stand out from text and
  tiles. Color has fixed meaning: one color for the treatment arm, another for the comparator, identical in the
  pictograms and the mini bar charts.
- No photos, no 3D, no gradients or gloss.

## Pictograms explain, never decorate

Every pictogram must carry information the reader needs: who was studied (people icons, a dialysis chair), what was
compared (the two arms side by side), how long (calendar or timeline), what was measured (outcome symbol beside its
number), where (a map outline). If it adds no understanding, leave it out. No generic hearts, kidneys or machines to fill
space. Flat vector, two or three colors, no text inside the drawings, readable at phone size.

## Typography (clearer, the approved change)

At the 1600 px design width (set about 15% stronger than the first approved samples, Dr. Rivero's adjustment): one font
(Inter); body about 20-21 px Medium (500), line-height about 1.35; nothing below about 17 px anywhere (trust row,
captions, footer included); key numbers about 34 px ExtraBold; title, column headers and labels scaled the same and
Semibold to Bold. One type scale used identically on every abstract. Labels semibold in the accent color, body in navy.
Give text room by trimming empty space, never by shrinking type.

## Content rules

- Every word and number comes from the appraisal page, which was checked against the full paper. Never add a claim,
  number, dose or interpretation that is not on the page.
- The verdict badge must match the page's verdict label.
- Calibrate verbs to the evidence: observational = "associated with"; a neutral trial with low power says so.
- Say whether the appraisal is from the abstract or the full article; the abstract, landing tile and page must agree.
- No review or sign-off tags. American English.

## Legal

Paraphrase only. Never copy, redraw or trace a journal's figure, table layout, visual abstract, logo or cover. No
patient-identifiable content.

## On the page

- One editable SVG per abstract from the repo's visual-abstract generator (the generator is the single template; never
  hand-style one abstract differently), a stacked phone version, and a WebP companion.
- `figure.jc-fig.jc-va`, capped at 640 px and centered (finalize.py), opening full screen in the image lightbox, with
  `<p class="fig-desc">` and `<dl class="fig-abbrevs">` for every acronym in the image; alt text matches the content.
- Run `python3 tools/journal_club/finalize.py` and `python3 tools/journal_club/build_landing.py` afterward.

## Before delivering

Compare it beside two existing abstracts (same pattern, type scale, colors); every number traceable to the page; badge
matches; pictograms informative; readable at phone width and in the lightbox; preview images saved for Dr. Rivero and
nothing pushed before his approval.
