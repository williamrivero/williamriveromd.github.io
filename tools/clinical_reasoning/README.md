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

Cases have four decisions; the access case has six decisions, feedback on all alternatives, new information,
a synthesis, guideline support distinct from clinical judgment, reconsideration
triggers, source references, and links to the wider library. Answers are never
sent or persisted; native details retain no-JavaScript reading. Printing opens
all stages and explanations and restores the previous open state afterward.

Checks: JavaScript syntax; builder freshness; local link/fragment resolution;
radio/check/reset/reveal behaviors; zero horizontal overflow at 375/768/1440px;
all four appearance themes and enlarged text; no-JavaScript reading; print
visibility; desktop and phone BROADEN navigation. Changes to shared navigation
must also retain `assets/finder-site-nav.js` behavior and refresh its fingerprint.

The December 6 expansion adds center HD infection, transplant rejection, PD
peritonitis, advanced-CKD transition, inpatient malnutrition and pneumonia/HF.
`resources.py` owns decision-specific site links and purpose notes; `sources.py`
owns the additional primary references. Preserve original publication stamps.
Use the correct population, route and limitations for each linked tool or
appraisal; a monograph is not an intraperitoneal antibiotic prescription.

The HD infection case includes a multidisciplinary access conference, clinical
and delivery comparisons, verified funding, a time-limited bridge and fallback.
`access_decision.py` enriches that case without implying a universal best access.
