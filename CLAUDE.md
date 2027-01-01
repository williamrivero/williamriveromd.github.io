# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Language & spelling — American English (non-negotiable)

Write **all** content in **American English**, always. This is a Philippine
audience; the Philippines uses American spelling and usage, and British
spellings are wrong here. This applies to every deliverable and to chat replies:
patient- and clinician-facing guide prose, image-prompt text, commit messages,
documentation, and conversational answers.

Use the American form every time: **hemodialysis** (never "haemodialysis"),
**hemodiafiltration**, **anemia**, **edema**, **pediatric**, **color**,
**center** / **in-center**, **fiber**, **liter**, **behavior**, **dialyze** /
**dialyzed** (the noun "dialysis" is spelled the same in both). Prefer
`-ize`/`-ization` over `-ise`/`-isation`, `-or` over `-our`, and `-er` over
`-re`. Do not default to British spelling under any circumstance. (The only
legitimate exceptions are proper nouns that are spelled that way officially —
e.g. a journal title like *Peritoneal Dialysis International* — and pre-existing
site-wide master-CSS code comments owned by `patch_master_css.py`.)

## What this site is

`renalcarematters.com` is a static patient-education website for Dr. William Gregory M. Rivero, MD (Nephrology, Internal Medicine, Philippines). It consists of ~90 standalone HTML guides on kidney disease topics and a homepage (`index.html`), served by Cloudflare Pages with no server-side component. The repo is named `williamriveromd.github.io` for historical reasons only — that name is unrelated to the live domain.

## Unique /why-free design

`why-free.html` is a unique signed-letter page: its own header colors, burgundy palette, maple-leaf and pen animations, and JavaScript-only thank-you intro. Preserve its layout, typography, custom share reservation, and complete letter text; never reset it to the house template. Shared infrastructure and proof-count updates should still run.

## Development commands

The site is a pure static bundle served by Cloudflare Pages — there is no
Node.js server component and no local dev server; preview by opening any
`.html` file directly in a browser, or point a plain static server (e.g.
`python3 -m http.server`) at the repo root.

```bash
# Python patch scripts — run from the repo root
python3 patch_master_css.py               # apply master CSS to all guides
python3 patch_master_css.py --dry-run     # preview changes without writing
python3 patch_master_css.py --guide anemia-management.html  # single guide

python3 patch_font_link.py                # set Google Fonts <link> → Inter/Manrope/Nunito Sans (drops Lora/DM Sans)
python3 patch_font_link.py --dry-run      # preview changes without writing
python3 patch_font_link.py --guide anemia-management.html   # single guide

python3 patch_kdigo2026.py                # apply KDIGO 2026 terminology fixes
python3 patch_kdigo2026.py --dry-run

python3 add_kap_toggle.py                 # add Kapampangan language button
python3 add_kap_toggle.py --dry-run

python3 fix_setlang_kap.py                # patch setLang() JS to support 'kap'
python3 fix_setlang_kap.py --dry-run

python3 patch_last_reviewed.py            # add/update Last Reviewed badges + JSON-LD on all guides
python3 patch_last_reviewed.py --dry-run
python3 patch_last_reviewed.py --guide anemia-management.html  # single guide

python3 patch_published_time.py           # stamp every guide with article:published_time (date + time, +08:00)
python3 patch_published_time.py --dry-run
python3 patch_published_time.py --guide hmo-ckd-coverage.html  # single guide

python3 patch_reading_time.py             # add/refresh the "Reading time" estimate in every guide hero
python3 patch_reading_time.py --dry-run
python3 patch_reading_time.py --guide understanding-ckd.html   # single guide

python3 patch_references_accordion.py            # accordion References section before the signature block (all guides)
python3 patch_references_accordion.py --report   # audit per-guide reference coverage (no writes)
python3 patch_references_accordion.py --dry-run
python3 patch_references_accordion.py --overrides refs.json  # supply citations for guides with no footer references
python3 patch_references_accordion.py --guide igan-guide.html  # single guide

python3 audit_apa_references.py                 # check APA-7 compliance of every guide's References accordion
python3 audit_apa_references.py --details       # show failing citation samples (which fields are missing)
python3 audit_apa_references.py --guide igan-guide.html  # single guide; exits 1 if anything fails (CI-friendly)

python3 audit_acronym_expansion.py             # every acronym expanded on FIRST use in the body (site policy — rule 13)
python3 audit_acronym_expansion.py --details   # list every first-use violation, per guide
python3 audit_acronym_expansion.py --report    # per-guide ratios, never exit-fails (survey the whole library)
python3 audit_acronym_expansion.py --guide igan-guide.html  # single guide; exits 1 if any acronym is unexpanded at first use

python3 audit_evidence_snapshot.py             # clinician Evidence Scorecard cards: ≤4 rows, short values + unit span, ≤100-char labels (rule 7)
python3 audit_evidence_snapshot.py --guide anemia-management.html  # single guide; exits 1 on any problem

python3 audit_hero_abstract.py                # clinician hero Summary abstract on every dual-mode guide (rule 14)
python3 audit_hero_abstract.py --guide igan-guide.html  # single guide; exits 1 on any problem

python3 patch_hero_meta.py                # hero byline: drop "Author" row, show Published date + References count
python3 patch_hero_meta.py --dry-run
python3 patch_hero_meta.py --guide understanding-ckd.html  # single guide

python3 patch_share_title.py             # strip the author suffix ("· W Rivero, MD") from <title>/og:title/twitter:title/JSON-LD headline
python3 patch_share_title.py --dry-run
python3 patch_share_title.py --guide igan-guide.html  # single guide

python3 patch_footer_attribution.py      # footer credit "© 2026 renalcarematters.com" on every guide/calculator (no author panel since Nov 18 2026)
python3 patch_footer_attribution.py --dry-run

python3 patch_symptom_widget.py           # install the floating Symptom-Checker widget on every content guide
python3 patch_symptom_widget.py --report  # audit which eligible guides lack the widget (no writes)
python3 patch_symptom_widget.py --dry-run
python3 patch_symptom_widget.py --guide hmo-ckd-coverage.html  # single guide

python3 patch_share_slot.py               # pre-sized empty slot where the hero share row goes (no layout shift; guides/ + academy/)
python3 patch_share_slot.py --check       # exit 1 if any page needs it
python3 patch_desktop_prepaint.py         # restore the saved "Desktop view" choice before first paint (pages with the desktop toggle)
python3 patch_desktop_prepaint.py --check
python3 patch_share_buttons.py            # install the share bar (hero icon row + "Share this guide" panel) on every content guide
python3 patch_share_buttons.py --report   # audit which eligible guides lack the share bar (no writes)
python3 patch_share_buttons.py --guide igan-guide.html  # single guide

python3 patch_guide_rail.py               # install the desktop side rail (References / Glossary / Share drawer) on every content guide
python3 patch_guide_rail.py --report      # audit which eligible guides lack the rail (no writes)
python3 patch_guide_rail.py --guide igan-guide.html  # single guide

python3 generate_search_index.py          # rebuild guides/search-index.json (terms from inside each guide for the index search bar)
python3 generate_search_index.py --guide igan-guide.html  # show one guide's extra search terms

python3 patch_audience_chips.py           # rebuild the Patients / Clinicians tile chips on guides/index.html from each guide's tabs
python3 patch_audience_chips.py --report  # list every guide's audience (both / patient / clinician)

python3 generate_latest_guides.py         # regenerate the "Latest guides" strip on guides/index.html
python3 generate_latest_guides.py --dry-run
python3 generate_latest_guides.py --count 6   # up to N updated + N new guides (default 15 each)

python3 generate_latest_calculators.py    # regenerate the "Latest calculators" carousel on guides/calculators.html (above the library)
python3 generate_latest_calculators.py --dry-run
python3 generate_latest_calculators.py --count 6   # show up to N cards (maximum 12; scrolls horizontally)

python3 generate_home_stats.py            # homepage "By the numbers" strip (references, Drug Index, Academy, freshness), counted from the pages
python3 generate_home_stats.py --check    # exit 1 if stale
python3 generate_sitemap.py               # regenerate sitemap.xml from files on disk
python3 generate_sitemap.py --dry-run     # preview added/removed URLs without writing
                                          # also writes sitemaps/{guides,academy,drugs,supplements,other}.xml: per-section copies for Search Console (Dec 8 2026)
python3 patch_modified_floor.py           # raise article:modified_time / JSON-LD dateModified to the publish date where older (search engines; --check)

python3 patch_canonical_clean_urls.py     # canonical / og:url / JSON-LD → extensionless URLs (Cloudflare 308s .html); see Deployment
python3 patch_canonical_clean_urls.py --dry-run

python3 patch_og_images.py                # share images ≤300 KB JPEG (images/og/) so Messenger/WhatsApp show the preview card
python3 patch_og_images.py --dry-run
python3 patch_og_images.py --guide igan-guide.html   # single guide
python3 patch_font_async.py               # Google Fonts load without blocking first paint (FONTS-ASYNC block; patch_font_link.py keeps it)
python3 patch_responsive_images.py        # 800 px phone copies of guide figures (images/resp/) + srcset/sizes; run after adding figures
python3 patch_responsive_images.py --guide igan-guide.html
python3 patch_hero_fetchpriority.py             # make each guide's hero (LCP) image load eager + high priority
python3 patch_hero_fetchpriority.py --dry-run   # preview changes without writing
python3 patch_hero_fetchpriority.py --guide understanding-ckd.html  # single guide
```

Run `patch_hero_fetchpriority.py` after adding any new guide so its first
(LCP) image ships with `fetchpriority="high" loading="eager"`. The script is
idempotent — a guide whose hero is already patched is skipped.

```bash
python3 patch_hero_fullwidth.py              # make every guide's hero image full-width
python3 patch_hero_fullwidth.py --dry-run    # preview changes without writing
python3 patch_hero_fullwidth.py --guide understanding-ckd.html  # single guide
```

Run `patch_hero_fullwidth.py` after adding any new guide to ensure the hero
(LCP) image figure has no `max-width` constraint and no centering `auto` margin,
and that the `<img>` itself has `width:100%;height:auto;display:block`. Safe to
re-run (idempotent). Run after `patch_hero_fetchpriority.py`.

```bash
python3 patch_hero_maxwidth.py               # cap every guide's hero image at max-width 600px, centered
python3 patch_hero_maxwidth.py --dry-run     # preview changes without writing
python3 patch_hero_maxwidth.py --guide diabetes-kidneys.html  # single guide
```

Run `patch_hero_maxwidth.py` after adding any new guide (and after
`patch_hero_fullwidth.py`) to cap the hero (LCP) `<img>` at `max-width:600px`
and center it (`margin:<top> auto <bot> auto`), so square (1:1) and portrait
(2:3) heroes don't render magnified at the full ~860px column width. The two
scripts coexist: `patch_hero_fullwidth.py` keeps the enclosing `<figure>`
full-width while this script caps and centers the `<img>` inside it (it only
touches the img's `max-width`/`margin`, which fullwidth never strips). The
script canonicalizes the hero's inline `style` — preserving `border-radius`,
`box-shadow`, and any author-set vertical margins, repairing missing-semicolon
merge bugs (e.g. `height:automax-width`) — and is idempotent. Banners using
`object-fit:cover` (deliberate fixed-height crops) are skipped.

```bash
python3 patch_mode_cls.py                 # remove physician-mode restore-on-load (CLS fix)
python3 patch_mode_cls.py --dry-run       # preview changes without writing
python3 patch_mode_cls.py --guide el-nino-heat-dialysis.html  # single guide
```

`patch_mode_cls.py` strips the bottom-of-page IIFE that restored physician
mode from `localStorage` *after first paint* — that post-render patient→
physician swap was the Cloudflare-RUM CLS of 0.364 on
`body.physician-mode>div.mode-physician`. `setMode()` still writes the choice
to `localStorage`, so in-page tab toggling is unaffected. Never reintroduce a
*post-paint* restore-on-load; run this script after adding any new dual-mode
guide, then run `patch_mode_restore.py` (below) to add the safe restorer.

```bash
python3 patch_mode_restore.py                 # add pre-paint physician-mode restore (no CLS)
python3 patch_mode_restore.py --dry-run       # preview changes without writing
python3 patch_mode_restore.py --guide igan-guide.html  # single guide
```

`patch_mode_restore.py` makes the clinician-tab choice survive page refresh
*without* reintroducing the CLS bug: it injects a tiny synchronous script
immediately after the opening `<body>` tag that applies `physician-mode`
**before first paint** (zero layout shift), reading the guide's own mode
localStorage key. Tab-button active states sync on DOMContentLoaded (a
color-only change). The invariant pair: mode restores are allowed **only**
pre-paint (this script); post-paint restores are forbidden
(`patch_mode_cls.py` removes them). Run both, in that order, after adding
any new dual-mode guide. Idempotent.

```bash
python3 patch_signature_position.py              # move dr-card + related-guides to right before footer
python3 patch_signature_position.py --dry-run    # preview changes without writing
python3 patch_signature_position.py --guide obesity-ckd.html  # single guide
```

Run `patch_signature_position.py` after adding any new guide or calculator section to ensure
the canonical page-tail order is: `</main>` → `<!-- DR CARD -->` → `<div class="dr-card-wrap">`
→ `<div class="related-guides">` → `<footer class="guide-footer">`. Nothing should intervene
between the signature block and the related-guides block, or between the related-guides block
and the footer. The script is idempotent. **When building a new guide, always place the
dr-card-wrap and related-guides immediately before `<footer class="guide-footer">`, outside
`<main>`, as the very last HTML before the footer.**

### Site-wide generator order and idempotency (Dec 5 2026)

The documented order is the `sitemap` workflow (`.github/workflows/sitemap.yml`), step by step:
`generate_sitemap` → `patch_modified_floor` → `generate_latest_guides` → `generate_search_index` → `patch_site_nav` →
`patch_guide_rail` + `tools/academy/apply_readiness_rail` → `patch_symptom_widget` → `patch_lang_float` →
`patch_share_slot` + `patch_desktop_prepaint` → `patch_vignette_trim` → `patch_hero_wash` → `generate_home_stats` →
`tools/calculators/build_calc_search_index` + `build_calc_index` → `build_calc_app` → `patch_theme_modes` →
`patch_atlas_links` → `tools/academy/apply_curriculum` → `tools/academy/apply_search` → `tools/academy/build_schola` →
`tools/academy/build_paratus` → `tools/atlas/build_atlas` → `tools/journal_club/apply_study_tools` → `tools/brand/identity`.
On a clean tree **every step must be a no-op**: a full second run changes nothing, and no step rewrites another
step's output (the Dec 5 2026 audit found ~2,100 file rewrites per run that cancelled out, plus Mac-vs-CI flips).
Rules for any generator or patcher you write or edit:
- **Keep an already-current block where it is.** If the page already carries your exact tag/style/block once,
  return the page unchanged; strip and re-insert only when it is missing, duplicated or stale. Re-appending
  "before `</body>`" or "before `</head>`" on every run makes two such tools move each other's blocks forever
  (apply_search / apply_curriculum / apply_readiness_rail / patch_lang_float / patch_vignette_trim / the Journal Club
  tools all follow this now).
- **Anchor next to, not between, other generators' blocks.** On the Academy landing the order is tagline →
  share-row slot (`patch_share_slot.py`) → search field (`apply_search.py`, `ACADEMY-SEARCH-HERO`, written after the
  slot). Before Dec 5 2026 the two scripts swapped these blocks on every run (the search field was never lost, only
  moved), and with the field first `share-buttons.js` (which fills the slot only when it is the tagline's next
  element) inserted a second row above the field (layout shift) and left the slot as an empty gap.
- **Write what the later steps would leave.** App manifests go through `tools.brand.identity.manifest_text()`,
  icon links in generated HTML through `version_identity_links()`, derived pages through
  `build_theme_dim.refresh_dimg()`; `apply_curriculum.py` writes `custom-curriculum.html` with apply_search's tag.
- **Nothing may depend on the machine.** CI checks out full history without blobs (`fetch-depth: 0`,
  `filter: blob:none`) because `build_atlas.py` (plate dates) and `tools/asset_retention.py` read `git log`; Pillow is
  installed before the first step; Pagefind is pinned (`pagefind[extended]==1.6.0`, the version in
  `academy/pagefind/pagefind-entry.json`). Pagefind's `wasm.*.pagefind` runtime differs in bytes between the Mac and
  Linux builds of the same version, so `tools/pagefind_wasm.py` keeps the committed files while the version is
  unchanged (bump the pin and the files update once). Use a current Python (`/opt/homebrew/bin/python3.13` on the
  Mac; `/usr/bin/python3` is 3.9 and cannot run `patch_atlas_links.py`).
- **Verify:** run the steps in order twice; the second run must leave `git status` unchanged. These exit 1 only
  on real work: `patch_theme_modes.py --check`, `build_theme_dim.py --check`,
  `tools/journal_club/apply_study_tools.py --check`, `patch_share_slot.py --check`, `patch_lang_float.py --check`,
  `patch_vignette_trim.py --check`, `patch_desktop_prepaint.py --check`, `tools/academy/apply_readiness_rail.py --check`,
  `patch_hero_wash.py --check`, `generate_home_stats.py --check`.

### Guide-wide content policies (every guide, from here on)

Invariants every guide must satisfy. The `/setup-guide` command runs the scripts in order.

1. **Date- and time-stamped publish date (= the merge/publish-to-main date).** Every guide carries
   an immutable `<meta property="article:published_time" content="YYYY-MM-DDTHH:MM:SS+08:00">`
   recording *when it went live* (Manila time). `patch_published_time.py` derives it from the
   guide's first git-commit datetime (for direct-to-main commits this is the merge moment) or
   "now" when stamped at merge time, and never overwrites an existing stamp. It also aligns the
   JSON-LD `datePublished`.

2. **Auto-appears in the Latest guides strip.** The strip is data-driven (newest
   `article:published_time` first), so a freshly stamped guide shows up automatically — **always
   re-run `generate_latest_guides.py` after adding any guide, even if not explicitly asked.** A
   `SessionStart` hook (`.claude/settings.json`) also runs `patch_published_time.py` +
   `generate_latest_guides.py` each session as a safety net, so a new guide is never left out.

3. **Reading-time estimate in the hero.** `patch_reading_time.py` adds a "Reading time" row to the
   `.hero-meta` block, computed from the guide's English word count (translations carried as
   `lang-hidden` data-lang siblings are excluded so the count is not inflated 4×) at 200 wpm. The
   badge uses inline styles so `patch_master_css.py` will not clobber it. **Dual-mode guides get one estimate per tab** (Nov 30 2026): the patcher counts the mode-patient and mode-physician sections separately and writes `<span class="rt-pt">` / `<span class="rt-md">`; `assets/site-nav.js` shows the one for the open tab.

4. **No Author byline in the hero.** The page credit is the footer attribution `© 2026 renalcarematters.com`
   (the author panel `.dr-card-wrap` is hidden site-wide by MASTER_CSS since Nov 18 2026; keep its markup, which
   `patch_references_accordion.py` and `patch_signature_position.py` anchor on), so `patch_hero_meta.py` strips any "Author: W Rivero…" row from `.hero-meta`
   and instead shows a **Published** date row and a **References** count row (the number of items
   in the accordion). Inline-styled, idempotent; never add an author line to a new guide's hero.

5. **Accordion References section before the signature block — APA 7 format.** Every guide's
   References block is a collapsible `<details class="ref-acc">` rendered by
   `patch_references_accordion.py` and inserted immediately before `.dr-card-wrap`.
   **The accordion is the only rendered References location.** Do NOT add a
   `<p>References: A · B · C</p>` line to the guide's `<footer class="guide-footer">` —
   the old footer-references placement is deprecated and must be removed on touch
   (references appearing twice — once in the footer, once in the accordion — is a
   duplication bug). For the patcher's data source, supply citations via
   `--overrides refs.json` (`{ "<file>": ["APA citation 1", …] }`); the patcher
   preserves an existing accordion's `<ol>` on subsequent runs, so once built the
   accordion is self-sourced. Each `<li>` in the rendered accordion **must be
   in APA 7 format**: `Author, A. A., Author, B. B., & Author, C. C. (Year). Sentence-case
   title. <em>Journal Name</em>, <em>Volume</em>(Issue), pages. <a href="https://doi.org/…">https://doi.org/…</a>`.
   - Up to 20 authors → list all (comma + `&` before the last). 21+ → first 19, `... `, final author.
   - Titles in **sentence case** (only first word + first word after a colon/em-dash capitalised);
     preserve acronyms (CKD, AKI, ChatGPT, SaMD, etc.).
   - Journal name in full title-case (not the PubMed abbreviation), italicised via `<em>`.
     Volume italicised via `<em>`; issue in parens (not italicised).
   - DOI rendered as a real `<a href="https://doi.org/...">…</a>` link. The patcher's tag
     whitelist preserves `<em>`, `<strong>`, `<b>`, `<i>`, and `<a>` in each citation —
     other inline tags are stripped. **Do not paste short-form citations** like
     "Smith 2023 (Nature)" — those are pre-APA legacy and must be migrated when touched.
   The canonical reference exemplar is `guides/ai-in-nephrology-practice.html` (26 sources,
   PubMed-verified via the `mcp__PubMed__*` MCP). For a guide that cites sources only inline,
   supply them with `--overrides refs.json` (`{ "<file>": ["APA citation 1", …] }`).
   **Never fabricate medical citations** — list only sources the guide actually relies on, and
   verify author/year/journal/volume/pages/DOI against PubMed before publishing.
   - `patch_references_accordion.py --report` audits coverage (count only).
   - **`audit_apa_references.py`** checks each citation's APA-7 compliance (italics for
     journal+volume, DOI/URL link, year, author block, page range) and reports the per-guide
     compliance ratio. **Run this before declaring a new guide done — a 0/N or partial
     compliance score means legacy short-form citations ("Smith 2023 NEJM", "KDIGO 2026",
     "EO 192 s.2015") slipped in and must be rewritten to full APA via PubMed lookups.** Pure interactive tools (calculators, symptom-checker, label
     scanner, recipe analyzer, interpreters, blank logs, the atlas/physiology reference
     pages) have no citable sources and are the documented exceptions — they're excluded
     by both the patcher and the audit.

6. **Justified body text.** Every guide's narrative body — every `<p>` inside a
   `<section class="section">` — is **fully justified** with automatic hyphenation
   (`text-align: justify; hyphens: auto`). This is enforced by `MASTER_CSS` in
   `patch_master_css.py` (`.section p` rule), so no per-guide override is needed. **Do not
   author `<p>` with inline `style="text-align:left"` or wrap body paragraphs outside
   `<section class="section">`** — that escapes the policy. Hero copy, alert-body `<p>`,
   figure captions, FAQs (`.qa-a`), and table cells are intentionally left ragged-right
   because justifying short or constrained-width content opens distracting rivers of
   whitespace; only the long-form section paragraphs are justified.

