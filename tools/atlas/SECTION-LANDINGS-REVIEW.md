# Atlas section landing review — December 7, 2026

Work remains uncommitted on `feat/atlas-section-landings`; nothing was pushed or deployed.

## Catalog-backed reels and tiles

Tiles count items within each existing category. Category actions open its first example; they do not claim to filter the entire category. All existing category controls remain below the composition.

### illustrations: 219 items in 9 categories

- Anatomy: **22** — example `#a1` (Gross Kidney Anatomy — Coronal Cross-Section).
- Physiology: **20** — example `#a18` (Urine Formation — Filtration, Reabsorption & Secretion).
- Pathology: **61** — example `#c1` (Simple vs Complex Kidney Cyst — Bosniak Classification).
- Kidney & the Body: **26** — example `#a37` (Cardiorenal Protection — Integrated Cardiovascular Defense).
- Algorithms & Maps: **15** — example `#al1` (CKD Progression Map — KDIGO 2024 Heatmap).
- Interventions: **27** — example `#p1` (Percutaneous Kidney Biopsy — US-Guided).
- Landmark Trials: **26** — example `#lm1` (Landmark CKD Progression Trials — MDRD, AASK & SPRINT).
- Resuscitation & Emergencies: **14** — example `#rx1` (Adult BLS — High-Quality CPR & AED).
- Embryology: **8** — example `#e1` (Pronephros — Week 3–4).

### 3d: 20 items in 5 categories

- Kidney anatomy: **3** — example `#kidney-section` (Kidney: coronal cut section).
- Microanatomy: **4** — example `#nephron` (The nephron, segment by segment).
- Dialysis access and devices: **7** — example `#av-fistula` (Arteriovenous fistula (radiocephalic)).
- Kidney and the body: **2** — example `#heart-kidney` (Heart and kidney (cardiorenal)).
- Disease and transplant: **4** — example `#kidney-transplant` (Kidney transplant in the pelvis).

### pathology: 48 items in 4 categories

- Glomerular disease: **29** — example `#path-normal` (Normal glomerulus).
- Tubules and interstitium: **8** — example `#path-atn` (Acute tubular injury).
- Vessels: **6** — example `#path-hyalinosis` (Arteriolar hyalinosis).
- Transplant: **5** — example `#path-amr` (Antibody-mediated rejection).

### radiology: 36 items in 3 categories

- Ultrasound: **17** — example `#us-normal-adult` (Normal adult kidney).
- CT: **7** — example `#ct-adpkd` (Polycystic kidney disease on CT).
- Plain film and urography: **12** — example `#xr-kub-staghorn` (Staghorn calculus on a plain film).

### videos: 42 items in 11 categories

- 1 · How the kidney works: **1** — example `#renal-ap` (Anatomy and physiology of the renal system).
- 2 · Acute kidney injury: **3** — example `#aki-prerenal` (Prerenal acute kidney injury).
- 3 · Chronic kidney disease and its drivers: **5** — example `#ckd` (Chronic kidney disease).
- 4 · Nephrotic syndromes: **4** — example `#mcd` (Minimal change disease).
- 5 · Nephritic syndromes: **5** — example `#igan` (IgA nephropathy).
- 6 · Electrolytes and acid-base: **6** — example `#hyperk` (Hyperkalemia).
- 7 · Urinary tract infection: **3** — example `#uti` (Urinary tract infection).
- 8 · Stones and obstruction: **3** — example `#stones` (Kidney stones).
- 9 · Dialysis access and treatment: **4** — example `#ij-cath` (Non-tunneled catheter: ultrasound-guided jugular access).
- 10 · Complications of dialysis: **6** — example `#sepsis` (Catheter infection and sepsis).
- 11 · Medicines at home: **2** — example `#epo-injection` (How to inject your EPO at home).

Sources: illustration counts are parsed from the existing page’s `TABS` and checked against its category grid; model counts come from `assets/atlas-3d.src.js` through `build_atlas_home.models3d()`; biopsy and radiology counts come from `rx-data`, generated from `pathology_cases.py` and `radiology_cases.py`; video counts come from `va-data`, generated from `video_cases.py` and its source catalog. Videos have 42 visible lesson cards, not 48 clips; the existing ~343-minute chip is retained from the video generator.

## Role scenarios

