# Journal Club: handoff for Claude Code (repo session)

**Current standing workflow (Dr. Rivero, December 5, 2026):** every future
appraisal includes both the approved visual abstract and FLOW v2 physiology
flowchart. Follow [VISUAL-WORKFLOW.md](VISUAL-WORKFLOW.md). The dated status and
queue below are the original November 30 handoff, retained as history.

Prepared November 30, 2026, from a Claude chat session with Dr. William Gregory Rivero.
**Status (November 30, 2026, Claude Code repo session): section 3 done locally; NOT committed, NOT pushed. Section 5 items await Dr. Rivero's sign-off; do not deploy without his explicit authorization.**

Done in the repo session: pulled; mock bars and noindex removed; hashed menu script (`patch_site_nav.py` now scans `journal-club/`);
Journal Club card at the same level as Guides in BROADEN with sub-pills Latest appraisals / Appraise it yourself / How we appraise /
Verdict labels; theme bootstrap and Appearance button; share bar with pre-sized slot; section-style animated landing hero (color wash,
title treatment, drifting appraisal words) like the other section landing pages; "Appraise it yourself" checklist with a bias card
and an "Appraise it first" box on every entry (Dr. Rivero's purpose: critical appraisal by residents, fellows and clinicians before
use, scientifically and guarding against our own biases); typeset text-only share cards (`tools/journal_club/make_placeholders.py`);
sitemap (journal kind), What's new entry, a Journal Club link on /guides/ ("How these guides are made"), CLAUDE.md section; status
chips flipped to "Done · Nov 30, 2026" for guides already updated in commit 49c601fe29. Image prompt pack: `IMAGE-PROMPTS.md`
(Dr. Rivero asked for advice on whether generated images may be shared publicly before any are made). Avacopan: a November 30, 2026
search found no FDA Commissioner decision after Amgen's July 23, 2026 hearing submission; the page's August 2026 status still holds.

## 1. What this is

Dr. Rivero decided to keep **Guides** as it is and add **Journal Club** as a second card in the **BROADEN**
menu. Journal Club is a section of dated, physician-written appraisals of new kidney research: what each
study found, how far to trust it, and what it changes in Philippine practice. Guides stay the evergreen library;
each Journal Club entry ends with the guides it updates.

## 2. What is already in the working tree (uncommitted)

| Path | What |
|---|---|
| `journal-club/index.html` | Landing page: what it is, four purposes, Guides vs Journal Club table, the 8-step appraisal method, verdict labels, latest appraisals, a patients-and-families note, ground rules |
| `journal-club/lorundrostat-explore-ckd.html` | Appraisal: Explore-CKD (lorundrostat), *Promising, not ready* |
| `journal-club/pre-vs-post-filter-hdf-children.html` | Appraisal: pediatric pre- vs post-filter HDF RCT, *Practice-informing* |
| `journal-club/dipstick-hemoglobinuria-iga-nephropathy.html` | Appraisal: IgAN dipstick hemoglobinuria cohort, *Practice-informing* |
| `journal-club/testosterone-measured-gfr-men.html` | Appraisal: RENIS testosterone and measured GFR, *Practice-informing* |
| `journal-club/cakut-whole-genome-sequencing.html` | Appraisal: CAKUT whole-genome sequencing, *Practice-informing* |
| `journal-club/trident-diabetic-nephropathy-classification.html` | Appraisal: TRIDENT class 5, *Promising, not ready* |
| `journal-club/fluconazole-nephrogenic-diabetes-insipidus.html` | Short appraisal: fluconazole in congenital AVP resistance, *Practice-informing* |
| `journal-club/avacopan-advocate-retraction.html` | *Evidence watch*: ADVOCATE retraction and KDIGO response |
| `assets/site-nav.js` | **Edited**: Journal Club card under BROADEN (`ITEMS.journal`, `GROUPS` broaden, `keyOf` for `/journal-club/`, `hrefs.journal`, `JOURNAL_LINKS` sub-pills, `SUBS.journal`). Hashed copy NOT regenerated |
| `docs/journal-club/HANDOFF.md` | This file |
| `docs/journal-club/source/build.py`, `entries.py` | Generator used for the seven appraisal pages (shared template + content). Kept for reference; the HTML files are the source of truth from here on |

All eight source papers are from *Kidney International*, November 2026 (vol 110), and all are open access
(CC BY or CC BY-NC-ND). The source PDFs are in Dr. Rivero's `Kidney_International_20261129.zip` (do not commit them).

`cf_build.py` deploys only `git ls-files`, so nothing here can go live until it is committed.

## 3. Mock-only things to replace before going live

