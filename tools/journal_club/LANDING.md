# Journal Club landing composition

Run `python3 tools/journal_club/build_landing.py` after adding or editing appraisal tiles.
The existing library tiles remain the source of truth. `landing_composition.py` derives
the topic counts and newest study preview in each topic; it preserves the library,
checklist, search and explainer. The selected topic count is a subset of the total.

Edit `assets/journal-landing.css` and `.js`, then rebuild to refresh their URL hashes.
The shared hero renderer maps `.jl-hero` to `.jl-visual`; this information panel uses
a decorative halo, never image disintegration. Its URL is also content-versioned.

Checks: `build_landing.py --check`, `apply_study_tools.py --check`,
`node tools/test_hero_effects.cjs`, and `node tools/journal_club/test_composition.cjs`
with a static server on port 8893 (or `JC_TEST_ORIGIN`). The browser check uses the
same Playwright installation as the Finder test. It covers every topic and matching
filter, source totals, keyboard controls, effects, four widths, reduced motion and
no-JavaScript reading. The search marker stays in place when study tools refresh.

The hero's right panel is the physiology-first walkthrough (`physiology_walk.py`, Dec 7 2026; it replaced the
pig-kidney clue stack the same day). For each appraisal in `PAPERS` it rebuilds that appraisal's FLOW v2 "Physiology
first" flowchart one row at a time (starting point, physiology = the proposed mechanisms, what was measured, outcome),
then shows our verdict and the flowchart's limitation line, then moves to the next paper. Every word comes from
`physiology/<slug>.json` and the tile's verdict badge; each paper must have four rows with the proposed mechanisms in
row 2 (the build stops otherwise). Its CSS is the JL-PHYS section of `journal-landing.css`. Still modes (reduced
motion, Dim, E-paper, data saver, "Pause hero effects") show each flowchart complete and Previous/Next move between
papers; print and no-JavaScript show the first (print: current) paper complete with every step's text.
