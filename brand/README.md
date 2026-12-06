# Renal Care Matters — Care Loop

Original identity approved December 4, 2026; refined silhouette approved December 6, 2026. The mark is a navy and teal care loop with a transparent kidney-shaped opening. Wordmarks use outlined Galvji Bold lettering; no installed font is required.

Canonical assets: brand/care-loop-v2/. Existing public filenames remain compatible:
- icon.svg: navy/teal; icon-dark.svg: white; icon-mono-navy.svg: navy.
- logo-horizontal-light.svg: primary two-line name beside the symbol, with dark and stacked companions.
- favicon.svg: navy, changing to ivory in dark browser chrome; PNG and ICO fallbacks use navy.
- care-loop-v2/master/rcm-horizontal-reverse.svg: compact header/footer wordmark.

## Production default

Standing instruction from Dr. Rivero, December 5, 2026: use this approved new
logo for all current and future Renal Care Matters productions, across guides,
figures, visual abstracts, share cards, handouts, PDFs, slides, videos, and apps.
Existing materials being edited or regenerated use the same identity. Use the
canonical SVG artwork directly (or its supplied PNG export when necessary),
with the color or reverse variant suited to the background. Exported files
must carry their own logo; the surrounding website header is not a substitute.
Do not recreate the mark with text, AI-generated artwork, or an older logo.
Keep clinical figures readable and retain each production's approved layout.

Palette: navy #071B42, teal #008C82, ivory #FAF7F0. App accents: Dosis teal, Calculo #365CB0, Schola #705393, Paratus #B44C37.
Keep clear space of at least one fifth of the symbol width. Prefer the unframed single-color mark at 16px. App icons are opaque square sources; their symbols fit inside the maskable safe circle. Operating systems apply their own masks.

assets/site-nav.js supplies the desktop lockup and mobile menu symbol. Run python3 patch_site_nav.py after edits; never modify fingerprinted copies directly.
python3 tools/brand/identity.py restores canonical app icons, aligns manifest colors, refreshes offline identity hashes and updates workers. Generator hooks preserve identity refresh on later builds. Worker activation refreshes branded assets while preserving saved pages, progress and downloaded data. Offline activation tolerates failed refreshes.

Browsers and operating systems may retain old bookmark/launcher icons until their next refresh. The server requires revalidation for identity assets.

## Approved silhouette refinement — December 6, 2026

The canonical `care-loop-v2/` filenames now contain the approved smooth outer
contour and smoother kidney opening. The versioned folder name is retained for
compatibility; do not restore its earlier geometry from history. Navy #071B42,
teal #008C82, ivory #FAF7F0, outlined wordmarks and proportions remain the identity.
Use the canonical SVGs directly; PNG and ICO exports have been refreshed.
The distinct app symbols are unchanged.

For the primary social card, use the color mark on a softly lit ivory medallion.
At 1200×630, the symbol SVG viewport is 232×232 and the ivory disc diameter is
256 (radius 128); the colored mark itself is about 201 px across. Preserve this
narrow border rather than the earlier 280 px disc. The medallion is a social-card
presentation, not a required background for every logo use. Keep transparent
symbol variants for other formats. The approved card uses Manrope ExtraBold 800,
104 px for the two-line main title with -5 px letter spacing, a deep navy stage,
teal dot-matrix wave, restrained angled light, and no personal name in its title.
Build source: `tools/home/build_share_card.py`; renderer: `tools/home/render_share_card.cjs`.

Rebuild the Care Loop PNG and ICO exports with `node tools/brand/render_care_loop.cjs`
(requires `@resvg/resvg-js` and Python Pillow). This keeps standalone icon PNGs
transparent and app tile PNGs opaque; it leaves distinct app symbols untouched.
