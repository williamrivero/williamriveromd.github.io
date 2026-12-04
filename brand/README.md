# Renal Care Matters — Care Loop

Approved December 4, 2026. The mark is a navy and teal care loop with a transparent kidney-shaped opening. Wordmarks use outlined Galvji Bold lettering; no installed font is required.

Canonical assets: brand/care-loop-v2/. Existing public filenames remain compatible:
- icon.svg: navy/teal; icon-dark.svg: white; icon-mono-navy.svg: navy.
- logo-horizontal-light.svg: primary two-line name beside the symbol, with dark and stacked companions.
- favicon.svg: navy, changing to ivory in dark browser chrome; PNG and ICO fallbacks use navy.
- care-loop-v2/master/rcm-horizontal-reverse.svg: compact header/footer wordmark.

Palette: navy #071B42, teal #008C82, ivory #FAF7F0. App accents: Dosis teal, Calculo #365CB0, Schola #705393, Paratus #B44C37.
Keep clear space of at least one fifth of the symbol width. Prefer the unframed single-color mark at 16px. App icons are opaque square sources; their symbols fit inside the maskable safe circle. Operating systems apply their own masks.

assets/site-nav.js supplies the desktop lockup and mobile menu symbol. Run python3 patch_site_nav.py after edits; never modify fingerprinted copies directly.
python3 tools/brand/identity.py restores canonical app icons, aligns manifest colors, refreshes offline identity hashes and updates workers. Generator hooks preserve identity refresh on later builds. Worker activation refreshes branded assets while preserving saved pages, progress and downloaded data. Offline activation tolerates failed refreshes.

Browsers and operating systems may retain old bookmark/launcher icons until their next refresh. The server requires revalidation for identity assets.