1. **Mock bars and `noindex`.** Each page has a yellow `.mock-bar` div and `<meta name="robots" content="noindex">`. Remove both.
2. **Nav script tag.** The pages load the unhashed `/assets/site-nav.js` (inside `<header>`, after `</nav>`) so the mock menu works without a build. Run `patch_site_nav.py` so it re-hashes the edited nav source and puts the standard hashed `<script>` tag on these pages too. Check that the script also covers `journal-club/` (it currently walks root, `guides/`, `academy/` and `drugs/`). If not, extend its directory list. Then run `--check`.
3. **Theme bootstrap.** The pages have no `rc-theme-boot` block. Run `patch_theme_modes.py` (or the equivalent patcher) so Auto/Light/Dim/Dark/E-paper and the floating appearance toggle work. Page CSS already supports `html[data-theme~="dark"]`.
4. **Page CSS.** Each page carries two `<style>` blocks: `w-base` (copied from `updates.html`) and the page block (`jc-css` or `jca-css` plus `jca-extra`). Follow CLAUDE.md's rule that bespoke CSS lives in a second block. If you move the shared article CSS into a fingerprinted `assets/journal-club.<hash>.css`, update all eight pages.
5. **Images.** The landing hero is a dashed placeholder circle. Each page points to an `og:image` under `/images/og/journal-club-*.jpg` that does not exist yet. Write a Constitution v1.0 image prompt pack (house illustrated style, **no flat SVG**, OG cards with text): 1 landing hero, 1 landing OG, and 8 appraisal OG cards. Dr. Rivero generates the images himself. The lorundrostat page also has a text pathway strip marked "Illustrated figure to come".
6. **Sitemap and discovery.** Add the nine URLs to the sitemap. Add a "What's new" entry on `/updates`. Consider a "Journal Club" link or tile on `/guides/`, and from each guide named under "What we changed on the site".
7. **CLAUDE.md.** Add a Journal Club section covering URL scheme `/journal-club/<slug>`, the page anatomy (below), verdict labels, the "Planned/Checked/Done" status chips, and the legal ground rules in section 6.

## 4. Page anatomy (keep consistent for new entries)

Hero (breadcrumb, design tag, verdict badge, H1, dek, "Appraised by Dr. William Gregory Rivero · date", citation
with DOI and license) → in-page pill TOC → **Bottom line** (3 points) → **In plain words** (patients and families) →
**The question** (PICO table) → **Physiology first** → **What they did / found** (tables; tables with a `<thead>`
get `class="t stack"` and `data-label` cells so they stack into cards on phones) → **How far to trust it**
(strengths/limitations, certainty by outcome) → **What it means in the Philippines** (numbered decision points) →
**Questions for discussion** → **What we changed on the site** (status chips) → Source and disclaimer.
Short format (fluconazole) and **Evidence watch** format (avacopan, with a timeline) are the two variants.

Verdict labels: Practice-changing (green), Practice-informing (blue), Promising, not ready (amber),
Hypothesis-generating (violet), Evidence watch (red; a change in the evidence, not a study verdict).

## 5. Needs Dr. Rivero's sign-off before publishing

