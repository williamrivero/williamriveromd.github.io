# Codex handoff: deepen Patients & Care Partners modules 01–32 and make the figures

Prepared December 5, 2026 for Codex on Dr. Rivero's Mac. Repo: the local clone of `williamrivero/williamriveromd.github.io`
(`/Volumes/Lexar/GitHub/williamriveromd.github.io-clean-20261128`). Pull `main` first: modules 41–50 (K04–K08, H05–H09)
were added today and this work builds on them. Use economical models. Dr. Rivero approved this plan on December 5, 2026.

## Two jobs

1. **Content:** bring modules 01–32 (C01–C12, K01–K03, H01–H04, P01–P03, T01–T03, S01–S02, A01–A03, F01–F02) up to the
   depth and visual texture of D01–D08 and H01. Rules below.
2. **Images:** generate (with a WebP companion for each PNG) every image in
   `docs/tech-courses/patients-care-partners-expansion-image-prompts.md` (modules 41–50: hero, two figures, tile, OG card
   each), plus the two new teaching figures per module you plan in job 1 (write their prompts into a new
   `docs/tech-courses/patients-care-partners-deepen-image-prompts.md` in the same format, using the house style in
   `tools/patients_care_partners/image_plan.py`: `STYLE`, `FIG_NEG`, `FIG_QC`). Place images in `images/` under the exact
   FILE NAME stems; the generator picks them up automatically (missing ones are skipped).

## Where the content lives
`tools/patients_care_partners/content/curriculum.json` is canonical (plus `refs.py`, `distractors.py`, `worksheets.json`,
`images.py` for figure plans `F(code, key, section, caption, alt)` and `HERO_ALT`). Lesson body blocks are rendered by
`blocks()` in `generate_patients_care_partners.py`.

## Audience and voice
Filipino adults living with chronic kidney disease and their care partners (family, kasambahay). Plain American English
(hemodialysis, anemia, color, center, behavior; never British spelling), roughly grade 7–8 reading level, warm, concrete,
second person ("you"). Match the depth and style of the existing richer modules D01–D08 and H01 in `curriculum.json` —
read at least D03, D05, D06 and H01 before writing. Philippine context where real: PhilHealth, DOH-licensed units,
barangay health centers, Mercury/Generika/Watsons pharmacies, jeepney/tricycle commutes, fiestas, typhoons, local foods,
kasambahay, OFW family members. Every person in stories is fictional (Filipino names, e.g. "Aling Nena, 58").

## Hard rules (the build or the reviewer will reject violations)
1. **No individual clinical targets.** Never give a personal fluid limit, food limit, blood pressure target, hemoglobin or
   lab target, medicine dose or machine setting. Say "your team sets your target". The validator rejects any text matching:
   `\b\d+(\.\d+)?\s*(ml|mL|liters?)\s*(a|per)\s*day\b`, `\bmg/dL\b`, `\bmmol/L\b`, `\bmEq/L\b`, `\b\d{2,3}\s*/\s*\d{2,3}\s*mmHg\b`.
   Also avoid g/dL values. General, non-personal facts are fine (e.g. "sit quietly for 5 minutes before measuring").
2. Never tell a patient to start, stop or change a prescription medicine on their own. Frame as "ask your team which
   of your medicines to pause when…". Emergency signs always route to calling the unit / going to the ER now.
3. Clinically accurate and current (KDIGO 2024 CKD, KDOQI 2019/2020 access and nutrition, KDIGO anemia, ISPD, CDC
   dialysis infection control). Philippine regulation outranks international guidance where they differ (e.g. DOH rules
   on dedicated machines/areas for hepatitis B/C patients). If unsure of a fact, leave it out.
4. **Sources:** every module cites 2–5 sources in `sourceIds`. Reuse existing curriculum sources (S01–S71; list them with
   `python3 -c "import json;[print(s['id'],s['title']) for s in json.load(open('tools/patients_care_partners/content/curriculum.json'))['sources']]"`)
   wherever they fit. New sources ONLY in your assigned ID range, each **verified on PubMed** with the `mcp__PubMed__*`
   tools (load them with ToolSearch, e.g. `select:mcp__PubMed__search_articles,mcp__PubMed__get_article_metadata`) or an
   official guideline/government URL you fetched. Never invent authors, volumes, pages or DOIs. For each new source give
   (a) a curriculum source object like
   `{"id":"S72","title":"Author A et al. Title. Journal Year;Vol:pages","url":"https://doi.org/...","scope":"one-line what it shows","verification":"PubMed abstract read","checkedAt":"2026-12-05"}`
   and (b) an APA 7 HTML string in the exact style of `refs.py` (all authors up to 20, `&amp;`, sentence-case title,
   `<em>Journal</em>, <em>Vol</em>(Issue), pages&ndash;pages. <a href="https://doi.org/...">https://doi.org/...</a>`).
   Keys in refs are lowercase (`"s72"`).
