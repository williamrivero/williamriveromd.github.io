# Required visuals for Journal Club appraisals

Standing instruction from Dr. William Gregory Rivero, December 5, 2026:
both visuals are part of the standard workflow for every future appraised
Journal Club article. An entry is production-complete when its appraisal,
visual abstract and physiology-first flowchart are ready together.

Clarification from Dr. Rivero, December 6, 2026: the physiology-visual requirement
also covers existing appraisals. Every article with a Physiology first section
must have a visual or algorithm that locates the study's intervention or
exposure in the pathway and connects that location to what the study actually
measured. Show unproven links explicitly. Articles without a Physiology first
section may be exceptions; do not invent physiology merely to fill a chart.

## 1. Establish the appraisal content

Use the article's reviewed Physiology-first, results and limitations text as
the source of the flowchart. Record the appraisal's source commit and path in
its configuration. Preserve its verdicts, certainty ratings and clinical
limits. A proposed pathway, surrogate, association or neutral result must keep
that meaning in the artwork. Follow the existing clinical sign-off rules.

## 2. Produce the visual abstract

Use **RCM Evidence Posters v1**, the approved PISCES reference and the shared
renderer. Read `tools/journal_club/visual_abstracts/STYLE.md` and `README.md`;
extend `content.json`, `editorial.json`, `layout.json` and the entry's `va_alt`
file. Retain the established visual-abstract placement in the appraisal.

Keep the dominant finding, explicit limitation and approved verdict band.
Use the existing support for split verdicts and hidden verdicts where
appropriate. Follow PISCES citation/independence formatting, true minus signs,
curly prose punctuation and nonbreaking spaces between values and units.
Include a figure description and expansions of abbreviations/trial names.

## 3. Produce the FLOW v2 physiology-first flowchart

Use `tools/journal_club/render_physiology_figures.py` and the approved
`tools/journal_club/physiology/flow.json` as the format reference. Add a
page-sourced configuration in that directory with `layout_version: 2`.

- One intervention/exposure node branches into one or two pathway nodes,
  converges on one measurement/surrogate node, then splits into one to three
  outcome nodes. Use the shared desktop and phone geometry.
- Each node has a title of at most **four words** and a subtitle of at most
  **five words**. Detailed explanations and limitations belong in the ledger
  and `.fig-desc` caption.
- Teal represents clinical findings shown in randomized evidence; amber
  represents measured surrogates, observations or explicitly worded
  associations. Gray dashed nodes/links represent proposed mechanisms or
  unresolved benefits. The legend must fit the study design. Arrows do not
  establish mediation. Retain neutral findings and uncertainty explicitly.
- Every node and limitation is supported by the appraisal's own text, with
  exact source passages in its node-to-sentence ledger. Do not invent a
  mechanism or clinical benefit to fill a box.
- Place exactly one physiology figure **inside `#physiology`, immediately
  after its first paragraph**. Preserve other illustrations already there.

Both visual types need desktop and phone companions, SVG masters and the
shared PNG/JPEG/WebP exports, detailed accessible descriptions, abbreviation
definitions, lightboxes and working downloads. Apply the canonical Care Loop
identity instructions in the root `AGENTS.md` and `brand/README.md` while
preserving the approved composition.

## 4. Render and wire

On Dr. Rivero's Mac, use **`/usr/bin/python3` with Pillow 11.3** for vector
metrics and raster compression. Pillow 12 causes existing abstracts to appear
stale. Confirm the interpreter/version before rendering; retain existing
abstract assets byte-for-byte unless their content is intentionally revised.

For a new entry, replace `SLUG` below with its actual slug and use a task-local
scratch directory:

```sh
/usr/bin/python3 tools/journal_club/render_editorial_abstracts.py
PYTHON=/usr/bin/python3 node tools/journal_club/render_editorial_rasters.cjs --slug SLUG --scratch /absolute/task/scratch
/usr/bin/python3 tools/journal_club/wire_visual_abstracts.py
/usr/bin/python3 tools/journal_club/render_physiology_figures.py --slugs SLUG --wire
```

The phone rasterizer has a Chromium fallback for embedded italic tspans;
verify that scientific names retain Sans italic. The renderer uses installed
Playwright or `RCM_PLAYWRIGHT_MODULE` for that fallback.

Run the existing finalize, landing, study-tools and chrome patchers after
wiring. Add the new landing tile as input to `build_landing.py`, then regenerate
the landing/search files. Preserve all existing entries when merging. Keep
unrelated Academy/Paratus rewrites out of the change.

## 5. Check both visuals before publication

```sh
/usr/bin/python3 tools/journal_club/render_editorial_abstracts.py --check
node tools/journal_club/render_editorial_rasters.cjs --check
/usr/bin/python3 tools/journal_club/render_physiology_figures.py --slugs SLUG --check
/usr/bin/python3 tools/journal_club/check_physiology_coverage.py
/usr/bin/python3 tools/journal_club/build_landing.py --check
/usr/bin/python3 tools/journal_club/apply_study_tools.py --check
git diff --check
```

Review the actual desktop and phone artwork. In bounded Chromium runs at
**390 and 1280 px**, verify both figures' placement, responsive sources, loaded
images, captions/abbreviations, lightbox open/Escape close, downloads/fallbacks,
and no overflow or JavaScript errors. Close browsers and servers in `finally`.
Confirm the landing tile and correct appraisal count. Save previews and check
results; a batch also needs a contact sheet.

## 6. Publish and report accurately

Follow the user's current branch/publication authorization. Merge normally,
preserve both sides' new entries and rebuild generated files. Never rebase or
force-push as part of this workflow. A successful preview deployment is reported
as a **branch preview**. Report an article as **live** only after the authorized
production deployment succeeds and the public page and its visuals are checked.

The completion report records the commit, source ledger, desktop/phone checks,
unchanged existing assets, publication destination and verified deployment.
