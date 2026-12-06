# Drug Index landing composition

`landing.py` supplies the RCM Kidney Care Finder composition for the default
Drug Index: Manrope landing typography, shared Inter navigation, split-line
SFMono-Regular/Consolas count tiles, six task previews, and role scenarios.
The existing search, filters, browse tabs, index and clinical copy stay intact.
The older opt-in `index-preview` continues to use its original layout.

The normal `generate_drug_pages.py` build includes the landing. For a scoped
presentation rebuild from current search data and registry inputs:

    python3 tools/drugdb/build_landing.py

Counts come from the same generator inputs: search-index entries, load_registry
(including pending renewals), category_groups, entries with kidney guidance,
and the supplement search index. Category counts overlap and are not additive.
No treatment, interaction grade, or schedule is calculated in the hero preview.
The default index's clinical Last updated date is preserved for layout work.

Edit `assets/drugs-landing.css` and `.js`; the generator uses content-derived
query versions and puts both assets in the Dosis worker's offline asset list.
Motion pauses on hover, focus, hidden tabs and offscreen hero; reduced motion
and E-paper disable autoplay. Native links and final counts work without JS.

The share image is generated with the canonical Care Loop reverse wordmark:

    RCM_PREVIEW_URL=http://localhost:8876 node tools/drugdb/build_landing_og.cjs

Set PLAYWRIGHT_MODULE to a local Playwright module path if it is not installed
in the repository. Browser checks cover desktop/320px/390px, search, keyboard
cycling, auto cycling, hover/focus pause, reduced motion, E-paper, no-JS
fallbacks and the Dosis drawer. Keep the /drugs/ canonical and sitemap entry.