5. "whatResearchShows" must state certainty honestly (`strong` | `moderate` | `limited` | `policy`), calibrate verbs
   ("associated with" for observational), and only claim what its cited sources show.
6. Acronyms: expand on first use in each module's prose (e.g. "acute kidney injury (AKI)").


## Job 1 rules
Dr. Rivero (the site's nephrologist) finds modules 01–32 too thin and not visual enough to keep patients interested.
The originals have three one-paragraph lessons. Bring each assigned module up to the depth and texture of D01–D08 and
H01 in `tools/patients_care_partners/content/curriculum.json` (read D03, D05, D06 and H01 first, and read every module you
are assigned in full).

## What to change per module
- **lessons**: keep every existing lesson's `id` and the gist of its title; keep everything the original says (it was
  clinically signed off) but expand it into rich blocks (block types are listed under `blocks()` in the generator): `{"h"}` subheadings,
  `{"ul"}`/`{"ol"}` lists with **bold leads**, `{"tip"}`, `{"warn"}` (label "Safety" or "Get help now"), and `{"cards"}`.
  Each lesson ≈150–280 words. Add a 4th lesson (id `<CODE>-L4`) where the topic needs it (most modules will). Practical,
  realistic detail: what to say on the phone, what to bring, what it looks like at home, Filipino settings.
- **Visual rhythm**: every lesson gets at least one non-paragraph block, and every module gets at least one `cards` block.
- **Both groups**: wherever the advice differs, add a `cards` block with up to three cards, titled exactly
  "If you are not on dialysis", "If you are on hemodialysis" and (only when relevant) "If you are on peritoneal dialysis"
  (or "After a transplant"). Core modules C01–C12 and the care-partner/family modules should do this where it is natural.
- **everydayPicture**: may be enriched (keep it to one paragraph, ≤130 words).
- **realSituation**: keep it; you may lengthen body and debrief with more concrete detail (same people, same outcome).
- **askYourTeam**: keep the existing questions and add up to two more (max 5).
- **DO NOT change**: `id`, `slug`, `title`, `pathway`, `quiz` (questions, options, answers, ids), `anchorQuestionId`,
  `worksheet`, `media`, `prerequisites`, `practicalEvidence`, `reviewStatus`. You may raise `minutes` to 20.
- **sourceIds / whatResearchShows**: keep existing sources; you may add sources (existing S01–S89 or new ones from S90
  up) if you add claims that need them, and update whatResearchShows text only to cover new claims honestly.
- If a lesson in a module is a list whose last item points to another module ("Module D05 covers…"), keep that pointer.

## New figures (visual content)
For each module, plan **2 new teaching figures** (they replace the interim painted rpcp-* figure, as image_plan.py describes), each tied to a section:
`{"code","key" (short kebab, must not reuse an existing key for that module),"section" ("picture" or "lesson-N"),
"caption" (short title),"alt" (plain-language description that doubles as the image brief: layout, people, labeled
items, all label text quoted; 2–4 sentences; no numeric targets)}`. Prefer concrete, emotionally warm scenes with labels
(step strips, before/after, "do this / not this", a labeled home scene) — patients respond to real-looking people and
places. Also give a one-sentence `heroAlt` per module only if the module's real situation changed.


Edit `curriculum.json` (and `images.py`, `refs.py`, `curriculum.json` `sources`) directly. New sources start at S90; every
new source PubMed-verified with an APA 7 string in `refs.py`. Run `python3 generate_patients_care_partners.py --check`
until it prints `content OK: 55 pages`.

## Build and publish (lessons from December 5)
1. `python3 generate_patients_care_partners.py --patch` (about 5 minutes). It republishes the whole Academy.
2. Keep only the Patients & Care Partners changes: revert every other `academy/` and `paratus/` page it rewrote
   (`git status --short | grep -E "^ M (academy|paratus)/" | grep -v -E "patients-care-partners|schola-offline"` → `git checkout --`).
   `academy/index.html` gets reordered head blocks from the rewire; revert it unless a count changed (then edit only the count).
3. The rebuild drops the theme bootstrap and the footer Terms link from the track pages. Restore them:
   `python3 patch_theme_modes.py`, `python3 tools/brand/identity.py`, `python3 tools/academy/apply_curriculum.py`,
   then `sed -i 's#<p class="rcm-attrib">© 2026 <a href="https://renalcarematters.com">renalcarematters.com</a></p>#<p class="rcm-attrib">© 2026 <a href="https://renalcarematters.com">renalcarematters.com</a> · <a href="/terms">Terms of use</a></p>#' academy/patients-care-partners*.html`.
4. `python3 tools/academy/build_schola.py`; delete any new hashed asset no page references.
5. Add a What's new entry in `data/site-updates.json` and run `python3 tools/updates/build_updates.py`.
6. Check pages at 390 px and 1280 px in Light and Dark (Chromium; close the browser in a finally block and make sure no
   test browser or server is left running), then commit to `main` and tell Dr. Rivero what went live and where.
