# Renal Rounds / Clinical Reasoning

`/clinical-reasoning/` is a clinician case-discussion library under BROADEN.
It complements evergreen Guides, role-based Academy courses, and study-based
Journal Club appraisals. All twelve cases are fictional. Do not present
case outcomes as measured benefit or choices as a validated decision rule.

Edit `content.py` and `build.py`; CSS/behavior live in
`assets/clinical-reasoning.css` and `.js`. Build with:

```
python3 tools/clinical_reasoning/build.py
python3 patch_site_nav.py
python3 patch_theme_modes.py
python3 generate_sitemap.py
python3 tools/clinical_reasoning/build.py --check
```

The builder uses shared navigation, theme bootstrap, title treatment,
share-slot sizing, identity URLs and Dim source IDs. It preserves the source
publication date. For later substantive revisions, update the reviewed/source
check date accurately and add source-specific evidence before publishing.
Use the existing article publication stamp rather than re-dating old cases.

Cases have four clinical developments; the access case has six. They include feedback on all alternatives, new information,
a synthesis, guideline support distinct from clinical judgment, reconsideration
triggers, source references, and links to the wider library. Answers are never
sent or persisted; native details retain no-JavaScript reading. Printing opens
all stages and explanations and restores the previous open state afterward.

Checks: JavaScript syntax; builder freshness; local link/fragment resolution;
radio/check/reset/reveal behaviors; zero horizontal overflow at 375/768/1440px;
all four appearance themes and enlarged text; no-JavaScript reading; print
visibility; desktop and phone BROADEN navigation. Changes to shared navigation
reach the Finder pages through `patch_site_nav.py` (they load the shared
site-nav.<hash>.js deferred; the separate finder-site-nav.js fork was retired Dec 11 2026).

The December 6 expansion adds center HD infection, transplant rejection, PD
peritonitis, advanced-CKD transition, inpatient malnutrition and pneumonia/HF.
`resources.py` owns decision-specific site links and purpose notes; `sources.py`
owns the additional primary references. Preserve original publication stamps.
Use the correct population, route and limitations for each linked tool or
appraisal; a monograph is not an intraperitoneal antibiotic prescription.

The HD infection case includes a multidisciplinary access conference, clinical
and delivery comparisons, verified funding, a time-limited bridge and fallback.
`access_decision.py` enriches that case without implying a universal best access.

## Development-led cases and visual assets

Cases now contain 50 clinical developments and 62 questions: the first development
pairs interpretation with a next-step question; later developments each contain
one question. `primers.py` owns the extra interpretation questions and
`case_layout.py` places each new clinical update before its question group.
The preceding question's answer contains rationale only. The final outcome is
separate. Section headings remain direct children for native bookmarks / Focus.

`visual_data.py` records the case values, interpretation limits and decision
branches. `render_visuals.py` produces native SVG case-data graphics, phone
companions and algorithms; `render_png.cjs` rasterizes the exact SVGs with
Playwright. Each exported graphic embeds canonical Care Loop artwork. Figures
are fictional teaching summaries, not patient scans or validated decision rules.
Categorical observations must not be interpolated into a predicted clinical course.

```
python3 tools/clinical_reasoning/render_visuals.py
node tools/clinical_reasoning/render_png.cjs
python3 tools/clinical_reasoning/build_landing_og.py
python3 tools/clinical_reasoning/build.py
python3 tools/clinical_reasoning/validate.py
python3 tools/clinical_reasoning/build.py --check
```

Image rendering needs Pillow and Arial (or explicit equivalent font configuration)
and Playwright. The site builder itself uses the standard library only.
`study_tools.py` reuses the current Journal Club notes and Piper read-aloud engines
with case labels and visible question stems / choices. It reuses the current shared
rail, glossary and Focus scripts. Keep Lessac / Ryan as the only voices and preserve
download cancellation without browser speech. Notes remain on the reader's device.

`landing_composition.py` adapts the RCM landing composition to four primary case
settings (3 HD, 6 ward, 2 transplant/PD, 1 transition). These counts partition the
12 cases, rather than claiming service coverage. The selector synchronizes the
featured snapshot, action and count tile. Role scenarios deep-link to actual cases.
The matching OG card is generated from the same case/category sources.

## Evidence-first revision

See [EVIDENCE.md](EVIDENCE.md) for the replacement of paragraph screenshots with
15 interpretation tasks across 12 cases. Current total: 50 developments and
68 questions. The earlier 62-question description above is historical.