Each page has three role cards. Patients and care partners open the first category’s example and read its explanation; students, nurses and technicians open the second category’s example and compare it with the teaching points; physicians open the third category’s example for discussion in context. The exact three destinations are the first three examples listed above. Existing native viewer buttons select cases/models, switch biopsy/radiology back to Explore when needed, and bring the viewer into view. Illustration fragments use the existing illustration router.

## Preservation and shared files

Changed source: `tools/atlas/section_composition.py`, `landing_composition.py`, `atlas_subhero.py`, the five `build_*.py` entrypoints, `test_landing.cjs`, `render_model_previews.cjs`, and `LANDING.md`. Shared styling/behavior: `assets/atlas-landing.css`, `atlas-landing.js`, and the Atlas registration comment in `rcm-hero-effects.js`. Generated output: all five section HTML pages, the overview’s shared asset URLs/preview alt text, `guides/atlas-offline.json`, and the Calculo manifest refreshed by `refresh_hero_effects.py`.

Original search/chips, section tabs, category grid, Recently added, viewers, clinical copy, Imago controls, canonical URLs and OG metadata remain. No logo artwork was generated or replaced; canonical site branding is preserved. No sitemap or updates page was edited.

## Required work blocked in this environment

Chromium launch failed before navigation with `bootstrap_check_in org.chromium.Chromium.MachPortRendezvousServer: Permission denied (1100)`. This sandbox does not allow escalation. Therefore desktop/phone visual inspection, rendered gradient confirmation, browser behavior checks, and the ten requested screenshots could not be completed.

3D previews are the explicit deviation: existing related Atlas illustrations are used with a visible disclosure. Genuine model screenshots must still be captured with `render_model_previews.cjs`, regenerated into the pages, and inspected. No missing preview files are referenced.

No screenshots were produced. Intended filenames are `{illustrations,3d,pathology,radiology,videos}-{desktop,phone}.png` under `/Volumes/Lexar/GitHub/atlas-sections-landing-shots/`.

No HTTP test server was started. Playwright reported both failed Chromium child processes exited with SIGTRAP and completed temporary-directory cleanup. Independent process inventory via `pgrep` was denied (`Cannot get process list`), so the requested external cleanup confirmation is unverified.

Browser failure log: `/tmp/atlas-browser-check.log`. This is a branch implementation awaiting the required visual verification, not production-complete.

## Verification results

Passed on the final generated output:

- `build_atlas.py --check`, `build_pathology.py --check`, `build_radiology.py --check`, `build_videos.py --check`.
- `build_atlas_3d.py --check` (landing freshness and existing bundle presence only).
- `section_composition.py --check` and `landing_composition.py --check`.
- `node tools/atlas/test_landing.cjs --static`: all six catalogs, totals, category membership, local preview existence, single active hero/H1, and preserved illustration search/app wiring.
- `node tools/test_hero_effects.cjs`: simulated hover/reform, pause/resume, hidden tab, reduced motion, Dim/E-paper, halo fallback, and online/offline asset behavior.
- JavaScript syntax checks and `git diff --check`.
- Direct comparison with HEAD: unchanged illustration TABS, biopsy/radiology/video data payloads, 3D viewer bundle reference, canonical links and OG metadata.

`node tools/atlas/test_landing.cjs` passed its static phase but could not start Chromium. None of its browser assertions or screenshots are reported as passed.

## HANDOFF-2 follow-up — December 7, 2026

Added an opaque foreground wrapper for section tabs and the 3D notice across all
five pages, without changing the overview wave or adding a canvas. The hero
search now updates at the 600px breakpoint, uses “Search 219 illustrations” on
phones and without JavaScript, and retains “Search the whole Atlas” as its
accessible label. Other section search placeholders are already short.

Replaced the preliminary PNG renderer with catalog-derived, branded 960×540
WebP captures (300 KB ceiling), content-hashed filenames, PLAYWRIGHT_PATH support,
a three-minute limit and finally cleanup for page/context/browser. The adapter
uses available model WebPs with “Preview of the 3D model”; missing captures keep
the explicit companion-illustration disclosure. All 3D reel images are included
in the optional offline manifest. Browser regression assertions cover the footer
backing and desktop-to-phone placeholder transition.

This follow-up did not launch Chromium or replace existing screenshots. The
handoff reports earlier browser tests passed outside the sandbox; those results
do not verify these changes. Actual model rendering, WebP appearance, desktop/
phone overlap and updated screenshots still require the external browser run.
No commit, push, deployment, sitemap or updates change was made.