7. **Evidence Scorecard card — stacked stat rows (Nov 2026 redesign; renamed from "Evidence
   Snapshot" Nov 10 2026).** Clinician-mode guides surface an "Evidence Scorecard" card (`<aside class="hero-cards mode-physician"> →
   .ov-card → .ov-list → .ov-stat (.v + .l)`, then an optional `.ov-src` line, then the
   `.ov-foot` "View evidence" link). `MASTER_CSS` stacks each row: the number on top,
   left-aligned, with its description underneath at full card width and a hairline between
   rows. On desktop the card takes the **right** column (`2fr minmax(300px, 1fr)`; moved from the left Nov 10 2026) and is centered
   vertically against the title block; at ≤820px it drops below the title and its rows form
   a two-up grid. Content rules, enforced by **`audit_evidence_snapshot.py`** (run it before
   declaring a clinician guide done):
   - **At most 4 rows.** Extra numbers belong in the clinician overview section of the body.
   - **`.v` is a number plus its unit, ≤ 8 characters** (unit excluded). Put the unit in
     `<span class="u">`: `<span class="v">≥115<span class="u">g/L</span></span>`. A short
     trial or score name (`CLIMB`, `ABI`, `euDKA`) is allowed. Never `<br>` in a value.
   - **Guideline names are not stats.** "KDIGO 2024", "KDOQI · ISRNM" and the like go in
     `<div class="ov-src">KDIGO 2024 · short note</div>` between the list and `.ov-foot`.
   - **`.l` ≤ 100 characters** (two to three lines). The card is display chrome, like the
     hero title, so acronyms in it may stay bare; `audit_acronym_expansion.py` skips the card
     and requires the expansion at the first use in the body instead.

8. **Text contrast in both light and dark mode (WCAG AA).** Every visible text
   element in a guide must pass **≥ 4.5:1** contrast against its background for
   normal text (`< 18.66 px` or `< 24 px` non-bold) and **≥ 3:1** for large text
   (`≥ 18.66 px` bold or `≥ 24 px`) **in both light and dark mode**, with the
   contrast walked through the actual ancestor-background chain (translucent
   parents flattened). Always test the new guide with `html[data-theme="dark"]`
   active before declaring it done. Common failure patterns to avoid:
   - **`color:var(--navy)` on text inside a card that uses a dark `--bg` in dark
     mode** — navy-on-navy is invisible. Use `var(--text)` or `var(--text-mid)`
     for body text and remap any per-guide navy heading via
     `html[data-theme="dark"] .my-card h4 { color: var(--text-mid) }`.
   - **Light-bg cards (`.illus-wrap-light`, hard-coded `#fff` cards) that keep
     their light background in dark mode** — the inherited dark-mode text colour
     turns invisible. Either pin the bg to dark in dark mode, or pin the text to
     a dark value (e.g. `#2a3548`) inside the light-bg card.
   - **White-on-`var(--teal)` chips** (`.fig-letter`, `.nt-section-tag`,
     `.unit-btn.active`) — `--teal` brightens in dark mode and the ratio drops
     below 4.5:1. Use a deep teal (`#0e4a50`) for the dark variant.
   - **`color:var(--text-faint)`** on small text — bumped to `#9ba6b8` in dark
     mode to clear 4.5:1 on the standard `#1a2535` dark card; never lower it.
   - **Hardcoded literal colours** (`#1f3864`, `#7a859a`, etc.) bypass the
     dark-mode token swap entirely. Always use the design tokens (`--text`,
     `--text-mid`, `--text-muted`, `--text-faint`, `--teal`, `--navy`, `--bg`,
     `--white`, `--border`) so the colour adapts automatically.

   Site-wide patterns are caught by `MASTER_CSS` dark-mode remaps (see the
   "Dark-mode contrast remaps" block in `patch_master_css.py`); guide-specific
   ones must live in the **second `<style>` block** of the guide so
   `patch_master_css.py` does not strip them.

10. **Category-tinted tile icons.** Every `.guide-tile` in `guides/index.html`
    renders its leading icon as a **uniform rounded square** (`30 × 30 px`,
    `border-radius: 8px`) tinted to the **parent section's category colour**.
    The tint is wired via a single `--cat-color` custom property set on each
    `.guide-section[data-section="…"]` in master CSS; `.tile-icon` resolves
    it with `background: color-mix(in srgb, var(--cat-color) 14%, transparent)`
    and `color: var(--cat-color)`. **Do not author per-tile `.tile-icon.calc`
    / `.read` / `.tool` / `.ph` / `.dl` overrides** — those classes are
    inert and the icon now derives its hue from category only. **Pick an
    icon (`data-icon="…"`) that actually depicts the guide's subject** —
    heart for cardio-renal, kidney for renal anatomy, drop for fluid/
    dialysis, flask for labs, etc. Available icon keys are defined in the
    `ICONS` map near the bottom of `guides/index.html`; add a new key
    there if no existing glyph fits.

11. **Image lightbox with plain-language descriptions.** Every content guide
    must (a) load `assets/image-lightbox.js` via a single deferred script tag
    just before `</body>`, and (b) give every inline `<figure>` a structured
    `<figcaption>` the lightbox can read. The v2.0 shape:

    ```html
    <figcaption>
      <p class="fig-desc">Plain-language description of the image.</p>
      <dl class="fig-abbrevs">
        <dt>SERCA</dt><dd>Sarco/endoplasmic reticulum Ca²⁺-ATPase</dd>
        <dt>UF</dt><dd>Ultrafiltration</dd>
      </dl>
    </figcaption>
    ```

    Behavior: single tap opens the lightbox with the `.fig-desc` line and
    any abbreviations panel; double-tap opens the full image in a new tab.
    A copyright-only figcaption is not enough — the lightbox caption panel
    will be blank. **When authoring a new figure, the plain-language
    description is required; the abbreviation list is required whenever
    the image contains any acronym.** `patch_image_lightbox.py` installs
    the script tag idempotently — it inserts it if missing and swaps any
    legacy `image-open.js` reference.

12. **Glossary & abbreviations accordion (`<!-- GLOSSARY-START --> … END -->`).**
    Every narrative content guide carries a collapsible `<details class="glossary-acc">`
    section placed immediately after `</main>` and before `<!-- REFERENCES-ACC-START -->`.
    It has two `<dl>` blocks: **Abbreviations** (every acronym or initialism used
    anywhere in the guide, defined once) and **Terms** (any specialised word a
    lay reader would not know — mechanisms, anatomical zones, physiology
    concepts). The section header is `Glossary & abbreviations` with EN/TL/CEB/KAP
    translations wired via `data-lang` spans exactly like every other translatable
    string. It gates only on narrative content — the same exclusion set as
    `audit_apa_references.py` and `patch_symptom_widget.py` (calculators,
    printable logs, the atlas/physiology reference pages) skip it. Rationale:
    the glossary is the on-page dictionary the lightbox's per-figure
    `<dl class="fig-abbrevs">` blocks point back to, and it is what patients
    and clinicians alike open first when a term is unfamiliar. **A new guide
    is not done until this section is present with every acronym in it.**

13. **Expand every acronym on first use in the content.** The first time an
    abbreviation or acronym appears in a guide's visible body text, it must be
    accompanied by what it stands for, in parentheses — **either order is
    accepted**: `Continuous Quality Improvement (CQI)` or
    `CQI (Continuous Quality Improvement)`. Every subsequent use may be the bare
    acronym. This is a **site-wide policy**, not per-guide, and it holds for
    patient- and clinician-facing guides alike (the on-page glossary of rule 12
    is the dictionary; this rule is the first-use courtesy in the running prose).
    - **Scope = English body prose.** Expand in the `data-lang="en"` content. Hero
      **titles**, the hero eyebrow **tag**, clinician **badge chips**, the **Evidence
      Snapshot** card, per-figure `fig-abbrevs` lists, and the section **nav-strip pills**
      are display chrome and stay as bare acronyms (expanding a headline reads poorly); the expansion lands at the
      first occurrence in the running text (a lead paragraph, an intro callout, or
      the dashboard/table row where the acronym first appears). For a multilingual
      guide, mirror the expansion into the TL/CEB/KAP sibling spans when you touch
      that string.
    - **Formula/symbol notation is exempt** — dialysis-dose notation (`Kt/V`,
      `spKt/V`, `eKt/V`) and element/ion symbols (`Na`, `K`, `Ca`, `PO₄`) are not
      initialisms and are defined in the glossary instead. A short curated exempt
      list (near-universal tokens like `IV`, `PO`, `BP`) lives in the audit script.
    - **`audit_acronym_expansion.py`** enforces it (structural check: is a
      parenthetical carrying the acronym present at/around its first content use).
      Same exclusion set as `audit_apa_references.py` (calculators, printable logs,
      the atlas/physiology pages are skipped). Usage:
      `python3 audit_acronym_expansion.py` (site summary, exits 1 on any violation),
      `--details` (list every violation), `--guide <file>` (one guide),
      `--report` (per-guide ratios, never exit-fails). The acronym set is each
      guide's own Glossary "Abbreviations" list UNION a curated global list at the
      top of the script — **add new acronyms there as they enter the library.**
    - **Run it before declaring a touched guide done** (like the APA audit). The
      existing library is being brought into compliance on-touch; a guide you edit
      should come out at `N/N` for the acronyms it uses.

14. **Clinician hero Summary abstract (dual-mode guides, Nov 2026).** Every guide with a
    Clinicians tab carries a short **Summary** panel in its clinician hero, directly under the
    subtitle (`.hero-sub`, or `.md-hero-sub` / the subtitle `<p>` in a separate clinician hero)
    and above `.hero-meta`. It fills the space beside the Evidence Scorecard card and gives a
    clinician the bottom line before they scroll. Markup:

    ```html
    <div class="hero-abstract mode-physician" role="note" aria-label="Summary">
      <div class="ha-label">Summary</div>
      <p><strong>Diagnosis.</strong> One or two sentences.</p>
      <p><strong>Practice.</strong> One or two sentences.</p>
    </div>
    ```

    - **2–3 paragraphs, each with a bold one-word or two-word lead** (Diagnosis / Monitoring /
      Treatment / Evidence / Practice / Bottom line …), **≤ 130 words in total**, English only
      (clinician mode is English-locked; no `data-lang` siblings).
    - **Content comes only from the guide itself** — restate its clinical answer, key numbers
      and guideline position; never introduce a claim, number or citation that is not in the
      body. Calibrate verbs to the evidence (observational = "associated with").
    - **Expand acronyms on first use inside the abstract.** It is the first prose a clinician
      reads, so `audit_acronym_expansion.py` treats it as body text (unlike the Evidence
      Snapshot card, which is chrome).
    - Keep `mode-physician` on the div when it sits in a shared hero, so patients never see it;
      inside a clinician-only wrapper it is harmless.
    - Styling is in `MASTER_CSS` (`.hero-abstract`, light, dark, print, plus a dark-glass
      variant for navy `.md-hero` heroes). **Do not add per-guide CSS for it.**
    - **Full clinical abstract for the side rail (Nov 16 2026, every new dual-mode guide; existing
      guides on touch).** Directly after the hero Summary's closing `</div>`, add a
      `<template class="clinical-abstract">` holding a longer structured abstract (about 350–600
      words): `<h4>` headings such as **Background**, the topic's mechanism/risk, **What to do**
      (or Diagnosis / Treatment), **Evidence**, **Practice**, and **Bottom line** (last one as
      `<p class="ca-bottom">`), with `<p>` and `<ul><li>` bodies. A `<template>` never renders on
      the page; the side rail's **Abstract** tab shows it (Clinicians mode only) and falls back to
      the short hero Summary when a guide has none. Same content rules as the hero Summary: only
      claims, numbers and guideline positions that are in the guide body, English only, acronyms
      expanded on first use inside it. Canonical example: `guides/vitamin-b1-niacin-kidney-care.html`.
    - **`audit_hero_abstract.py`** enforces presence, label, 2–3 bold-led paragraphs,
      ≤ 130 words and hero placement: `python3 audit_hero_abstract.py` (exits 1 on any problem)
      or `--guide <file>`. Run it before declaring a dual-mode guide done.

15. **No author name in share titles (Nov 11 2026).** When a guide is shared on Facebook,
    Viber, Messenger or X, the link preview shows the page title. Titles must **not** end with
    an author suffix (`· W Rivero, MD`, `– W Rivero, MD`, `| Dr. W Rivero, MD`, `— Dr. Rivero`,
    etc.) in `<title>`, `og:title`, `twitter:title`, or the JSON-LD `headline`; the page is
    credited by the footer attribution. Hub pages (`guides/index.html`,
    `guides/calculators.html`, `404.html`) end with `· Renal Care Matters` instead. Leave the
    JSON-LD `author` object and the dr-card untouched. **`patch_share_title.py`** enforces it
    (idempotent; `/setup-guide` runs it, and the SessionStart hook runs it site-wide as a
    safety net). The About page and the homepage keep the doctor's name by design.

9. **Category-tinted Latest-guides cards.** Each section in `guides/index.html`
   (`<div class="guide-section" data-section="…">`) has its own colour — visible
   as the small `.section-color-bar` ("|") before the section title:
   - `nephrology` → `#1a6b72` (teal)
   - `internal` → `#c55a11` (orange)
   - `nutrition` → `#2e6b3e` (green)
   - `lifestyle` → `#7c3aed` (violet)
   - `advanced` → `#6b46c1` (purple)
   - `dialysis` → `#1f3864` (navy)
   - `critical` → `#b91c1c` (red — Acute Kidney Injury & Critical Care Nephrology)
   - `infections` → `#0e7490` (cyan-teal — Infections & the Kidney)
   - `medicines` → `#9d174d` (rose — Medicines, Supplements & Kidney Safety)
   - `philippines` → `#c2410c` (amber-orange)
   - `download` → `#92710a` (gold)

   `generate_latest_guides.py` reads each guide's category from its tile in
   `guides/index.html` (via `data-section` on the parent `.guide-section`) and
   emits `style="--card-color:<hex>"` on every `.latest-card`. The `.latest-card`
   CSS uses that variable for both the gradient background and the hover shadow,
   so each card carries its category's identity across the strip. **Always
   re-run `generate_latest_guides.py` after** (a) adding a new guide tile,
   (b) moving a guide to a different section, or (c) editing the `SECTION_COLORS`
   palette. New categories added to the index need a matching entry in the
   `SECTION_COLORS` dict at the top of the generator. The same colour scheme is
   the single source of truth for any future category-tinted UI (filter pills,
   guide-tile accents, related-guide chips).

   **Guides index layout (Nov 2026).** Every section starts **collapsed**
   (script `#guides-index-collapse-js` at the end of `guides/index.html`;
   styles in `<style id="guides-index-collapse">`). Search or a filter opens
   every matching section; clearing both returns to the collapsed overview;
   "Expand all / Collapse all" sit above the sections. Section counts, sidebar
   "Jump to section" counts and sub-group counts are computed from the tiles at
   load — **do not hand-edit those numbers.** Category order (Nov 8 2026 recategorization,
   each guide filed by its main subject): Nephrology & Kidney Disease → Dialysis → Acute
   Kidney Injury & Critical Care Nephrology → Internal Medicine & Metabolic Health →
   Infections & the Kidney → Medicines, Supplements & Kidney Safety → Nutrition & Diet →
   Lifestyle & Rehabilitation → Advanced & Emerging Topics → Perspectives → Philippine
   Access, Coverage & Local Habits → Downloads. Three sections have sub-groups
   (`<div class="sub-group" id="<prefix>-<key>" data-sub="<key>">`):
   **Nephrology** (`neph-`): `basics`, `ckd`, `glomerular`, `complications`, `transplant`,
   `life`. **Dialysis** (`dial-`): `start` (preparing & living), `hd` (prescription,
   adequacy, technique), `pd`, `access`, `complications`, `unit` (unit operations & safety).
   **AKI & Critical Care** (`crit-`): `aki`, `icu` (CRRT, blood purification, POCUS).
   All dialysis guides live under Dialysis, not Nephrology or Advanced. Sub-groups are
   themselves collapsible (class `sub-collapsed`, collapsed by default; search, filters,
   jump links and
   "Expand all" open them). **A new tile in a sub-grouped section goes inside the matching
   sub-group**, not directly under `.section-body`; add any new sidebar jump link by hand.
   **Library intro blocks (Nov 21 2026).** Above the sections: "New this month" (`#lib-new`, filled in the browser from
`latest_guides.json`, guides first published in the last 30 days; hides when none), "Clinical tools", "Printable handouts"
(10 hand-picked downloads with first-page thumbnails in `images/downloads/<name>.webp`, made with `pdftoppm -r 60`, 240 px
wide; "See all N downloads" opens `#sec-downloads`) and "How these guides are made". Their CSS is in
`<style id="lib-tools-css">`. Its dark rules are `html[data-theme="dark"]` (converted from `body.dark-mode` Dec 1 2026; its own toggle script was removed, theme.js drives the `#dark-toggle` button).
The "Start Here" pathways include an "I'm a clinician" tile (`PATHWAYS.clinician`). The "Most-used tools & guides" spotlight and "Featured calculators" blocks were removed (Nov 21 2026); "How these guides are made" sits right after the intro paragraph, 4 panels per row. **Nov 28 2026 (Dr. Rivero):** "Clinical tools", "Printable handouts" and the author note moved BELOW the guide list (`.library-intro.library-outro`, after the main layout); the top keeps the intro, "How these guides are made" and "New this month". The Broaden menu links land on their results: `?for=<role>` scrolls to the filtered list (`#gi-toolbar`), `#latest-new` / `#latest-updated` open the Latest category and that sub-group and scroll to it, and on this page those menu links apply in place without a reload (collapse script, `jump()` / `openHash()`). **Sidebar (Nov 28 2026, Dr. Rivero):** Filter by type (All guides, All calculators, Nephrology atlas, **All handouts** = `data-filter="download"`, shows only the Downloads category and scrolls to it), Filter by role, and **Filter by category** (`.filter-btn.cat-btn[data-cat="sec-…"]`, one per category incl. Latest & Updated; shows only that category, opened, with its live count; tap again or pick any type/role filter or search to clear; script `#gi-cat-js`). "Filter by clinical topic" and "Jump to section" were removed, and the matching topic pills from the mobile filter bar (which gained "Handouts"). A new category needs a `cat-btn` in the sidebar.
**Search.** The search bar matches each tile's title, teaser and `data-text`, plus the
   terms in `guides/search-index.json` (fetched once on first use of the search box). That
   file is built by `generate_search_index.py` from inside each guide: headings, nav pills,
   glossary terms, figure descriptions, table headers, bold terms, meta keywords, and the
   body words that are distinctive to that guide (used 3+ times, in fewer than 15% of
   guides). **Run it after adding or substantially editing a guide**; the sitemap GitHub
   Action also rebuilds it on every push to `main`. Never hand-edit the JSON.
   **Audience chips.** The green **Patients** and blue **Clinicians** chips on every tile
   say which audience tabs the guide has: both chips for a guide with Patients & Families
   and Clinicians tabs, one chip for a single-audience guide. They are rendered from the
   `AUD` map in the "Audience pills" script, which `patch_audience_chips.py` generates from
   the guide files (it also sets the `clinician` data-tag on tiles; the sidebar Clinicians
   filter itself was removed Nov 9 2026). **Run it after adding a tile or changing a guide's tabs**; never hand-add a
   `tag-clinician` chip to a tile.
   The **"Latest & Updated Guides"** category pinned at the top of the list
   is built in the browser from the strip that `generate_latest_guides.py`
   writes between the `LATEST-GUIDES` markers (the strip itself is hidden on
   this page). It copies the matching category tiles into "New guides" and
   "Recently updated" sub-groups, is not a `.guide-section` (so it never
   affects counts), and hides while a search or filter is active. On first
   load (and after a search or filter is cleared) it opens with "New guides"
   expanded; a URL #anchor to another section skips this. Keep running
   the generator as before; nothing in this block is hand-edited.

The **Latest guides** strip lives on `guides/index.html` between `<!-- LATEST-GUIDES-START -->`
and `<!-- LATEST-GUIDES-END -->` (above the mobile filter bar / "Continue reading" rail). Each
card shows the guide title, its publish date, and the guide's OG share image *peeking* on the
right edge (an absolutely-positioned, mask-faded thumbnail — the same treatment as the
`.spotlight-thumb` cards). The strip scrolls horizontally (fixed-width cards + scroll-snap) and
is regenerated by `generate_latest_guides.py` (newest publish time first) — do not hand-edit the
block; `latest_guides.json` is written alongside as the ordered data.

The **Latest calculators** carousel lives on `guides/calculators.html` (between
`<!-- LATEST-CALCS-START -->` and `<!-- LATEST-CALCS-END -->`; since Dec 2 2026 it sits directly below the hero/search and above quick views), the same
peeking-thumb horizontal-scroll treatment for the newest `calc-*` pages. It is regenerated by
`generate_latest_calculators.py` (writes `latest_calculators.json`); the block carries its own
scoped `lc-`-prefixed `<style>` so it survives `patch_master_css.py`.

**Calculator category colours.** Each calculator grid `<section>` on `guides/calculators.html` still carries
`style="--sec-color:#hex"` (read by `generate_latest_calculators.py` to tint the Latest-calculators cards). Since the
Dec 1 2026 redesign the library cards themselves are neutral with ONE small dot per group (see "Calculator redesign").
Keep new calculators inside the correct category section (and its `data-grp` group).

**Floating Symptom-Checker widget.** Every content guide loads the fingerprinted
`assets/symptom-widget.<hash>.js` (built from the source `assets/symptom-checker-widget.js`) via a single
deferred `<script>` before the final `</body>`. **One design everywhere (Dec 1 2026, Dr. Rivero: "the circular one with
the beacon is the updated one and should be the one used"):** a 44 px navy circle with a stethoscope and a gold beacon dot
(two slow rings; still for reduced motion and E-paper), no text pill on any page or screen size; the label is the
aria-label plus a hover tooltip (EN/TL/CEB/KAP, follows the language switch); Dark/Dim use a lifted navy with a light
outline. The script styles and places itself (`html body button.sc-fab` + `!important`, outranking the old master-CSS
`.sc-fab{right:88px}` lines still in older guides): it sits in the right-hand column directly above `.float-controls`
(theme + language buttons; `.rcm-lf-solo` on pages without a stack), then search / back-to-top when present, 12 px apart,
at the column's right edge, the same order as site-nav.js `stack()`, so it is right with or without site-nav.js. Click opens
`/guides/symptom-checker.html?embed=1` (resolved from the script's own URL) in a modal. Edit
`assets/symptom-checker-widget.js`, then run `patch_symptom_widget.py`: it writes `assets/symptom-widget.<hash>.js`, prunes
old copies and repoints every eligible guide (older `symptom-checker-widget.js` tags, older hashes and the legacy `../js/`
path included); the sitemap workflow runs it too. `_headers` caches `/assets/symptom-widget.*` immutable; the hashed name
deliberately does not start with `symptom-checker-widget.` so the unhashed source stays on the short cache. It skips
non-narrative pages: the guides index, `symptom-checker.html` itself (the widget self-disables there anyway), calculators
(`calc-*`, the calculators index, `ckd-dri-calculator.html`; `add_calc_nav_pill.py` also strips it from calculators), the
pure interpreter/atlas tools (`WIDGET_SKIP` adds the Atlas radiology / biopsy / video pages, widget-only, so the share bar
and rail keep their own eligibility), printable log/blank sheets, and the Academy (`strip_symptom_widget.py`). `--report`
lists has / stale / none. `guides/ketoanalogue-supplementation.html` has its own in-page "Ketoanalogue Safety Symptom
Checker" section (`.symptom-widget-wrapper`): topic content, not a launcher; leave it.
**Flyout pilot (Dec 1 2026, Dr. Rivero):** on the guides in `PILOT` (top of `assets/symptom-checker-widget.js`:
hemodialysis-complications, understanding-ckd, hypophosphatemia-phosphate-wasting; `?scflyout=1` anywhere for testing;
`PILOT = null` = every guide) the button opens a flyout instead of the modal: a 400 px right panel (bottom sheet ≤ 640 px,
drag handle, swipe or tap to close), no iframe, focus trapped, Esc / × / scrim close, focus back on the button. Top to bottom:
"Your Context" chips (never pre-selected), "Remember my context on this device" (off by default; when on, ONLY the context ids
go to localStorage `rcm-sc-context`), symptom groups as collapsible chip rows plus a search box (context-only symptoms appear
only with their context, as on the page), modifier questions inline under a ticked symptom, the limits text; a result bar
fixed at the bottom (live region; tap for What to do now, What triggered this, What to bring, one related guide), then
"This is decision support, not a diagnosis.", the full-page link and Clear all. All wording is the page's own except the
controls in `W` (search, remember, loading, show/hide). It reads ONE data file, `data/symptom-checker.json`, built from
`guides/symptom-checker.html` by `tools/symptom_checker/build_data.py` (contexts, groups, symptoms, modifiers, bands, advice,
what to bring, limits, related guides in four languages; the rules are a declarative copy of the page's `RULES` and combo
escalations, reasons word for word; `RELATED_WHEN` picks the related guide). `patch_symptom_widget.py` writes the minified
`assets/symptom-widget.<hash>.json`, fills its name into the source's `'__SC_DATA__'` placeholder before hashing the script,
and warns when the page changed after the data was built (`source_sha1`). **After editing the checker page:**
`python3 tools/symptom_checker/build_data.py && python3 tests/symptom_checker_parity.py && python3 patch_symptom_widget.py`.
The parity test (Playwright) compares the flyout engine (`SC-ENGINE` block) with the page's own code: 37,504 rule checks
(every symptom x modifier combination x 256 context sets) and 8,944 scenarios through the page's real controls; it must pass
100%. `tests/symptom_flyout_ui.py` checks open/close, bands, four languages, Light/Dim/Dark/E-paper, 1280/390, AA contrast,
overflow, the remember toggle and that non-pilot guides keep the modal.

**Share bar (journal-style, like NEJM / KDIGO / ASN).** Every content guide loads
`assets/share-buttons.js` via a single deferred `<script>` before the final `</body>`. At load
it renders a compact icon row under the hero byline (`.hero-meta`; under the first `<h1>` if a
guide has none) and a labeled **"Share this guide"** panel where the content ends (before the
glossary, else the references accordion). Networks: Facebook, X, LinkedIn, Bluesky, WhatsApp,
Viber (opens the app / Viber Desktop; on computers it also copies the link), Email, Copy link, plus the phone's native share sheet. Under the end panel and the side rail's Share drawer it adds a **"Report a correction"** line (Nov 21 2026): an email to admin@renalcarematters.com (address assembled in JS) with the page title and URL prefilled, EN/TL/CEB/KAP labels. It shares
the page's canonical URL, carries EN/TL/CEB/KAP labels, injects its own scoped `.rcm-share`
styles (white-on-brand buttons all ≥ 4.5:1), and hides in print. `patch_share_buttons.py`
installs the tag idempotently using the **same eligibility rules as the Symptom-Checker
widget** (imported from `patch_symptom_widget.py`) **plus every calculator** (`calc-*`, `calculators.html`,
`ckd-dri-calculator.html`; Nov 17 2026), where the end panel reads "Share this calculator". The drug
database pages load it from `generate_drug_pages.py`. Run it (or rely on `/setup-guide`) after
adding any new guide; `--report` audits coverage. Never hand-author share markup in a guide.
**Layout-shift guards (Nov 27 2026, after Cloudflare showed CLS 0.44 on the calculators index).** The deferred share script
used to insert its hero row after first paint and push the hero text down. `patch_share_slot.py` writes an empty
`<div class="rcm-share-slot" aria-hidden="true">` at the row's anchor (after each `.hero-meta`, else after the first `<h1>` /
its `.hero-tagline`), sized by a `<style id="rcm-share-slot-css">` right after the first slot (34 px; 74 px on phones, where
the row wraps); the script fills the slot instead of inserting. The slot must NOT carry the `rcm-share` class (the script
stops if a `.rcm-share` exists). The sitemap workflow and `publish_academy.py` run it, so new and regenerated pages keep it.
`patch_desktop_prepaint.py` puts a `<!-- DESKTOP-PREPAINT -->` restore of `wgmr-desktop` right after the viewport meta.
Same lesson elsewhere: anything in the first screen whose size depends on a deferred script needs its size in the HTML
(the Calculo hero button now ships its core CSS inline, `CTA_CSS` in `build_calc_app.py`; kidney-physiology's origins pin is
CSS `position:sticky`, no JS absolute/fixed switching).

**Help panel (Dec 25 2026, Dr. Rivero: a SeriousMD-style help widget).** `helpButton()` in `assets/nav-aids.js` adds the round "?" button (`.rcm-help-fab`; on phones it sits in the "This page" sheet; not on the Finder map); the first tap loads `assets/help-panel.js` (tabs Home, Help, News, Tasks) and `data/help-panel.json`. The data comes from `tools/help/build_help_panel.py` (reads `help.html`, `data/site-updates.json`, `tools/journey/content.py`; `--check`), which the sitemap workflow runs, so edit those sources, not the JSON. Ticks share `localStorage rcm-journey` with My Kidney Journey. When `help-panel.js` changes, raise its `?v=` in `nav-aids.js`. The right column of floating buttons is ordered in `stackNow()` (`assets/site-nav.js`), from the corner up: Help, Appearance and language, Search, Symptom Check, back to top; it also lifts the guide side rail on short windows.

**Floating language switch (Nov 30 2026, Dr. Rivero: "for uniformity of placement and easy access").** Every guide with the four header language chips (`#glb-en` … `#glb-kap`, 208 guides) loads `assets/lang-float.<hash>.js`: a 44 px circle showing the current language (ENG, TAG, CEB or KAP; Dr. Rivero: "I don't want an upright pill") that opens the four choices above itself on tap and shrinks back once one is picked (also on Esc or a tap elsewhere), inserted as the first item of the bottom-right `.float-controls` stack, directly above the Auto/Light/Dim/Dark/E-paper button (fixed at bottom 80 px when a page has no stack). It keeps no state of its own: a choice clicks the page's header chip, and a MutationObserver mirrors the chips' `active` class, so the saved language and the header stay the single source of truth. Edit `assets/lang-float.js`, then run `patch_lang_float.py` (fingerprints, prunes, tags pages; `--check`, `--guide`); the sitemap workflow and the ANCA/CAKUT pipelines run it; `_headers` caches it immutable. **The header chips are hidden (Nov 30 2026, Dr. Rivero: "We already have a circular widget for language. Remove all lang toggles in the top navbar."):** the same patcher writes `<style id="lang-hdr-hide">` in the head of every page it tags (`.site-header .header-lang, div:has(> #glb-en){display:none}`), pre-paint, so the float is the only visible language switch. The chips stay in the DOM because the float clicks them and mirrors their active class: never delete them from a guide. `div:has(> #glb-en)` also covers the older guides whose chips sit beside the audience toggle in `.guide-toggle-bar`; it hides only the chip wrapper. On phones `site-nav.js` then shows the section pill in the header (it sets `rcm-has-lang` only when the chips are visible).

**Side rail (desktop/tablet ≥ 1024px, Nov 2026).** Every content guide also loads
`assets/guide-rail.js` (tag placed right **after** the share-buttons tag; its Share tab calls
`window.rcmShare.renderGrid`). It adds a slim sticky icon rail on the right edge — **Summary** (the clinician hero Summary
abstract, rule 14, cloned; Clinicians mode only), **Scorecard** (the clinician Evidence
Scorecard card, cloned from the hero; the tab shows only while that card is visible, i.e. in
Clinicians mode), **Graphics** (a gallery of the guide's content figures visible in the current
audience view, with the `.fig-desc` caption; tapping a thumbnail scrolls to the figure and opens it
in the image lightbox; hero, signature and related-guide images are excluded), **References** (with source count), **Glossary**, **Share**, each only if the
guide has it — that slides out a tabbed drawer. Drawer content is **cloned at load** from the guide's own References accordion
(`.ref-section`) and Glossary accordion (`.glossary-section`), so those accordions stay the single
source of truth: keep authoring them exactly as rules 5 and 12 say. While the rail is active, the
end-of-guide References, Glossary and "Share this guide" blocks are hidden on screen; they still
render on phones (< 1024px), in print, and for search engines. In-page links into the references
or glossary (e.g. citation links `#ref-3`) open the drawer on that item; a `#ref-N` link with no
matching anchor opens reference N. Esc / scrim click / ✕ closes. Scoped `.rcm-rail` /
`.rcm-drawer` styles are injected by the script (light + dark, hidden in print).
`patch_guide_rail.py` installs it with the same eligibility rules; run it (or `/setup-guide`) after
adding any new guide. **The rail script is fingerprinted (Nov 18 2026):** pages load `assets/guide-rail.<hash>.js`; edit the unhashed
`assets/guide-rail.js`, then run `patch_guide_rail.py` (writes the hashed copy, prunes old ones, repoints all pages; the
sitemap workflow also runs it). `_headers` caches `/assets/guide-rail.*` immutable. Never link the unhashed file: a 4-hour
Cloudflare cache kept the pre-calculator rail live for hours. **"On this page" tab (Dec 2 2026, Dr. Rivero approved):** on pages with
a `nav.dd-toc` (Drug Index monographs and supplement pages) the rail adds an "On this page" tab (first tab) holding the
page's own section list, rebuilt on open, the current section highlighted like the rail's active tab; a tap closes the
drawer and follows the #link. At >= 1024 px drugdb.css hides the left `.dd-toc` column before first paint (`@media
(scripting: enabled)`), so the monograph gets the full width; phones keep the sticky section pills, with no list drawer.
The generators add the rail tag (`FLOAT_RAIL`, `RAIL_PH`), left out of the content hash so it never re-dates a page;
`patch_guide_rail.py` only repoints drug pages, never installs. The tab stands down under the drug-v2 preview. Accepted
deviations: rows are 3 px apart (References use 9 px between multi-line citations), and section jumps land below the sticky
Drug Index bar (`.dd-sec` scroll-margin = header + bar at >= 1024 px).

```bash
python3 add_calc_nav_pill.py               # add floating bottom-center nav pill to all calculator pages
python3 add_calc_nav_pill.py --dry-run     # preview (shows each page's right-hand guide target)
python3 add_calc_nav_pill.py --guide calc-kfre.html  # single calculator page
```

Run `add_calc_nav_pill.py` after adding any new calculator page. It injects a
floating, fixed bottom-center rounded "pill" (between `<!-- CALC-NAV-PILL-START -->`
/ `END` markers, just before the final `</body>`) split into two chevron links:
the left chevron returns to the calculators index, the right chevron opens that
calculator's primary related guide — auto-detected as the first real content
guide in the page's Related Guides block (calculators/index/symptom-checker are
skipped; falls back to `understanding-ckd.html`, with per-page exceptions in the
script's `OVERRIDES` map). Targets `guides/calc-*.html` plus
`ckd-dri-calculator.html`. Idempotent — the existing block is stripped and
re-inserted each run, so right-hand targets refresh if Related Guides change.
Inserts before the **last** `</body>` so JS print-popup strings
(`win.document.write('…</body></html>')`) are never touched.

```bash
python3 patch_calc_handoff.py              # install the shared cross-calculator input handoff on all calculators
python3 patch_calc_handoff.py --dry-run
python3 patch_calc_handoff.py --guide calc-cockcroft-gault.html  # single calculator
```

Run `patch_calc_handoff.py` after adding any new calculator. Every calculator
loads `assets/calc-handoff.js`, a self-activating script that **carries the
common patient inputs across the whole calculator library** — age, sex, eGFR,
height (cm), weight (kg), serum creatinine (mg/dL) — via the `wgmr-rx-patient`
localStorage key, so entering them once prefills every related calculator. It
keys off the library's id-suffix convention (`<prefix>-age`, `-sex`, `-egfr`,
`-height`/`-ht`, `-weight`, `-scr`/`-creat`), prefills **only empty** fields
(never clobbers a user's entry), and is **unit-guarded** — weight/creatinine are
read and written only in their default units (no active `<prefix>-wbtn-lb` /
`<prefix>-cbtn-si` toggle), so a kg value is never pushed into a lb field. New
calculators inherit the feature automatically as long as their inputs follow the
`<prefix>-<field>` id convention. The script supersedes the old per-page
`RX-HANDOFF` blocks (removed on patch). Inserts before the **last** `</body>`.

```bash
python3 build_calc_app.py                  # Calculo app: head block on every calculator, worker, manifest, offline list
python3 build_calc_app.py --check          # exit 1 if anything is out of date (no writes)
python3 tools/calculators/build_calc_search_index.py   # guides/calc-search-index.json (calculators index search)
python3 tools/calculators/build_calc_index.py          # calculators.html library layout (idempotent; run before build_calc_app.py)
```

**Calculo (Nov 17 2026): the calculators as an installable, offline web app.** `build_calc_app.py` adds a
`<!-- CALC-APP-START/END -->` head block to every `guides/calc-*.html` and `guides/calculators.html` (manifest link,
iOS meta, `assets/calc-app.js`) and swaps their Home Screen icon to `images/app/calculo-180.png`; writes
`guides/calc-app.webmanifest` (name "Calculo", scope `/guides/calc`, so the app holds exactly the calculators),
`guides/calc-sw.js` (network-first pages with a saved-copy fallback) and `guides/calc-offline-manifest.json` (every page
plus every same-origin asset it references, and `guides/calc-search-index.json`: `[path, hash, bytes]`); and inserts the
install button (`<!-- CALC-APP-CTA -->`, before the "Guides" link, which now sits in "About this library" below the list) on the calculators index. **Left drawer (Nov 28 2026, Dr. Rivero: "a cohesive theme" with Schola, Paratus and Dosis):** the install + offline panel `#calc-app` is drawn by `assets/calc-app.js` on every calculator page as a left drawer, opened by an indigo "Calculo" tab on the left edge (a round icon button at bottom 136 px on phones), the index hero button, or any `#calc-app` link; sizes come from the offline manifest; the tab shows "Saving N%" during a download. The old in-page panel (`CALC-APP-PANEL`) is no longer inserted. One complete download (Dr. Rivero's rule: no partial sets), ~530 files, ~45 MB stored; updates fetch only changed
files. In the installed app `calc-app.js` replaces the page pill with a bar (Back · All calculators · Search · Print) and
hides the desktop/mobile toggles. The sitemap workflow runs it on every push, so a new calculator joins Calculo
automatically; run it locally too. Bump `ASSET_V` in the script when `assets/calc-app.js` changes.
`guides/ckd-dri-calculator.html` is outside the app scope (its name does not start with `calc`).

**Calculator design layer (Nov 18 2026).** `build_calc_app.py` also puts a `<!-- CALC-UI-START/END -->` block last in
the `<head>` of every `guides/calc-*.html` and `guides/ckd-dri-calculator.html`, loading fingerprinted copies of
`assets/calc-ui.css` and `assets/calc-ui.js` (`assets/calc-ui.<hash>.css|js`; old copies are pruned, `_headers` caches
them immutable). Edit the unhashed sources, then run `build_calc_app.py`. The layer gives every calculator one compact
"clinical instrument" design (white card with a teal top rule, one Units row, sentence-case labels, 16 px inputs so iOS
does not zoom, tabular-number result readout, a folded "Formula, sources & limitations" note) without editing pages. On a
page with 2+ calculators, each starts collapsed to its numbered title ("Expand all", #hash links and printing open them). A calculator unit is a `.calc-wrap` / `.calc-card`, a `.kapc-tool` / `.mgc-panel`, or any box marked `data-calc-unit` (used on `calc-dialysis-prescription.html`); a marked box that opens with its own h2/h3 is titled by it (a typed "1 —" number is dropped). **Give a new multi-calculator page `.calc-card` units or `data-calc-unit` boxes so it collapses.** Tabbed pages (PROM suite, SLEDAI, frailty, nutrition screening, CQI toolkit) keep their tabs. Calculo applies updates to saved calculators on its own when the offline manifest changes (`calc-app.js`).
Each calculator gets a **Sample data** button that fills the fields from the page's own `e.g.` placeholders (score-type
calculators: a middle answer; up to 3 date fields), marks them amber, and **Clear sample** restores the previous values;
pages that already have their own Example buttons are skipped. Sample values never reach the shared patient store
(`calc-handoff.js` ignores fields marked `data-rcm-sample`). New calculators get all of this automatically; give their
inputs an `e.g. <value>` placeholder so the Sample button has something sensible to fill.
**Calculator side rail (Nov 18 2026).** Calculators load `assets/guide-rail.js` too (`patch_guide_rail.py` now uses the
share-bar eligibility minus `calculators.html`). On calculators the rail shows **Formula & evidence** (the page's
`details#evidence` / `section#evidence` / `details#methods` / `details#formula` block, moved off the page on screens
≥ 1024px, together with each calculator's folded "Formula, sources & limitations" note; the nav-strip "Evidence" link opens it), **References** and **Share**. Since Dec 1 2026 this rail only runs with the `?v2=0` escape hatch: calc-v2 builds its own rail (see "Calculator redesign"). Calculators carry **no author panel**:
`calc-ui.css` hides `.dr-card-wrap` (the markup stays because `patch_references_accordion.py` anchors on it), and every
calculator footer ends with `© 2026 renalcarematters.com`.

**Calculator redesign (Dec 1 2026, Dr. Rivero approved it as the default).** *Calculator pages:* the `V2_FLAG` pre-paint
script in the CALC-UI head block (`build_calc_app.py`) puts `calc-v2` on `<html>` for every visitor; `assets/calc-ui.css|js`
(sections marked "Calculator redesign" / "Tool-first") then give a tool-first page: compact header (kicker, title, first
sentence of the hero text, one meta line, chips for All calculators / guide / About / Share), the calculator moved to the top
with the Instructions folded into "How to use" (open on a page's first visit, `rcm-calc-howto`; folded on phones), the page's
own result box moved into a sticky right column at ≥ 1100 px (`.cv-cols`) or a bottom result bar + sheet below that, "No
assessment yet" before a result, "Inputs changed: recalculate", Copy result and Print summary; the nav-strip sections, About,
Related, References, Glossary, Formula & evidence and Share move (not copied) into one drawer opened from an icon rail
(docked beside the calculator on desktop, flyout with scrim on tablets, a "Learn" sheet plus a ⋯ menu on phones; `#id` deep
links open the tab; print shows everything); Calculo / print / view / top live in the rail or the ⋯ menu; `guide-rail.js`
stands down (`window.__rcmRail`). Recently used (`rcm-calc-recent`, titles and links only). Calculations, thresholds and
clinical text are never changed. Generic: 212 of 269 pages get the result column, 18 multi-calculator pages keep inline
results, 39 with no single result box keep their own result layout. `?panel=1` (`calc-panel`) is the flyout view: inputs,
result, "Open the full calculator and guide"; its links use `location.replace` so the phone's Back closes the flyout.
Hidden escape hatch for debugging only: `?v2=0` or localStorage `rcm-calc-v2` = "0" (never link it). *Index:*
`guides/calculators.html` is transformed IN PLACE once by `tools/calculators/build_calc_index.py` (marker
`<!-- CALC-V2-INDEX -->`; later runs synchronize external tools and Latest placement and refresh the `assets/calc-index.<hash>.css|js` tags and the tool count): compact hero
with the search under the title, chips All / Favorites (`wgmr-calc-favs`) / Recently used, the four-group category sidebar
(a Categories bottom sheet ≤ 760 px, collapsible on tablets), toolbar (count, A–Z, cards/list `rcm-calc-view`, role chips
`wgmr-visit-persona`), cards rendered by `assets/calc-index.js` from the `.calc-results` card markup (still the source of truth
and the no-JS view: edit cards there), ranked search over `guides/calc-search-index.json`
(`tools/calculators/build_calc_search_index.py`, fetched on first focus, in the Calculo offline list). Phones open a tool in a
full-height flyout, tablets (641–1099 px or touch ≤ 1366 px) in a right panel; desktop opens the page and Back restores the
index. The Latest strip sits above quick views; Calculo video, install button and intro text sit below the library. External tools are registered in `tools/calculators/external_calculators.json` (URL, title, description, category section ID, published date, thumbnail; optional modified, tag, keywords), shared by the Latest, index, and search builders. Palette: navy ink, the header in the
site navy `#1f3864` like every other page (it was a darker `#0f1e2e` until Dec 1 2026: the one-top-bar-color rule wins; neither
calc-ui.js nor calc-index.js paints the header any more), the dark page `#0f1520` like every page, the kicker above the title
is the site's outlined title pill,
indigo `#4f46e5` (dark `#a5b4fc`) for navigation and links, teal for Calculate / result card / How to use, neutral
surfaces, one dot per group (kidney `#1a6b72`, labs `#c2410c`, specialties `#be185d`, ages `#92710a`). Edit
`assets/calc-ui.*` and `assets/calc-index.*` (never the hashed copies). **Rebuild order:**
`python3 tools/calculators/build_calc_search_index.py && python3 tools/calculators/build_calc_index.py && python3 build_calc_app.py`
(the sitemap workflow runs all three; every other generator that edits `calculators.html` keeps working on its own markers,
and running the whole set twice gives no diff). `/guides/calculators-preview` 301s to `/guides/calculators`.

**Foldable / large-screen layout removed (Nov 20 2026, Dr. Rivero).** The Nov 18 foldable work for Calculo and Dosis
(viewport-fit=cover, list | detail panes, fold continuity, side-by-side calculator columns, book posture, compact short-landscape
hero) affected ordinary phones and was rolled back. Both apps use the single-column layout everywhere; do not reintroduce it.

```bash
python3 patch_calc_english_only.py         # strip translations from all calculators (English-only)
python3 patch_calc_english_only.py --dry-run
python3 patch_calc_english_only.py --guide calc-kfre.html  # single calculator
```

**Calculators are English-only.** `patch_calc_english_only.py` removes every
`data-lang="tl|ceb|kap"` translation element (depth-aware) and the `setLang`/
`wgmr-lang` language-restore machinery from each calculator (the on-load restore
would otherwise hide the English spans and blank the page for a visitor whose
last-used language wasn't English). Run it after adding any new calculator.
Because the shared patch scripts add multilingual hero-meta labels, the
calc-touching ones are **calculator-aware** and emit English-only labels for
`calc-*` pages so translations never return: `patch_reading_time.py` (Read time),
`patch_hero_meta.py` (Published / References), `patch_references_accordion.py`
(References).

```bash
python3 build_companion_pdfs.py                 # render every downloads/*.html companion to PDF
python3 build_companion_pdfs.py --list          # list buildable companions
python3 build_companion_pdfs.py rcm-gout-uric-acid-guide   # render a single companion
```

All downloadable **patient companion PDFs** (the `downloads/` filter on
`guides/index.html`) share one house style and are built HTML→PDF with WeasyPrint
(`pip install weasyprint`). The single source of truth for their look is
`downloads/_companion-style.css` (top-strip → navy hero + doctor badge → yellow
knowledge band → numbered sections → navy running headers → heat-map/data tables →
branded footer with page numbers). The canonical reference layout is
`downloads/rcm-diabetic-diet-guide.html`.

To add or edit a companion: create/edit `downloads/<name>.html` linking the shared
stylesheet (`<link rel="stylesheet" href="_companion-style.css">`) — use **only**
classes defined in that CSS, never an inline `<style>` block — then run
`build_companion_pdfs.py` to (re)render `downloads/<name>.pdf`. Each `<div class="page">`
must fit exactly one A4 page; physical PDF page count should equal the number of
`.page` divs. Adjust shared colours/spacing in `_companion-style.css` only, so the
whole set stays uniform. Files beginning with `_` are partials and are not rendered.

Standard credential line (top-strip, every companion):
`W.G.M. Rivero MD · FPCP · DPSN ·  · williamriveromd.com · <year>`.

> The old per-PDF reportlab generators (`generate_holiday_companion_pdf.py`,
> `generate_sodium_food_guide_pdf.py`) have been **removed** — they produced a
> different, inconsistent look and would revert those PDFs out of the shared style.
> Do not reintroduce them; build companions via the shared HTML pipeline above. The
> PSN HD endorsement form is an official external document and is intentionally left
> in its original style.

There are no automated tests or linters.

## Architecture

### Static HTML guides (`guides/*.html`)

Each of the 90 guide files is a self-contained HTML document with:
- **Inline `<style>`** — all CSS lives inside the file, not in an external stylesheet
- **Inline `<script>`** — all JS at the bottom of the file
- **Multi-language content** — English, Tagalog, Cebuano, and Kapampangan text coexisting in the DOM, toggled by class

**Do not edit CSS directly in guide files.** The master CSS is maintained in `patch_master_css.py` (`MASTER_CSS` string near the top of the file) and batch-applied with the script. One-off edits to a guide's `<style>` block will be overwritten on the next `patch_master_css.py` run.

**Guide-specific CSS must live in a SECOND `<style>` block.** `patch_master_css.py` rewrites **only the first** `<style>` block in each file (see its `replace_style_block`). Any bespoke styling — especially for **standalone printable handouts/forms** (e.g. `bp-log-blank.html`, `bp-monitoring-log.html`, `alcohol-drinking-log.html`, with their `.toolbar`/`.page`/`.bp-log` layouts) — must be placed in a **second `<style>` block after the first**, so a master-CSS run never clobbers it. The first (master) block still supplies the design tokens (`--navy`, `--teal`, …) and base resets, so the second block can rely on them. ⚠️ Symptom of getting this wrong: the page renders **completely unstyled** after a `patch_master_css.py` run because its only `<style>` block was overwritten with the generic guide CSS (this is exactly what repeatedly "damaged" `bp-log-blank.html`). When building any standalone form, give it two style blocks from the start.

### Site-wide chrome conventions (lock-in)

These are the load-bearing layout conventions every guide must follow. All of them live in MASTER_CSS (in `patch_master_css.py`) plus a small number of HTML patchers. **Re-run the relevant patchers after adding any new guide, or after a manual edit, to lock the conventions back in.**

1. **Top nav bar** (`<header class="site-header">` — direct children, in order):
   - `<a class="brand">EXPLORE</a>` — left (the label was HOME until Nov 30 2026; generators write EXPLORE, and `generate_drug_pages.py` hashes the header with HOME so the rename never re-dates drug pages)
   - `<div class="header-lang">` — Lang chips (multilingual guides only)
   - `<nav class="header-nav">` — **must be a direct child** of `.site-header`; `margin-left:auto` flushes it to the right. Links, in this order (Nov 28 2026, Dr. Rivero; follows the menu groups): **ACADEMY · PHYSIOLOGY · ATLAS · GUIDES · DRUGS · CALCULATORS · ABOUT**, with the current page rendered gold + non-clickable (`.is-current`). This plain row is only the no-JavaScript fallback; the script below replaces it.
   - **`patch_site_nav.py` owns the order and the phone menu** (run by the sitemap workflow on every push and by `publish_academy.py`; `--check` exits 1 when stale). It reorders every header-nav in the root, guides/, academy/ and drugs/ (keeping each page's hrefs and is-current, adding any missing standard link) and puts one synchronous `<script src="/assets/site-nav.<hash>.js"></script>` right after `</nav>`. Edit `assets/site-nav.js`, never the hashed copy; `_headers` caches it immutable. `generate_drug_pages.py` imports `NAV_ORDER` / `script_tag()` from it and hashes the header in its pre-Nov-26 form (`legacy_header_for_hash`), so nav changes never re-date drug pages.
   - **Phone menu (≤ 640 px):** the script hides the brand and the row and shows a "Menu" button top left (its icon is a gold beacon dot with two slow pulsing rings, still for reduced motion and E-paper; while the menu is open the same beacon turns red-orange beside the word "Close", no X) (the current section as a gold pill in the center, or the language chips on guides). It opens a dropdown of icon-tile cards in groups (Nov 28 2026, Dr. Rivero) **Orient** (Home) · **Learn** (Academy with pills Physicians / Nurses / Technicians / Ancillary Staff / Admin Staff / Patients (track anchors on /academy/; Patients = `#track-patients`, the Patients & Care Partners track, rose dot, added Nov 28 2026 at Dr. Rivero's request), Physiology, Atlas, then an **Emergency Readiness** card (`/academy/emergency-readiness`, menu only, "You are here" on every emergency-readiness, resuscitation-lab*, disaster-preparedness*, emergency-cards and /paratus/ page) with pills Resuscitation Lab, Megacode Practice Lab, Disaster Readiness (`/academy/disaster-preparedness`), Disaster Drills (`/academy/disaster-preparedness-practice`); Nov 28 2026, Dr. Rivero; teal) · **Broaden** (Guides, "curated topics", with pills New `/guides/#latest-new`, Updated `/guides/#latest-updated`, and role links Patients & Care Partners / Nephrology Nurses / Renal Technicians / Physicians / Dietitians = `/guides/?for=patients|nurses|technicians|physicians|dietitians`; purple) · **Assess** (renamed from Review Dec 8 2026; Handouts now in Explore) (Drug Index with pills Monographs `/drugs/#dd-browse`, Interaction Analyzer, Med Scheduler; then Calculators with pills eGFR (CKD-EPI 2021), eGFR (cystatin C), CrCl (Cockcroft–Gault), UACR (kidney teal), ICD-10 search, SC/PWD discount (labs orange); the Calculators card itself opens the full index; orange) · **Connect** (About, Feedback = /review, Videos = /watch/ (menu only; Nov 29 2026, Dr. Rivero), What's new = /updates (menu only; Nov 30 2026, Dr. Rivero); Why it's free = /why-free (menu only; Dec 2 2026); gold, five cards: two pairs and a full-width author card), the current page outlined in gold ("You are here"). **Learn balance (Nov 30 2026, Dr. Rivero):** all four Learn cards are full width; Physiology has pills Course map / Guided tour / 12 modules / Balance Explorer (overview first; Dr. Rivero, Nov 30 2026: "reorder this logically") (`PHYS_LINKS`), Atlas has Illustrations / 3D models / Radiology cases / Biopsy cases / Video lessons (`ATLAS_LINKS`; the radiology, pathology and video pages count as Atlas for "You are here"). On phones every card's pills start folded, the current one too. Sub-link pills live in `SUBS` (`TRACKS`, `EMERGENCY_LINKS`, `GUIDE_LINKS`, `DRUG_LINKS`) and render right under their card; **in the phone menu they are folded** (Nov 28 2026, Dr. Rivero): a chevron button (`.rsn-more`) beside the card opens them, the current section starts open, and a card with a chevron marks "You are here" with a gold dot. In the desktop dropdowns (mouse/trackpad screens) they are folded too and open while the pointer or keyboard focus is on the card or its links (`.rcm-hx`, chevron `.rcm-hc`; Dr. Rivero, Nov 30 2026: "collapse subtopics ... on hover expand"); **the pointer must rest on the card for 0.4 s before they open** (`transition-delay:.4s` on `:hover`, 0 s on `:focus-within`), because expanding pushes the cards below down by ~190 px and Dr. Rivero could not catch the Journal Club card while passing over Guides (Nov 30 2026); the dropdown also waits 400 ms after the pointer leaves before closing; touch tablets show them open (`hoverable` = `(hover: hover) and (pointer: fine)`). An open dropdown also closes on `pointerdown` outside it, because iPad Safari sends no click for a tap on plain text or empty space (Nov 30 2026). Each dropdown scrolls when taller than the window (max-height set from its top in `openD()`). The guides index "Filter by role" sidebar and mobile pills use the same five roles (`data-filter` = patients / nurses / technicians / physicians / dietitians), each mapped to tile tags by `ROLE_TAGS` (patients = patient + caregiver, nurses and technicians = dialysis-staff (no nurse tag yet), physicians = nephrologist + internist-gp, dietitians = dietitian; resolved by `filterTags()` in counts and filtering); `?for=<role>` selects that filter on load (`roleFromUrl()`). Tile tags are unchanged, so the saved-persona highlight still uses the old tag names. Classes `rcm-nav*` on the header, `rsn-*` inside the panel (the homepage already uses `rcm-card`). The panel is a `div role="navigation"`, not `<nav>`, because some pages style every `nav` element. If the script fails to load, the row stays.
   - **Desktop / tablet (> 640 px, Nov 26 2026, Dr. Rivero):** the same script hides the row's links and puts a category
     bar inside `.header-nav`: EXPLORE (brand; renamed from HOME Nov 30 2026, Dr. Rivero: "a better fit") · LEARN ▾ · BROADEN ▾ · ASSESS ▾ · EXPLORE ▾ · REVIEW ▾ (Nov 28 2026; Dec 8 2026: old REVIEW renamed ASSESS, Handouts moved to EXPLORE, and a new REVIEW group (id "feedback", green) holds About, What's new, Feedback and Why it's free; ASSESS also lists Lab Interpreter and Nutrition Tools (card opens /guides/calculators#nutrition; sub-links Nutrition Calculator, Recipe Analyzer, Food Label Scanner); on mouse screens the Explore App Hub card opens its four apps on hover or focus and folds when the pointer leaves), each a dropdown of the same
     icon-tile cards (`.rcm-dg` / `.rcm-dt` / `.rcm-dp`, shared `rsn-*` tile styles under `.rsn-host`). Hover or click opens
     (a click right after a hover-open keeps it open), Esc / outside click closes, keyboard accessible, clamped to the
     viewport. Same groups and sub-link pills as the phone menu. Connect holds About and **Feedback** (/review, rate the
     site; labeled "Review" until Nov 28 2026; menu only; not in the plain row). The current category is gold.
   - ⚠️ Do NOT wrap `.header-nav` in another `<div>` — that breaks the auto-margin push. Run `patch_relocate_toggles.py` if a guide was built before the convention, or use the same patcher idiom for fresh guides.
2. **Floating toggle widgets** (every guide).
   - Bottom-right `.float-controls`: Appearance button (44 px circle), opening the shared Theme / View / Text size panel in `assets/theme.js`.
   - The separate desktop/mobile floating control is hidden by the shared Appearance source; its legacy node/handler remains for the View row. The `wgmr-desktop` key and `patch_desktop_prepaint.py` restore remain unchanged.
   - On pages with View support, the left stack closes the old gap: `.dl-fab` (download, `bottom:80px`, when present) → `.print-btn` (`bottom:24px`); notes and Focus automatically follow above them. Other pages keep their existing positions. Installed-app spacing remains owned by each app bar.
   - The Symptom Checker button (44 px circle with a beacon) stacks itself directly above `.float-controls` in the same right-hand column (see "Floating Symptom-Checker widget").
   - Run `patch_relocate_toggles.py` to migrate any guide built with the old in-bar dark/desktop buttons; the script is idempotent.
3. **Audience tabs** (dual-mode guides only — patient/clinician toggle below the header):
   - Labels are uniform: **"Patients & Families"** and **"Clinicians"** (no "For " prefix, no role emoticons).
   - `.audience-tabs` background **inherits the hero palette** — mint when patient mode is active, periwinkle when clinician mode is active — so the bar reads as one continuous strip with the hero. Hard-coded in MASTER_CSS.
4. **Hero must be properly closed** with its `</div>`. A missing close lets the hero engulf the rest of the page (symptom: hero background bleeds down to the footer). See `hematuria-blood-in-urine.html` commit for the canonical fix.
   - **Direct children of `<div class="hero-grid">` must be only**: `hero-copy`, `hero-cards`, `hero-figure`, `hero-toc`. Any other element (intro-callout, urgent-banner, translation-notice, stray `<h1>`/`<p>`, etc.) becomes an extra grid column and starves `.hero-copy` to near-zero width (symptom: title wraps one word per line, hero grows to 2000+ px tall). Content blocks like callouts/banners belong **outside** the hero, in a fresh `<div class="container">` right after `</section>`. Run `python3 validate_hero_grid.py` to scan all guides for this bug.
5. **Calculator index** (`guides/calculators.html`): the `.calc-results` `<a class="related-card">` cards (the source the Dec 1 2026 library renders from) show titles + descriptions only, **no** peeking thumbs. Only the Latest-Calculators carousel (above the library) shows category-hero thumbs (`generate_latest_calculators.py`). The carousel auto-includes **any** new calc that has an `article:published_time` — if the calc has no `og:image`, the script falls back to the matching `images/hero-cat-{section}.webp`, so a brand-new calc is **never silently dropped** from the Latest strip.
6. **Lang chips** (multilingual guides): exactly four (`glb-en/tl/ceb/kap`) inside `<div class="header-lang">` adjacent to the brand. Calculators and tools are English-only (no lang chips). They are hidden on screen; the floating language switch drives them (see "Floating language switch").

**Theme & typography.** Guides/calculators use the pastel hero theme — light mint hero
(patient) / light periwinkle hero (clinician) with dark text — and an all-sans type system:
**Inter** for headlines, section titles, and numbers; **Manrope** for body text and UI;
**Nunito Sans** for the hero subtitle. Lora and DM Sans have been removed. The fonts are
declared in `MASTER_CSS` *and* loaded via the `<head>` Google Fonts `<link>`, which is managed
by `patch_font_link.py` (run it alongside `patch_master_css.py`). The homepage (`index.html`),
the guides listing (`guides/index.html`), and `nephrology-atlas.html` keep their own font
stacks and are excluded from both. The optional `patch_hero_theme.py` adds the epilepsy-style
circular-vignette + clinician cards and is **opt-in** (only for guides with a hero photo +
dual-mode clinical sections), not part of the default rollout.

**Vignette white margin (Nov 28 2026, Dr. Rivero: "why is the white circle so big").** v3 vignette art is a photo disc
inside a white border (the circle fills ~84–90% of the square), and the page draws its own disc, so the border showed as a thick
white ring. `patch_vignette_trim.py` (guides/ + academy/; run by the sitemap workflow and `publish_academy.py`; `--check`) measures
each hero image and adds `class="hero-vignette vtrim" style="--vt:<scale>"` plus `<style id="vtrim-css">` in the head, so the
picture is scaled until the photo fills the disc (it fits a circle to the photo's edge in 32 directions, so off-center circles and bright skies are handled); full-bleed art and `.zoom` heroes are left alone, and the disc's faint white outline is removed on every vignette page. Re-measures on every run.

**Circular-vignette hero placement (convention).** On desktop (≥821px) a guide's circular
vignette (`figure.hero-figure > .hero-vignette`) renders as an **oversized disc that bleeds
off the top and right** of the hero — copy on the left (z-index above the disc), disc anchored
`top:-64px; left:58%` so it touches/clips the top border and overflows the right. The MASTER_CSS
rule is scoped to `:is(body:not(.physician-mode), body.single-mode)`, i.e. it applies to
patient-mode heroes **and** to **single-tab guides**. A single-tab guide (one with no
Patient/Clinician mode toggle — including **physician/clinician-only** guides) must carry the
`single-mode` class on `<body>` so its lone vignette bleeds like a patient hero; without it a
physician-only guide (`<body class="physician-mode">`) would be excluded and the disc would
render small and contained. **When building any single-tab guide, add `single-mode` to the
body class** (e.g. `<body class="physician-mode single-mode">`). The bleed is desktop-only;
the ≤820px mobile stack is untouched, and `.hero{overflow:hidden}` clips the disc to the hero.

### One page frame and type scale (Nov 30 2026, Dr. Rivero: "It's so hard for people with vision problems ... size changes in the size of the titles, the size of the font, the page, the margins")

`assets/site-nav.js` (`frameCss()`, loaded synchronously on every page, so it applies before first paint) sets one frame and one
type scale site-wide. Frame: content edge `--rc-edge` = max(clamp(20px,4vw,48px), (width - 1180px)/2); the top bar (brand left,
menus right; the homepage keeps its centered bar), and on section landing pages (pages with `#hx-title-css`, the physiology course
home, the Atlas `section.ash` pages, Atlas illustrations, About) the hero and the body below it all start at that edge. Titles:
landing h1 clamp(36px,4.68vw,57.6px) (phones clamp(28.8px,8.55vw,39.6px)); content-page h1 (guides, modules, calculators, drugs, Journal
Club entries) clamp(28.8px,3.24vw+3.6px,39.6px); homepage h1 clamp(36px,7.2vw,82.8px) (all titles cut 10%, Dr. Rivero, Nov 30 2026); line under a title 17–19px Manrope; section h2 26–32px; section body text (`p`/`li`
directly in a section) 17–18px / 1.7. Academy text sits in a zoomed box (apply_type_scale.py), so sizes there are divided by
`--rc-z` / `--rc-zh` to land on the same rendered size. A new landing page or page family: add its outer and inner containers to
`outer` / `inner` in `frameCss()`, then run `patch_site_nav.py`. Do not give a new page its own hero title size or margins. Content pages (guides, calculators, modules, physiology modules, Journal Club entries) keep an 800 px reading column
(`--rc-read`) but it starts at the same edge, not centered; drug pages use the full frame. The label above every title
(`.hero-tag`, `.hero-eyebrow`, `.w-tag`, `.ash-crumb`, `.header-eyebrow`, the hero breadcrumb `.nc-bar`, the calculators' `.cv-kicker`) is one outlined pill:
Inter 700 11.5 px, letter-spacing .14em, 18 px above the title (Dr. Rivero, Nov 30 2026: "make the labels match as well"). On screens wider than 640 px the gutter is clamp(64px,5vw,80px) on EVERY page, wide enough to clear the left drawer
tabs (Schola, Emergency, Paratus, Calculo, Dosis, Imago, Atlas lists) and the right side rail, so pages with and without
drawers keep the same scale and edge (Dr. Rivero, Nov 30 2026: "no page content collides with drawers"). Atlas pages keep
max(42px, edge) beside their pull tabs. The calculators' sticky toggle bar, the "Share this ..." panel and the Atlas / Videos
footers sit on the same frame. **Floating icon shape (Dec 4 2026):** every formerly circular floating icon button uses a rounded square with a 12px corner radius, enforced in site-nav.js frameCss (including mobile app launchers and floating drawer closes). Keep circular map pins, pulses, avatars, color swatches, and the Finder circle/oval view symbols intact. Standalone tools without shared navigation get the same shape from patch_site_nav.py. Legacy fixed Appearance buttons without a floating class are tagged rcm-fw-theme: keep them 8px from the safe screen edge, at least 24px above the bottom, and hide them while scrolling on phones.

**Balanced tables and card text (Dec 13 2026, Dr. Rivero: "some tables have very narrow columns (1st column) with others very wide").** `frameCss()` in `assets/site-nav.js` gives every table column a width floor (6.5em; first column 8.5em and allowed to wrap, which overrides the `white-space:nowrap` first columns in 15 guides; 5em when a row has 7+ cells; 7.5em on phones, where a table wider than the screen scrolls sideways in its own box), lets long words wrap, and leaves calculator units (`.calc-wrap`, `.calc-card`, `[data-calc-unit]`, `.cv-cols`) and `.heat-map` alone. Do not add per-page column widths or nowrap first columns. Same block: Related Guides cards fill each row (an odd last card widens instead of sitting beside an empty slot), `<p>` inside cards/columns/grids in a `.section` is left-aligned without hyphenation (rule 6 justification stays for long section paragraphs), figure captions keep their own centered alignment with a small inset, and a footer reading list marked `p.rcm-refs-list` is left-aligned, one source per line. The "Keep going" cards (`assets/nav-aids.js`) share the row (auto-fit).

**Back-to-top on every long page (Dec 6 2026, Dr. Rivero: "For all lengthy pages ... apply the floating widget to go back to the top of the page", reference /academy/):** `assets/site-nav.js` adds the Academy-style `.scroll-top-btn` (class `rcm-btt`, its own `<style id="rcm-btt-css">`) to any page that does not already ship one and is at least 2.5 screens tall; it shows after 300 px of scrolling, returns focus to the h1, and the stacking code places it in the right-hand column or the phone dock. Pages with their own `.scroll-top-btn` (guides, Academy, drugs) keep it. Do not hand-add back-to-top buttons to new pages; run `patch_site_nav.py` after editing site-nav.js.

**Floating buttons (Nov 30 2026, Dr. Rivero: "Move out all floating widgets closer to the edge so it won't obscure any body
text"):** on screens wider than 640 px every floating button sits 8 px from the screen edge (left stack: notes pen, Focus, print,
download, view toggle; right stack: theme, language, search, back-to-top), inside the 64 px page gutter; Symptom Check and the
guides index "CKD Live" button become 44 px rounded-square buttons, and site-nav.js stacks the right-hand buttons in one column
(`stack()`: float-controls, search, back-to-top, Symptom Check) so none overlaps another. On phones (≤ 640 px) every floating button sits in one bottom reading dock aligned to the text column edges, above `env(safe-area-inset-bottom)`, with the page padded so nothing is ever covered; it slides away while scrolling down and returns on scrolling up, near the end or at the top (Dec 5 2026, Dr. Rivero: "Mind the placement of the floating widgets in portrait, they should not obstruct content. They should not overflow into the margin as well."). The shared `site-nav.js` owns both margin stacks and the phone row. With Listen paused/stopped, the dock sits directly above the measured player and reserves both heights; while playing, only Listen shows. Tablets retain the Nov 30 margin rule, without a Focus-only Listen lift. Light, Dim, Dark and E-paper use the matching dock surface. The Calculo, Paratus, Schola and Dosis app launchers (`.ca-tab`, `.pa-tab`, `.sch-tab`, `.dd-app-tab`) join the phone dock as app buttons, retaining their edge tabs on tablets; other drawer tabs stay at the edge. The calculator pill or measured result bar sits below the phone row; tablet result bars stay within the column to clear the margin buttons. A new floating button: add its class to `FW`
in site-nav.js and to the edge rules in `frameCss()`. The calculators' old "Auto · Dim / Desktop" strip under the menu (`.guide-toggle-bar` with `#desktopToggle`) is turned by
frameCss() into one rounded-square legacy view button at the bottom left; the shared Appearance source now hides that button and exposes Phone layout / Full layout in its View row. The strip’s appearance button is hidden where the rounded-square theme button
exists. Bars holding the audience tabs (`#tab-pt`) are left alone. `/images/*` is cached one day with background revalidation
(`_headers`), so a picture replaced under the same name reaches readers within a day. One card style (frameCss: radius 14px, 1px outline, 2px hover lift; each section keeps its colors; the Academy info cards
`.tc-card` joined Dec 1 2026 and lost their 4 px teal left edge; `.related-card` / `.dd-tool` use `--rc-card-bd`, so Dark gets the
dark outline), (footer: replaced Jan 1 2027 by the shared homepage-style footer, "Site footer" block in `assets/site-nav.js`, which fills each page's own `<footer>`, keeps its note and drops the old credit line; the homepage and /why-free keep theirs) one footer line (centered Manrope 13.5px with a rule above, text #4a5568 light / #e8eaf0 dark; guides, the guides
index `.site-footer` with its three columns kept, Atlas, Videos, Journal Club, /404). One dark page background: `#0f1520` on every
page family (guides, guides index, Academy, About, calculators, Journal Club, Videos/What's new/Atlas home/Handouts via
`build_watch_pages.py` BASE_CSS; Dec 1 2026). Journal Club entry headings inside boxes (`main.a-main .box>h2`) are on the 26–32 px
section scale. `/404` (served at any missing path, so every URL in it is absolute) has the standard header, theme bootstrap and an
h1 styled by the frame; its old extension-adding redirect was removed (Cloudflare Pages already serves `/path` for `path.html`). tips (`.rcn-toast`) just below the top bar,
and the older-style guides' outermost `.container` blocks on the same reading column. The homepage and the physiology tour
(`guides/kidney-physiology.html`, course Module 0) are excluded from all of it (Dr. Rivero, Nov 30 2026: "Leave home page and
physiology module 00 different"; `HOME` / `TOUR` in frameCss()). Also from frameCss(): one top-bar color (#1f3864) on every page; older guides' own section bars (`nav.algo-nav`, `nav.toc`)
styled and placed like `.nav-strip`; hero number chips (`.w-stat`, `.dd-chip`, `.acad-stat`, `.erh-stat`, `.kph-stat`,
`.ash-chips li`) one 34 px Inter chip; drug-page and Journal Club breadcrumbs (`.dd-crumb`, `.a-hero .crumb`) are the title
label (the drug pages' generic `.hero-tag` is hidden). **Header menus (desktop, Nov 30 2026, Dr. Rivero: "Journal club impossible
to click on mac"):** a menu closes 900 ms after the pointer leaves; switching to a neighboring menu while one is open waits
350 ms (hover intent); a card's sub-links open after 350 ms of hover and stay open (`.rcm-hx-on`) until the menu closes, so the
cards below never jump back under the pointer.

### Performance rules (Nov 30 2026, Dr. Rivero: "the website, though, feels sluggish")

Measured with the phone-class CPU slowed 4x. The fixes and the rules they set:
- **Never animate `background-position`, `width`, `top/left` or a `filter` on a moving layer.** Each forces a style pass and a
  repaint every frame. The eight section heroes (guides index, calculators, Atlas, Academy, Emergency Readiness + its Paratus
  copies, Videos, Drug Index, physiology course) used a background-position color wash: on the guides index that was ~800 ms
  of style work every 3 s while idle. They now carry `<div class="hx-wash">` as the hero's first child (`hero_wash.py`):
  240% of the hero, `background:inherit` (so dark/Dim follow the hero's own rules), slid by `transform` on the graphics chip.
  `patch_hero_wash.py` (idempotent, `--check`) installs it; the sitemap workflow, `publish_academy.py` (before the offline
  lists), `build_course.py --pipeline`, `build_watch_pages.py` and `generate_drug_pages.py` (Drug Index) run it. A new
  animated hero: use the wash, add it to `TARGETS`. Animate only `transform` and `opacity`.
- **Landing-page titles (Nov 30 2026, Dr. Rivero: "make it stand out more, bespoke and tastefully designed"; "Only the landing
  pages get this treatment"):** `hero_title.py` (per page: h1 selector, light/dark accent blend, title colors, one line or not,
  size) and `patch_hero_wash.py` (which writes `<style id="hx-title-css">` on every TARGETS page plus `TITLE_ONLY` = updates.html,
  wraps the last word of a title with no `<em>`, and turns a `<br>` in a one-line title into a space) give the section landing
  pages one look: Inter 800, about 61 px on a laptop, on one line where it fits (wraps at <= 760 px), the `<em>` accent painted
  with the page's color blend, and a short gold-to-accent bar under it. The physiology course home has the same design in its
  own builder. build_updates.py, build_watch_pages.py and generate_drug_pages.py emit the `<em>` themselves so their output
  matches. Module pages and guides keep their own titles.
- **Homepage orbs** lost `filter: blur(60px)` and `mix-blend-mode: screen` (37 -> 60 fps idle); their radial gradients are
  already soft.
- **No forever-loops:** a `requestAnimationFrame` loop must stop when its element is hidden or off screen (the guides-index
  Latest-strip auto-scroll ran 60 times a second while the strip was hidden). Scroll handlers run at most once per frame,
  never read `scrollHeight`/`offsetHeight` per event (cache it, re-measure on resize), and move things by `transform`.
- **Invisible overlays get `visibility:hidden`** and their `backdrop-filter` only while open (the guides-index pathway
  dialog blurred the whole screen while invisible).
- **MutationObservers must not react to their own changes.** `classList.add/remove` record a mutation even when nothing
  changes; touch a class only when its state differs, and re-check in `requestAnimationFrame`. (`assets/atlas-tools.js`
  froze the 3D, radiology and biopsy pages on wide screens on Nov 30 2026 this way.)

### Language system

All pages use the same in-DOM multilingual pattern:

```html
<span data-lang="en">English text</span>
<span data-lang="tl" class="lang-hidden">Tagalog text</span>
<span data-lang="ceb" class="lang-hidden">Cebuano text</span>
<span data-lang="kap" class="lang-hidden">Kapampangan text</span>
```

`setLang(lang)` iterates `['en','tl','ceb','kap']`, toggling `lang-hidden` on all `[data-lang]` elements, then persists the selection to `localStorage`. The active language button gets the `active` CSS class.

- **Homepage** (`index.html`): button IDs `lb-en`, `lb-tl`, `lb-ceb`, `lb-kap`
- **Guides** (`guides/*.html`): button IDs `glb-en`, `glb-tl`, `glb-ceb`, `glb-kap`

When adding new translatable text to a guide, always add sibling `data-lang` spans for all four languages; omitting one causes that language to show no content in that section.

**Code-switching is allowed for difficult translations (all guides).** When a medical or
technical idea has no natural, widely understood Kapampangan word, write the KAP span the way
Kapampangan speakers actually talk: **Kapampangan–English** or **Kapampangan–Tagalog**
code-switching (e.g. `inflammation king batu`, `bystander mu`, `paninikip ning dibdib (chest
tightness)`, `ing worm check (pamanintun king bulati)`). Prefer the familiar English or Tagalog
term, optionally with a short Kapampangan gloss in parentheses, over coining an unfamiliar
"pure" Kapampangan word. The same latitude applies to Cebuano (Cebuano–English/Tagalog) and to
Tagalog (Taglish) when the English clinical term is what patients hear in clinic. Keep the
sentence grammar in the target language; switch only the hard term. Never leave a KAP span
blank or fall back to an all-English sentence.

### CSS color tokens

Two token sets exist — **do not mix them**:

| Token | Homepage (`index.html`) | Guides (master CSS) |
|---|---|---|
| Body text | `--text: #111827` | `--text: #1e2a38` |
| Background | `--cream: #f4f6f9` | `--bg: #f9fafb` |
| Accent | `--teal: #145c63` | `--teal: #1a6b72` |

Guides also expose `--text-mid`, `--text-muted`, `--text-faint`, `--red`, `--red-soft`, `--amber`, `--amber-soft`, `--green`, `--green-soft`, `--purple`, `--purple-soft`. All foreground/background combinations are WCAG AA verified (≥4.5:1 normal text, ≥3:1 large text).

Dark mode is `html[data-theme="dark"]` (guides, calculators, Academy, Dosis, the homepage since Dec 1 2026, and the guides index, whose old `body.dark-mode` rules were converted).

### Appearance themes: Auto / Daylight / Twilight / Night (lock-in; renamed Dec 23 2026)

**Current rules (Dr. Rivero, Dec 23 2026; they replace anything older below or elsewhere in this file):**
- The Appearance button offers **Auto · Daylight · Twilight · Night** on every page. Stored values stay `auto` / `light` / `dim` / `dark`
  in `wgmr-theme-mode`, one choice for the whole site (the Finder map alone keeps `wgmr-finder-theme-mode`).
- **E-paper is retired everywhere.** A saved `epaper` becomes `light`. Leftover `[data-shade="epaper"]` rules are inert; never add new ones.
  The old `assets/theme-epaper.*.css` stays only for pages saved offline.
- **Auto = the visitor's clock only:** Daylight 6:00 to 17:59, Twilight 18:00 to 21:59, Night otherwise. The device's dark setting is ignored.
- **Landing pages** (`LANDINGS` in `tools/landing_lighting.py`, 38 pages) get `data-landing` and `assets/landing-lighting.css`: ocean blue and
  turquoise by day, indigo with sunset light at twilight, each section's original dark art at night. Add a new landing page there.
- **Reading pages** get matching light in the hero band only (`--rc-day`, `--rc-day-md`, `--rc-dusk` in `frameCss()`, `assets/site-nav.js`).
- After editing any of these run `patch_site_nav.py`, then `patch_theme_modes.py`; both must then pass `--check`.

#### Earlier notes (names there: Light = Daylight, Dim = Twilight, Dark = Night)

The Appearance button opens a shared popover with a five-option **Auto · Light · Dim · Dark · E-paper** theme radiogroup, a **Phone layout · Full layout** View radiogroup only on supported browser pages, and the existing Text size options. Theme choices keep the panel open; View choices close it. Phone layout maps to `wgmr-desktop=0` (default), Full layout to `wgmr-desktop=1`; the key and pre-paint restore are unchanged. Opening the panel immediately hides any prior theme toast; theme changes inside it do not show a toast. Outside pointer, Escape, Close, or leaving the panel dismisses it, with focus returned on explicit dismissal. Arrow keys and Home/End select within each radio row. All options have 44 px targets; the fixed panel clears the Listen player, follows phone widget hiding, and hides View in installed apps. Listen’s ⋯ Appearance item pauses active playback and opens this same panel above the player.

Theme choice is stored in `localStorage['wgmr-theme-mode']`; default `auto`.

| Theme | `<html>` attributes |
|---|---|
| Light | no `data-theme` (or `data-theme="light"`) |
| Dim | `data-theme="dark" data-shade="dim"` + `/assets/theme-dim.css` (one stable name, revalidated) |
| Dark | `data-theme="dark"` |

**E-paper** (Nov 25 2026, Dr. Rivero): fifth theme option (Auto · Light · Dim · Dark · E-paper), manual only
(Auto never picks it). A light theme (no `data-theme="dark"`) with `data-shade="epaper"` plus the hand-written
`assets/theme-epaper.css` (fingerprinted by `patch_theme_modes.py`, loaded pre-paint by the bootstrap like Dim): COLORED
e-paper (Dr. Rivero: "make it colored e-paper"), one `saturate(0.6) contrast(1.1)` filter on `<html>` (muted color like a
color e-ink screen; covers every page family's tokens), animations and transitions finished at once
(durations ~0, not `animation:none`, so fade-ins still end visible), no text-shadow or backdrop blur, black body text,
underlined plain links. For color e-ink readers, glare and motion-sensitive readers. The legacy `wgmr-dark` key reads 0.

**Auto:** the system dark setting wins (→ Dark); otherwise local clock — Light
06:00–17:59, Dim 18:00–21:59, Dark 22:00–05:59. Web pages cannot read the
ambient-light sensor; phones set to automatic appearance switch at sunset and
Auto follows them.

- **Dim is generated, never hand-written.** `build_theme_dim.py` reads every
  dark-mode rule site-wide and re-emits it for Dim with near-black surfaces
  lifted to charcoal and text re-checked to WCAG AA. Dark rules may be written
  `[data-theme="dark"]`, `[data-theme~="dark"]` / `[data-theme~=dark]` or
  `body.dark-mode`: all are read (the old advice to use `~=` "so Dim is not
  regenerated" is retired, Dec 1 2026; Dim now follows those rules too). Sources:
  inline `<style>` blocks, local stylesheets, and the dark CSS that shared
  scripts inject (including the Appearance panel in theme.js; read from the string literals of every local `<script src>` a
  page loads: site-nav frame, side rail, share bar, Calculo, Schola, Paratus,
  Academy tools, language switch, Atlas tools, Symptom Checker, Dosis ...).
- **Stable source ids (Dec 1 2026).** Every Dim rule is scoped to the source it
  came from with `[data-dimg~="<id>"]`: an inline block by a hash of its text
  (`i…`), a stylesheet (`c…`) or script (`j…`) by its file name with the
  fingerprint stripped. `assets/theme-dim-groups.json` maps each page to its ids
  and the bootstrap writes them on `<html>`. A page's ids change only when its
  own CSS changes, and every page loads ONE stable `/assets/theme-dim.css`
  (`Cache-Control: no-cache` in `_headers`), so rebuilding Dim rewrites no
  pages. (Before, group ids were renumbered on every rebuild and the file was
  fingerprinted, so a Dim rebuild rewrote thousands of pages; pages using only
  `~=` rules got no Dim at all.)
- **`patch_theme_modes.py`** runs the build, writes fingerprinted
  `theme.<hash>.js` / `theme-epaper.<hash>.css`, and puts the pre-paint bootstrap
  (`<!-- rc-theme-boot -->` block, with that page's `data-dimg` ids) in every
  page with dark mode, replacing the old `wgmr-dark` one-liner. Generators that
  write the block themselves call `patch_theme_modes.current_block(rel=...)`.
  **Run it after adding or regenerating any page, and after changing any
  dark-mode CSS** (idempotent; only pages whose block changed are written):
  `python3 patch_theme_modes.py`.
  `python3 patch_theme_modes.py --check` writes nothing and exits 1 only when a run
  would change something (pages, `theme-dim.css`, `theme-dim-groups.json`, `drugs/sw.js`,
  fingerprint files); it uses the real fingerprints and an in-memory Dim build.
  `--dry-run` prints the same report and always exits 0 (Dec 5 2026; before, it used
  `/assets/theme.HASH.js` placeholders and reported every page as refreshed).
  `python3 build_theme_dim.py --check` exits 1 when Dim is stale.
  **Pages derived from another page** (the Paratus copies, `academy/custom-curriculum.html`
  built from the landing's `<head>`) must carry their OWN Dim ids: their generator calls
  `build_theme_dim.refresh_dimg(path, text)` before writing. A copied bootstrap keeps the
  source page's ids, and `patch_theme_modes.py` then rewrote those pages on every run
  (the sitemap and drugdb-pages workflows flipped 41 Paratus pages back and forth).
  A page that gets the bootstrap for the first time (legacy one-liner replaced, or block
  inserted) takes its ids from the patched page, so they include theme.js, and the groups map
  is updated in the same run: one pass is enough (before, drugdb-pages wrote ~3,500 drug pages
  with short ids and the next sitemap run rewrote them all, after every drug rebuild).
  drugdb-pages also runs `patch_hero_wash.py` and `build_calc_app.py` before the theme step,
  for `drugs/index.html` and the Dosis saved shell.
  CI runs it too: the `sitemap` workflow (every push to `main`) and `drugdb-pages`
  (after the drug generator, which still emits the legacy one-liner) both run it
  and commit the result, so generated pages never lose the themes.
- **theme.js keeps every page in step (Dec 1 2026):** it mirrors the resolved theme
  onto `body.dark-mode` (and removes the dead `body.dark`), re-applies on
  `pageshow` from the back/forward cache, on returning to the tab, on focus and on
  a change made in another tab (every mode, not just Auto), inserts the Dim /
  E-paper `<link>` at the same spot the bootstrap writes it (just before the
  `theme.<hash>.js` tag) so a tap and a reload give the same cascade, and
  prefetches both files when the page is idle. Do not write page-specific theme
  toggles: the round button (`#darkToggle` and the legacy ids) is all a page
  needs; `toggleDark()` opens the panel; `rcTheme.open(trigger)` is the shared menu entry point. `rcTheme.cycle()` remains available for legacy programmatic consumers.
- **E-paper text** comes from the page's own text tokens (`--text`, `--text-mid`,
  `--text-muted`, `--text-faint`, `--muted`, `--ink` set near-black on
  `html[data-shade="epaper"]`), so white text on colored panels is left alone.
- **Form fields:** `site-nav.js` `frameCss()` gives every text input, select and
  textarea a border of at least 3:1 in every mode (`--rc-field-bd`, #7a879b
  light / #8a96a8 dark and Dim; border color only).
- **Homepage:** follows the chosen mode since Dec 1 2026 (`<style id="home-dark">`
  in index.html; Dim through the builder) with the round Appearance button in its
  floating stack. review.html and terms.html have the button too
  (`<style id="rc-appear-css">`).
- **Audit:** `python3 tools/audit_theme_modes.py` (Playwright + Chromium; not in CI,
  the workflows have no browser) opens one page per family in Light, Dim, Dark and
  E-paper at 1280 and 390 px, checks tap-vs-reload differences and WCAG AA
  contrast, and exits 1 on any failure. `--pages`, `--modes`, `--no-toggle`,
  `--details`. Run it after changing theme or dark-mode CSS.
- `patch_strip_body_dark.py` removes dead `body.dark` rules (nothing sets that
  class); `body.dark-mode` is untouched.
- Edit behavior in `assets/theme.js` (the source), then re-run the patch.
- The bootstrap must stay in `<head>`, before first paint — never a post-paint
  restore (CLS). The legacy `wgmr-dark` key is kept in sync for older
  per-page scripts; new pages need no theme code of their own.
- Dark-mode contrast rule 8 still applies; Dim inherits every dark fix
  automatically on the next patch run.

### Supporting data files

- `related_guides.json` — maps each guide filename to an array of related guide filenames; consumed by the "Related Guides" section rendered in each guide
- `sitemap.xml` — generated by `generate_sitemap.py`; run it after adding or removing any page (it preserves existing per-URL changefreq/priority and only adds/removes entries; `<loc>` URLs are extensionless, see the canonical URL rule below). Do not hand-edit.
- `downloads/` — PDF patient handouts; referenced from guides and the homepage

### Deployment

Cloudflare Pages only — GitHub Pages is unpublished/disabled and there is no `CNAME` file. Pushing to `main` auto-deploys in 30–60 seconds. Cloudflare builds can finish out of order: when an older commit's build ends after a newer one, production serves the older build (seen Dec 7 2026) until the next push to `main`, so verify the live file, not only the green Cloudflare check. There is no build step — commit HTML files directly. `renalcarematters.com` (apex) is canonical. `www.renalcarematters.com` must be redirected to the apex by a Cloudflare dashboard Redirect Rule: Pages `_redirects` cannot match a hostname (a `https://www…/*` line there was silently ignored; as of Dec 7 2026 www served every page with 200, about 20% of all requests). **`_redirects` rule order (Dec 7 2026):** Pages treats every rule after the first splat (`*`) or `:placeholder` as dynamic and reads only 100 dynamic rules, so keep every plain rule ABOVE the "Dynamic rules" section at the bottom of the file (before this fix, rules past the 100th were live 404s). Redirects also win over existing files, so never add a splat that covers live pages. Missing addresses under `/drugs/supplements/` get `drugs/supplements/404.html`, which forwards a person to `view?b=<slug>` for the ~6,000 brand pages retired on Nov 17 2026. The old domain, `williamriveromd.com`, is retired and 301-redirects all paths to `renalcarematters.com` — never use it in a new canonical, link, or meta tag. The `sitemap.xml` and `robots.txt` are static files in the repo root; a GitHub Action (`.github/workflows/sitemap.yml`) regenerates and commits `sitemap.xml` on every push to `main`.

**Canonical URL rule for new content (extensionless, Nov 17 2026).** Cloudflare Pages
308-redirects every `/path.html` to `/path` and `/folder/index.html` to `/folder/`, so a
canonical ending in `.html` points search engines and link previews at a redirect. Every new
page must have: (1) `<link rel="canonical">` → the **extensionless** URL,
`https://renalcarematters.com/guides/[filename-without-.html]` (e.g.
`https://renalcarematters.com/guides/igan-guide`, `/about`, `/drugs/meropenem`); directory
indexes use the trailing-slash form (`/guides/`, `/drugs/`), and the homepage stays
`https://renalcarematters.com/`; (2) `og:url` (same extensionless URL), `og:image`, `twitter:`
meta all on `renalcarematters.com`; (3) JSON-LD `url`/`@id`/`mainEntityOfPage`/breadcrumb
`item` extensionless and `logo` on `renalcarematters.com`; any `hreflang` alternates
extensionless too; (4) nav/footer/inter-guide links on the apex only. **Internal `<a href>`
links may keep `.html`** (they still work through the redirect, at the cost of one 308 per click or crawl; `patch_clean_links.py` cleans the Drug Index pages and `patch_site_nav.py` the header menu, Dec 7 2026; guides, Academy and hub pages keep `.html` because generators read those hrefs as file names); only canonical, `og:url`,
JSON-LD, `hreflang` and sitemap `<loc>` URLs must be extensionless. `generate_sitemap.py`
writes extensionless `<loc>` entries, and the drug generators (`generate_drug_pages.py`,
`generate_supplement_pages.py`) emit extensionless canonicals. For hand-built pages, run
`patch_canonical_clean_urls.py` (below) after authoring; it is idempotent. Do not resubmit the
sitemap to Google Search Console per-guide — CI keeps it current and Google re-reads it on
schedule; only resubmit manually after a mass URL restructuring.

```bash
python3 patch_canonical_clean_urls.py                 # canonical / og:url / twitter:url / hreflang / JSON-LD → extensionless (root, guides/, downloads/)
python3 patch_canonical_clean_urls.py --dry-run       # preview changes without writing
python3 patch_canonical_clean_urls.py --check         # exit 1 if any page still has a .html canonical (CI-friendly)
python3 patch_canonical_clean_urls.py --guide igan-guide.html  # single page
python3 patch_canonical_clean_urls.py --include-drugs # also patch already-built drugs/ pages in place (normally the generators do this)
```

**Pre-push guardrail.** Before committing a change that touches URLs, meta tags, or
structured data, grep the changed files for the old domain:

```bash
git diff --name-only main | xargs grep -n "williamriveromd\.com" 2>/dev/null
```

`williamriveromd.com` may legitimately appear only in: the repo path itself
(`williamriveromd.github.io`), the Twitter handle `@williamriveromd`, and dev-machine local
paths. Any occurrence outside those three — especially in a canonical, link, meta tag, or
visible patient-facing text — is a regression; fix it before committing.

**Deferred / do-not-touch items.** The repo name (`williamriveromd.github.io`) stays as-is —
renaming it changes the URL and requires reconnecting Cloudflare Pages, not worth the risk
mid-transition. The Twitter handle `@williamriveromd` is a social handle, not a URL; leave it
unless a deliberate rebrand. Bare-text `williamriveromd.com` mentions in code comments, skill
docs, or planning markdown are cosmetic and non-SEO — only sweep patient-visible rendered
strings if/when doing a scoped branding pass.

## Renal Arcade (`/renal-arcade`, games in their own folders)

Arcade work follows the `arcade-game` skill (`.claude/skills/arcade-game/SKILL.md`): game map, landing rebuild
order, per-game tests and launch checks. A PostToolUse hook (`.claude/hooks/arcade_autotest.py`) runs the matching
`tools/arcade/test_*.cjs` after every edit in a game folder. Review agents: `arcade-clinical-reviewer` (teaching
content) and `arcade-playtester` (browser accessibility). A PreToolUse hook (`.claude/hooks/confirm_push.py`) asks
before any `git push`.

## Git workflow

**Commit directly to `main`.** Do not create feature branches, do not open PRs, do not ask about PRs. Edit files in place and push straight to `main`. Only use a branch + PR workflow if the user explicitly asks for "review mode" or a PR.

### Approved Care Loop identity (December 4, 2026)

**Standing production instruction (Dr. Rivero, December 5, 2026): use the new
approved Care Loop logo for all current and future Renal Care Matters
productions**, including pages, guides, figures, visual abstracts, share cards,
handouts, PDFs, slides, videos, and apps. Existing materials being edited or
regenerated use this identity too. Use the exact canonical SVG/PNG assets in
`brand/care-loop-v2/`, with an appropriate color/reverse variant and clear space
as documented in `brand/README.md`. Exported artwork must include the logo in
the file itself. Do not redraw it, generate an approximation, or return to a
retired logo. Preserve clinical information and approved production layouts.

The former Connect top-navigation group is now labeled Explore (Dr. Rivero, December 4, 2026), a discovery-oriented home for the future Kidney Care Finder. Keep its existing links until the Finder is ready. Its internal `connect` ID remains stable for styling and state.

The selected logo is the refined Care Loop, with navy `#071B42`, teal `#008C82`, ivory `#FAF7F0` and outlined Galvji lettering. Canonical SVG/PNG assets live in `brand/care-loop-v2/`; existing `brand/` and root favicon filenames remain compatible. Header branding lives in `assets/site-nav.js`, fingerprinted by `patch_site_nav.py`. Keep the mobile Menu behavior and the unique `/why-free` page palette.

Dosis uses a teal capsule, Calculo a blue rounded calculator, Schola a purple open book, and Paratus a terracotta shield/bolt. `tools/brand/identity.py` restores their approved icon exports, aligns manifest colors, refreshes offline manifest asset hashes and adds a targeted worker activation refresh. Run it after app builds; both regeneration workflows do so. Never clear downloaded clinical pages or learner progress for a logo update. `node tools/brand/test_worker_refresh.cjs` checks online and offline activation preservation. `brand/README.md` documents use and maintenance. Historical icon drawing scripts now restore canonical assets rather than redrawing the retired designs.

## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- For codebase questions, first run `graphify query "<question>"` when graphify-out/graph.json exists. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).

## PDF handling

This project has the `markitdown` MCP server configured (`.mcp.json`, package
`markitdown-mcp`) for converting documents to Markdown. **Whenever the user
shares or references a PDF (uploaded file or local path), use the `markitdown`
MCP tool to convert it to Markdown instead of reading the raw PDF directly** —
it produces cleaner structured text (headings, tables, lists) than ad hoc PDF
text extraction. This applies to reference PDFs, lab reports, journal articles,
etc. provided for a guide. Pure image PDFs (scans with no text layer) may still
need a different approach.

## Renal Care Academy (`/academy/`, Nov 2026)

Staff-training tracks (Nephrology Nursing, Hemodialysis Technician, Water Treatment Technician, Biomedical Technician), all
generated: `generate_nursing_course.py` and `generate_tech_courses.py --patch` write the pages in guides/ and run the patch
pipeline, then `tools/academy/publish_academy.py` moves them to academy/. Never hand-edit academy/*.html. **Landing hero
(Nov 23 2026):** the same family as the Calculators and Drug Index heroes (animated color wash, chip tag, title, stat
chips, one button per track, training words and study icons drifting behind), built by `academy_hero()` in
`generate_tech_courses.py` (`ACADEMY_HERO_CSS` / `ACADEMY_HERO_JS`, passed to `shell(hero_html=...)`). Track counts come
from the course data; a new track needs an icon in `TRACK_ICONS` and a short name in `build_academy()`.
**Larger reading type (Nov 25 2026, Dr. Rivero):** `tools/academy/apply_type_scale.py` (run by `publish_academy.py`
after every publish) puts `<style id="academy-type">` last in each academy page's head: CSS zoom 1.125 on main, the
pre-main callouts, glossary, references and related guides (1.09 on phones; hero subtitle/meta 1.12/1.08), page title h1 46 px (31 px on phones), not on the
header, nav strip, floating buttons or rail. The same block colors plain text links (`a` without a class) with the site teal (`var(--teal)`, lighter in dark mode) at zero specificity, so no Academy page shows browser-blue links (Dec 1 2026). Academy CSS is px-based, so zoom is the one-rule scale; adjust it there.
**Hero tiles color-coded by track family (Nov 25 2026, Dr. Rivero):** `tools/academy/apply_track_colors.py` (run by
`publish_academy.py`) tags each landing hero tile `data-family` (nursing teal, physicians navy, technicians orange,
ancillary green, administrative purple: the share-card palette), read from the landing page's own Tracks section h3s;
untracked nursing subtracks fall back to nursing. Adds `<style id="academy-track-colors">` and regroups the tiles
into one column per family (`.acad-cols` > `.acad-col` with a heading and count; Dr. Rivero: "5 columns, each column a
track"); the columns stay inside the hero text width (Dr. Rivero chose "fit within text width": compact type; each tile's icon sits as a faint watermark at the lower right, opacity .16 light / .2 dark; on desktop the five columns fill the hero width in equal fractions, with tile type (clamp + cqi) and the watermark icon (30% of the tile) sized relative to the column width, not fixed px; the hero container is 1040 px, so its text starts about 40 px outside the body text margins, like guides/index);
≤ 900px the families stack, tiles two to a row. Long "A/B" titles get `<wbr>` after the slash.
**Hero subtitle (Nov 25 2026, Dr. Rivero):** "Free, structured training built around every role in kidney care", a `<p class="hero-tagline">` right after the h1, inserted by the same patcher (`TAGLINE` in `apply_track_colors.py`; edit it there). `assets/share-buttons.js` anchors its icon row after a `.hero-tagline` that directly follows the h1, so Share sits below the subtitle.
**Share card counts (Nov 25 2026):** the landing share card's stats line (images/og/academy/academy-index.jpg) is read from
the landing page's stat chips by `build_academy_og.py` (`landing_stats()`); after adding a track or modules, rebuild it:
`python3 build_academy_og.py --art images/academy/og-art --only academy-index`. The blank tablet in that art carries a QR code to
/academy/ (`QR_SCREENS` in the script: screen box measured on this art; new art needs a new box).
**Related Guides thumbnails (Nov 25 2026):** every card in an academy page's Related Guides block shows a thumbnail
(`images/<linked-stem>-rg-thumb.webp`). After adding a course or module, run `python3 generate_rg_thumbs.py` (covers
academy/*.html: own vignette hero, else og:image, else the course home's image; per-page fixes in `SOURCE_OVERRIDES`)
and then `python3 patch_rg_card_thumbs.py` (adds the thumbs to existing cards; the generators pick them up on rebuild).
**Highlights & Notes (Nov 25 2026, Dr. Rivero):** learners select text in a module to highlight it (yellow, green, blue, pink) or attach a note; a "My notes" button (orange, top of the left floating stack) opens a drawer listing the page's notes by section, links to other modules with notes, and offers Export (.md), Print / PDF, Back up all (JSON), Restore and Delete. Notes live in localStorage only (`rcm-notes:<path>` keys; no account, no network), re-anchored on load by quote + 40-char prefix/suffix; a passage changed by a rebuild shows as a kept "orphan" in the drawer. Source `assets/academy-notes.js` (edit this), fingerprinted by `tools/academy/apply_notes.py` (run by `publish_academy.py`) into `assets/academy-notes.<hash>.js`, cached immutable by `_headers`; never link the unhashed file. **Rollout:** every academy page (`PILOT = None` in apply_notes.py, after a POD Module 1 pilot); set `PILOT` to a set of file names to limit it. **Bookmarks and Resume (Nov 25 2026, Dr. Rivero), same script:** a ribbon button on every `section[id]` h2/h3 bookmarks that section (stored as `bm` in the same `rcm-notes:<path>` record; listed at the top of the drawer, now "My notes & bookmarks"; included in Back up / Restore). The reading position is saved while scrolling (`rcm-pos:<path>`: a text anchor + %, not a pixel offset, so it survives layout changes); reopening a module between 5% and 97% offers "Pick up where you left off" (never auto-scrolls), and the landing page and track hubs (file names without `-NN-`, not final exams or trainers) offer "Continue" for the last module read (`rcm-last`, 60 days), which opens it at `#rcm-resume`. Module pages are file names containing `-NN-`. Tapping × on either prompt marks that spot `dismissed` (not offered again until the learner reads further), and the drawer's **Forget where I left off** clears every `rcm-pos:*` key and `rcm-last` (Dr. Rivero, Nov 25 2026: deleting notes and bookmarks did not stop the prompt).
**Schola, the Academy app (Nov 25 2026, Dr. Rivero: name "Schola", Latin for school; "per track + Download all"):** installable, offline web app with scope `/academy/`. `tools/academy/build_schola.py` (run by `publish_academy.py` and the `sitemap` workflow, after every other patcher) writes `academy/schola.webmanifest`, `academy/schola-sw.js` (worker: pages network-first with a 4 s fallback to the saved copy, else a recently opened copy, else a "not saved yet" page; figures/scripts saved-copy-first, and with no signal a large figure falls back to its saved small copy) and `academy/schola-offline.json` (`files` [path, hash, bytes], `shared` = landing page + scripts + theme files + icons, `tracks` [{id, title, pages, bytes, h, files}], `small` large->small figure map). A track = its hub, modules, final exam and trainer (longest hub-name prefix). Only the figure a phone displays is saved: the smallest `<picture>`/`srcset` candidate (WebP `<picture>` PNG fallbacks are never fetched, so never saved): about 4-46 MB a track, about 263 MB for everything, no new files on the site. `assets/schola.js` (fingerprinted and tagged on every academy page by `apply_notes.py`, which also puts the `<!-- SCHOLA-HEAD -->` manifest / Home Screen icon block in every academy head in place of `/site.webmanifest` and `/apple-touch-icon.png`) draws the landing panel `#schola` as a LEFT DRAWER (Dr. Rivero, Nov 25 2026: not the first thing you see when scrolling), opened by a navy "Schola" tab on the left edge (a round icon button above the notes pen on phones ≤ 640 px) or by `/academy/#schola` (the hub card's install link), closed by ×, the scrim or Esc; while a download runs the tab shows "Saving N%". The drawer holds (a "Study tools in every module" explainer for highlights and notes, bookmarks, resume and offline; Install / iPhone-iPad steps; Download all; per-track Save, Update, Remove; storage used) and a "Save this track" card at the top of every track hub; it downloads into the `schola-saved` cache with an `X-RCM-Hash` header per file (updates and resumes fetch only changed or missing files) and keeps saved-track state in localStorage `schola-state`. In the installed app it adds a bottom bar (Back, Academy, Track) and lifts the floating buttons above it. Icons: `images/app/schola-*.png` (`tools/academy/make_schola_icons.py`: cream open book with a gold ribbon on navy). `_headers`: worker and offline list `no-cache`, `assets/schola.*` immutable. Notes, bookmarks and resume work offline (localStorage); on iPhone/iPad the Home Screen app has storage separate from Safari.
**Module pager, "editorial" (Nov 27 2026, Dr. Rivero chose it over teal cards):** `tools/academy/apply_pager.py` (run by `publish_academy.py`; `--check` exits 1 when stale) rewrites each module page's generator `<div class="nc-nextprev">` into a module rail (one segment per module in the track, earlier ones teal, this one orange; "Module N of T" / "K modules to go" / "Last module"), a navy rule, a quiet previous link, and a next link with a large teal module numeral (a check mark for "Series complete" / "Finish") and an orange "Continue" underline on hover. Keeps the `nc-nextprev` / `nc-np` classes (print hiding, Listen skip list); the row is a `div role="navigation"`, not `<nav>`. CSS is `<style id="academy-pager">` in each head, colored by page variables so Light, Dim, Dark and E-paper follow. Track size = files `<prefix>-NN-*.html`.
**Print moved off the floating stack (Nov 25 2026, Dr. Rivero):** `academy-notes.js` hides the floating `.print-btn` on every academy page; printing is **Print this module** (first button in the My notes & bookmarks drawer, next to Print my notes) and **Print** in the Schola app bar (the installed app has no browser menu, so it needs its own print button). The bottom-left of an academy page now holds only the notes pen (plus the Schola button on the landing page on phones).
**No Symptom Checker in the Academy (Nov 25 2026, Dr. Rivero):** the floating Symptom Checker is a patient tool, so `tools/academy/strip_symptom_widget.py` (run by `publish_academy.py`) removes its script tag from every academy page after each publish (the shared patch pipeline adds it while the pages are still in guides/). Never add it back to academy pages.
**Listen (read aloud):** `assets/academy-listen.js` is the shared source for Academy, guides and Journal Club. Sitewide, only the synthetic Piper voices Lessac and Ryan are permitted (Dr. Rivero, December 5, 2026). No browser/device voice option or fallback is allowed. Default to Lessac, retain a saved Ryan selection, and migrate legacy device voice preferences to Lessac. Cancelling the one-time download, unsupported browsers or repeated synthesis failure pauses at the saved sentence. Retry a failed sentence once using the same synthetic voice. Build with `tools/academy/apply_listen.py` and `tools/journal_club/apply_study_tools.py --no-index`, then refresh Schola and Paratus offline manifests. Retain all existing reading, highlighting, figure, speed and resume controls.

**Pronunciation dictionary (Dec 4 2026, Dr. Rivero: the reader said "syncope" wrong; it is SING-kuh-pee, /ˈsɪŋ.kə.pi/):** one site-wide medical pronunciation dictionary for every Listen reader (Academy modules, guides, Journal Club). Files: `data/pronunciation-house.json` (hand-curated, EDIT THIS; house entries win), `data/pronunciation/telnyx-medical-pronunciations.csv` (Telnyx open medical pronunciation dictionary, CC BY 4.0, vendored unmodified; credit in `data/pronunciation/NOTICE.md` + `LICENSE-DATA.txt`, in the bundled script header, and on the Academy landing page's "Choose a voice" study-tools card), `data/pronunciation/espeak-cache.json` (what espeak-ng says for each word), `data/pronunciation-lexicon.json` (GENERATED by `tools/tts/build_lexicon.py`; never hand-edit). Runtime `assets/tts-lexicon.js` (edit this) is bundled in front of `academy-listen.js` by `apply_listen.py` and by `tools/journal_club/apply_study_tools.py`, with the compact data written into its `"__RCM_TTS_LEXICON__"` placeholder by `tools/tts/lexicon.py`: the dictionary lives inside the fingerprinted player script, so `_headers` needs no new rule (immutable with the bundle) and Schola/Paratus save it offline with the player. **Only the spoken text changes, at the moment a sentence is spoken** (`sayDevice()` in `speakNext()` / `speakDeviceOnce()`, `sayPiper()` in `synthAt()`); `build()`, `items[].parts`, the sentence spans and both highlights are computed from the page text and never see the dictionary, so the highlight stays on the real words. Matching is whole-word (never inside another word), case-insensitive except entries marked `case` (acronyms), plus a plain plural/possessive unless `plural: false` ("syncopal" and "edematous" are their own entries). Per engine: **device voices** speak the entry's `say` respelling (lowercase with hyphens, e.g. `sing-kuh-pee`; acronyms as dotted letters, e.g. `A.K.I`, never "E.G." which voices read as "for example"); **natural Piper voices** get the entry's `ipa` (espeak-ng style: stress mark right before the vowel, `ɹ`, `ɚ`, `iː`) as phonemes: `assets/academy-piper-worker.js` `splice()` turns IPA parts into ids through the voice's own `phoneme_id_map` (Piper's own "[[ raw phonemes ]]" method) and phonemizes the text around them with espeak-ng; a symbol the voice does not know falls back to the text. The build uses `ipa` for Piper only where espeak-ng would say the word differently (`skeleton()` comparison), and `say` text for Piper only where it phonemizes differently from the word, because a respelling can only make a correct voice worse. Telnyx import: drug, clinical and anatomical terms that occur on the site (never their acronyms: PD = Parkinson disease, HD = Huntington disease there); their IPA (converted by `to_espeak()`) for Piper where espeak differs; their respelling for device voices only when Telnyx measured it HELPS; questionable entries listed in `TELNYX_SKIP`. Units without a number (`mg/dL`, `µmol/L`, `mL/min/1.73 m²` ...) are entries; units after a number are still spoken by `UNIT` in `speakable()` first, so nothing is said twice. **Add a word:** add `{"term": "...", "ipa": "...", "say": "...", "cat": "..."}` to `langs.en` in the house file (standard American pronunciation; leave out anything uncertain and ask Dr. Rivero), then `python3 tools/tts/build_lexicon.py` (`--report` lists what each engine will say, `--check` exits 1 when stale; with `pip install piper-tts` it asks espeak-ng live, else it uses the cache and applies a new word's IPA unconditionally), then `python3 tools/academy/apply_listen.py && python3 tools/journal_club/apply_study_tools.py && python3 tools/academy/build_schola.py && python3 tools/academy/build_paratus.py`. `langs.tl` / `ceb` / `kap` exist and are empty (the readers are English only today); the player picks the list by `<html lang>`. Tests: `node tests/tts_lexicon.test.cjs [<piper-wasm build dir>]` (matching, plurals, units, case, IPA splice; with `npm pack @diffusionstudio/piper-wasm` unpacked, the real espeak-ng phonemizer) and `python3 tests/tts_listen_playwright.py` (Chromium, a recorder in place of the device voice: the voice gets "sing-kuh-pee", the highlight covers "syncope", the page text is unchanged). Nobody can hear the voices in the build sandbox: listen on a phone after changes.
**Certificate of completion (Nov 27 2026, Dr. Rivero; Bernard Cruz's suggestion):** on an end-of-course examination, a pass (80%, or the page's own "Passed" verdict) opens a "Congratulations!" panel (medal, confetti burst; no confetti for reduced motion or E-paper) under the result; the learner types the name to print, can tick an optional preceptor sign-off line, and the browser draws an A4-landscape certificate (canvas: guilloche border and rosette, serif title, gold seal): name, track (last breadcrumb link), N-module course with "an estimated N minutes of study" (module words at 200 wpm + 40 min exam, nearest half hour, written by the patcher as `data-study-min` on the script tag), score and %, time on the exam (first answer to Check answers), "with Distinction" at 95% (38/40) or better, date (American style), certificate code and QR. Save image (share sheet on phones) or Print / save as PDF. States "Not CPD-accredited" and preceptor sign-off; the optional preceptor line is blank, for a hand signature on the printed copy (never typed, never stored).
**Module gate (Dr. Rivero chose "pass every module quiz", Nov 27 2026):** the certificate unlocks only when every module quiz of the track has been passed on the same device (its own `data-pass`, else 80%, never on a "Not yet passed" verdict) AND the examination is passed. `assets/academy-progress.js` (fingerprinted and tagged on every module page of a track with a final exam by the same patcher) records each module's best quiz result in localStorage `rcm-cert-progress` `{track:{NN:{s,t,p,d}, _exam:{s,t,d,m}}}` and imports results the course scripts already remembered (`rcm-course-<course>-progress` / `<html data-nc-store>`). The exam page shows a "Certificate checklist" (module list JSON `#rcm-cert-modules`, written by the patcher from each module's h1) above the form; a pass with modules missing shows "You passed the examination" plus the modules still to pass; the exam pass is saved, so returning later (or from another tab) unlocks the certificate. The server refuses a registration whose `modules_passed` is below the module count and stores it; /verify shows "all N module quizzes passed". Device-local and not tamper-proof (no login): it makes the full course the required path, not a proof.
**Packets (Nov 27 2026, Dr. Rivero):** the completion packet is two A4-landscape pages shown, saved and printed together: the certificate and a "Record of Module Results" (`drawRecord(..., "complete")`: name, track, study minutes, N of N module quizzes passed, exam score/date/minutes, one row per module with best quiz score and the date passed, two columns beyond 16 modules, certificate code and QR). The incomplete packet is a single "Progress Record" page (`drawRecord(..., "progress")`: orange "IN PROGRESS · NOT A CERTIFICATE" tag, diagonal NOT A CERTIFICATE watermark, rows marked passed / not yet passed / not taken, no code or QR, never registered), made from the checklist ("Print a progress record") or from the locked panel after an exam pass.
**Instructions on every final exam (Nov 27 2026, Dr. Rivero):** the same patcher puts a "How to get your certificate of completion" section (`#certificate`, between CERT-HOWTO markers, with its own small `<style>`) just before the section holding `#nc-quiz`: six steps (pass all N module quizzes, same device and browser, pass the exam, type the name, save or print the two-page packet, be online for the QR) plus a note on the progress record, CPD and removal. Edit `howto()` in `tools/academy/apply_certificate.py`.
**Timed examination (Nov 27 2026, Dr. Rivero):** every final exam is timed at one minute per drawn question. The questions stay hidden (`form.rcm-x-locked`) behind a "Timed examination" card until **Start the examination**; a fixed pill (`.rcm-x-bar`) counts down with answered/total, amber at 5 min, red at 1 min. At 0, each unanswered question gets a "No answer (time ran out)" option (`.rcm-x-none`, data-correct 0) and the form is submitted, so the course script grades it. Only the FIRST check of a drawn set counts for the certificate; "Try these again" is marked a practice attempt; "New set of questions" relocks for a new timed attempt; reloading draws a new set. Exam minutes = Start to Check answers, capped at the limit.
**Actual time on modules (Nov 27 2026, Dr. Rivero):** `academy-progress.js` also counts active seconds per module page in localStorage `rcm-cert-time` `{track:{NN:sec}}` (5 s ticks while visible and with input in the last 2 minutes, or while Listen is speaking/playing, even with the screen locked; gaps over 30 s never count). The Record of Module Results and the Progress Record show a TIME column and "time on module pages" next to the estimate; registration sends `active_min` (stored, shown on /verify as "Time on module pages").
**Personal Study Record (Nov 27 2026, Dr. Rivero: "similar to the Progress Record", not called a certificate):** every track hub gets a "Personal study record" section (`#study-record`, between STUDY-RECORD markers, right after `#assessment`; nav pill "Study record" after Assessment) showing quizzes passed, exam result, checklists signed off and active time, a module table with an editable sign-off date per module, a name box and **Make my study record**: one A4-PORTRAIT canvas page (teal "SELF-STUDY RECORD · NOT A CERTIFICATE" tag, faint NOT A CERTIFICATE watermark, learner, date printed, track, four summary boxes, one row per module with TIME / QUIZ / PASSED ON / CHECKLIST SIGN-OFF, a blank "Reviewed by the head nurse, preceptor or supervisor" name/signature/date box, disclaimer footer). Print or save as PDF, or Save image; no code, no QR, never registered, nothing sent. Every module page with a `#skills` or `#competencies` section gets a "Preceptor sign-off for your study record" date box at the end of that section (inside a `<form>` so Listen skips it). Data: reads `rcm-cert-progress`, `rcm-cert-time` and the course's own store (`store` in the JSON: `<html data-nc-store>`, else `rcm-course-<data-course>-progress`, else `rcm-nursing-progress`); writes only `rcm-skills` `{track:{NN:"YYYY-MM-DD"}}` (no future dates); the typed name is kept in sessionStorage for the visit only. Hub data `#rcm-study-modules` = `{track, name (.nc-cur), store, exam, modules:[[NN, title, file, hasChecklist, data-pass]]}`. Source `assets/academy-study-record.js` (edit this), fingerprinted and tagged by `tools/academy/apply_study_record.py` (run by `publish_academy.py` right after apply_certificate.py; idempotent), immutable in `_headers`.
**Placement pre-test (Nov 27 2026, Dr. Rivero: "a transferee with 5 years of HD experience takes a pre-test and is shown only the modules they need"; mastery 80%; always-required list proposed by Claude):** `tools/academy/apply_placement.py` (run by `publish_academy.py` after apply_study_record.py; idempotent) writes `academy/<track>-pretest.html` for every track (noindex; built on the hub's head, header and footer; holds every testable module's self-assessment bank as JSON `#rcm-pt-data`, harvested from the module pages, so it works offline; Schola saves it with its track: `build_schola.py` does not treat `-pretest.html` as a hub; `apply_review.py` `wanted()` skips it so the shift drill never interrupts the test), puts a "Placement pre-test" section (`#pretest`, PRETEST markers, nav pill "Pre-test" after "Start here") right after `#start` on each hub with `#rcm-pt-hub` JSON, and tags every module page with the script (`data-track`, `data-mod`). Settings in `data/academy-placement.json` (edit this): `mastery` 0.8, `per_module` 5 questions drawn at random from the module's bank (fewer if the bank is smaller), `retake_hours` 24 (a module below mastery can be retaken after that), `always` = modules no one can place out of per track, each tagged with a category whose reason the learner sees (orientation, infection prevention, emergencies, water/machine safety, medication safety, safeguarding, privacy, capstone). Flow: tick modules (all testable ones by default), one module per screen, no feedback until scored, each result saved at once (`Stop here` keeps progress); results page shows Optional (placed out) / Study / Required / Not tested per module, "Review my answers" with rationales, "Start with Module N", test more or retake eligible modules, Print my result (with a head nurse sign-off line), Start over. Hub: result summary + Optional / Study / Required chips on the module cards. Module page: a banner under the hero meta when placed out (reading optional, link to `#quiz`) or on the study path. **The certificate gate is unchanged**: placing out never counts as a module quiz pass. Data in localStorage `rcm-placement` `{track:{mods:{NN:{s,t,m,at,q,a}}}}`; nothing sent. Source `assets/academy-placement.js` (edit this), fingerprinted as `academy-placement.<hash>.js` (immutable in `_headers`).
**Verification (Dr. Rivero chose "show name + details"):** "Make my certificate" registers it at `POST /api/certs` (Pages Function `functions/api/certs.js`, shared code `functions-lib/certs.js`; same D1 binding `REVIEWS_DB`, table `certificates`, created on first request; Turnstile as for reviews; 10 per hashed connection per day; the same name/exam/day/score reuses its code). The server issues the code `RCA-<track initials>-<yymmdd>-<8 random hex>` and the Manila date; the QR opens `/verify?c=<code>` (`verify.html`, hand-written, noindex), which shows name, track, date, modules, score, exam minutes and study time, or "revoked" / "not found", and says it confirms issue by the site, not who sat the exam (the exam is scored in the browser). Admin: `GET/POST /api/certs/admin` with the reviews admin key (revoke / restore / delete; delete = a learner's request to erase their name). The **Certificates** tab on `/review-admin` (same key) lists them newest first, searches by name or code, and has Open verify page / Revoke / Restore / Delete. Offline or when registration fails, the learner still gets an unregistered copy (local SHA-256 code, no QR, "Not registered for online verification"). Source `assets/academy-certificate.js` (edit this), bundled after `assets/vendor/qrcode-generator.js` (qrcode-generator 1.4.4, MIT) by `tools/academy/apply_certificate.py` (run by `publish_academy.py`) into `assets/academy-certificate.<hash>.js` (immutable in `_headers`), tagged on `*-final-exam.html`, or only the pages in `PILOT` (pilot: hemodialysis-technician-final-exam.html). Local test: Playwright needs `serviceWorkers:'block'` (Schola's worker hides `/api` routes from page.route).
**Interactive branching cases (Nov 27 2026, Dr. Rivero; pilot: POD Modules 13, 16, 18):** a decision-by-decision case with a
bedside monitor (vitals, extra readings, a drawn rhythm strip: normal / peaked / st / irregular / wide) in a section `#sim`
("Interactive case", nav pill before Skills checklist), placed just before `#skills` (else `#quiz`). Data: one JSON per case in
`data/academy-cases/` (schema in the docstring of `tools/academy/apply_cases.py`; choices graded best / ok / poor / harmful,
each with feedback, optional `then` consequence and `vitals`). Every decision node sits on every path (weaker choices show
their consequence and rejoin), so each run scores the same N decisions; first choice per node is scored (best 2, ok 1), after a
weaker choice the learner can "Try another option" (practice) or carry on. Best score per case in localStorage
`rcm-case:<id>`; nothing sent anywhere. Source `assets/academy-cases.js` (edit this), fingerprinted and tagged by
`apply_cases.py` (run by `publish_academy.py`; validates the JSON and stops on errors). Listen skips `#sim` with a spoken note.
Clinical content follows the module text, defers to the unit protocol and the attending nephrologist, and needs Dr. Rivero's
sign-off. Add a case: write the JSON with `"page"` = the module file name, run the patcher.
**Review deck (spaced repetition, Nov 27 2026, Dr. Rivero):** `assets/academy-review.js` (edit this; fingerprinted and tagged
by `tools/academy/apply_review.py`, run by `publish_academy.py`, on every page with `#nc-quiz`, the landing page and the deck
page). After "Check answers" on any module quiz or final exam, each missed question is copied (stem, options, rationale) into
localStorage `rcm-review` and scheduled in five Leitner boxes (1, 3, 7, 14, 30 days; past box 5 = learned, removed); a right
answer to a due deck card in a module quiz also promotes it. `academy/review-deck.html` (generated by the same patcher from the
landing page's head, header and footer; noindex; shared in Schola via `SHARED_PAGES` in `build_schola.py`) runs a 5-question
"shift drill" or up to 10 due cards, shows boxes, manage / remove / back up / restore / clear. The landing page shows a
"due today" card when anything is due. Not recorded for the certificate.
**Same event, every role (team drill, Nov 27 2026, Dr. Rivero):** `academy/same-event-every-role.html` follows one HD event phase by phase (Recognize 0–2 min, Respond 2–10 min, Stabilize or escalate 10–30 min, After the shift) through four roles: Hemodialysis Nurse, Physician-on-Duty, Technician (Dialysis Technician for intradialytic hypotension, Water Treatment Technician for the chlorine breakthrough) and Head Nurse, with handoff (amber) and stop-and-call (red; "per unit protocol, but always ask the Attending Nephrologist for guidance") flags, "Where it breaks" cards, debrief questions, links to the matching modules, and a "Running it as a team drill" huddle note. Content: `data/academy-drills/same-event.json` (edit this; thresholds must match the modules: total chlorine 0.1 mg/L worker-then-polisher as in Water Treatment Module 4, IDH as in POD Module 13). `tools/academy/apply_cross_role.py` (run by `publish_academy.py` before apply_review.py; idempotent; validates role ids and link targets) builds the page from the landing page's head, header and footer as fully rendered HTML (a side-by-side table on desktop, one stack per role on phones; inline script switches event and view, deep links `?event=idh|water&role=nurse|pod|tech|hn`), adds a "Team drill" section and nav pill on the landing page after Study tools (CROSS-ROLE markers) and a teal callout before the qualifications box on the five applicable hubs (CROSS-ROLE-HUB markers; `HUBS` in the script). Saved offline by Schola (`SHARED_PAGES`). Add an event: append to `events` in the JSON. Clinical content needs Dr. Rivero's sign-off.
**Start-of-shift drill (Nov 27 2026, Dr. Rivero):** the same script, now tagged on EVERY academy page (hubs and trainers
too; `wanted()` in apply_review.py), serves the five most overdue cards in a dialog (`.rcm-sd`, z-index 100010, above the
resume prompt and notes drawer; bottom sheet on phones) on the first Academy page opened in a new shift: 8 h or more
since the last offer (`SHIFT_GAP`), at least one card due, never on final exams, the deck page or print. The offer time
is claimed before drawing, so a second tab does not repeat it. "Not this shift" / × / Esc / scrim wait for the next
shift; "Stop these pop-ups" turns it off; the deck page has a checkbox to turn it back on. State in localStorage
`rcm-review-shift` `{at, off}` (device setting, not in the deck backup). Drill engine `makeDrill(root, opts)` is shared
by the deck page and the dialog.
**Preceptor sign-off on the learner's device (Nov 27 2026, Dr. Rivero):** every skills checklist can be completed on the learner's phone instead of only on paper. Each checklist gets a panel; the learner hands the phone over, the preceptor taps **Preceptor: start sign-off**, enters initials (2+ letters) and the date (default today, no future dates), ticks "I am the preceptor and I am observing this learner", then taps a rating per step: each tap is stamped with those initials and that date (tap again to clear). **Sign off checklist** is refused until every `.tc-crit` step has the passing rating (lists the ones left); other unpassed steps stay on the record as rated; optional learner name; signing locks the checklist (**Reopen** in preceptor mode unlocks it, ratings kept). Preceptor mode ends on **Done: hand back to learner** or after 15 min without a tap. The learner can Print record (one-checklist printout: step, rating, initials, date, signature lines), Share / Copy as text, or Clear. Recognized: module `ul.nc-check` (Satisfactory / Needs practice / Not observed when the section mentions "satisfactory", else Signed off / Needs practice), and tables `table.nc-sign`, with `tr.nc-sign`, or with "(date, initials)" header columns whose scale is Satisfactory/Needs practice/Not observed, Done/Not done, numeric (OT-PT 0/1/2, pass = top score), or date-and-initials stamp columns plus a comments column (nursing educator competency tables); other tables are left alone. Storage: localStorage `rcm-skills:<track>/<NN>|<scale>` (module page and the trainer page's "Module N" table share one record; steps matched by wording, near-identical wording matched silently), else `rcm-skills:<page>#<heading>|<scale>`. **Linked to the Personal Study Record:** a sign-off writes its date into `rcm-skills` `{track:{NN:date}}` (and the module's "Preceptor sign-off for your study record" date box); Reopen / Clear remove it only if it is still that date. Nothing sent anywhere; works offline in Schola. Device-local and not tamper-proof: the panel says the unit's competency form is the authority. Source `assets/academy-skills.js` (edit this), fingerprinted and tagged by `tools/academy/apply_skills.py` (run by `publish_academy.py`; `PILOT` limits pages) into `assets/academy-skills.<hash>.js` (immutable in `_headers`). UI carries `rcm-sk-ui rcn-ui` so Notes ignores it, and Listen excludes `.rcm-sk-ui`.
**Emergency quick cards (Nov 27 2026, Dr. Rivero; expanded to 14 cards the same day):** `academy/emergency-cards.html` (generated by `tools/academy/apply_emergency_cards.py`, run by `publish_academy.py` after apply_review.py; built on the landing page's head, header and footer, all card CSS and script inline, so it works without JavaScript and from one saved file). Cards 1 **Code during hemodialysis** (`#code`) and 2 **Blood leak alarm** (`#leak`) are hand-written HTML in the script (`CODE_CARD` / `LEAK_CARD`); cards 3 to 14 (`#hypotension`, `#access-bleeding`, `#air-embolism`, `#hemolysis`, `#anaphylaxis`, `#chest-pain`, `#arrhythmia`, `#hyperkalemia`, `#hypoglycemia`, `#seizure`, `#stroke`, `#fever-rigors`) are data in `tools/academy/emergency_cards_data.py` (recognition cue, 5 to 7 steps as (role, html, at-the-same-time), one "Critical" warning visible outside the fold, a details fold with seven fixed headings: other causes, monitoring, circuit, return the blood?, escalation, restart, records; Learn-it lessons; source keys). **No drug doses on cards 3 to 14** ("per the unit's protocol / order set"); card 1 keeps only the AHA 2025 epinephrine and amiodarone doses (the hyperkalemia doses were removed Nov 27 2026; AHA 2025 and ERC 2021 disagree on calcium and bicarbonate in arrest, and the card says so). References: `data/academy-emergency-cards-refs.json` (APA 7, PubMed-verified; the build stops on an unknown key or a missing lesson file). **Review status is data:** `REVIEW` in the data file; a card without a reviewed entry shows a white "DRAFT · Clinical review required" badge and a "draft" tag in the card index; set `{"status": "reviewed", "by": ..., "date": ...}` only on Dr. Rivero's documented sign-off. **All 14 cards signed off by Dr. Rivero on November 28, 2026** (at his request the reviewed badge reads "Validate against your own unit protocols", with no name or date); a new card starts as a draft again. Page: a card index in four groups, a "Circuit words used on every card" glossary (stop UF / stop the blood pump / clamp / return the blood / disconnect / end the treatment), each card with a status line and a Sources line linking `#ref-<key>`. Offline: listed in `SHARED_PAGES` in `build_schola.py`, and its own **Save for offline use** button saves just this page into `schola-saved` with its manifest hash. **Print cards**: each card starts an A4 page, steps never split, details and the glossary open, light colors even from Dark mode. The landing page no longer carries a callout for them (Nov 28 2026, Dr. Rivero: it took the focus away); they open from the red "Emergency" drawer tab on the left edge, above the Schola tab (built by `tools/academy/apply_resus_lab.py`, EMERGENCY-READINESS markers, with the Resuscitation Lab, Disaster Preparedness and both practice pages) and a link box before `#skills`/`#quiz` in the 26 modules in `MODULE_LINKS` (EQC-LINK markers). Review packet with topic map, evidence matrix, unit decisions, six second-release briefs and the validation report: `tools/academy/EMERGENCY_CARDS_REVIEW.md`. **Schola worker fix (same day):** a request made with `cache: 'no-cache' | 'reload' | 'no-store'` (Schola Save/Update downloads, the cards' Update saved copy) now goes to the network first; before, the worker answered it from the saved copy, so updates re-saved stale files under the new hash.
**Resuscitation Lab second display (`resuscitation-lab-practice.html?display=1`, Nov 28 2026, Dr. Rivero):** a bedside-monitor screen driven by the Megacode recorder: lead II ECG over an SpO₂ pleth trace (cyan) and a capnogram (yellow, 0–50 mmHg scale, one breath per respiratory rate; flat with NO CO₂ SENSOR when EtCO₂ is "—"), HR / NIBP / SpO₂ / EtCO₂ (with RR) boxes, in that order, colored by simulation alarm limits (EtCO₂ yellow outside 30–50, red below 20 or above 60; RR yellow outside 8–30), optional defibrillator (energy, Sync, Charge, Shock), Full screen. Rhythm presets fill EtCO₂ and RR too (arrest rhythms assume CPR with an advanced airway: EtCO₂ 8–12, RR 10; ROSC steps in the sample playlists jump to 40). Changing the rhythm continues the sweep from where it is (no restart at the left edge). The Live view is a fixed 1280 × 720 frame scaled to the panel width. The pleth follows each QRS by about 0.2 s, its height falls with systolic pressure, and it goes flat with "NO PULSE" in VF/asystole or when SpO₂ is entered as "--" (use that for PEA). Both traces use a fixed pixel gain (`ECG_GAIN` / `PL_GAIN` in `Strip()`, `assets/academy-resus-lab.js`) and are redrawn at the canvas size on every resize, so full screen or a tall screen never stretches the waves. Built by `tools/academy/apply_resus_lab.py` (CSS `.rl-mon2` / `.m-*`). Choosing a rhythm in the form fills typical teaching values (`PRESET`), sent only on Update display; rhythms include PEA, Long QT (sinus; alarm "QTc HIGH") and Torsades de pointes (continuous twisting polymorphic VT; Sync refuses it, as for VF/asystole). With Sync on, a white ▼ sense marker sits over each detected R wave (none in VF, asystole or torsades). "Show the label" toggle; "Beep" button: QRS (default; beeps in PEA, silent in VF/asystole) / pulse ox (pitch falls with SpO₂, silent without a pulse) / off; louder Sync and Shock sounds through a compressor; "Tap for sound" until the first touch. `assets/academy-cases.js` draws `longqt` and `torsades` too. "Rhythm after the next shock" (form): when a shock is delivered on the display, the rhythm changes to that rhythm's preset values ~2 s later (once the shock artifact settles), the form follows (`fromShock` message), and the choice resets to "No change" after one shock. VF is drawn as a chaotic waveform (independently wandering components, no regular swell or polarity flip) so it is distinct from torsades. Monomorphic VT ("wide" at 120/min or faster) is a run of identical rounded domes with a sharp downstroke and no P waves; AF has a visible fibrillatory baseline. Beat-pattern rhythms (Nov 28 2026) use `beatPlan()` in `assets/academy-resus-lab.js`: first-degree AV block, Mobitz I (4:3 Wenckebach), Mobitz II (4:3, fixed PR), complete AV block (independent P waves at 80, wide escape at the set rate), sinus with PVCs (every fifth beat, compensatory pause, weak pleth pulse) and ventricular bigeminy; the "Electrical rate" is the ventricular rate. The case-monitor engine (`academy-cases.js`) does not draw these patterned rhythms yet. **Rhythm playlist** (form): steps captured from the form ("Add current settings"), each with an optional "After a shock" target step; Go / Previous / Next or keys 1–9, N, P (not while typing); the dropdown "Rhythm after the next shock" also lists playlist steps (`step:<id>`, sent as `afterShockState`), and after a shock the facilitator page re-arms the new step's own transition, so chains run (VF → shock → VF → shock → ROSC). Seven sample playlists (`SAMPLE_LISTS`); the first loads on first use; saved playlists in localStorage `rcm-resus-playlists`, working list `rcm-resus-playlist`. **Live view**: a scaled iframe of `?display=1&thumb=1` (silent, no controls; Hide/Show remembered in `rcm-resus-thumb`) beside the form preview. The defibrillator panel is drawn at 200% (`zoom:2`, 140% on phones; status on its own row, controls in order on the next). Note: re-running `apply_resus_lab.py` rewrites the practice page without the Academy search tag; run `tools/academy/apply_search.py --no-index` after it.
**Cartoon explainers (Nov 28 2026, Dr. Rivero):** **Thumbnail card + video lightbox (Nov 28 2026, Dr. Rivero: "a small-sized thumbnail which zooms in when touched and plays full width ... like the lightbox for images"):** every embedded explainer is now one compact card from `explainer_embed.py` (repo root; `VIDEOS` holds path, title, length, accent): poster with a play button and the length, title, "Cartoon explainer · N", Share and a folded transcript; a `div.xpl`, not a `<figure>`, so the image lightbox and the rail Graphics gallery ignore it. The thumbnail is a link to `/watch/<name>` (no-JavaScript fallback); with JavaScript it opens `#vid-lb`, styled like the image lightbox, the video zooming out of the thumbnail and playing full width (100vw on phones, up to 1280 px), title + Share under it; closes on ×, a tap outside, Esc or Back. Inline `<style id="xpl-css">` + `<script id="xpl-js">` (`ASSETS`, guarded, delegated clicks). Used by `generate_drug_pages.py` (`explainer()`), `build_calc_app.py` (`XPL`), `apply_resus_lab.py` (`paratus_xpl()`, and `ASSETS` after `{CSS}` on the practice page), and `assets/academy-resus-lab.js` writes the Megacode card with the same markup (paste `explainer_embed.card("megacode-shared-monitor")` there when it changes). Dark rules use `[data-theme~="dark"]` (Dim follows them too since Dec 1 2026). A new explainer: add it to `VIDEOS` and call `embed(name)`. The Disaster Drills lab (`academy/disaster-preparedness-practice.html`) has "How to run the Disaster Drills" (1 min 38 s, female guide, Lessac voice) in its "Start here" section, after the intro paragraph (`disaster_practice_main()` in `apply_resus_lab.py`; video `videos/academy/disaster-drills-explainer.mp4`; sources `tools/academy/explainers/disaster-drills/`; watch page `/watch/disaster-drills`; Dr. Rivero, Nov 29 2026). The older notes below describe the full inline players these replaced. Players are never collapsed, carry `controlslist="nodownload noplaybackrate"`, no picture-in-picture and no right-click menu (deters saving; the file URL is still public), and a **Share** button in the caption that shares the video's WATCH PAGE `/watch/<name>` (native share sheet, else copy link), never the video file. **Watch pages** (`watch/<name>.html`, built by `tools/academy/explainers/build_watch_pages.py`; never hand-edit): Facebook/Messenger/Viber only show a link card and never play a video from another site, so each watch page's share card (`images/og/watch/<name>.jpg`, 1200 × 630) is the video frame with a big play button, its length and "Watch on renalcarematters.com"; the page shows the player, a button to the tool and its own Share. Run the builder after adding or re-rendering an explainer (add it to `VIDEOS`). **Player and sharing on watch pages (Nov 29 2026, Dr. Rivero; `WATCH_JS` in the builder):** the video tries muted inline autoplay on open, with a "Tap for sound" button while muted (sound only after that tap; under 15 s played, it restarts from the beginning); a rejected play(), reduced motion, Data Saver or the E-paper theme get a large "Play video" button instead. Buttons: **Share link** (navigator.share with title, a benefit-first message from `SHARE` in the builder, and the canonical page URL, else copy the message; the message is editable under "Edit message" and used only for that tap; og:/twitter: description is the fixed `SHARE` text; share cards are `images/og/watch/<name>.<hash>.jpg` + `.webp`, re-hashed on every render), **Share video** (only where `navigator.canShare({files})` accepts an MP4: the file is fetched only on that tap, with progress and Cancel, shared with the message and page link as its text; if the tap's transient activation has expired by then, a "Share now" button shares from its own tap) and **Download video** (same-origin link, file name `renalcarematters-<name>-explainer.mp4`). A short "Sharing" note says a link opens the video page and that a video plays in a Facebook feed only when uploaded there as a video or Reel; never promise autoplay inside Facebook, Messenger or Viber. The Videos page autoplays nothing (one video at a time, in the lightbox, on tap) and its cards say "Share link". VideoObject `uploadDate` comes from the git date the MP4 was first committed; it also carries `publisher` and `transcript`. **Videos page `/watch/` (Nov 29 2026, Dr. Rivero):** the same builder writes `watch/index.html` ("How-to videos": every explainer as a thumbnail card in groups from `GROUPS` (Academy, Emergency Readiness, Drug Index and Dosis, Calculators and Calculo; a video in no group lands in "More videos"), played in the explainer lightbox (`explainer_embed.ASSETS`), with Open-the-tool, Video page and Share; video count and total minutes counted from the files) and its share card `images/og/watch/index.jpg`; every watch page links to it ("‹ All videos" above the title, "See all the how-to videos" under the player). All nine pages use the site shell (Nov 29 2026, Dr. Rivero: "follow the style of the other pages"): the standard site header and menu (`site_header()` from `patch_site_nav.NAV_ORDER` / `script_tag()`; `patch_site_nav.py` scans watch/ too), Inter/Manrope, the Auto/Light/Dim/Dark/E-paper bootstrap written by the builder itself (`theme_block()`, the same block `patch_theme_modes.py` writes, so a rebuild never strips it) with the round theme button, a hero band (breadcrumb Videos › Cartoon explainer, a "Video · m:ss" chip, title, lead; on /watch/ the animated color wash with drifting tool names and rising play icons, like the Academy and Calculators heroes) and the site footer. Dark rules use `[data-theme~="dark"]` (Dim follows them too since Dec 1 2026). **Landing composition (Dec 7 2026, Dr. Rivero):** /watch/ carries the RCM landing composition (group reel, "screening room" right panel: Ken Burns poster push-in with a progress bar and Up next queue, count tiles, scenarios), applied by `tools/watch/landing_composition.py` (called by the builder; see `tools/watch/LANDING.md`). A new explainer: add it to `VIDEOS` and to a group. `generate_sitemap.py` lists /watch/ and each video page. To play inside Facebook, upload the MP4 to Facebook itself. the Megacode Practice Lab's Shared monitor display section has an always-visible "Watch the 1-minute explainer" player (`figure.rl-xpl`, poster shown, preload none, in `academy-resus-lab.js`; video `videos/academy/megacode-shared-monitor-explainer.mp4`, poster `.jpg`, transcript). The Med Scheduler and Interaction checker pages have one in their hero: `explainer(name, label)` (`figure.ms-xpl`, always visible, preload none) in `generate_drug_pages.py` (inline style `XPL_CSS`, so DRUG_CSS and every drug page stay unchanged; video `videos/dosis/<name>-explainer.mp4` + `.jpg` poster; transcript read from `tools/academy/explainers/<name>/script.txt`). The Drug Index (`/drugs/`) has one in its hero too, after the "Updated weekly" line: "Meet the Drug Index and Dosis (1 min 26 s)" (`explainer("drug-index", ...)` in `index_page()`; Paratus male guide and Ryan voice with a teal badge; Share = `/watch/drug-index`; Dr. Rivero, Nov 28 2026). The calculators index has one too, right under the hero's "Guides" link: "Meet Calculo (1 min 12 s)" (`figure.ca-xpl`, `XPL` block in `build_calc_app.py` between CALCULO-EXPLAINER markers; video `videos/calculo/calculo-explainer.mp4`; Share = `/watch/calculo`). The index title is "Clinical Calculators & Tools" (Dr. Rivero, Nov 28 2026; was "Nephrology Calculators & Clinical Tools"). The library covers every specialty, not only nephrology (Dr. Rivero, Nov 28 2026): keep the index meta, hero, share card (`images/og/calculators-index-og.jpg`), Calculo manifest name ("Calculo · Clinical Calculators"), thumbnail alts ("clinical calculators") and the explainer specialty-neutral. The Emergency Readiness page (and its /paratus/ copy) opens its "Act, learn, practice" section with "Welcome to Emergency Readiness" (2 min 19 s, female guide, Lessac; Nov 29 2026, Dr. Rivero: an orientation to the whole section: why it is cross-role, the four hero tiles, a real quick card (card 3, with its roles and critical warning), the folded details and circuit words, printing, the two courses, the BLS/ACLS readiness levels, both practice labs, the site menu path and Paratus; `explainer_embed.embed("emergency-readiness", "er-explainer")` in `paratus_xpl()`, then the Paratus card via `card()`; video `videos/academy/emergency-readiness-explainer.mp4`, sources `tools/academy/explainers/emergency-readiness/`, watch page `/watch/emergency-readiness`, first in the Videos page's Emergency Readiness group; re-render it when the card count, module counts or readiness rules change), then "Meet Paratus (1 min 23 s)" above the Act / Learn / Practice panels (`paratus_xpl()` in `apply_resus_lab.py`, `.rl-xpl` styles; video `videos/paratus/paratus-explainer.mp4`; Share = `/watch/paratus`); it is the first explainer with a MALE guide (navy scrubs, short hair) voiced by Piper "Ryan" high (en-us-ryan-high, rhasspy/piper v0.0.2 release; dataset license CC BY-NC-SA 4.0, fine for this free site). Sources and pipeline in `tools/academy/explainers/` (README). Not saved offline by Schola or Paratus (4 MB, streamed). The Journal Club landing page has one in its hero under the stat chips: "How to use the Journal Club" (2 min 14 s, female guide, Lessac; Nov 30 2026, Dr. Rivero), written by `patch_guides_explainer.py` (JC-EXPLAINER markers, `journal_club()`); video `videos/journal-club/journal-club-explainer.mp4`, sources `tools/academy/explainers/journal-club/`, watch page `/watch/journal-club`. Re-render it when the verdict recorder, the five labels or the reading tools change.
**Emergency Readiness hero (Nov 29 2026, Dr. Rivero: "instead of a circular vignette ... a subtle animation like the guides, atlas, academy, calculator index"):** `er_hero()` in `tools/academy/apply_resus_lab.py` (`ER_HERO_CSS` / `ER_HERO_JS`, `<style id="erh-style">`, `section.hero.erh`) replaces the vignette on `academy/emergency-readiness.html` (and its /paratus/ copies): a slow color wash (rose, cream, mint; dark: deep red, navy, teal), emergency words drifting across and emergency icons rising (`.erh-float`), the breadcrumb, title and tagline, count chips (quick cards counted from emergency-cards.html, modules from MODS + DMODS; the two text chips hide on phones) and four tiles (quick cards, Resuscitation Lab, Disaster Preparedness, practice labs). Dark rules use `[data-theme~="dark"]` (Dim follows them too since Dec 1 2026); reduced motion shows the words still and faint; print hides the layer. The share slot sits after the tagline.
**Paratus, the Emergency Readiness app (Nov 28 2026, Dr. Rivero: name "Paratus", Latin for ready; "separate from Schola", with the practice labs):** The Academy's own emergency pages (PAGE_RE) also load `paratus.<hash>.js` (tagged by `build_paratus.py`, stripped from the /paratus/ copies): there it adds only the drawer, its tab below the Schola and Emergency tabs (bottom 212 px on phones); download works there, install links to /paratus/ (an Academy page installs Schola), and no app bar, offline badge or `#eqc-save` hiding. installable, offline web app at `/paratus/` (scope `/paratus/`; a browser allows one service worker per scope and Schola owns `/academy/`, so Paratus has its own folder). `tools/academy/build_paratus.py` (run by `publish_academy.py` and the `sitemap` workflow after build_schola.py) copies every emergency page from academy/ (emergency-readiness, emergency-cards, every resuscitation-lab* and disaster-preparedness* page: modules, pretest, final exam, trainer, both practice labs) plus the two linked practice tools from guides/ (`TOOLS`: calc-resuscitation-lab-toolkit, calc-dialysis-continuity-planner) into `paratus/` (index.html = the Emergency Readiness copy), swapping the SCHOLA-HEAD / CALC-APP head block for a PARATUS-HEAD block (manifest, Home Screen icon, `noindex`; the copies keep the academy canonical), removing schola.js, academy search and calc-app.js, adding `assets/paratus.<hash>.js`, and pointing links outside Paratus to /academy/ or /guides/. Never hand-edit `paratus/`. It also writes `paratus/paratus.webmanifest`, `paratus/paratus-sw.js` (pages network-first, 4 s, then the saved copy; query strings such as the `?display=1` second display use the same saved page; assets saved-first with the small-figure fallback) and `paratus/paratus-offline.json` (~262 files, ~37 MB, ONE complete download like Calculo). `assets/paratus.js` (edit this, then run the build): registers the worker, draws the install + download panel as a LEFT DRAWER on every /paratus/ page (Dr. Rivero, Nov 28 2026: "Get Paratus should be in the left drawer"), opened by a deep-red "Paratus" tab on the left edge (a round button above the notes pen on phones), by `#paratus` or by any link to `/paratus/#paratus`; the tab shows "Saving N%" during a download; an app bar (Back · Home · Cards · Practice · Print) in the installed app, an offline badge, hides the cards' Schola-based "Save for offline use", and on iPhone/iPad Home Screen explains that Open display goes to Safari (separate storage) so the live view or two Safari tabs should be used. Cache `paratus-saved`, record localStorage `rcm-paratus-offline`. Icons `images/app/paratus-*.png` (`tools/academy/make_paratus_icons.py`: white ECG trace on deep red). Entry point: a "Get Paratus" button at the top of the red Emergency drawer (apply_resus_lab.py, `.erd-get`), linking `/paratus/#paratus` (no banner on the Emergency Readiness page). `_headers`: worker and offline list no-cache, `assets/paratus.*` immutable.
**Academy-wide search (Pagefind, Nov 28 2026, Dr. Rivero):** `tools/academy/apply_search.py` (run by `publish_academy.py` before build_schola.py, and by the `sitemap` workflow, which `pip install`s `pagefind[extended]`) builds a static Pagefind index into `academy/pagefind/` (generated, deterministic, ~9 MB, ~710 files; never hand-edit) and tags every academy page with the fingerprinted `assets/academy-search.<hash>.js` (edit the unhashed source; `_headers` caches it and the hashed index folders immutable, `pagefind-entry.json` no-cache). Indexed: landing, track homes, modules, trainer/educator pages, emergency readiness / resuscitation lab / disaster homes, the team drill, and each emergency quick card as its own result (`emergency-cards.html#<card>`). Not indexed: final exams, pre-tests, practice labs, the review deck (question banks), drafts. Each record is the hero title + subtitle + `<main>`, minus `#quiz`, `#sim`, forms, citation markers, the pager and buttons; each section id is copied onto its first heading so results open the section. Filters `track` (landing hero names) and `kind` (Module, Track home, Trainer page, Emergency, Academy). UI: a "Search" pill first in the sticky section bar (a floating button bottom right on pages without one), a search field under the landing hero subtitle written into the HTML (ACADEMY-SEARCH-HERO markers, no layout shift), `/` or Ctrl/Cmd+K; a dialog with kind chips, a track menu, results with up to three matching sections, "not saved for offline" when offline and the page is not in Schola, and `/academy/?search=<q>` deep links. Offline: `build_schola.py` adds every `academy/pagefind/` file to `shared`, so any Schola download includes search; the worker serves them saved-copy-first. Without pagefind installed locally the patcher only tags pages and CI rebuilds the index on push.
**Side rail on the Emergency Readiness pages (Nov 28 2026, Dr. Rivero):** `tools/academy/apply_readiness_rail.py` (run by `publish_academy.py` after apply_resus_lab.py, and by the sitemap workflow after `patch_guide_rail.py`) adds the share bar and the current `guide-rail.<hash>.js` to `emergency-readiness.html`, `emergency-cards.html` and the two `-practice.html` labs (their generators drop both), and repoints every academy page's rail tag to the current fingerprint. The quick cards' References sit in a `div.ref-section`, so the rail shows References + Share there and card source links open the drawer; the other pages show Share. Hidden in the Resuscitation Lab monitor display (`body.rl-display-mode`).
**Tap-to-define glossary terms (Nov 28 2026, Dr. Rivero):** on every module page, `assets/academy-glossary.js` (edit this) reads the page's own Glossary & abbreviations section in the browser and gives the first use of each term in every `section.section` a dotted teal underline (`span.rcm-gl role="button"`, not a `<button>`, so Listen still reads the words; text-decoration only, no layout shift). A tap (or Enter) shows a small card with the term and its definition (a bottom sheet on phones) and **See in glossary**, which opens the side rail Glossary drawer with the term highlighted (≥ 1024 px) or opens the accordion at the end of the page and flashes the term. Matching: abbreviations exact case, whole word; terms case-insensitive with plurals; "Term (ABBR)" entries match both forms; longest first. Skipped: headings, links, buttons, `#quiz`, `#sim`, `#reading`, forms, citation markers, hidden languages. The HTML files are unchanged (Pagefind and Notes see the same text). `tools/academy/apply_glossary_terms.py` (run by `publish_academy.py` before apply_search.py) fingerprints it to `assets/academy-glossary.<hash>.js` (immutable in `_headers`) and tags every `-NN-` page that has a glossary. Selecting text for a highlight never opens the card.
**Focus Mode (Nov 29 2026, Dr. Rivero: off by default, Highlights & Notes kept reachable):** a distraction-free reading view. Source `assets/academy-focus.js` (edit this), fingerprinted and tagged by `tools/academy/apply_focus.py` (run by `publish_academy.py`): every academy module page and every content guide (Symptom Checker eligibility; `PILOT` / `GUIDE_PILOT` = None since Nov 29 2026, after the POD Module 1 and nephrotic-syndrome pilots). Entry (Nov 29 2026, Dr. Rivero: "a floating widget right above the annotation icon"): one round teal button (`.rcf-fab`, tooltip "Focus mode (F)") in the left floating stack on every screen size, 12 px above the Highlights & Notes pen on Academy pages (it reads the pen's own position) and above Print / Download / the view toggle on guides; it follows the pen when Listen or the Schola/Paratus app bar lifts the stack. The F key still toggles. The section-bar pill and the side-rail button were removed. In Focus Mode the header, nav pills, hero picture/meta, share row, rail, Symptom Checker, Evidence Scorecard and other floating buttons are hidden; a slim top bar shows module/guide, current section, progress and minutes left; the Aa panel has text size (zoom), Sans/Serif, paragraph focus (dims all but the block at reading height), the guide's four-language switch (guides only) and the site theme. On state in sessionStorage `rcf-on`, settings in localStorage `rcf-prefs`. The patchers leave an already-current tag in place (no reordering churn). **Older guides rebuilt (Nov 30 2026, Dr. Rivero):** the 35 guides that carried `data-rc-main` were rebuilt onto the template (one hero, one nav strip, one `main.container`, sections tagged by mode, one References and one Glossary accordion; stacked Patient/Clinician pages merged). The marks are gone; `patch_reading_roots.py` stays for any future older-style page. **Older guides (Nov 29 2026):** about 35 guides built before the template (separate Patient/Clinician pages, a <main> with no class, sections straight in <body>, their own algo-nav/toc bars) carry `data-rc-main` on the element(s) holding the reading text, written by `patch_reading_roots.py` (idempotent; `--dry-run` lists the picks; never nests marks). Focus Mode uses the visible marked element(s) as the reading area (else `main.container`), and re-reads the area after a Patients/Clinicians switch. Run it after adding an older-style guide. `guides/kidney-physiology.html` is excluded on purpose (immersive page; Dr. Rivero).
**Tap-to-define glossary terms on guides (Nov 29 2026):** `apply_glossary_terms.py` also tags every content guide (`GUIDE_PILOT` = None, rolled out Nov 29 2026) that has a Glossary & abbreviations section (78 of the guides do); per-figure `.fig-abbrevs` lists are skipped.
**Listen, figure slideshow, bookmarks and resume on guides (Nov 29 2026, Dr. Rivero; on every template guide after the lupus-nephritis pilot):** the Academy scripts run on content guides in a guide mode. `assets/academy-listen.js` (tagged on guides by `tools/academy/apply_listen.py`, `GUIDE_PILOT`): "Listen to this guide" and "Figure slideshow" under the hero meta, shown only while English is selected (the voices read English; switching language closes the player), the saved place kept per audience view (`rcm-tts:<path>` / `#clinicians`), and a Patients/Clinicians switch closes the player and rebuilds the buttons for that view. `assets/academy-notes.js` (tagged on guides by `tools/academy/apply_notes.py`, `GUIDE_PILOT`; Schola stays Academy-only) runs with `html.rcn-guide`: no highlighting or notes, a ribbon on every section heading, an orange bookmark button ("My bookmarks" drawer: bookmarks, other pages, Back up / Restore, Delete, Forget where I left off), "Pick up where you left off" (never writes the Academy's `rcm-last`), and the site's Print button stays. Both patchers leave an already-current guide tag in place. Set `GUIDE_PILOT = None` to roll out to every template guide (`<main class="container">` + section bar).
**Study tools section on the landing page (Nov 27 2026, Dr. Rivero):** `tools/academy/apply_study_tools.py` (run by `publish_academy.py`) puts "Study tools in every module" (`#tools`, between STUDY-TOOLS markers, after #use, nav pill "Study tools") on academy/index.html: one card each for Listen, voices, figures while listening, Figure slideshow, highlights and notes, bookmarks, resume, offline with Schola, Light/Dim/Dark/E-paper, print, plus a driving note and a privacy line. Edit the `CARDS` text there when a tool changes; inline emphasis uses `<strong>` (`.tc-card b` is the block title). The section opens with the cartoon explainer "How to use the Academy study tools" (3 min 6 s, female guide, Lessac; Nov 29 2026, Dr. Rivero: how to use each tool and how to move through a module; re-edited the same day to add Focus mode and a closing thank-you) as a lightbox card, `explainer_embed.embed("study-tools", "tools-explainer")`; video `videos/academy/study-tools-explainer.mp4`, sources `tools/academy/explainers/study-tools/`, watch page `/watch/study-tools`. Re-render it when a tool it shows changes.
**Occupational and Physical Therapist track (Nov 25 2026):** Ancillary Staff subtrack, package `tools/techcourses/otpt/` (content mNN.py, banks quizbank.py = handoff JSON + quiz_new.py, situations.py, figs.py, refs.py). Rebuild: `python3 generate_tech_courses.py --course otpt --patch`, then `python3 tools/techcourses/otpt/expand_acronyms.py` (first-use acronym pass; the generator's auto_expand misses first uses in objectives, quiz stems and link titles) and, only if the landing card changes, `python3 tools/techcourses/otpt/wire_landing.py` (idempotent OTPT markers in academy/index.html). Toolkit: `python3 tools/techcourses/otpt/build_toolkit.py` builds guides/calc-renal-rehabilitation-toolkit.html (core tested by `node tools/test_otpt_calcs.cjs`). The track sets no universal exercise-clearance numbers: parameters come from the physician and the unit sheet. Images (75, audited) come from /Volumes/Storage/Renal Care Academy/OT-PT/images; share cards are images/og/<slug>-og.jpg.

**Attending Pediatric Nephrologist track (Nov 27 2026):** Renal Care Physicians subtrack, package `tools/techcourses/apn/` (29 natively authored modules mNN.py; per-module parts in `parts/` — `refs_NN.py`, `figs_NN.py`, `sit_NN.py`, `imgplan_NN.json` — merged by refs.py / figs.py / situations.py). Built from Blueprint v2 (33-entry handoff consolidated to 29 pages; dialysis expanded to seven modules, 16 and 20–25, at Dr. Rivero's request). Rebuild: `python3 generate_tech_courses.py --course apn --patch`, then `python3 tools/techcourses/apn/wire_landing.py` (idempotent APN markers in academy/index.html; first-insertion test uses the BRANCH marker because apply_track_colors.py drops hero-tile comments) and `python3 tools/techcourses/apn/expand_acronyms.py`. Image plan + GPT prompt pack: `python3 tools/techcourses/apn/build_image_prompts.py <out.md>` (reads parts/imgplan_NN.json). No doses or order sets anywhere (handoff rule); guideline ranges quoted as the source states them. Companion calculator `guides/calc-pediatric-nephrotic-course.html` (KDIGO 2025 / IPNA 2022 definitions: FRNS ≥2 in 6 months or ≥3 in any later 12 months; SDNS within 14 days; no doses). Signed off and approved by three pediatric nephrologists (Dr. Rivero, Nov 30 2026); at his request no review tag is shown. The pediatric APD pilot after July 31, 2026 is shown as unresolved. `tools/academy/apply_certificate.py` now skips Finder duplicates ("name 2.html") when it lists a track's modules.

**Renal Patients and Care Partners (Nov 28 2026):** a patient and family track beside the five staff tracks, built by its own generator `generate_patients_care_partners.py` from `tools/patients_care_partners/content/` (`curriculum.json` is canonical: 32 modules C01-C12, K01-K03, H01-H04, P01-P03, T01-T03, S01-S02, A01-A03, F01-F02 in nine pathways; `course.py` hub copy and readings; `refs.py` APA 7 from PubMed; `distractors.py` the reviewed fourth option per question; `images.py`; `worksheets.json`). Built from Blueprint v2.0 (`~/Downloads/Renal Patients & Care Partners/v2/`). Pages: hub `academy/patients-care-partners.html`, modules `patients-care-partners-NN-<slug>.html` (NN 01-32 in curriculum order; the stable ID is shown on the page), `-final-check.html` (pathway-built check: core anchors + every safety question + fill to 20, pass 80% with every safety question right; prints a "self-reported learning summary", never a certificate; deliberately not `-final-exam.html`, so apply_certificate.py skips it), `-urgent-help.html`, `-worksheets.html` (23 blank A4 forms), `-facilitators.html`. Rebuild: `python3 generate_patients_care_partners.py --calc --patch` (toolkit, pages, patch pipeline, publish, then `tools/patients_care_partners/wire_landing.py` and `apply_track_colors.py`); `--check` validates; toolkit alone `python3 tools/patients_care_partners/build_toolkit.py` -> `guides/calc-patient-care-partner-toolkit.html` (six tools; tested by `node tools/test_pcp_calcs.cjs`). **Landing (Dr. Rivero: "put the hero tile below the Administrative under Patients"):** `wire_landing.py` (PCP-HERO / PCP-TRACK markers, idempotent; counts bumped once) adds the hero tile with `data-family="patients"` and a "Patients & Care Partners Track" h3 + course card after the Administrative Staff Track; `apply_track_colors.py` has a sixth family `patients` (rose #9d174d, dark #f08cb5) and `STACK = {"administrative": "patients"}`, which puts the Patients column under the Administrative column inside one `.acad-col-stack` grid column. Hard rules: no individual fluid allowance, potassium/phosphorus value, blood pressure target, dose or machine setting anywhere (the generator scans for them); every tool target is typed by the learner from their own team; practical evidence is never set by a quiz. `apply_study_record.py` and `apply_placement.py` skip this track (no staff study record or placement pre-test); `build_schola.py` folds its four extra pages into the one Schola track. **Images (version 2, Nov 28 2026; 147, audited):** plan and GPT prompts `python3 tools/patients_care_partners/image_plan.py` -> `docs/tech-courses/patients-care-partners-image-prompts.md` (every hero shows its module's own "real situation", every figure quotes its lesson; the painted first set was retired). Placed as: heroes `images/<page>-vignette-hero.png/.webp` (1536; the hub and extra pages use `images/patients-care-partners-vignette-hero`), 42 figures `images/patients-care-partners-NN-<key>.png/.webp` placed in the section named in `images.py` (`picture`, `lesson-1..3`), module tiles `images/patients-care-partners-NN-card.webp`, course tile `images/patients-care-partners-card.webp` + `images/academy/landing/patients-care-partners.webp`, share cards `images/og/<page>-og.jpg` for every page (facilitators use the hub card; toolkit `calc-patient-care-partner-toolkit-og.jpg`), composite art `images/academy/og-art/patients-care-partners.webp`. **Signed off by Dr. Rivero, November 29, 2026 (whole track, both languages); at his request no review tag is shown** (`STATUS = ""` in course.py, `reviewStatus` "signed-off"; pages keep only "Last checked"). New modules added later need his sign-off before they go live. **Everyday self-care pathway (Nov 29 2026, Dr. Rivero: "beef up" adherence, records, reminders, unit conduct, appointments, exercise, fluid, OTC products, other organ systems; plus dialysis-unit safety):** eight modules D01-D08 (NN 33-40, appended so existing URLs stay; second in `PATH_ORDER`, "Everyday self-care"): records, medicine reminders with iPhone/Android steps, products to avoid (NSAIDs, phosphate preps, star fruit), appointments and visits, conduct and safety in the dialysis unit, food and fluid habits, exercise, the rest of the body; worksheets W24-W31; sources S53-S71 (PubMed-verified). C04, C05, C06 and H01 each gained a 4th lesson linking to them. **English and Tagalog** (Dr. Rivero's choice): `content/tl.json` holds the Tagalog per module plus `_ui` page labels; pages render `.pcp-l[data-lang]` pairs, a pre-paint script sets `html.pcp-tl` from `?lang=tl` or localStorage `rcm-pcp-lang` (no layout shift), and hidden-language elements get `lang-hidden` so Listen and Notes skip them. Lesson bodies may be a string or a list of blocks (`{h}`, `{ul}`, `{ol}`, `{tip}`, `{warn}`, `{cards}`). Images (Nov 29 2026): heroes, figures, tiles and share cards for D01-D08 placed from `~/Downloads/Self-Care/images/` (heroes resized 2048 to 1536); prompts in `docs/tech-courses/patients-care-partners-selfcare-image-prompts.md`. Figures are listed in the build-managed self-care block at the end of `images.py` (two per module for D04 and D05: `clinic-manners`, `unit-courtesy`). All 10 self-care figures are placed (Nov 29 2026; the D02 `reminder-steps` label was retouched in Inter ExtraBold after the image generator misspelled "pressure"). A missing figure leaves a `figure pending` comment, so placing the file and rebuilding is enough. Landing: `wire_landing.py` N = 40, "ten pathways" (the hero tile's count is now kept current; the landing modules stat was bumped +8 by hand once). **publish_academy.py fix (same day):** `academy_names()` added every file in academy/ including `index.html`, so a publish moved guides/index.html over the Academy landing page; it now skips index.html.

## Immersive physiology introduction (Module 0, Dec 3 2026)

Playback: `assets/kidney-journey-playback.js` owns a single absolute, time-based scroll clock. `journey-playing` must override CSS smooth scrolling; relative scrollBy requests can stall on iPadOS. Start expands all lesson details, includes all 15 plates and every following section, and uses reading holds between eased moves. Browser-bar height changes must not pause playback. The guiding light shares the same clock, stays decorative, and is hidden for reduced motion. Run `node tests/kidney-journey-playback.cjs`.


Content revision: keep the four nephron processes distinct (filtration, reabsorption, secretion, excretion), show approximate adult volumes as teaching values, and qualify nephron-number variability. The full 20-function library remains linked as optional depth. The calculator in `assets/kidney-physiology-calculator.js` never estimates GFR from age alone or predicts urine volume: it uses creatinine/age/sex or a clearly fictional eGFR 100 example, and all volume arithmetic stays indexed per 1.73 m². Run `node tests/kidney-physiology-calculator.cjs` after changes. Keep visible FAQs and FAQPage JSON-LD synchronized.


`guides/kidney-physiology.html` has a dedicated five-act developmental journey.
Edit its scoped `assets/kidney-journey.css` and `assets/kidney-journey.js`; refresh
both query versions when publishing changes. The inline SVG is an illustrative,
not-to-scale permanent kidney: collecting branches, nephron assembly, then vessels
and flow are revealed with scroll. It replaces the competing Three.js, Spline,
and crossfaded labeled-frame backgrounds. Keep the 15 original embryology plates
in the manual “Look closer” disclosure. Developmental events overlap in time;
do not present the five acts as exclusive gestational intervals. Native scrolling
and arrow keys stay native; playback is optional and stops on user input. Reading
view, reduced motion, no-script and print expose the full story without a long pin.
The calculator follows the physiology content. Experience controls are consolidated
in one bar; shared guide tools recede only while the anatomy is on stage.

## Normal Kidney Physiology course (`/guides/normal-kidney-physiology`, Nov 30 2026, Dr. Rivero)

A 13-part course that replaces the single physiology guide as the PHYSIOLOGY section (Dr. Rivero: "Guide series";
English first, TL/CEB/KAP in a later pass). Course home `guides/normal-kidney-physiology.html`; **Module 0** is the existing
immersive `guides/kidney-physiology.html` (kept, with a "Module 0 of the course" pill in its hero and a "Continue to Module 1"
button in its closing CTA, KP-COURSE-LINK / KP-COURSE-CTA markers); Modules 1–12 are
`guides/normal-kidney-physiology-NN-<slug>.html` (balance, blood-and-filtrate, four-processes, filtration-and-feedback,
sodium-and-volume, water-and-concentration, potassium, acid-base-and-metabolism, minerals-and-hormones, nutrients-and-wastes,
tests, integrate). Blueprint: `docs/physiology/GUIDE-BLUEPRINT-v2.md`. **All generated; never hand-edit these pages.**
- **Build:** `python3 tools/physiology/build_course.py --pipeline` (writes the 13 pages, then runs the per-guide patch pipeline,
  the reading-tool taggers (Listen, bookmarks, Focus, tap-to-define glossary; academy/ and paratus/ are copied aside and restored so
  they never churn), then patch_theme_modes, patch_site_nav and patch_footer_attribution). Without `--pipeline` the pages lose their
  patches, so always use it. Content: `tools/physiology/content/m01_03.py`, `m04_06.py`, `m07_09.py`, `m10_12.py` (dicts M01–M12);
  course list `course.py`; styles `course.css` (dark rules as `[data-theme~="dark"]` (Dim follows them too since Dec 1 2026));
  script `kp-course.js` → fingerprinted `assets/kp-course.<hash>.js` (immutable in `_headers`); inline SVGs `svgs.py`;
  references `refs.json` (R1–R28, APA 7, PubMed-verified; cite as `[[R7]]`, numbered per page).
- **Each module:** dual mode (Patients & Families = Understand; Clinicians = Learn + Apply, the Apply sections tagged "In
  practice"), question band, objectives, the picture and where it stops, predict-and-reveal, a Stop-and-wonder card, a Then → Now
  panel (claim, evidence type, sources), an evidence panel with Design / Population / Limits badges, three retrieval questions,
  take-home rules, teach-back, cross-layer buttons, a course bar and pager, completion marks (localStorage `rcm-kp-done`), hero
  Summary + auto-built `<template class="clinical-abstract">`, Evidence Scorecard, glossary. Mode key `wgmr-kidphys-mode`.
  Nav-pill labels are hand-written in `PILLS` in build_course.py (one per clinician section). All four audits pass on every page.
- **Clinical rules:** physiology only; no doses, targets or fluid/potassium advice; KDIGO 2024 grades quoted as KDIGO gives them
  (ungraded practice points stay ungraded); observational findings worded "associated with"; mouse/cell work labeled as such.
- **Tool:** `guides/calc-kidney-balance-explorer.html` (filtered load, net reabsorption/secretion, urine volume from solute,
  osmolar and free-water clearance, indexed vs absolute GFR), built by `tools/physiology/build_explorer.py` on the pure core
  `assets/kidney-balance-core.js` (tests: `node tools/test_kidney_balance.cjs`, 51 pass). Card in Kidney Function & GFR on calculators.html.
- **Menu:** `assets/site-nav.js` maps `/guides/(normal-)?kidney-physiology(-NN-…)` to Physiology, sends the Physiology card to the
  course home and adds pills Course map / Guided tour / 12 modules / Balance Explorer (`PHYS_LINKS`; the course map was restored Nov 30 2026 as an exception to the no-SVG rule); the plain row still links the tour.
  Entries in related_guides.json. **Not on guides/index and not in the Latest strip** (Dr. Rivero, Nov 30 2026: "It has its own
  section"): `generate_latest_guides.py` skips `normal-kidney-physiology*` (`SKIP_PREFIX`), and its `local_thumb` also finds
  share cards kept in `images/og/`. **Animated hero on the course home** (Nov 30 2026, Dr. Rivero: "its own subtle animated hero
  like the other major sections"): `kph` classes in `HOME_CSS` / `KPH_JS` in build_course.py (teal, indigo, amber color wash,
  physiology words drifting, kidney icons rising, count chips; the live "filtered since you opened this page" counter was removed Nov 30 2026 at Dr. Rivero's request; dark rules use
  `[data-theme~="dark"]`; still and faint for reduced motion; hidden in print). Module pages keep their vignette heroes.
- **Introductory video lessons (Nov 30 2026, Dr. Rivero):** `tools/physiology/video_links.json` (module -> [section id, Video Lessons card id]) puts an "Introductory video lesson" box (`.kp-vid`) at the end of the named section, linking `nephrology-atlas-videos.html#<id>` with the card's title, short line and length; `tools/atlas/build_videos.py` reads the same file and lists "In the physiology course" links on each card. Both builds stop on an unknown or hidden card. Rebuild the course (`--pipeline`) and the Video Lessons page after editing it.
- **Explainer and course map (Nov 30 2026, Dr. Rivero):** the course home carries "How to use the Normal Kidney Physiology course" (2:28, female guide, Lessac; `XE.embed("physiology")` under the hero buttons, KP-EXPLAINER markers; sources `tools/academy/explainers/physiology/`; watch page /watch/physiology). The SVG course map (`svgs.course_map`, section `#map`, nav pill "Course map") was restored as an exception to the no-SVG rule.
- **Images (Codex):** the plan lives in `tools/physiology/figures.py` (12 wordless hero vignettes, 22 teaching figures, 14 share-card
  art pieces; captions, alt text and abbreviation lists for the page). `python3 tools/physiology/build_prompts.py` writes the
  prompt pack `docs/physiology/IMAGE-PROMPTS.md` (copy in ~/Downloads/Physiology/). Codex saves PNGs with the exact names into
  `~/Downloads/Physiology/images/`; then `python3 tools/physiology/build_images.py --src <that folder>` (`--status` lists what is
  missing) places heroes (1536 px) and figures (png + webp), cuts tiles from the heroes (`images/<page>-tile.webp`) and typesets
  the share cards in Inter (`images/og/<page>-og.jpg`, ≤ 300 KB; typeset placeholders are live until the art arrives); rebuild the
  course afterwards. A figure or hero appears on a page only once its file exists.

## Nephrology Visual Atlas (`/atlas/` + `guides/nephrology-atlas-illustrations.html`, Nov 29 2026, Dr. Rivero)

**Landing page and sections (Nov 30 2026, Dr. Rivero: "should have its own landing page ... Sections: Illustrations, 3D
Models, Biopsy Cases, Radiology Cases, Video Lessons").** `atlas/index.html` (`/atlas/`; generated by
`tools/atlas/build_atlas_home.py`, which `build_atlas.py` calls; never hand-edit) is the Atlas home: the shared `ash` hero
(kind `home`, count chips), an introduction, five section cards (thumbnails `images/atlas-thumbs/section-*.webp` cut from the
section share cards), one search over every plate and case (`#atl-data` JSON), "Recently added" across plates and cases (git
first-commit dates), the Atlas explainer and an Imago card. Share card `images/og/atlas-og.jpg` (`make_atlas_og.py
landing_card()`, our own art only). Every Atlas page carries the same section tab row (`atlas_subhero.sibs_nav()`, `SIBS`:
Overview · Illustrations · 3D Models · Biopsy Cases · Radiology Cases · Video Lessons; absolute links). The illustrations
moved from `guides/nephrology-atlas.html` to `guides/nephrology-atlas-illustrations.html` (h1 "Atlas Illustrations", crumb
back to /atlas/). **Old links keep working:** `_redirects` sends `/guides/nephrology-atlas(.html)` to `/atlas/` with a 301
(the browser keeps a `#plate` fragment), and a pre-paint script on /atlas/ forwards any fragment that is not `#atl-…` to
`/guides/nephrology-atlas-illustrations#<id>`. Imago keeps its manifest id and scope (`/guides/nephrology-atlas` covers the
new name); its worker sends an installed app that starts at the old address (`?source=atlas-app`) to the Illustrations page
and serves the saved Illustrations for the old address when offline. The menu, the plain nav row (`patch_site_nav.py`) and
"See it in the Atlas" cards (`patch_atlas_links.py`) point at /atlas/ or the Illustrations page. In the text below,
"the Atlas page" means the Illustrations page.

The plate data (`const TABS` in the page: titles, descriptions, steps, tags) is hand-edited in the page. Everything added on
Nov 29 lives outside it, in `assets/atlas-app.js` (edit this) and `tools/atlas/atlas_extras.json`, built by
`python3 tools/atlas/build_atlas.py` (the sitemap workflow runs it; `--check` exits 1 when stale) into the fingerprinted
`assets/atlas-app.<hash>.js` (immutable in `_headers`), an ATLAS-APP head block and the script tag. The script:
- **Search covers the whole Atlas** while typing (virtual tab `TABS.__all`, sections prefixed with their category;
  "N illustrations in all categories"); clearing it returns to the category the reader was in.
- **Every plate has its own link** (`#<id>`, e.g. `#c25`): opening a plate pushes the address, Next/Previous replace it,
  Back closes the plate, and a link to a plate in any category opens it (the page's own `openByHash` only searched the
  current category).
- **Plate view:** Full screen / Share (the plate's own link; native share sheet, else copy) / Copy link; tapping the
  picture opens a full-screen viewer (pinch, wheel and double-tap zoom, drag, Esc; "Open original" for the file). The
  page's old double-click/double-tap to a new tab is suppressed.
- **Under each plate:** "In plain words" (a patient-friendly line written ONLY from the plate's own description, no new
  numbers or claims), "Read more in the guides" (1 to 2 guide slugs per plate; titles read from each guide's `<title>`;
  the build stops on an unknown slug), "Sources: the References section of the linked guide" (no per-plate citations:
  never invent them), and "added to the Atlas <Month YYYY>" (from `dates`, else the plate image's first git commit).
  A new plate needs a `plates` entry in the JSON (the build lists plates without one).
- **Imago, the Atlas app** (Dr. Rivero, Nov 29 2026: named Imago, Latin for image, to go with Calculo / Dosis / Schola / Paratus): installable and offline. Left drawer opened by a plum "Imago" tab
  (round button on phones) or `#atlas-app`; one complete download ("Download Imago"; ~156 files, ~39 MB: the page, every plate `.webp`, the
  scripts, theme files and icons; PNG fallbacks are not saved) into cache `atlas-saved`, record `rcm-atlas-offline`.
  `guides/atlas.webmanifest` (scope `/guides/nephrology-atlas`), `guides/atlas-sw.js` (page network first, 4 s, then the
  saved copy; plates saved-copy first), `guides/atlas-offline.json`. Icons `images/app/atlas-*.png` (white kidney with a
  gold ureter on plum).
  **3D models are optional (Nov 29 2026, Dr. Rivero):** `atlas-offline.json` holds the core (page, plates, scripts) in
  `files` plus a `models3d` block (`files`, `bytes`, `h`: the 3D page, its script and the GLBs). The drawer shows an
  "Include the 3D models" checkbox (localStorage `rcm-atlas-3d` = "1", off by default) with the added size; ticking or
  unticking after a finished download tops up or trims the `atlas-saved` cache at once. The saved version is
  `h` or `h+models3d.h`; the record keeps `m3`. Offline, an unsaved 3D page shows its own "not saved" note.
  **Radiology cases are a second optional part (Nov 29 2026):** a `radiology` block in `atlas-offline.json` (the radiology
  page plus every `/images/atlas-radiology/*.webp` it names; ~49 files, ~2.5 MB), checkbox "Include the radiology and biopsy cases" (the biopsy cases are in the same part)
  (localStorage `rcm-atlas-rx`), record field `mr`, saved version `...+r<radiology.h>`; the Atlas worker also serves
  `/guides/nephrology-atlas-radiology` (`PAGERX`) with its own offline note.
- **Landing (Nov 29 2026, Dr. Rivero: "update the aesthetics and design of the landing page"):** the hero has a large
  search field (`#al-hero-search`, mirrored into the sidebar search, so it searches the whole Atlas) with "Try" topic
  chips (`.al-chips button[data-q]`), and six stat pills (illustrations, categories, new this month; then 3D models, radiology cases and biopsy cases, counted from their sources and linking to their pages). Below the hero,
  "Explore by category" (one tile per tab: thumbnail, name, short description, live count; a tap switches the tab and
  scrolls to the plates) and "Recently added" (the 12 newest plates by date, `#id` links). `build_atlas.py` writes the
  stats between ATLAS-HERO-STATS markers, the tiles and strip between ATLAS-LANDING markers (static HTML, no layout
  shift), the 480 x 270 thumbnails `images/atlas-thumbs/<stem>.<hash>.webp` (stale ones pruned) and the CSS
  `<style id="atlas-landing-css">` in the ATLAS-APP head block (`LANDCSS`, `TILE` / `DESC` / `COLOR` per tab). The same
  CSS fixes the Atlas dark theme (dark `--surface`, `--muted`, the `*-pale` badge tokens and navy titles), using
  `[data-theme~=dark]` (Dim follows them too since Dec 1 2026). While a plate is open the landing hides (`html.al-detail`) and
  the plate scrolls to the top of the screen. A new tab needs `DESC` / `COLOR` entries.
- **3D models (Nov 29 2026, Dr. Rivero):** `guides/nephrology-atlas-3d.html` (indexed; linked from the Atlas landing
  "Turn it in 3D" banner; saved by Imago with the Atlas, so the Atlas worker also serves `/guides/nephrology-atlas-3d`).
  Viewer source `assets/atlas-3d.src.js` (three.js bundled by `tools/atlas/build_atlas_3d.py`, which needs
  `THREE3D_DIR` with node_modules, into `assets/atlas-3d.<hash>.js`). Codex's procedural GLB files live in
  `models/atlas-3d/<id>.glb`; the build copies each to `<id>.<hash>.glb` and wires it in; a model without a GLB falls back
  to the shapes built in code. Node extras `defaultVisible:false` / `flowPath` start hidden, `path_*` lines drive the flow
  particles, `<key>__label` empties place the labels, `x_` nodes are decorative. All 12 models load Codex files (the
  nephron was rebuilt Nov 29 so its distal tubule returns to its own glomerulus at the macula densa). **Realistic rendering (Nov 29 2026, Dr. Rivero: "photorealistic"):** default "Realistic" mode (button in the tool row;
  "Simple" is remembered in localStorage `rcm-atlas3d-real` = "0"): RoomEnvironment reflections, Neutral tone mapping, soft
  shadows, GTAO ambient occlusion (desktop only; phones skip the composer), and `realize()` swaps each material for a
  MeshPhysicalMaterial preset chosen by the GLB material NAME (`PRESET`: catheter, cuff, gray, dialysate, bone, skin, fat,
  artery/vein/ureter, capsule/translucent, heart/muscle, other tissue) with shader-made grain, mottling and surface vessels
  (3D noise, no textures). New GLB material names should use those words so they get the right look.
  **Lighter realistic mode (Nov 30 2026):** the GTAO ambient-occlusion pass is off (`AO = false`), shadows are 1024 px PCF
  and the pixel ratio is capped at 1.5: the full pass froze Chrome on Dr. Rivero's MacBook (Simple mode worked).
  Share card `images/og/nephrology-atlas-3d-og.jpg`. **Download size is shown (Nov 30 2026, Dr. Rivero: models "not loading" or "loading very slowly"):** every model fetches and renders (parse plus the realistic pass is about 0.8 s even for the biggest), so the wait is the download alone, 0.9 to 5.8 MB per model, already meshopt- and WebP-compressed. `build_atlas_3d.py` writes a `__GLBSZ__` map of file sizes beside `__GLB__`; the model list shows each size as a chip (`.m3-size`), the loading line counts up in percent of MB from the loader's onProgress, a "large model" note appears after 8 s, and a failed load offers Try again (`.m3-retry`). `bytesOf` and `mbText` are function declarations, not `const`: the model list renders above them and a `const` puts them in the temporal dead zone, which breaks the whole page. **Notices (Nov 29 2026, Dr. Rivero):** the 3D page header carries a `.m3-notice` box (hand-written in the page): "Large files" (each model 1 to 2 MB, slower to load, Wi-Fi rather than mobile data, download Imago on Wi-Fi with Include the 3D models) and "New: a Realistic view of the kidney hilum and the tunneled catheter; realistic versions of the other models are coming". **Realistic view (Nov 29 2026, Dr. Rivero):** models listed in `LIFE` in `assets/atlas-3d.src.js` get a "Labeled model | Realistic view" switch in the info panel and a "Realistic view" chip in the model list. The realistic file is `models/atlas-3d/<id>-lifelike.glb` (hashed by build_atlas_3d.py like the others; Imago saves it with the 3D models): a lifelike textured model with no parts or labels, its own materials kept (no `realize()`), framed from the front (`LIFE_VIEW`); Flashcards and Quiz me stay with the labeled model, and the stage caption reads "Realistic view · not to scale". Kidney and catheter made Nov 29 2026 from Codex four-view reference sheets with Meshy 7.5 (website, Multi-view, Image Enhancement off, Private, 35 credits each), the catheter clamps recolored by geometry (left limb red, right limb blue: Meshy painted the front colors on the back), then `gltf-transform optimize --compress meshopt --texture-compress webp --texture-size 1024` (simplify 0.1 kidney, 0.2 catheter; 335 KB and 457 KB). Sources and the report: `~/Downloads/Imago/meshy-pilot/v2/`. **Quality over file size (Dr. Rivero, Nov 29 2026: "I don't want to compromise quality"):** realistic models ship at `gltf-transform optimize --compress meshopt --texture-compress webp --texture-size 2048 --simplify-ratio 0.3 --simplify-error 0.0003` from the full Meshy originals (0.9 to 3.9 MB each). **Realistic models replace the schematic ones (Nov 29 2026, Dr. Rivero: "label the realistic view and remove the old labeled model"):** `LIFE_SWITCH = false`, so a model with a `LIFE` entry loads only its realistic file (no switch); its old Codex GLB was deleted and the coded schematic is kept only as the source of part glosses. Optional `short` overrides the model-list line. **Labeled realistic views (Nov 29 2026):** each `LIFE` entry has `parts: [name, [x,y,z], gloss]`, numbered dots pinned to the model surface (no separate meshes, so textures stay intact), with Explore / Flashcards / Quiz me as on the labeled models; an empty gloss reuses the labeled model's gloss for the same part name. Label points are picked on an orthographic render of the web GLB and ray-cast onto the mesh (helpers in /tmp during the session: pick.html + pick.cjs; re-pick if a model file changes). Meshy's Split option needs Texture off, so it is not used. Meshy sometimes exports a model facing -z (kidney hilum, dialyzer): check which side is the front before writing `view` and the description. Codex's "right side" view is usually seen from the object's right of the front image (camera +x) and goes in Meshy's Left slot; for body specimens it may mean the patient's right (retroperitoneum): check which side the anterior structures face before assigning slots. All 12 models are realistic (Nov 29 2026), plus a 13th, **kidney-transplant** (set "Disease and transplant", Nov 30 2026), and the tunneled catheter was redone IN THE BODY (exit site, cuff, tunnel over the clavicle, venotomy loop, right IJ, SVC, tip in the opened right atrium; Dr. Rivero: "just has the catheter. Redo"), both from Codex sheets in `~/Downloads/Imago/meshy-pilot/v5/` (for both, Codex named the side views by the patient's side: left.png to Meshy Left). Seven more followed the same night from `v6/BRIEF-v6.md` (hydronephrosis, polycystic-kidney, pd-catheter-abdomen, av-graft, kidney-biopsy, vasa-recta, hd-circuit; 20 models in all). Each new model needs a `MODELS` entry (title, points, a small schematic build that supplies part glosses) plus its `LIFE` entry; a `MODELS` entry may carry `needsLife: true`, which hides it until its realistic file exists (and keeps it out of build_atlas.py's model count). Codex names side views by the patient's side for body specimens (transplant, catheter, hydronephrosis, PD) and by the object's side otherwise (polycystic, AV graft, biopsy, vasa recta, HD circuit): check each sheet. When Meshy duplicates a part from a side view drawn as a three-quarter view (the PD catheter came out with two external segments twice), build from front + back only; the heart-kidney and liver-kidney models show normal anatomy, with the congestion / hepatorenal physiology carried in the part glosses and teaching points (their old toggles are gone) (references by Codex in ~/Downloads/Imago/meshy-pilot/v3 and v4). A new realistic model needs a `LIFE` entry with parts and its `-lifelike.glb`, then build_atlas_3d.py and build_atlas.py. The Imago download card shows a Wi-Fi tip (`.at-wifi`) above Download, turning red ("You seem to be on mobile data") where the browser reports `navigator.connection.type === "cellular"` or Save-Data.
- **Search engines (Nov 29 2026):** the plate cards are drawn by JavaScript (each `<img>` gets its plate's `alt`; landing
  thumbnails beside visible titles keep `alt=""` on purpose). `build_atlas.py` (`seo()`) keeps the description, og and
  twitter descriptions current with the counts, adds the canonical link, and writes an `ImageGallery` JSON-LD block
  (ATLAS-LD markers, before `</body>`) with one `ImageObject` per plate: name, its alt text as description, image URL,
  `#id` link, credit, copyright and license (`/terms`).
- **Landing hero art (Nov 30 2026, Dr. Rivero: the nine empty boxes "said nothing about the page"):** the Overview hero's motif is a wire-mesh kidney (`KIDNEY` / `KLAT` / `KLON` and `MOTIF["home"]` in `tools/atlas/atlas_subhero.py`): the bean outline with latitude and longitude lines clipped to it, the hilum and ureter, three faint plate dots, and a scan line crossing it (`.ash-scan`, still for reduced motion and E-paper). `.ash-art.ash-home` sizes it so the whole bean fits the short hero. Changing the subhero CSS means rebuilding all five Atlas pages (radiology, pathology, videos, home, atlas).
- **Look:** fonts are Inter (headings, labels, numbers) and Manrope (body), replacing Cormorant Garamond / DM Sans /
  DM Mono. Footer: "Nephrology Visual Atlas · All illustrations for clinical educational use" and
  "© 2026 renalcarematters.com · Terms of use". The top navbar brand reads EXPLORE.
- **Attribution printed on the plates (Nov 29 2026, Dr. Rivero: "Correct the attribution to renalcarematters.com"):**
  the credit baked into 110 plates (both the .webp and the .png) was replaced from "© williamriveromd.com" with
  "© renalcarematters.com" (OCR-located, painted over with the local background, redrawn in Inter Bold in the original
  color and position; navy pills redrawn white-on-navy). New Atlas art must carry "© renalcarematters.com".
- **Categories (Nov 29 2026, Dr. Rivero: "Review the taxonomy of categories"):** nine tabs, in this order: Anatomy
  (gross, nephron, urogenital, imaging) · Physiology (tubular transport, hormones & minerals, integration/eGFR/diuretics) ·
  Pathology (congenital & cystic, stones & urinary tract, glomerular, AKI, CKD complications, vascular & hypertensive,
  tumors, transplant medicine, diagnostics) · Kidney & the Body (other organ systems that affect the kidney: heart,
  diabetes & metabolism, liver & gut, blood & cancer; new organ sections are added as plates arrive) · Algorithms & Maps
  (risk maps, electrolytes, diagnostic evaluation, AKI/dialysis/infection) · Interventions · Landmark Trials ·
  Resuscitation & Emergencies · Embryology. Plate ids never change when a plate moves, so #id links keep working;
  mechanism plates with al ids now sit in Pathology and Kidney & the Body. A new tab needs a sidebar button, a header
  stat pill (`data-stat-tab`) and a `TAB_LABEL` entry in `assets/atlas-app.js`; filter chips use the `CHIP` map (else the
  first two words).
- **Radiology cases (Nov 29 2026):** `guides/nephrology-atlas-radiology.html`, built by `python3 tools/atlas/build_radiology.py`
  (`--check`) from `tools/atlas/radiology_cases.py` (findings ONLY from what each image shows and its Commons description;
  markers `[x%, y%, label, side?]`, first = the Quiz "Find it" target) and `data/atlas-radiology/sources-pilot.json`
  (author, license, Commons page; verified with the Commons API). 36 open-licensed images (Tier 1 expansion Nov 30 2026: 12 cases
  added on renal artery stenosis, transplant Doppler, dialysis access and catheters, fluid overload and VExUS, vascular
  calcification and bone disease, renal infarction and emphysematous pyelonephritis; Dr. Rivero signed off all 12 on November
  30, 2026). Seven are CC BY figures from open-access PubMed Central articles, credited like the biopsy page's journal figures
  (citation, figure, DOI, PubMed Central, license; `credit_html()` in `build_radiology.py`, the page's `creditHTML` returns
  `c.cred`); `ct-epn` had patient identifiers masked before commit (its `changes` field in the sources file says so; never commit
  an unmasked identifiable image: the repo is public). Labels that would leave the image flip side or wrap (`fitMarks()`), on
  this page and the biopsy page. Both builders keep the Atlas-tools and side-rail tags added by later steps, so all three
  `--check` runs pass in the order radiology, pathology, atlas. Originals byte-identical in
  `data/atlas-radiology/originals/` (SHA-256 in manifest.csv; not deployed), web copies `images/atlas-radiology/<id>.webp`
  (max 1600 px) and `-thumb.webp`. Markers are an HTML overlay, never drawn into the picture; every case shows the credit
  line (author, source, license, changes). Modes Explore / Flashcards / Quiz me. Indexed and linked from the Atlas landing
  ("Radiology cases" banner under "Turn it in 3D", `nrx` in `build_atlas.py`) since Nov 29 2026 (Dr. Rivero asked Claude to
  resolve the marker review; markers checked against the full-size originals). Share card
  `images/og/nephrology-atlas-radiology-og.jpg` (credits the Commons contributors). Run `patch_theme_modes.py` after a rebuild. **Findings and markers reviewed and signed off by a radiologist (Dr. Rivero, November 29, 2026); no review tag is shown.** Radiopaedia, MedPix and
  publisher atlases are never copied (plan: `docs/atlas/radiology-pathology-atlas-plan.md`).
- **Study tools on every plate (Nov 29 2026, Dr. Rivero), all in `assets/atlas-app.js`:** the plate toolbar has
  **Save** (device-only list, localStorage `rcm-atlas-fav`; a "Saved plates" button at the end of the sidebar categories opens
  them as a virtual tab `__saved`, saved cards carry a gold star; `#saved` opens the list), **Test yourself** and **Print**.
  Quizzes never invent content: plate questions come from the plate's own Key (on the six numbered-key plates: "what does
  marker N show?") and its signed teaching points ("which statement is the big idea / pitfall / bedside point on this
  plate?", distractors = the same point from other plates in the category); the toolbar's **Quiz me** asks 10 questions
  from the current category (or Saved / search results): "which plate is this?" (plate image, title band covered) and
  "which plate teaches this?". Best scores in localStorage `rcm-atlas-quiz`. Numbered-key plates also get "Hide the key and
  test yourself" (key text blurred, tap a row to reveal). **Answer-free quiz copies (Nov 29 2026, made by Codex: OCR + glyph masking, no image model; markers, titles and legends pixel-identical):** `images/<stem>-quiz.webp/.png` for a39, c29, c30, c31, p23, p24. `build_atlas.py` finds any `<stem>-quiz.webp` beside a plate's image and sets `X.plates[pid].quiz`; the app shows it while the key is hidden (button reads "Hide the key and the labels") and in the plate's "what does marker N show?" questions, and Imago saves the .webp. A new numbered-key plate gets the same treatment by dropping its quiz copy into images/ and rebuilding. **Print** builds `#ax-print` (plate, description, key, teaching
  points, plain words, trial references, link and © line) and shrinks the image (100 to 50 mm) and text (10.5 to 9 pt) until it
  fits one A4 or Letter page; trial references move to page 2 only when they would push text below 9 pt (3 plates);
  dark/Dim/E-paper are switched off while printing.
- **Links between the atlases (Nov 29 2026):** `tools/atlas/atlas_crosslinks.json` (plate id -> `rx` radiology case ids,
  `px` biopsy case ids; curated by topic; every build stops on an unknown id). Plates show "See it on real images" cards;
  radiology and biopsy cases show "In the illustrated Atlas" links back (`plate_links()` in `build_radiology.py`, used by
  `build_pathology.py`). Add a row when a new plate or case shares a topic.
- **"See it in the Atlas" in guides and Academy modules (Nov 29 2026):** `patch_atlas_links.py` (repo root; idempotent;
  `--check`, `--report`; run by the sitemap workflow before the Academy search step and by `publish_academy.py`) puts plate
  cards at the end of `<main>` (Academy: before the "Read next" section), between ATLAS-LINKS markers, `data-pagefind-ignore`,
  own `<style id="atlas-see-css">` (`[data-theme~="dark"]`, Dim follows them too since Dec 1 2026). Guides: plates whose "Read more in the
  guides" list names that guide (up to 4; EN/TL/CEB/KAP labels on multilingual guides). Academy modules: `tools/atlas/
  atlas_academy_match.py` (the module links a guide the plate lists, AND the plate title's distinctive words appear 6+ times
  in the module text; up to 3). Thumbnails `images/atlas-thumbs/` via `build_atlas.thumb()`. About 396 pages carry it.
- **Atlas tools (Nov 30 2026, Dr. Rivero):** `assets/atlas-tools.js` (edit this), fingerprinted by `build_atlas.py` into
  `assets/atlas-tools.<hash>.js` and tagged on all four Atlas pages (Atlas, 3D, radiology, biopsy; re-run `build_atlas.py` after
  `build_radiology.py` / `build_pathology.py`, which drop the tag). It adds: the round Appearance button (Auto / Light / Dim /
  Dark / E-paper) on the Atlas page, which had none; an on-screen **Pointer** (button on the plate image, the full-screen
  viewer and the radiology/biopsy image; on the 3D page it is a pill in the viewer toolbar, `.m3-tools`, Nov 30 2026, since a
  floating button covered the pills; "L" toggles, Esc or a second tap on Pointer stops; it also turns off when the reader moves to another plate, case, model or lesson (a new #hash or a tap in the topic list), because its drawing layer sits over the viewer and blocks the video controls and 3D handling; on the video and 3D pages a note "Turn off Pointer to …" shows while it is on (Nov 30 2026, Dr. Rivero); while it is on the 3D toolbar sits above the drawing layer, z-index 7, Nov 30 2026 fix: it used to be covered so the pointer could not be turned off): a red or green laser dot (color swatches beside the Pointer button while it is on, localStorage `rcm-atlas-ptr`; Dr. Rivero, Nov 30 2026) that follows the mouse or finger
  and press-and-drag ink in the same color (each stroke keeps the color it was drawn in) that fades after about 3 s, for teaching on a shared screen; and **drawers on smaller screens**: the left
  panel (Atlas categories ≤ 1024 px; radiology/biopsy cases and 3D models ≤ 1180 px) and the right panel (findings, model notes;
  Explore mode only, so quizzes stay on the page) slide out from pull tabs at the screen edges, so the image fills the screen. **Phones and tablets (Nov 30 2026, Dr. Rivero: "fix the navigation issues on tablets and mobile"):** at 640 px and below the edge tabs are replaced by one bottom-center pill (`.atl-pill`: Categories / Cases + Findings / Models + About / Lessons), because the tabs covered text and images; on tablets each panel's container (and the main Atlas `.al-wrap`, `gut` in `CONF`) gets a 42 px gutter (`.atl-gut-l/-r`) so the tabs never cover content; under a drawer the video player is not sticky (`.atl-grid1>.va-stage`); `.atlas-footer` has 96 px bottom padding so the corner buttons never cover Terms of use; touch tablets (`(pointer:coarse) and (hover:none)`, up to 1440 px) always get the drawers, whatever the width, because a pinned side panel that scrolls on its own drifted and was cut off in iPad Safari (Dr. Rivero: "the panels are able to scroll vertically without any anchors"; iPad Pro is wider than 1180); drawers use `100dvh` and leave 72 px + the safe area at the bottom so Safari's toolbar never hides the last lines; main Atlas section headers wrap on phones (the nowrap badge made the page 19 px wider than the screen).
  The Atlas gallery toolbar also has **Flashcards** beside Quiz me (every category, including Algorithms & Maps; `flashOpen()`
  in atlas-app.js): the plate with its title band covered, then its own title, steps or key and signed teaching points; "Again
  later" brings a card back 3 to 5 cards on; Space flips, arrows mark it.
- **Kidney biopsy cases (Nov 29 2026):** `guides/nephrology-atlas-pathology.html`, built by `python3 tools/atlas/build_pathology.py`
  (`--check`; reuses the radiology viewer's CSS and JS from `build_radiology.py`) from `tools/atlas/pathology_cases.py` (groups
  gl / ti / va / tx; findings ONLY from the image and its source's own label: the Commons file title or the PMC figure legend)
  and `data/atlas-pathology/sources-pilot.json`. 48 images (32 Wikimedia Commons, 16 figures from CC BY 4.0 open-access
  case reports and reviews in PubMed Central, credited with authors, journal, figure and DOI; their arrows and panel letters are the
  authors'). 13 added Nov 30 2026: ANCA fibrinoid necrosis, IgA nephropathy with crescents, membranous PLA2R/IgG subclasses,
  full-house immunofluorescence, cryoglobulinemic GN, dense deposit disease (EM), light chain deposition disease, Congo red
  amyloid, preeclampsia endotheliosis, Fabry disease (light and EM), myoglobin casts and T-cell-mediated rejection; their
  findings were checked against the full PMC legends (the membranous IgG2 and DDD "Mes" wording follows the legends), signed
  off by Dr. Rivero (no tag shown), and linked to 14 plates in `atlas_crosslinks.json`: originals byte-identical in `data/atlas-pathology/originals/` (SHA-256 in manifest.csv), web copies
  `images/atlas-pathology/<id>.webp` (max 1600 px) and `-thumb.webp`. Landing banner "Kidney biopsy cases" (`npx`, `.al-px`);
  share card `images/og/nephrology-atlas-pathology-og.jpg`. Imago saves it with the radiology cases (one optional part,
  "Include the radiology and biopsy cases"; worker `PAGEPX`). `path-igan-if` is listed in the sources but not downloaded yet. **Findings and markers of all 48 cases (the 35 of November 29 and the 13 added November 30, 2026) reviewed and signed off by Dr. Rivero, December 1, 2026; at his request no review tag is shown.** New biopsy cases need his sign-off before they go live.
- **Video Lessons (Nov 30 2026, Dr. Rivero; name "Video Lessons", not "Video Atlas" and not "Videos", which is /watch/):**
  `guides/nephrology-atlas-videos.html`, built by `python3 tools/atlas/build_videos.py` (`--check`) from
  `tools/atlas/video_cases.py` (cards, `GROUPS` learning path of ten sections, `CORRECTIONS`, `STATUS`) and
  `data/atlas-videos/sources-pilot.json` (Commons file, author, license, length, subtitles, `transcodes`). 40 cards from 46
  Wikimedia Commons files (~338 min): Osmosis animations (CC BY-SA 4.0), CDC dialysis-safety videos and Wikipedia VideoWiki
  (public domain), Ultrasound of the Week and Gillman et al. ultrasound clips; five "No video yet" cards are written but hidden
  until a video exists. Nothing is re-hosted: a native `<video preload="none">` streams Commons' own transcodes (480p VP9 WebM,
  then 360p MPEG-4, then 240p; per-file list from `transcodes`), subtitles from the Commons TimedText API, and the Commons
  embed player as fallback; the video plays in the box beside its card (no lightbox: Dr. Rivero) and sticks to the top on
  phones. Each card: questions to ask while watching, teaching points, "What has changed since this video", plate and
  radiology links, credit line; 42 timestamped "RENALCAREMATTERS NOTES: corrections and updates" on the 12 cards with English
  transcripts (tap a time to seek), and a folded "Read the transcript" under the teaching points from
  `data/atlas-videos/transcripts/<source id>.en.txt` (Commons TimedText as published; only line breaks changed; attribution
  line under it). The builder stops on an unknown plate or radiology id, an unused source, or a license outside CC BY-SA 4.0 /
  CC BY 4.0 / CC0 / public domain. `STATUS = "signed"` (Dr. Rivero, Nov 30 2026) makes it `index, follow` with no pilot
  banner. Wired in: landing banner `.al-va` and a "Video lessons" stat pill (`nva` in `build_atlas.py`), the Atlas
  description count, the menu pill, the Atlas tools (`assets/atlas-tools.js` page `va`: Pointer on the player, a "Lessons"
  drawer at 1180 px and below (raised from 1100 on Nov 30 2026 to match the other Atlas pages: iPad landscape had three cramped columns), and, since Nov 30 2026 (Dr. Rivero), an "About this lesson" right drawer holding the lesson card ("About" in the phone pill); tapping a timestamp in its notes closes the drawer so the video is in view; the Pointer adds `position:relative` only to a host that has no position (`.atl-pt-rel`), so the sticky player and 3D viewer stay sticky; `build_videos.py` keeps the tools tag); a round Full screen button (`.va-fs`, top left of the player, or double-click the video) puts the whole stage in full screen, not the bare `<video>`, so the Pointer stays on top of a playing video (Chrome/Edge also hide the video's own full-screen control, `controlslist=nofullscreen`; iPhone falls back to the video's own full screen); `show()` keeps the Pointer's nodes when it redraws the stage for another lesson, the
  sitemap, and an Imago note (videos stream and are not saved offline). Share card `images/og/nephrology-atlas-videos-og.jpg`
  from `tools/atlas/make_atlas_og.py` (topic tiles, no third-party stills). Pilot notes, curation log and the review points
  (UOTW #10 reading, the "What has changed" claims) in `docs/atlas/video-atlas-pilot.md`. Re-check licenses and transcodes
  against the Commons API quarterly (`prop=videoinfo&viprop=derivatives`). If a CSP is ever added it needs
  `media-src`/`img-src https://upload.wikimedia.org` and `frame-src https://commons.wikimedia.org`.
- **Search on each section page (Dec 1 2026, Dr. Rivero: "no search bar in the radiology atlas"):** Radiology Cases, Biopsy Cases,
  Video Lessons and 3D Models each have a search field at the top of their list (inside the left drawer on tablets and phones).
  It filters the list as you type (accent- and case-insensitive, every word must match; radiology and biopsy search title,
  short line, findings, why it matters, teaching points and marker labels; lessons search title, short line, group, questions,
  teaching points and "what has changed"; models search the visible title, short line and group), hides empty groups, shows
  "N of M", and with no match links to the whole-Atlas search (`/atlas/?q=<words>#atl-search`, which /atlas/ already reads).
  Esc clears, Enter opens the first match, the clear button keeps the drawer open; it hides (and clears) in Flashcards and Quiz
  on the radiology and biopsy pages. One design and one script: `SEARCH_CSS`, `SEARCH_JS` (`atlSearch()`) and `search_html()`
  in `tools/atlas/build_radiology.py`, used by `build_pathology.py` and `build_videos.py`; the case and lesson groups render into
  `.rx-sets` / `.va-sets` under the static field (no layout shift). The 3D page is hand-written and its list is drawn by the
  bundled viewer, so `build_radiology.py` also keeps an `<!-- ATLAS-LIST-SEARCH -->` block before `</head>` of
  `guides/nephrology-atlas-3d.html` in step (CSS + a script that, at DOMContentLoaded, moves the model groups into `.m3-sets`
  and puts the field above them; it also lays the Models drawer out as a plain column with headings, which was a sideways
  strip on phones); `build_radiology.py --check` covers that block too. Never edit the block by hand.
- **Teaching points and figure keys (Nov 29 2026, Dr. Rivero: "Boost the teaching points"):** each plate in `TABS` carries
  `teach: [{k, t}]` — 5 labeled points (Big idea, Structure or Mechanism, Why it matters or Evidence, At the bedside,
  Pitfall) written to the medical-teaching-standard — shown as a "Teaching points" box under the plate and searched.
  Plates whose image has numbered callouts (a39, c29, c30, c31, p23, p24) carry `key: [...]` instead of `steps`
  ("Key to the figure"). TABS item lines must keep single-quoted keys/strings (`{ id:'a1', ... webp:'...'`), because
  `build_atlas.py` reads them by regex. A new plate needs `teach` written to the same standard. **Signed off by Dr. Rivero, November 29, 2026 (all 212 plates); at his request no review tag is shown.** New teaching points need his sign-off. **Trial references (Nov 29 2026):** every Landmark Trials plate lists its own trials under "Trial references" (APA 7, PubMed-verified; replaces the generic Sources line), from `tools/atlas/atlas_trial_refs.json` (`refs` by key, `plates` = plate id -> keys; the build stops on an unknown key). A new trial plate needs its keys there. ADVOCATE (avacopan, plate LM25) was retracted by NEJM on June 29, 2026; it is cited as [Retracted] with the retraction notice and the KDIGO response. Since Nov 29 2026 (Dr. Rivero: "resolve with best option") the plate itself is corrected: title "(retracted)", a red "Retracted Trial" tag, description, teaching points and plain words rewritten so nothing rests on ADVOCATE, the FDA's April 2026 proposal to withdraw avacopan cited (key AVACOPAN-FDA), and the picture stamped RETRACTED over the ADVOCATE results with the Lesson line redrawn ("Reduced-dose glucocorticoids: noninferior, fewer infections; plasma exchange is reserved for selected patients (KDIGO 2024)."). The original picture is in git history. Outstanding GPT image work
  (content fixes, rebuilds, attribution-only edits, 30 roster-gap plates) is in `docs/atlas/atlas-image-prompts-2026-11.md`.


## ANCA vasculitis guide (`/guides/anca-vasculitis`, Nov 30 2026, Dr. Rivero)

Built from `docs/anca-vasculitis/GUIDE-BLUEPRINT-v2.md` (POD voice, medical teaching standard). **Generated: never hand-edit
`guides/anca-vasculitis.html`.** Content lives in `tools/anca/content_patient.py` (EN/TL/CEB/KAP tuples) and
`tools/anca/content_clinician.py` (English HTML, KDIGO 2024 statements quoted from the corrected guideline PDF); guide CSS in
`tools/anca/guide.css` (second style block, prefix `av-`; dark rules use `[data-theme~="dark"]` (Dim follows them too since Dec 1 2026));
references (APA 7, PubMed-verified) in `tools/anca/refs.json`. Rebuild with `./tools/anca/pipeline.sh` (build + every per-guide
patcher + the four audits); revert unrelated churn from the site-wide vignette patcher before committing. Figures render only once
their file is in `images/` (`<!-- figure pending -->` otherwise). Images: prompts `docs/anca-vasculitis/IMAGE-PROMPTS.md`
(F0 hero, F1–F10 figures, OG1/OG2, T1 tile), Codex handoff `docs/anca-vasculitis/CODEX-HANDOFF.md`, placement
`python3 tools/anca/place_images.py --src ~/Downloads/ANCA-Vasculitis-Guide/images` (typeset placeholder OG cards from
`tools/anca/make_placeholders.py` until then; a `.final` marker stops them being overwritten). New calculator
`guides/calc-five-factor-score.html` (1996 and 2009 FFS) built by `tools/anca/build_ffs_calc.py`. The avacopan box is dated
"as of November 30, 2026": re-check kdigo.org, the Federal Register docket and EMA at every review. Not yet medically signed off
(open items in blueprint Section 11).

## CAKUT guide (`/guides/cakut-congenital-kidney-anomalies`, Nov 30 2026, Dr. Rivero)

Same build as the ANCA guide: **generated, never hand-edit the page.** Content `tools/cakut/content_patient.py` (EN/TL/CEB/KAP)
and `content_clinician.py`, CSS `tools/cakut/guide.css` (`ck-` classes), references `tools/cakut/refs.json`; rebuild with
`./tools/cakut/pipeline.sh`. Images: prompts `docs/cakut/IMAGE-PROMPTS.md`, placement
`python3 tools/cakut/place_images.py --src ~/Downloads/CAKUT/images` (hero, 10 figures, two share cards, tile). Companion calculator
`guides/calc-cakut-genetic-testing.html` (`tools/cakut/build_calc.py`, `./tools/cakut/pipeline_calc.sh`, refs `refs_calc.json`).
Eight Atlas plates list it under "Read more in the guides" (`tools/atlas/atlas_extras.json`).

## Journal Club (`/journal-club/`, Nov 30 2026, Dr. Rivero: a second card in BROADEN, the same level as Guides)

Dated, physician-written appraisals of new kidney research: what a study found, how far to trust it, what it changes in
Philippine practice. Guides stay the evergreen library; each entry ends with the guides it updates. Handoff and history:
`docs/journal-club/HANDOFF.md`. **Hand-written HTML** (the generator in `docs/journal-club/source/` is reference only).
- **Required appraisal visuals (Dr. Rivero, December 5, 2026):** every future appraised entry includes both the approved
  RCM Evidence Posters v1 visual abstract and the FLOW v2 physiology-first flowchart. These are standard production
  deliverables. Follow `docs/journal-club/VISUAL-WORKFLOW.md`: page-sourced node ledger, short labels, detailed caption,
  evidence encodings, desktop/phone exports and browser checks. Place the flowchart inside `#physiology`, directly after
  its first paragraph. Keep the existing visual-abstract placement. Declare an entry complete only after both visuals
  pass; declare it live only after the authorized production deployment and public-page verification.
- **URLs:** landing `journal-club/index.html` (`/journal-club/`), entries `journal-club/<slug>.html` (`/journal-club/<slug>`).
  Canonical, og:url and JSON-LD extensionless. Share card `images/og/journal-club-<slug>.jpg` (landing: `journal-club.jpg`).
- **Section design:** the landing hero is the section family's animated hero (`section.w-hero.jc-anim`: purple-teal wash via
  `patch_hero_wash.py` TARGETS, title treatment in `hero_title.py`, drifting appraisal words and rising icons in `.jc-float`,
  count chips). Chrome (Appearance button, share bar with a pre-sized slot, mock removal) comes from
  `tools/journal_club/finalize.py` (idempotent); then `patch_site_nav.py`, `patch_hero_wash.py`, `patch_theme_modes.py`,
  `patch_share_slot.py` and `generate_sitemap.py`, which all cover `journal-club/`. Menu: `ITEMS.journal`, BROADEN group
  (`["guides",1],["journal",1]`), sub-pills `JOURNAL_LINKS` in `assets/site-nav.js`.
- **Entry anatomy (keep for new entries):** hero (breadcrumb, design tag, verdict badge, H1, dek, "Appraised by Dr. William
  Gregory Rivero · date", citation with DOI and license) → pill TOC → Bottom line (3 points) → In plain words → The question
  (PICO) → Physiology first → What they did / found (tables with `<thead>` get `class="t stack"` + `data-label` cells) →
  How far to trust it (certainty by outcome) → What it means in the Philippines → Questions for discussion → What we changed
  on the site (status chips `Planned` / `Checked` / `Done · <date>` = `span.st.done`) → Source and disclaimer. Variants:
  short (fluconazole) and Evidence watch (avacopan, with a timeline). Add each new entry to the landing list (a `jc-item`
  tile, then `build_landing.py`) and the stat count.
- **Landing layout ("Option B", Dec 2 2026, Dr. Rivero):** hero (unchanged, with its Pagefind search and explainer), then
  `#latest`: its kicker, h2 and intro paragraph, then a two-column block between `<!-- JC-LANDING-START -->` /
  `<!-- JC-LANDING-END -->` written by `python3 tools/journal_club/build_landing.py` (idempotent; `--check` exits 1 when
  stale). Left sidebar (`aside.jcl-side`, 280-320 px, not sticky): an instant "Filter appraisals" field (filters the tiles on
  the page; separate from the hero's Pagefind search), Topics (All topics + broad groups with live counts; `TOPICS` in the
  script maps each tile's `.jc-cat` to a group, unmapped categories go to "Other"; stored as `data-topic` on each tile), "What
  the labels mean" (the five verdicts as toggle filters, meanings = the first sentence of each card in `#verdicts`) and the
  purple "Appraise it yourself first" box (the four `#appraise` questions, links to `#appraise` and `#method`). Right column:
  the newest appraisal as a featured card, then compact rows under month headings, newest first; while a filter is active the
  featured card becomes a row and empty months hide. At 900 px and below the sidebar stacks above the list and Topics and the
  verdicts become horizontal chip rows. CSS `<style id="jc-landing-css">` (head), script `#jc-landing-js` (inside the markers,
  filters only; all markup is server-rendered). **To add an appraisal, add its `<a class="jc-item">` tile (the original tile
  markup works) anywhere between the markers, then run `build_landing.py`**: the tiles are the source of truth, re-sorted by
  date and re-rendered; a new `.jc-cat` needs a `TOPICS` entry. After the list: the "Appraise it yourself" checklist
  (`#appraise`, kept open), then every other intro section folded inside `<details class="jc-how" id="how">` "How this Journal
  Club works" (`#about`, `#purpose`, `#vs-guides`, `#method`, `#verdicts`, `#patients`, `#rules`). `<script id="jc-order-js">`
  opens the fold when a link or #hash points inside it, and before printing. Keep new intro material inside the fold.
- **Image lightbox (Dec 2 2026):** `finalize.py` adds `assets/image-lightbox.js` and its overlay CSS (`<style id="jc-lb-css">`) to every appraisal with a figure; Journal Club pages do not load MASTER_CSS, so never add the script without that CSS. Each figure needs a `.fig-desc` and, when the image has acronyms, a `dl.fig-abbrevs`. Visual abstracts (`figure.jc-fig.jc-va`) are capped at 640 px wide and centered (Dec 2 2026, Dr. Rivero: readers enlarge them in the lightbox); the rule is in `LB_CSS`, so every appraisal gets it.
- **Purpose first: appraise before you apply (Dr. Rivero: "it promotes critical thinking as my mentors taught me"; "do it
  scientifically and prevent our own biases").** The landing page's `#appraise` section is a checklist any resident, fellow or
  clinician can use on any article (1 Can I believe it? · 2 What did it show? · 3 Does it apply to my patient? · 4 Check your
  own biases: decide the criteria first, methods before conclusions, RoB 2 / ROBINS-I or -E / QUADAS-2 / GRADE, appraise in
  pairs), printable on its own ("Print the checklist"). Every entry opens its `<main>` with an "Appraise it first" box
  (`#appraise-first`) asking the reader to open the DOI and record their own verdict before reading ours. Menu pill
  "Appraise it yourself". Keep both on every new entry.
- **Study tools (Nov 30 2026, Dr. Rivero picked them from a checklist):** Listen, Focus mode, highlights and notes, bookmarks and
  resume (full Academy mode; `rcm-last` is never written), a Glossary & abbreviations accordion with tap-to-define terms
  (master list `tools/journal_club/glossary_data.py`), Journal Club search (Pagefind index in `journal-club/pagefind/`, dialog
  `assets/journal-club-search.js`), the desktop side rail, and a **"My verdict" recorder** in each `#appraise-first` box
  (`assets/journal-club-verdict.js`; localStorage `rcm-jc-verdict:<slug>`; compares with our verdict and certainty read from the
  page). All installed by `python3 tools/journal_club/apply_study_tools.py` (idempotent, `--check`; the sitemap workflow runs it
  so the pages follow re-fingerprinted shared scripts). Journal Club copies of the Listen and Notes scripts are generated from
  the Academy sources (`journal-club-listen.<hash>.js`, `journal-club-notes.<hash>.js`); never edit them.
- **Current visual abstract identity (Dec 3, 2026, Dr. Rivero): RCM Evidence Posters v1.** Read `tools/journal_club/visual_abstracts/STYLE.md` and README.md, and inspect `approved-pisces-preview.png` before any new visual abstract. Use the checked-in editorial renderer and data; this supersedes the old three-column/calm/Landmark style. Both Claude and Codex should reuse it. Keep the finding, its limit, and the current appraisal verdict prominent; export desktop and phone vectors plus rasters, run the documented checks and refresh all content-hash URLs.
- **Visual abstracts:** one per appraisal, our own design from `docs/journal-club/VISUAL-ABSTRACT-PROMPTS.md` (Codex), every
  number checked against the appraisal before placing. `python3 tools/journal_club/wire_visual_abstracts.py --src <folder>`
  writes `images/journal-club/va/<slug>.webp|-800.webp|.jpg` and a "Visual abstract" figure after the "In plain words" box
  (VA-START/END markers, download link). Then re-run `apply_study_tools.py` for the search index.
- **Methods review (Codex, applied Nov 30 2026 at Dr. Rivero's request):** certainty ratings are labeled an editorial judgment
  informed by the GRADE domains, not a formal GRADE profile (caption under every certainty table and on the landing page); the
  checklist names the tool that fits each design (RoB 2 and its crossover version, ROBINS-I/E, QUADAS-3, PROBAST+AI, QUIPS); each
  appraisal ends "How far to trust it" with a folded **Appraisal details** box (design, structured lens, main concerns, what it
  cannot establish), written by `tools/journal_club/apply_appraisal_details.py` (ADT markers; edit the `D` dict). Wording rules
  for new entries: "no association detected" is not "no effect"; odds ratios on different scales do not rank tests; mechanism
  never raises certainty; separate practical suggestions from what the study showed; date regulatory status separately.
- **Critical appraisal decides guide updates (Dr. Rivero, Nov 30 2026):** the landing page says so (note `#appraisal-updates`,
  the "Keep the guides current" card and a "How we keep it honest" rule). Keep that true: a new study changes a guide only
  after it has been appraised, and the change is listed under "What we changed on the site".
- **Visual abstracts:** follow `docs/journal-club/VISUAL-ABSTRACT-STYLE.md` (calm journal-site style within the house graphics rules; one shared generator template; content only from the appraisal page). Read it before making or revising any abstract.
- **Verdict labels:** Practice-changing (green), Practice-informing (blue), Promising, not ready (amber),
  Hypothesis-generating (violet), Evidence watch (red; a change in the evidence, not a study verdict). Verdicts and
  certainty ratings need Dr. Rivero's sign-off before publishing.
- **Legal and editorial ground rules (every entry):** paraphrase; at most one short quote per source; never copy figures,
  table layouts or abstracts; open-access papers first (all-rights-reserved papers paraphrase only); link the DOI, never
  upload or link PDFs; name funding and sponsor ties; allege misconduct only when an official body has; no
  patient-identifiable cases; no buying links or promotion; dated verdicts with a correction policy. Images are original
  house art only (no redrawn journal figures, no journal logos or covers); see `docs/journal-club/IMAGE-PROMPTS.md`.

## What's new (`/updates`, Nov 30 2026, Dr. Rivero: "a changelog or Site Updates in Connect")

`updates.html` is generated by `python3 tools/updates/build_updates.py` (`--check`) from `data/site-updates.json` (edit this:
one entry per change a reader would notice, newest first; `tag` New / Improved / Clinical update / Fix; `date` Manila;
`link` a site path; reader-facing wording, never a raw commit log). Same shell as the Videos pages (imports
`build_watch_pages.shell`), month groups with a timeline, tag filter chips, CollectionPage JSON-LD, share card
`images/og/updates.jpg`. It also writes `updates-latest.json` ({latest, count}); `assets/site-nav.js` (`markNew()`) fetches it
once per session (sessionStorage `rcm-upd`, on idle) and shows a gold dot on CONNECT and a "New" badge on the What's new card
for 30 days after the latest entry until the visitor opens /updates (localStorage `rcm-updates-seen`). **Add an entry whenever
something reader-visible ships**, then run the builder. **Same-day grouping (Dec 7 2026, Dr. Rivero: "combine entries if same project and same date", "no need for blow by blow updates"):** entries with the same `date` and project (optional `project` field, else the title before its colon, e.g. "Kidney Care Finder: …") render as ONE card with every tag they carry, the most common link and a one-sentence summary (the subtitles joined); add a hand-written summary in `groups` (`{date, project, title, text, link}`) when that list reads long. Keep writing one entry per change; never pre-merge them by hand. **Landing composition (Dec 7 2026, Dr. Rivero: "apply RCM landing composition on /updates"):** the hero, count tiles and right panel come from `tools/updates/updates_landing.py` (called by build_updates.py; CSS/JS `assets/updates-landing.css/.js`, content-hashed; `.ul-hero`/`.ul-visual` registered in `rcm-hero-effects.js`). Right panel = release timeline: one bar per update day (last 12), a playhead walks oldest to newest showing that day's cards; readers scrub by click, drag or arrow keys. Still on the newest day for reduced motion, Dim/E-paper, data saver and "Pause hero effects"; panel Pause button; no-JS bars link to the cards (`id="u-<date>[-n]"`). Entries before Nov 28 2026 were dated from these notes (the local git
history starts Nov 28).

## Homepage numbers (Nov 27 2026, Dr. Rivero)

**Reading Cloudflare reports (Dec 2 2026, Dr. Rivero):** p95 request duration on low-traffic paths is noisy (a few slow requests decide it), so judge speed by real-user (RUM / Web Vitals) timings, not by per-path p95.
**Gentle offline downloads (Dec 2 2026, Dr. Rivero):** Dosis (DRUG_JS), Schola, Paratus, Calculo and Imago share one small download helper, copied into each script (`dlGet` / `dlPool`, `DL_N = 3`, `DL_STALL = 30000`): at most 3 files at a time; a file with no progress for 30 s is aborted and tried once more, then counted as failed, and Resume download fetches only missing or changed files (X-RCM-Hash). Keep the five copies identical.

The reach section ("Read around the world") and the closing heading carry Cloudflare figures Dr. Rivero supplies by hand
(Nov 2–Dec 2: 547,300 visits, top countries by pageviews); update them only from his reports. The "By the numbers" strip at
the end of "Why you can trust it" is generated by `generate_home_stats.py` (HOME-PROOF markers; the sitemap workflow runs it):
references cited, Drug Index medicines and registrations, Academy modules / tracks / quiz and exam questions, and guides
added or updated this month, all counted from the pages. Two live cells stay hidden until there is data (5 or more):
certificates earned (`GET /api/certs?stats=1`, a count only, no names) and the average reader rating (`GET /api/reviews`,
approved ratings only). The grid uses 4 columns, 5 with one live cell, 3 with both. Search visits wait for referrer data.

## Terms of use (`/terms`, Nov 26 2026)

`terms.html` (hand-written): copyright in Dr. Rivero's own name (William Gregory M. Rivero, MD); PDF handouts under
CC BY-NC-ND 4.0; guides, Academy, calculators and Drug Index free for individual and clinic use, copying elsewhere needs
written permission; contact address assembled in JS. `patch_footer_attribution.py` (guides/ and academy/) writes the credit
line with a "Terms of use" link (`STD`); the homepage, About and Review footers link it by hand. Drug, drug-class and
supplement pages get it from `TERMS_LINK` in `generate_drug_pages.py` (excluded from the content hash, so it never re-dates
a page); the 445 static supplement brand pages the file budget no longer rebuilds were patched in place. `finalize()` reads the
first 32 KB for the old date (it read 4 KB, and the theme bootstrap pushed the date past it, re-dating every page).

## Site reviews (`/review`, Nov 26 2026)

Visitor ratings for the site, stored privately on Cloudflare (Dr. Rivero: "Your Cloudflare"; stars public, comments after
approval; then every rating validated first). **Pages Functions** in `functions/api/reviews.js` (GET public summary, POST
submit) and `functions/api/reviews/admin.js` (queue + approve / rating_only / reject / delete, bulk), shared code in
`functions-lib/reviews.js` (outside `functions/` so it is not a route). `tools/deploy/cf_build.py` excludes both folders
from `_site`. Cloudflare settings on the Pages project: D1 binding `REVIEWS_DB` (table created on first request),
secret `REVIEWS_ADMIN_TOKEN` (admin key; also salts the hashed connection code), Turnstile `TURNSTILE_SITE_KEY` +
secret `TURNSTILE_SECRET` (enforced once the secret is set). Without `REVIEWS_DB` the page says "opens soon".
Every submission starts `pending`; only `approved` / `rating_only` count toward averages; comments show only when
`approved`; "What should we improve?" is private (admin only). Form: overall stars (required); optional aspects Ease of use,
Design, Readability, Navigation, Content quality, Usefulness (worded "Clinical usefulness" for clinician / staff /
student), Learning value (only for those roles or when Academy is picked); "What do you like most?" (up to 3, incl.
"It's free"); role list includes "Dialysis staff or trainee". Abuse limits: honeypot, minimum time on page, no links,
3 per hashed connection per day, Turnstile. Admin page `/review-admin` (noindex; key kept in sessionStorage) flags
"same connection" and "burst" (within 10 min). Dates shown American style; admin times in Manila time. Local test:
`npx wrangler pages dev <site dir> --d1 REVIEWS_DB=local --binding REVIEWS_ADMIN_TOKEN=test` with `functions/` beside it.
**Guides explainer video (Nov 29 2026, Dr. Rivero):** "How to use the Guides" (1:51, Dr. Rivero's own cartoon avatar in a lab coat, Ryan's voice; sources in `tools/academy/explainers/guides/`, see its README entry) sits as a thumbnail card in the guides index hero, under the stats row, written by `patch_guides_explainer.py` (GUIDES-EXPLAINER markers, idempotent; uses `explainer_embed.py`, so a tap plays it full width in the video lightbox); it is also on the Videos page and /watch/guides (`build_watch_pages.py`, group "Guides"). The Atlas explainer ("How to use the Nephrology Visual Atlas", now 2:26 with the female guide and the Lessac voice, Nov 30 2026; earlier 2:04 with Dr. Rivero's avatar and Ryan's voice) was removed on Nov 29 2026 and redone on Nov 30 2026 at his request as a full walkthrough of the current Atlas (search, categories, filters and Saved plates, a plate and its teaching points, In plain words / real images / guides, the toolbar, Quiz me, the 3D models, the radiology and biopsy cases, Imago): card in the Atlas header under the Try chips (`patch_guides_explainer.py`, ATLAS-EXPLAINER markers), /watch/atlas, the Videos page group "Guides and the Atlas"; sources `tools/academy/explainers/atlas/` (README). Re-render it when the Atlas counts or the plate toolbar change. `build_watch_pages.py` keeps an existing watch page's `uploadDate` (Dec 1 2026; it used to re-stamp every page, and a shallow clone gave wrong dates); watch pages sit on the content frame (`.w-hero .in` / `.w-main` at `--rc-edge`, content-page h1 scale, in `WATCH_CSS`), while /watch/ keeps the landing scale.
**Email alerts (Nov 29 2026, Dr. Rivero):** `functions-lib/notify.js` emails Dr. Rivero through Resend for every new rating (it waits for approval) and every newly issued Academy certificate (a reused same-day code sends nothing), with a link to /review-admin; sent with `context.waitUntil`, so a failed email never affects the visitor. Off until the Pages project has the secret `RESEND_API_KEY` and the variable `ALERT_EMAIL` (comma-separated for several); optional `ALERT_FROM` = a sender on a Resend-verified domain (without it Resend's test sender only delivers to the Resend account's own email).

## Drug database (`/drugs/`, Nov 2026)

A MIMS/Lexi-style drug reference for clinicians, generated — never hand-edit `drugs/`.
- **Data** (`data/drugs/`): PH FDA registry shards + `generics.json` (`tools/drugdb/build_registry.py`, from the
  crawl run on Dr. Rivero's Mac), US labels `labels/<slug>.json` (`tools/drugdb/fetch_fda_labels.py`, weekly
  workflow `drugdb-labels`; per-drug label picks pinned in `tools/drugdb/label_overrides.json`), `pnf.json`,
  `prices.json`, `controlled.json` (DDB S2 / precursors), `pharmacies.json` (link-outs only — no scraped prices).
- **Registry refresh keeps unexpired misses (Dec 2 2026, Dr. Rivero: "keep unexpired misses flagged instead of deleted").**
  The Dec 2 crawl lacked 179 registrations whose expiry dates were still in the future (they were restored). Now
  `build_registry.py` reads the previous shards before writing (`--previous-registry`, default the current
  `data/drugs/registry/`): a registration the crawl lacks is KEPT with `"missed_in_crawl": "<date of the first crawl that
  missed it>"` while its expiry date is today or later (`--today`, default Manila today), and dropped once it expires or is
  listed in `data/drugs/registry_removed.json` (portal-confirmed cancelled, or not found by number AND by brand search). A
  later crawl that lists it again replaces it with the fresh record (flag gone). It prints a summary (kept / first missed
  today / still missing / dropped as expired / dropped as confirmed) and writes `_missed_in_crawl.json` for the portal check.
  Product rows show "Not in the FDA list retrieved <date>; verify on the portal". **Renumbered registrations:**
  `data/drugs/registry_renumbered.json` (`{old: {to: new, ...}}`) sets `renumbered_to` / `renumbered_from`; generics counts
  skip the old number, and `load_registry()` in `generate_drug_pages.py` hides it, so the page shows one row under the
  current number with "Previously registered as ...". **2% stop rule:** if more than 2% of the previous registrations are
  missing from the crawl (`--max-missing-pct`), the build stops before writing anything; `--allow-large-drop` overrides it
  only when the drop is real. After a build, run `tools/drugdb/build_aliases.py` (needs `labels/`, `renal/`, `summary/`).
- **Clinical content** (`renal/`, `renal-short/`, `summary/<slug>.json`) renders **only** when
  `review_status == "approved"` (Dr. Rivero's sign-off). Agents draft as `"pending"`; never set "approved"
  without his explicit approval. **Delegated sign-off (Dr. Rivero, Nov 18 2026):** do not route routine drafts back to
  him item by item. The agent sets `"approved"` itself when every statement is (a) a value he supplied, (b) US-label text
  verified on openFDA/DailyMed (quoted or faithfully summarized), or (c) a descriptive finding from PubMed-verified
  literature, cited and worded at the evidence level ("associated with"), adding no dose recommendation that no label or
  guideline states. Log it in `revision_log` with `approved_by: "W. G. M. Rivero, MD (delegated to Claude, <date>)"` and
  list what was approved in the reply. Still ask him first for: a dose recommendation stated by no label or guideline, a
  conflict between sources that needs a clinical call, removing or softening a contraindication or warning, or anything
  that would rest on an excluded source. Sources: US labels (public domain) and PubMed-verified literature/guidelines —
  never Lexicomp, UpToDate, Micromedex, MIMS, Renal Drug Handbook, Sanford. Kidney bands keep the label's
  measure (Cockcroft–Gault CrCl stays CrCl). Tile colors: green no change · amber dose/caution · red avoid ·
  gray not studied · `hide` = band not applicable.
- **Food supplements & medical foods** (`data/drugs/supplements/`, `tools/drugdb/build_supplements.py` →
  `generate_supplement_pages.py` → `drugs/supplements/`): PH FDA food registrations (FR numbers) typed `supplement`,
  `fsmp` (FOOD FOR SPECIAL MEDICAL PURPOSES) or `fsdu` (FOOD FOR SPECIAL DIETARY USE, e.g. Glucerna, Efione Nu Reno),
  each with its own banner; renal FSMP/FSDU formulas join the "Renal nutrition formulas" list and always get a static
  page; extra static pages via `tools/drugdb/supplement_pages_allowlist.txt`. Kidney notes in
  `supplement-notes/<slug>.json` render only when approved; the Kidney notes section (and its TOC/pill) appears only for
  kidney-marketed brands, renal formulas and brands with a notes file ("in preparation" until approved).
  Registrations that state no supplement wording (milk supplements, adult nutrition drinks, RUSF, snack wafers) are type
  `other`, "Other food registration", with a neutral food-product banner; only a stated FOOD/DIETARY/HERBAL SUPPLEMENT (or
  "no approved therapeutic claims") gets the food-supplement banner and chip. Mixed-type brands show one banner/chip per
  type, a "Registered as" row per registration, and a hero line from the most common type (ties: most recent).
  **Brand families** (`tools/drugdb/supplement_brand_families.json`): variant brand names merged onto one page (Ferolip +
  Ferolip CT + Ferolip Chews); merged names stay searchable (`a` in the search index), `view.html?b=<old>` forwards, and
  an old slug that had a static page needs a 301 in `_redirects`.
- **Not-found note + distributor search (Nov 21 2026):** an empty search on the Drug Index or the supplements index says the
  product may not be registered with the FDA Philippines and links to verification.fda.gov.ph. Supplement search already
  matches the distributor/importer (`co`), e.g. "Healthy Options". Unregistered products are never added to the index
  (Dr. Rivero, Nov 21 2026): the index lists only FDA Philippines registrations.
- **EU SmPC** (`data/drugs/labels-eu/`, `tools/drugdb/fetch_eu_smpc.py`, weekly `drugdb-eu-labels`): for generics with
  no US label, EMA SmPC text reproduced verbatim with acknowledgment (Dr. Rivero's decision, Nov 17 2026). Per-slug
  product picks (prefer / exclude / valency / none) are pinned in `tools/drugdb/eu_label_overrides.json`. National
  sources are link-only (`labels-intl/<slug>.json`: Health Canada DPD records, Spain CIMA search links); never
  reproduce their text. See `data/drugs/SOURCES.md`.
- **Brand overrides** (`data/drugs/brand_overrides.json`, Nov 18 2026): brand names Dr. Rivero confirmed for PH FDA
  registrations that list no brand (e.g. DRP-19166 = Fosbind), keyed by registration number. Applied only while the FDA
  record's brand is blank/"None"; the product row shows "Brand per distributor; the FDA record lists no brand." Remove an
  entry once the FDA lists the brand. Same pattern as `dispensing_overrides.json`.
- **Variant spellings** (`data/drugs/aliases.json`, built by `tools/drugdb/build_aliases.py`; manual fixes in
  `tools/drugdb/alias_overrides.json`): registry typos, salt leftovers and INN/USAN pairs (allopurino, aciciovir,
  aciclovir) map to a main molecule page. High confidence: banner to the main page, canonical to it, `noindex`
  (so off the sitemap), products also listed on the main page; medium: "Did you mean" only. Re-run after a registry rebuild.
- **Kidney injury risk** (Nov 20 2026): a hero chip, a "Kidney injury risk" section after Kidney dosing, an index filter
  (`#dd-f-n`, search field `nx`) and a Browse by > Kidney injury risk view (`?view=nephrotox`, grouped by mechanism:
  tubular, hemodynamic, interstitial nephritis, crystal, glomerular, TMA, immune, osmotic, contrast, unstated). Tags are
  hand-curated per INGREDIENT in `tools/drugdb/nephrotox_rules.json`; `tools/drugdb/build_nephrotox.py` copies each
  rule's quote VERBATIM from the named US label (fails if the text is gone) into `data/drugs/nephrotox.json`, which the
  generator reads (`Ctx.nx`). Combination pages inherit their components' tags; a page whose products are all applied to
  skin, eye, ear or nose (or inhaled) is not tagged (`NX_LOCAL`). Unlabeled NSAIDs/aminoglycosides carry a class
  statement from another US label (tier "class"). Deliberately NOT tagged, with reasons in the rules file's "excluded":
  ACE inhibitors/ARBs/SGLT2 inhibitors/finerenone, diuretics, rhabdomyolysis-, tumor-lysis- or dehydration-mediated AKI,
  DRESS, and warnings about use IN kidney disease (metformin, gadolinium, denosumab). Every page says an untagged drug is
  not necessarily kidney-safe. Add a drug: add a rule, run the builder, then the generator. Approved under delegated
  sign-off (label text only).
- **Interaction checker + favorites** (Nov 20 2026): `drugs/interactions.html` (generated; "Check interactions" button on
  every drug page, chip on the index hero, precached for offline use) and `drugs/interactions.json`. Pick medicines by PH
  brand, generic or other name (typeahead), from Favorites/Recent chips, or by pasting a prescription (longest name match
  per line); state lives in the URL (`?d=slug,slug&k=hd`), kidney function prefills from the Calculo eGFR store
  (`wgmr-rx-patient`). Favorites (`wgmr-drug-favs`, ☆ button on drug pages, a row on the index) and recent
  (`wgmr-drug-recent`) are device-only localStorage. Pairs come ONLY from approved `summary/<slug>.json`
  `key_interactions` rows, shown verbatim with their grade: Contraindicated (an Avoid row whose action starts
  "Contraindicated."), Avoid, Adjust or monitor, Minor. `tools/drugdb/interactions.py` resolves each row's drug_or_class
  to named molecules (ingredient names, salt-stripped names, `synonyms.py`) and classes
  (`tools/drugdb/interaction_classes.json`: detect regex + members; "nephrotoxic" = the kidney injury tags; a CYP3A4 row
  with no stated strength = strong + moderate); food/alcohol/lab-test rows go to "Also check", unmatched rows (mostly
  drugs not registered in PH) to "Other listed interactions", so no row is dropped. `python3 tools/drugdb/interactions.py
  --report [--rows]` shows coverage. **Crawlers (Dec 2 2026):** query variants of the checker are kept out of search (robots.txt `Disallow: /drugs/interactions?` and `.html?`, a pre-paint script sets `noindex, follow` when the URL has a query, `rel="nofollow"` on the script-built `?d=` links); never add WAF, rate-limit or bot-fight rules for it without Dr. Rivero. Kidney checks: same ingredient twice, 2+ drugs with a kidney injury tag, NSAID +
  ACE inhibitor/ARB + diuretic, and each drug's APPROVED kidney tile at the chosen kidney function. Class membership is
  pharmacology only; never add clinical wording to the classes file. Coverage grows as more summaries are approved. **Label-derived lists (Nov 20 2026):** a `summary/<slug>.json` may hold only
  `key_interactions` (+ sources, review fields); rows are faithful summaries of the US label's Drug Interactions /
  Contraindications sections (severity from the label's own wording: contraindicated or "avoid" -> Avoid, with an action
  starting "Contraindicated." for the Contraindicated grade; dose change or monitoring -> Adjust or monitor), approved
  under delegated sign-off with source id `LABEL_IX`. The page's references note then reads "Interaction summary".
- **Med Scheduler** (Nov 20 2026): `drugs/med-scheduler.html` (generated; chip on the index hero, link from checker
  results, precached for offline use) and `drugs/med-scheduler.json`. Clinician tool, English only. The patient's day
  (wake, meals, bedtime; remembered in localStorage `wgmr-ms-routine`), hemodialysis days and session times (MWF / TTS
  presets) and a toggle that holds blood-pressure medicines until after dialysis; medicines added by search or by pasting
  a prescription (sig parser: OD/BID/TID/QID/HS/q8/q6/post-HD/3x a week/weekly/PRN, "before breakfast", "with meals").
  A greedy optimizer places each dose to meet, in order: label meal/time-of-day rules, stated spacing between drugs, then
  "absorption" rows kept 1 hour apart, then the fewest dose times. Separate timetables for non-dialysis and dialysis days;
  dialysis-day doses during the session move to after it (session end + 30 min). Output: unmet spacing warnings, the
  why-each-placement list with label quotes, spacing met/not met, "Interactions timing cannot fix" (checker grades), and
  the OPTIMIZED MEDICATION INTAKE SCHEDULE text for SeriousMD remarks (Copy / Print). Sources: `tools/drugdb/timing_rules.json`
  (meal, tod, hd = unit/after, verbatim US label quote + URL; separations [owner, partner prefix, hours before, hours
  after] tied to approved interaction rows) -> `tools/drugdb/build_timing.py` (fails if a quote is gone) ->
  `data/drugs/timing.json`; `practice` entries in the rules file are prescriber defaults Dr. Rivero supplied (statins at bedtime, to limit
  stomach upset; Nov 20 2026), shown as "Practice default", never as a label quote; a time written in the pasted sig
  (before/after/with breakfast, lunch, dinner) always wins. With the hold toggle on, once-daily blood-pressure medicines
  (class antihtn) get one fixed time EVERY day (`#ms-aht`, default "By shift": morning session -> after lunch, midday or
  afternoon -> after dinner, evening -> bedtime; or a fixed choice); twice daily with a morning session = after lunch +
  bedtime; alpha blockers at bedtime. Dr. Rivero's practice default for consistency and adherence (Nov 20 2026). Other
  held doses: only those due from 4 h before the session to its end move to after it, and two doses of one medicine are
  never stacked (min gap 4 h, 3 h for TID+; spread evenly up to bedtime). **Evidence timing (Nov 21 2026, Dr. Rivero, PubMed-verified):** `evidence` entries in
  the rules file set meal/time with cited studies (tag "Evidence", "Show evidence" lists the DOI): ferrous sulfate/fumarate/
  gluconate in the morning on an empty stomach (von Siebenthal 2023). `purpose` gives calcium salts (carbonate, acetate,
  citrate, lactate) a per-medicine "Used as" menu: phosphate binder = with meals, calcium supplement = between meals
  (meal value `between`: mid-morning, mid-afternoon, bedtime) (Schiller 1989; Recker 1985 for carbonate in low stomach acid);
  the sig sets it ("binder", "with meals", "supplement", "between meals"), else TID/QID = binder, otherwise supplement. Placement notes show the tag only (Practice default / Evidence), never a person's name (Dr. Rivero, Nov 21 2026). Two "Try a sample prescription" buttons (fictional hemodialysis and non-dialysis CKD regimens, `SAMPLES` in the JS) fill the routine and the medicine list and build the schedule. **Print (Nov 21 2026):** building a schedule also renders a print-only patient sheet (`#ms-sheet`, classes `mss-*`): title, date, blank Name / Prepared by lines, the routine and dialysis days, one table per day type (Time | Medicine and dose with a tick box | How to take), Other medicines, and a short footer. Once it exists, print hides everything else on the page (`:has(#ms-sheet)`); each day table stays on one page. **Pill count (Nov 21 2026):** a "Pill count" card (days to cover, default 30, localStorage `wgmr-ms-pcdays`) lists per dose (tablets/capsules/sachets read from the Dose column; 1 assumed and starred when missing), doses a day, and the total for N days counted on the real calendar from today with the chosen dialysis days (post-HD and 3x-weekly doses fall on dialysis days, weekly on Mondays); injections and unit-given medicines count as doses. Pills a day is shown for dialysis and non-dialysis days. The print sheet and the remarks text carry the same count. "dose after dialysis" also comes from APPROVED kidney tiles whose HD text says so
  (`scheduler_data()` excludes avoid/no-data tiles and negative phrasing). Approved under delegated sign-off (label text only).
- **Therapeutic areas** (Browse by > Therapeutic area): keyword rules in `tools/drugdb/therapeutic_areas.py`; dosage-form
  groups (`FORM_GROUPS`) in `generate_drug_pages.py`. Match whole words, not substrings (Dec 1 2026 fixes: "mineral" hit
  "mineralocorticoid", "xanthine" hit "xanthine oxidase", "inotrop" hit "insulinotropic", "tonic" hit "cardiotonic",
  "sympathomimetic" hit "parasympathomimetic", "gel" hit "Softgel"/"Soft Gelatin Capsule" and filed 60 capsule generics
  under Dermatology). `OVERRIDES` pins a generic only with its WHO ATC code as the reason; `ROUTE_PINS` adds the route to a
  registration whose form text omits it. After a rule change, diff the area of every generic (run the generator with
  `--out-dir` before and after) and run `python3 tools/drugdb/test_therapeutic_areas.py`.
- **Weekly update chain** (Nov 23 2026): `drugdb-labels` runs Mondays 01:47 Manila (Sunday 17:47 UTC, off the hour:
  GitHub delayed the 02:00 run by 5 h and dropped the :30 and :00 runs on Nov 23) and, when it finishes, starts
  `drugdb-eu-labels` with `gh workflow run`, which starts `drugdb-pages` (a push made with the workflow token does not
  trigger other workflows, so the labels never reached the pages before). Their own crons (EU 05:17, pages 07:41 Manila)
  are fallbacks; all three need `actions: write`. The hero `.dd-sched` line says "every Monday morning, Philippine time" and "Next update" is computed in the browser (next Sunday 17:47 UTC). If a cron changes, update both.
- **Saved pages keep the current themes** (Nov 25 2026): `drugs/sw.js` carries `var RC_THEME=...;/*rc-theme*/`, which
  the generator writes as null and `patch_theme_modes.py` fills (current bootstrap with `__G__`, plus the legacy
  `wgmr-dark` one-liner). The worker's `fresh()` swaps each saved page's theme block for the current one (keeping its
  `data-dimg` groups; default `0 1 2 3`, supplements `6`), so pages saved before the themes, or pointing at a pruned
  theme-dim / theme file, get Auto/Light/Dim/Dark/E-paper without a re-download. Always run `patch_theme_modes.py`
  after the drug generator (CI does).
- **Saved pages stay on the current layout** (Nov 23 2026): the offline manifest hash ignores asset names, so a saved
  page kept the drugdb.<hash>.css/js it was saved with (devices that downloaded Dosis before Nov 20 still showed the
  rolled-back foldable layout offline or on slow networks). The worker's `fresh()` rewrites every saved copy it serves to
  the current CSS/JS names (and drops `viewport-fit=cover`); no re-download needed.
- **Drug class section on unlabeled pages** (Nov 23 2026): a page with no US label, no EU SmPC and no component
  cross-reference gets "Drug class and related medicines" (`drug_class_html`, id `drug-class`, after Use): the PH
  registry class with a link to its class page, and up to 12 same-or-related-class generics that DO have US/EU text
  (`Ctx.class_peers`; classes compared by `class_key()` word sets, plurals and ordinals folded; a match is an
  identical set or one contained in the other with 2+ shared words; closest first; variant spellings never listed),
  with the note that same-class medicines are not necessarily interchangeable. Structure only, no clinical claims.
- **Overview summaries for unlabeled drugs** (Nov 23 2026, Dr. Rivero chose "class, how it works and main uses, no
  doses"): an approved `summary/<slug>.json` may carry `overview: {class, mechanism, uses[]}`. When a page has no US
  label and no EU SmPC, `uses` fills the Use section (titled "Use", with a "summarized from published literature" note)
  and `mechanism` + `class` fill Mechanism of action, both with the reviewed chip; the summary's `sources` join
  References. Only PubMed-verified reviews/trials, worded at the evidence level, never a dose, never contradicting a
  regulatory restriction already cited on the page (e.g. trimetazidine: EMA 2012 add-on only). Approved under
  delegated sign-off and logged in `revision_log`. First batch: trimetazidine, doxofylline, fusidic acid.
- **Local-insert monographs, evidence tables, numbered citations** (Nov 25 2026; first: elobixibat, from the Philippine
  Goofice insert): for a drug with no US or EU label, an approved `summary/<slug>.json` may also carry `overview.uses_note`
  and `dose_note` (replace the "summarized from literature" line), `special_populations` {hepatic, pediatric, older,
  pregnancy, breastfeeding, overdose: [text]} (each fills its section only when no label/SmPC text does), and `evidence`
  {title, nav, intro, rows: [{study, design, intervention, findings, limitations}], notes: [text]} (section `evidence`,
  after the kidney sections; stacked cards under 760 px). Any page-only text may cite sources as `[[ID]]` or `[[ID,ID]]`
  (ids from the file's `sources`); `resolve_cites()` turns them into numbered links to References and stops the build on
  an unknown id. It touches nothing on a page without markers (only cited reference items get `id="ref-src-<ID>"`):
  any markup added to every page changes every content hash, and CI then re-dates ~2,300 pages (happened Nov 25 2026). Never put `[[ID]]` in `key_interactions` or in kidney bands/hd/pd/crrt/short (the interaction checker and
  Med Scheduler reuse those): write "(PH insert)" there. Dose statements come only from the insert; clinical
  interpretation is labeled as such. Changing `DRUG_CSS` renames `drugdb.<hash>.css`: rebuild with `--keep-dates` (or
  repoint the old name) so pages never point at a pruned file, (Dim rules for it are scoped to the stylesheet's stable id, so a rebuild rewrites no page).
- **Reviewed use notes and cautions** (Dec 1 2026, Dr. Rivero's sign-off of the held Drug Index items): an approved
  `summary/<slug>.json` may carry `use_note` (one line under the label's indications, e.g. finerenone in CKD without
  diabetes) and `cautions` [text] (listed first under Warnings/Precautions, e.g. fish oil and bleeding); `dose_note` also
  renders on labeled pages. All three take `[[ID]]` citations. A new indication, monitoring schedule or warning still
  needs his sign-off; only pages carrying the fields change.
- **INN/BAN to US names for label matching** (Nov 23 2026): `INN_TO_USAN` in `tools/drugdb/fetch_fda_labels.py` also maps
  same-molecule names (ursodeoxycholic acid -> ursodiol, calcipotriol -> calcipotriene, desferrioxamine -> deferoxamine,
  valproate semisodium -> divalproex sodium, recombinant human erythropoietin alfa -> epoetin alfa, ...), brand-as-generic
  registry entries (Benlysta, Lantus SoloStar, Glucophage) and registry typos. Never map vaccines, blood factors,
  botulinum toxins or fluid mixtures: their US labels describe one maker's product.
- **Browse by** (Drug Index): Generic name (server-rendered A–Z, default) plus Brand, Drug class, Therapeutic area,
  Dispensing category and Kidney dosing, rendered in the browser from `drugs/browse.json` and `drugs/browse-brands.json`
  (written by the generator). View remembered in `?view=` and localStorage `wgmr-drug-view`. Therapeutic areas come
  from the editable keyword map in `tools/drugdb/therapeutic_areas.py` (no WHO ATC; `python3 tools/drugdb/therapeutic_areas.py`
  prints the share per area and a spot-check sample). Brand rows link to `<generic>.html?brand=<name>#products`.
- **Parenteral nutrition** (Browse by > Parenteral nutrition, `?view=pn`; Nov 17 2026): intravenous nutrition products
  listed by BRAND under sub-types (multi-chamber bags, amino acids, lipid emulsions, additives, other), each linking to
  `<generic>.html?brand=<brand>#products`; Nephrosteril carries the "Renal formula" tag and hepatic formulas a "Hepatic
  formula" tag. Member generic pages show "Part of: Parenteral nutrition products". Product types only, no clinical
  content. Membership and sub-types live in the editable `tools/drugdb/pn_products.json` (brands, registrations for
  unbranded products, generic_defaults, include/exclude generics, category regex); an unmapped PN brand falls into
  "Other parenteral nutrition", so add new brands there. Dextrose/glucose infusions with vitamins are excluded (not PN
  clinically); Livamin stays excluded; Moriavit is "Essential amino acids" with no Renal formula tag. Built by `pn_index()`
  in `generate_drug_pages.py`.
- **Company search** (Drug Index search box): `drugs/search-extra.json` carries `m` (every manufacturer, distributor
  and importer) and `mb` (index-aligned with `m`: refs into the core record's brand list `b`; a negative ref is an
  unbranded product, `r[-ref-1]`). A company match is labeled "company" and lists that company's brands under the
  generic as `Brands: Renvex · (unbranded, DRP-19166)`, each linking to `<generic>.html?brand=<brand or reg. no.>#products`
  (12 shown, then "+N more"). Built by `company_brands()` in `generate_drug_pages.py`.
- **Related guides** (Nov 17 2026): drug pages and supplement brand pages end with a "Related guides" card list (title,
  OG thumbnail, meta description; extensionless guide URLs) before References, plus a TOC entry, only when a guide
  qualifies. `tools/drugdb/build_related_guides.py` scans each content guide's English text (skips tl/ceb/kap spans,
  nav, footer, references, glossary, signature, related-guides block; calculators, logs, atlas/physiology and
  interpreter pages excluded) for generic names, salt-stripped ingredients, `synonyms.py` names, a few class terms
  (SGLT2 inhibitor, ESA, phosphate binder, IV iron ...) and brand names of 5+ letters that are not ordinary words.
  Score: title hit +10, heading mention x3, body mention x1; qualifies with a title/heading hit or 3+ body mentions;
  top 4 per drug (3 per supplement brand, from its name, top-3 ingredients and probiotic/omega-3/ketoanalogue/fiber
  category). Writes `data/drugs/related_guides.json`; manual add/remove in `tools/drugdb/related_guides_overrides.json`;
  `--show <slug> ...` prints picks with scores. `drugdb-pages` CI runs it before the generators and re-runs when
  `guides/*.html` change, so new guides get linked automatically.
  **Calculators** join the same section ("Related guides & calculators", up to 3): curated rules in
  `tools/drugdb/related_calculators.json` (regex on generic/ingredient names, exact slugs, supplement keys, or `scan` =
  link every drug the calculator page itself names at least twice and at least a quarter as often as its most-named drug),
  plus Cockcroft–Gault (label uses CrCl) or CKD-EPI eGFR for every drug with APPROVED kidney dosing. Add a rule when a
  new drug-specific calculator ships.
- **Installable app + offline (PWA, Nov 17 2026), named "Dosis" (Home Screen label; manifest `short_name`):** the generator writes `drugs/app.webmanifest` (scope `/drugs/`, icons in
  `images/app/`), `drugs/sw.js` (service worker; its version changes whenever the worker, asset versions or the offline page
  change) and `drugs/offline.html` (noindex), and every drug/supplement page head carries the manifest link and worker
  registration (`APP_HEAD`). The worker precaches the shell CSS/JS, the index and the search/browse JSON; drug pages are
  network-first with a 3.5 s fallback to the saved copy, opened pages go to a rolling cache (300), and the index panel
  "Dosis: use the Drug Index as an app" (`#dd-app`) offers Install (Android/desktop prompt; iPhone instructions) and ONE offline
  download, the complete Drug Index (Dr. Rivero, Nov 17 2026: no partial sets, for reliability where there is no signal), into the
  `rcm-drugs-saved` cache: every drug page (variant spellings included), the drug-class pages, the supplement/medical-nutrition
  pages and the supplement data shards the brand viewer reads (~4,150 files, ~160 MB stored, ~40 MB download). The generator writes
  `drugs/offline-manifest.json` LAST in `main()` (`[path, content hash, bytes]` per file plus an overall hash `h`); each saved file
  carries its hash (`X-RCM-Hash`), so updates and resumed downloads fetch only missing or changed files, and the worker fetches the
  manifest network-first. **Left drawer (Nov 28 2026):** the panel `#dd-app` is no longer on the index page; `drugdb.js` (DRUG_JS) draws it as a left drawer on every drug, class, supplement, checker and scheduler page, opened by a teal "Dosis" tab on the left edge (round button at bottom 136 px on phones, above the print button), the index hero button, or any `#dd-app` link; sizes come from the offline manifest. The index hero carries a prominent "Install Dosis, the Drug Index app" button (`#dd-app-cta`, links to the panel); in the installed app it
  reads "Set up offline use" until the download completes, then hides, and the index shows "Offline use is not set up yet" until then. **iPhone/iPad:** no install prompt exists, so the panel shows Share → Add to Home Screen steps and a
  warning to install first and download inside the Home Screen app (Safari tabs and the Home Screen app keep separate storage,
  and Safari may clear tab storage after 7 days); the Home Screen icon is `images/app/dosis-180.png` (teal capsule, full-bleed; page hashes
  treat it as the legacy `/apple-touch-icon.png` tag); worker `waitUntil` calls are wrapped (`keep()`) for Safari. In the installed app (`display-mode: standalone` /
  `navigator.standalone`) `drugdb.js` adds a bottom app bar (`.dd-appbar`: Back · Drug Index · Search), since there is no browser toolbar. Content hashes ignore `APP_HEAD` and asset-version bumps
  (`HASH_ASSET_VERSION`), so chrome-only changes rewrite pages but keep their "Last updated" date. `_headers` serves `sw.js` with
  `no-cache`. Clinical rules are unchanged: only approved content is on the pages that get saved.
- **Fingerprinted CSS/JS (Nov 17 2026):** pages load `/drugs/drugdb.<content-hash>.css` and `.js` (templates carry
  `__DRUGDB_CSS__` / `__DRUGDB_JS__`, filled in `finalize()`; older fingerprinted copies are pruned on each build), cached
  immutable for a year via `_headers` (`/drugs/drugdb.*`). Never go back to `drugdb.css?v=N`: during a deploy Cloudflare
  edge-cached the OLD file under the NEW query twice; a new file name cannot be pre-cached. `ASSET_VERSION` now only
  versions `browse*.json`; no bump is needed when CSS/JS change.
- **Fingerprinted data files (Dec 2 2026, after the Cloudflare reports showed the search files moving ~11 GB a month):** `fingerprint_data()` copies every data file the pages fetch (search-index, search-extra, az, interactions, med-scheduler, browse, browse-brands, supplements/search-index) to `drugs/data/<name>.<hash>.json` (immutable for a year in `_headers`; superseded copies pruned) and writes `drugs/data-v.json` (name -> current copy, `no-cache`). Pages keep their plain `data-src` names: `drugdb.js` resolves every data fetch through `ddFetch()` / the map, so a data change never rewrites pages or `drugdb.<hash>.js`. The worker precaches the copies only when the device lacks them (no full re-download on each worker update), serves plain names from the current copy (saved pages, older scripts, offline), answers `data-v.json` from its own map offline, and `fresh()` repoints saved pages' data attributes; the offline manifest lists the copies (row hash = fingerprint), so a Dosis update fetches only changed files. The plain files are still written for older scripts and other tools (academy apply_tools.py, supp.js, the preview script).
- **Clinical section order + readability (Nov 17 2026):** drug pages follow `CLINICAL_ORDER` in `generate_drug_pages.py`
  (Use → Contraindications → Dosing: adult, kidney, hepatic, pediatric, older adult → Administration → Dosage forms →
  Warnings → Interactions → Adverse reactions → Monitoring → Pregnancy → Breastfeeding → Overdose → Mechanism →
  Pharmacodynamics → Pharmacokinetics → Formulary → Related → References); new sections must be added to that list.
  Verbatim label text is laid out, never reworded: `label_paras()` (2–4 sentence paragraphs, bold run-in subheadings
  such as "Age 65 or greater —", '•' lists), `highlights_html()` (highlights preamble as one bullet per cross-referenced
  point) and `tidy_label()` (spacing only: "( 5.1 )"→"(5.1)", "B 12"→"B12", "m 2"→"m²", stray spaces before
  punctuation). `split_numbered()` ends a subsection title where the body begins (drug name not after of/for/on, a
  repeated title stem, an all-caps brand, a body-starter verb); titles never break mid-word. Prose is 16 px, line-height
  1.7, max 72ch. **Presentation-only changes: build with `python3 generate_drug_pages.py --keep-dates`** (keeps every page's
  Last updated date; commit the output so CI finds the same hashes), never let a layout change re-date 2,000+ pages.
- **Sticky Drug Index bar (Dec 2 2026, Dr. Rivero chose "option 1" plus a sticky current-drug label; approved as the default for everyone the same day):**
  on monographs, drug-class pages and supplement brand pages (never the index, checker, scheduler; stands down under
  `html.drug-v2`), a slim bar slides in under the site header once the title scrolls away: "‹ Drug Index" (history.back()
  when the reader came from the index, so it restores its state; supplements go to /drugs/supplements/), the current drug
  plus the section being read (IntersectionObserver on the page's own sections; labels from its table of contents), a search
  field (the index's own data and matching: search-index.json, search-extra.json for companies, the supplements index,
  fetched on first focus; listbox, arrow keys, Enter, Esc, "/" focuses) and A–Z previous/next generics from
  `drugs/az.json` (written by the generator in the index's Generic name A–Z order, variants left out; fetched when the bar
  first shows; precached by the worker). Phones (≤ 640 px): back arrow, name with the section on a second line, a search
  icon that expands the field over the row, ‹ ›. Fixed position (nothing reserved in the flow), transform/opacity only;
  every box has a fixed width so nothing moves while scrolling (CLS 0); **built from the site's general components, not its own look** (Dr. Rivero, Dec 2 2026: "I want the designs to be cohesive"; "Do not create individual templates if there is a general one in place"): the bar is a `.nav-strip` (MASTER_CSS white strip, 1px border, no shadow, dark #141c2a), its links are `.nav-pill`, the field shares the Drug Index field rule (`.dd-toolbar input` / `.dd-search input`), results are the index's own `ul.dd-results.dd-list` rows (`mark.dd-hl`, `.dd-why`, `.dd-sub`, `.dd-note`) in a frameCss-style card (radius 14px, 1px outline), hidden text uses `.dd-hidden`; edges are the header's (padding-left `--rc-edge`, right max(8px, edge - 11px)); 61 px tall like the guides' nav-strip (52 px on phones); while it shows, the stuck `.dd-pills` / `.dd-toc`
  sit below it (their sticky `top` changes only while they are still in the flow). Code: the "Sticky Drug Index bar" blocks
  appended to DRUG_CSS and DRUG_JS (`.dn-*`). On by default (`var DNAV_DEFAULT=1;` in that DRUG_JS block;
  the generator's DNAV code). `?nav=0` turns it off for the tab (sessionStorage `rcm-drug-nav` = "0"): a quiet debugging opt-out,
  never linked anywhere. Two deviations from the general components, accepted by Dr. Rivero (Dec 2 2026): the search-results box
  uses the standard card style, and the bar is 52 px on phones (61 px elsewhere). If the drugdb stylesheet is missing the bar
  removes itself. At >= 1024 px the section list lives in the side rail's "On this page" tab (see "Side rail"), not the
  left `.dd-toc` column, and section jumps land below this bar; phones keep the pills.
- **Redesign PREVIEW (Dec 1 2026, Dr. Rivero approved an opt-in preview; not the default):** the calculator redesign's UI on
  the Drug Index home, the interaction checker, the Med Scheduler and the monographs. Opt in with `?v2=1` on any drug page (this
  tab only, sessionStorage) or by opening `/drugs/index-preview` (noindex, canonical /drugs/, not in the sitemap or the offline
  manifest; sets localStorage `rcm-drug-v2` = "1"); the "Exit preview" button or `?v2=0` clears it. Every page carries one tiny
  pre-paint script (`v2_head()` in `generate_drug_pages.py`) that, only after opt-in, puts `drug-v2` on `<html>`, writes the
  fingerprinted `assets/drug-v2.<hash>.css` (its URL is assembled in JS so `build_theme_dim.py` never scans it) and loads
  `assets/drug-v2.<hash>.js`. Edit the sources `assets/dosis-v2.css|js` (never the hashed copies), then run
  `python3 generate_drug_pages.py --keep-dates` (writes the hashed pair, prunes old ones, repoints every page, precaches the pair
  in `drugs/sw.js`, whose `fresh()` repoints saved pages) and `python3 patch_theme_modes.py`. The tag is chrome, stripped from the
  content hash like `APP_HEAD`, so no page is re-dated. All changes happen in the browser by MOVING the page's own elements
  (no markup, data, interaction rows, grades, timing rules or print sheet change): index = search in a compact hero, chips,
  All / Favorites / Recently viewed (`wgmr-drug-favs`, `wgmr-drug-recent`; monographs add themselves to Recent in the preview),
  the Browse-by tabs and filters as a left sidebar (bottom sheet ≤ 760 px, collapsible on tablets), toolbar with live count and
  Cards / List (`rcm-drug-view-mode`), light tiles with one dot per view; tools = inputs and full output left, a derived result
  summary in a sticky right column ≥ 1100 px or a bottom bar + sheet below, "How it works" and the video in a Learn drawer opened
  from hero chips or a desktop icon rail; monographs = the table of contents as a right rail ≥ 1024 px, a "Sections" button and
  sheet below, light related-guide tiles. `_headers` caches `/assets/drug-v2.*` immutable.
- **SC/PWD medicine discount calculator (built Dec 1 2026; Dr. Rivero approved it, live Dec 2 2026):** `drugs/scpwd-calculator.html` (generated by `scpwd_page()`; rules, sources, page body and the inline CSS/JS
  live in `tools/drugdb/scpwd.py`, inline so `drugdb.css/js` and every drug page stay unchanged). English only; Drug Index hero
  tile, crumbs on the checker and Med Scheduler, precached in `sw.js`. Since Dec 2 2026 it uses the shared CALC-UI / calc-v2 layer (also refreshed by `build_calc_app.py`), with a sticky desktop result, mobile result sheet, Sample data, and a folded formula/sources note. It keeps the Dosis app scope; its worker precaches the calculator UI assets. Rule: senior citizen (RA 9994) or PWD (RA 10754) gets
  20% off AND no VAT on medicines; VAT-registered store + VAT-able medicine = price / 1.12 x 0.80 (BIR RR 5-2017 Sec. 4:
  1,120 -> 1,000 -> 800; RMC 38-2012 Q30; DOH AO 2010-0032); medicine on the FDA VAT-exempt list (NIRC 109(1)(AA), TRAIN/CREATE;
  inclusion follows the approved indication per the FDA FAQ) or a non-VAT store = price x 0.80; "not sure" shows both.
  Eligible: Rx and OTC medicines, vitamins/minerals registered as drugs, vitamin/mineral food supplements only when prescribed
  (DOH AO 2012-0007-A); not eligible: other food supplements, food, cosmetics, devices. Centavos rounded half up at each step.
  `python3 tools/drugdb/test_scpwd.py` checks the Python twin and the page's JS core (node) on 14 cases. **Retail price lists**
  (`data/drugs/prices-retail.json`, entries with `source` / `effective_date` / `vat` exempt|vatable|unknown / `calc_vat` /
  `vat_note`; separate from `prices.json`): rendered by `retail_list_html()` in the Price section with the regular price and OUR
  computed SC/PWD amount (the list's own SC/PWD column is never republished) plus a calculator link with the price filled in.
  First list: Wegovy and Mounjaro, "Pharmacy price list via SeriousMD, effective November 1, 2026" (Mounjaro treated as
  VAT-exempt: tirzepatide on the FDA diabetes list; Wegovy as VAT-able, a working assumption not confirmed on the FDA list).
  The registry's `vat_exempt` flag is per GENERIC (build_registry.py: any listed strength flags every product), so
  `VAT_CHIP_SUPPRESS` (generate_drug_pages.py; `{"semaglutide": {"wegovy"}}`) drops the header "VAT-exempt" chip for that
  generic and the row label for the listed brands, and the calculator opens on "Not sure" there (Dec 2 2026, Dr. Rivero:
  the flag mislabeled Wegovy). **"SC/PWD price" box (Dec 2 2026):** every monograph whose price section shows a price
  (DPRI 2026/2021 rows, a retail list, or chain prices; ~437 pages) opens that section with a green box (`scpwd_callout()`,
  inline `<style id="dd-scpwd-css">`, so drugdb.css is unchanged) linking to the calculator prefilled with the first price:
  a retail shelf price first, else the first DPRI row's median, else its reference price, else a single price (GAMOT fees
  are never used); each DPRI row also gets its own "SC/PWD price" link. The VAT prefill follows the FDA flag (all products
  yes, none no, mixed unsure). Pages with only pharmacy search buttons get no box. **Calculators library:** a card in
  Pharmacology & Dosing links to `/drugs/scpwd-calculator.html` (the canonical page stays in /drugs/);
  `build_calc_search_index.py` `EXTRA` indexes it under the card href with its search terms, and `assets/calc-index.js`
  opens cards whose href starts with "/" as a normal page (no flyout).
- **Build:** `python3 tools/drugdb/build_related_guides.py && python3 tools/drugdb/merge_renal_short.py && python3 generate_drug_pages.py` (workflow
  `drugdb-pages` rebuilds on data changes and Mondays). `generate_sitemap.py` includes `drugs/*.html`
  (not `drugs/category/`). Nav: `patch_nav_drugs.py` adds DRUGS after GUIDES in every guide header.

## Why this site is free (`/why-free`, Dec 2 2026)

`why-free.html` is the signed author letter: Newsreader display type, native system sans body (Public Sans fallback), portrait opening,
four acts, disclosure statement, five pledges, four accuracy checks, six advocacy tiles, and a navy help band.
All original prose is preserved verbatim. Styles and progressive enhancements are scoped in
`assets/why-free-letter.css` and `assets/why-free-letter.js`. The portrait has 960×1200 WebP/JPEG and a
480×600 phone WebP; the supplied signature SVGs have their outer background paths removed to expose
navy/white handwriting. Share card: `images/og/why-free.jpg` (1200×630). The standard share script fills
the reserved hero slot. The first visit defaults to Light through a pre-paint script outside the generated
theme block; saved appearance choices win. Number reels run once on scroll using only transform/opacity,
and are off for reduced motion or E-paper. All final values remain readable without JavaScript.

The page's autumn palette is scoped to this page, including its header/menu, controls, cards and footer. The burgundy
hero uses ivory type; the rest of the letter uses warm neutral surfaces and burgundy accents, with coordinated
Light/Dim/Dark/E-paper palettes. Navigation becomes a simple two-column top list below 1024 px (one column on small
phones); share controls have reserved 44/94/144 px slots as needed for text size. Print stays a black-on-white letter.

The opening signature reuses the original filled path through a transform-only mask reveal (2.95 seconds total).
The six decorative maple leaves receive independently randomized airflow, drag, updrafts and flutter in
`startLeafWind()` in `assets/why-free-letter.js`; keyframes use only transform/opacity, run once for about 24–31 seconds,
and pause offscreen or in hidden tabs. An accessible Pause/Resume button is created only when wind is enabled.
Reduced motion, E-paper, printing and width changes finish motion without replay; no-JS shows complete static artwork.
The pre-paint opt-in stays outside the generated theme block. CSS/JS query versions refresh browser caches on publish.

`generate_home_stats.py` writes both the homepage HOME-PROOF block and the letter's WHY-LETTER-PROOF
block from the same `counts()` result, including in the existing sitemap workflow after each push.
`--check` validates both. No copied count constants; only the four-language figure is fixed.

About retains a short link and redirects legacy `#why-free` and its eight topic fragments to the same
fragments on `/why-free`; those IDs remain valid. Connect retains its “Why it's free” tile.

Kidney Care Finder rename (Dec 3 2026): page `/kidney-care/`, H1 “Find Kidney Care,” menu “Kidney Care Finder”; direct 301 redirects preserve legacy routes. History: `/dialysis-locator/` → `/kidney-centers/` (Dec 2) → `/kidney-care/` (Dec 3, 2026).


### Kidney Care Finder locator layers

Edit locator generator sources, then rebuild `tools/locator/build_locator_data.py` and `tools/locator/build_locator.py`; never edit fingerprinted copies. After locator CSS/JS changes, run `patch_hero_wash.py`, `patch_theme_modes.py`, `build_theme_dim.py`, `tools/academy/build_paratus.py`, and `generate_sitemap.py`. Check generator freshness, JavaScript syntax, `validate_hero_grid.py`, `patch_site_nav.py --check`, `patch_canonical_clean_urls.py --check`, and `git diff --check`.
- Population: `tools/locator/build_locator.py` configures the prebuilt population PMTiles at `https://tiles.renalcarematters.com/ph-popcen2024-areas-2026-12-02.pmtiles`; its population preprocessing script is not present in this worktree. See `data/locator/SOURCES.md`.
- Transport: `tools/locator/transport/build_transport.py` builds `kidney-care/data/transport/`; see `data/locator/SOURCES.md`.
- Financial assistance: `tools/locator/financial-assistance/build.py` builds `kidney-care/data/financial-assistance/`; see `data/locator/SOURCES.md`.
- Hospital level/ownership: `tools/locator/hospital-context/build.py` builds `kidney-care/data/hospital-context/` for existing hospital cards only; see `data/locator/SOURCES.md`.
- Estimated travel access (item 14) is not built: local openrouteservice requires Docker, which is not installed on this Mac; stopped without installing system software. Later plans: building-coordinate-only 30/60/90-minute driving-car isochrones toward centers, no ferries, population within reach, and areas beyond 60 minutes from listed HD centers, disclosing missing hospital-based units. See `data/locator/SOURCES.md`.

Locator Show filter (consolidated spec, Dec 3, 2026): six equal choices drive the map, virtualized list, count, and marker Key. HD, PD, and transplant default on; `?show=` preserves the selection, including an empty selection. Optional YAKAP, GAMOT, and local-assistance full data load only on activation; compact indexes load on first search. The page builder fingerprints `<type>.json` and `<type>-index.json` from the parallel data builders when present. Match services by `ukey` into one card and pin. Keep the source spelling searchable and use display case in the UI.

Financial assistance is preview-only: enabled on `*.pages.dev`, localhost/127.0.0.1, or `?fa=1`; hidden on the public host otherwise. Its six subtypes belong in Filters, never Layers. The legacy standalone assistance overlay remains disabled because assistance now shares the core results. The expanded subtitle appears on previews; the public subtitle remains current until YAKAP/GAMOT are enabled for public launch. Population and Transport are the only overlays. Dialysis clinics are “PhilHealth-accredited”; Z Benefits facilities are “contracted.”

Inline Centers tiles (Dec 3, 2026): details expand inside one virtualized list row; no bottom card sheet. Collapsed rows are 64 px; ResizeObserver measures the expanded row and anchors scrolling. Keep #lc-card in the selected row and .lc-open buttons inside #lc-list for accessibility and performance checks. Tile/pin selection keeps Centers open, reveals the row, highlights the pin, and moves the map with drawer-aware padding; repeat tap, Back, and Esc collapse. Empty-map taps close mobile/tablet drawers. Long details use .lc-more folds. Show chips, assistance checkboxes, and the Key share the map's SVG symbols with accessible type labels; preserve check/outline state in all four themes. Optional data types remain lazy and the assistance preview flag remains unchanged.

Address overrides record a nonempty label, source_kind (nhfr, osm, web, or center-confirmed), checked date (verified_date), and internal verifier. HD/PD/transplant overrides may be published and feed drive-time areas only for nhfr or center-confirmed pins; the builder rejects osm/web candidates. Center-confirmed updates require matching the PhilHealth accreditation number and calling the published center phone number. NHFR pins must be checked against the DOH Health Facility Registry. Publish source label and checked date, never verified_by or sender fields.

## Clinical Reasoning / Renal Rounds (December 6, 2026)

Third BROADEN card after Guides and Journal Club; `/clinical-reasoning/`.
Six fictional, unfolding clinician cases with two decisions each, explanation
of every option, guideline support distinct from judgment, reassessment
triggers, references and links into the existing site. Source and maintenance:
`tools/clinical_reasoning/README.md`. Build from `content.py` using `build.py`;
do not edit generated pages. Choices stay in page memory, with no score or
submission. Preserve native details reading without JavaScript, printable
explanations, the shared Appearance controls and canonical Care Loop identity.

## Lab Interpreter (`/guides/lab-interpreter-guide`, Dec 8 2026)

Hand-edited tool page (all JS inline). Reads typed values, text PDFs, scanned PDFs and photos (on-device Tesseract from
`/assets/vendor/tesseract-6.0.1`, pdf.js 4.10.38 self-hosted, jsPDF vendored in `/assets/vendor/jspdf-2.5.1`); photos are
retried at 90/270/180 degrees when fewer than 3 values are found. The tool section sits first in `<main>`. The hero is the
RCM landing composition (`tools/lab_interpreter/landing_composition.py`, LIL-COMPOSITION markers; `--check`): panel reel,
"report decoder" right panel whose badges come from the tool's own `interpKey()` / `calcDerived()` on `SAMPLE_DATA`, count
tiles and scenarios; assets `assets/lab-interpreter-landing.css|js` (also hold the tool's two-column input grid and dark-mode **Report dates (Dec 8 2026, Dr. Rivero):** `_findLabDate()` (block "Lab date reader") reads the date from any labeled line and ranks labels: collected/specimen/extracted > requested > received > reported/released/validated > plain "Date"/"Petsa" > an unlabeled date near the top; birth, admission, discharge, printed and expiry dates are skipped. Formats: ISO (with time), MM/DD or DD/MM with - / . and 2- or 4-digit years, "Dec 8, 2026", "Dec. 8 2026", "08-Dec-26", "8 December 2026", "28th November 2026", Filipino month names. A numeric date that reads both ways is settled by other dates in the same report (a 25/03 elsewhere = day first), by dropping a reading in the future, or by a month-name date within 3 days; otherwise month first and an amber "Which is it?" box asks the reader (`_ldConfirmHTML`, `_ldChoose`, per file in compare mode). Tests: `node tests/lab_interpreter_dates.test.cjs` (cases written for December 2026). **PDF output (Dec 8 2026, Dr. Rivero):** both PDFs (single-date Laboratory Report Card, `_doExportPDF`; Lab Trend Flow Sheet, `_doExportFlowsheetPDF`) use the shared clinical PDF kit `assets/rcm-pdf-kit.js` (`RCMPdf`), like the Nutrition Prescription Calculator and Recipe Analyzer: Care Loop header + optional clinic logo, patient box, numbered panel tables with At goal / Watch / Flag tags, calculated values, remarks box, signature line (name, PRC license no., date), "About this report" disclaimers (on-device, recommendatory, clinician judgment, check OCR values, not an alert system) and guideline sources, running header/footer with page numbers. The flow sheet's visit matrix is drawn with kit primitives (print-safe marks: filled dot = Flag, ring = Watch; teal trend line). Rx Check uses the same kit since Dec 8 2026.
label fixes). Re-run the script after editing those assets, the hero meta or `SAMPLE_DATA`.

## Nutrition Tools landing page (`/nutrition-tools`, Dec 27 2026, Dr. Rivero)

Assess > Nutrition Tools opens `nutrition-tools.html`, an RCM landing composition page. **Generated: never hand-edit it.** Run
`python3 tools/nutrition/build_hub.py` (`--check` exits 1 when stale) after changing the nutrition engine, foods, samples, or the
`#nutrition` section of `guides/calculators.html` (its cards are read from there; a new one missing from `GROUPS` lands in the last
group). Panel numbers come from the tools' own engine through `tools/nutrition/hub_panel.cjs` (one fictional patient). Styles
`assets/nutrition-hub.css` on top of `assets/ckd-nutri-landing.css`, behavior `assets/nutrition-hub.js`, share card
`python3 tools/nutrition/hub_share_card.py`.