- Every verdict label and every certainty rating (Claude's judgment, loosely GRADE-based).
- Philippine-context statements written without local verification: genetic testing is usually sent abroad and
  paid out of pocket; measured GFR (iohexol) is rarely available locally; few PH units dialyze children or run online
  HDF; lorundrostat registration status in the Philippines (deliberately not stated; confirm with FDA Philippines).
- **Avacopan status** is written as of August 2026 (KDIGO statement plus FDA and manufacturer notices). Search for any
  FDA hearing decision or KDIGO update after that date and update the timeline first.
- Dr. Rivero raised legal exposure. Advice given (not legal advice; he will have a lawyer review): summarize in our own
  words, no reproduced figures or abstracts, open-access papers first, neutral (non-promotional) wording about drugs,
  critique methods and not people, disclose funding, keep the "In plain words" and "do not change your medicines"
  lines, dated verdicts with a correction policy. A one-page Journal Club editorial policy for his lawyer was offered
  but not yet written. Draft it as `docs/journal-club/EDITORIAL-POLICY.md` if he asks.

## 6. Legal and editorial ground rules (enforce on every new entry)

- Paraphrase; at most one short quote per source; never copy figures, tables' layout or abstracts.
- Prefer open-access papers (CC BY, CC BY-NC-ND). For "all rights reserved" papers, paraphrase only.
- Never upload or link journal PDFs. Link the DOI.
- Name funding and author ties to sponsors. Allege misconduct only when an official body has (FDA, EMA, journal, KDIGO).
- No patient-identifiable cases (Data Privacy Act). No buying links or brand promotion. Free, no ads.
- American English. His name is written "Dr. William Gregory Rivero". Contact admin@renalcarematters.com.

## 7. Planned guide updates generated by these appraisals

Each appraisal lists these as "Planned". Do them after sign-off, then flip the chip to "Done" with a date:

- `primary-aldosteronism`, `difficult-to-control-hypertension`, `new-therapeutic-agents-ckd`: aldosterone synthase inhibitors (lorundrostat, investigational).
- `hemodiafiltration-deep-dive`, `hemodiafiltration-new-standard`: pre- vs post-filter physiology; pediatric trial and BP/sodium signal.
- `igan-guide`, `hematuria-blood-in-urine`: dipstick hemoglobinuria as an activity marker; dipstick vs microscopy.
- `how-to-properly-assess-kidney-function`, `calc-which-kidney-test`: measured GFR settling the testosterone question; "very muscular or on testosterone" as a cystatin C trigger.
- `ckd-children-young-adults`, `kidney-transplant`: who to send for CAKUT genetic testing; related-donor genetic evaluation.
- `diabetes-kidney-disease-not-always-diabetic`, `nephrology-atlas-pathology`: RPS classes and proposed class 5 (original illustration only).
- `dysnatremia`: AVP-resistance terminology; fluconazole negative result.
- `complement-targeted-therapy-kidney-disease`: confirm it records the European Commission revocation (Aug 2026).

Related work already in the repo: `docs/cakut/` and `docs/anca-vasculitis/` hold guide blueprints and Codex handoffs.
Keep Journal Club entries linking to those guides once they are published.

Also update Dr. Rivero's tracker `~/Downloads/renalcarematters-journal-review-opportunities.xlsx` (Status and Notes)
if it is reachable in your session.

## 8. Next entries (queue)

- **Debate:** lupus nephritis triple therapy point–counterpoint (Kidney Int 2026;110:1356–1366; all rights reserved, so paraphrase only).
- **Outside paper:** Chou et al., early SGLT2 inhibitor after AKI requiring dialysis, *JAMA Netw Open* 2026;9:e2631231 (open access). Appraise the original, not KI's journal club summary.
- **Paired papers:** genetic determinants of creatinine and cystatin C (KI 2026;110:1483–1492) with the testosterone entry as "Why your eGFR can mislead".
- **Case of the month:** rewrite the PAN and tumor-induced osteomalacia cases as original teaching cases.

## 9. Repo state at handoff

- `main` was **2 commits behind `origin/main`**. Pull first; `assets/site-nav.js` was edited locally, so resolve any conflict there by keeping both changes.
- Two unrelated untracked files were already present: `docs/atlas/biopsy-new-cases-handoff.md` and `docs/atlas/radiology-tier1-handoff.md`. Leave them alone.
- Dr. Rivero prefers that Claude operate GitHub Desktop for commits and pushes, and only when he authorizes the push.

## 10. Verification already done (in the chat session)

- All nine pages render at 390 px and 1280 px with no script errors and no horizontal scroll.
- The phone menu and the desktop BROADEN dropdown show the Journal Club card, with "You are here" on Journal Club pages.
- Every decimal figure in the six study appraisals was matched against the source paper text.
- Every `/guides/...` link points to an existing guide file.

## 11. Study tools (Nov 30 2026, Dr. Rivero's checklist)

`python3 tools/journal_club/apply_study_tools.py` (idempotent; `--check`, `--no-index`) adds to every appraisal: sections
(`section.section` / `section.jc-aside` for Discuss and Site updates), the "My verdict" recorder in `#appraise-first`
(`assets/journal-club-verdict.js`, localStorage `rcm-jc-verdict:<slug>`), a Glossary & abbreviations accordion
(`tools/journal_club/glossary_data.py`; an entry appears only if the page uses it), the Source citation as a `.ref-section`
list, a Search pill, and the scripts: side rail, tap-to-define glossary and Focus mode (the current Academy copies),
Listen and Highlights & Notes (Journal Club copies built from the Academy sources, `journal-club-listen.<hash>.js` /
`journal-club-notes.<hash>.js`: "this appraisal" wording, full notes mode, Resume, never the Academy "Continue" key), and
`journal-club-search.<hash>.js` over the Pagefind index `journal-club/pagefind/` (search field in the landing hero).
Re-run it after editing an appraisal or the glossary data, and whenever the shared Academy scripts are re-fingerprinted.
Explainer script and shot list: `tools/academy/explainers/journal-club/` (not rendered).
