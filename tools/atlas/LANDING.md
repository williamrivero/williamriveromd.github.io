# Atlas landing composition

`build_atlas_home.py` applies `landing_composition.py` after building the home page.
The adapter reads the existing five section cards and search catalog, checks their
counts agree, and generates the hero selector, previews, count tiles and scenarios.
It preserves the original library, search, recent items and Imago links.

For a landing-only change (including a sparse checkout):

```
python3 tools/atlas/landing_composition.py
python3 tools/atlas/landing_composition.py --check
node tools/atlas/test_landing.cjs
node tools/test_hero_effects.cjs
```

The browser check uses local page/assets with production fallbacks for unchanged
images. Set `PLAYWRIGHT_PATH` if Playwright is installed outside `~/.cache/kc-shots`.
Full Atlas content changes still use `build_atlas.py`. CSS and JS live in
`assets/atlas-landing.*`; the adapter refreshes their content hashes. Shared hero
motion uses `.at-hero` / `.at-visual` with a decorative halo, preserving clinical
images and text. Category motion stops for reduced motion, Dim/E-paper, hidden or
offscreen pages, hover/focus and the Pause control.
