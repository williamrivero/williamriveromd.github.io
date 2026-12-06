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

## Five section landings

`section_composition.py` derives the section reels from the illustration TABS,
3D model definitions, or generated case JSON. It calls the same `render()` used
by the overview. The five generators call this adapter; the existing header is
retained in an inert `<template>` for its generator-owned subtitle, search,
chips, notes and refresh markers. Only the new hero is exposed in the DOM.
The `.at-hero` / `.at-visual` registration in the shared effects covers all six
pages without duplicate canvases. Clinical images always retain their pixels;
the effect is a decorative halo.

Use Python 3.12 or newer (the preexisting case generators use modern f-strings):

```
python3.13 tools/atlas/build_pathology.py
python3.13 tools/atlas/build_radiology.py
python3.13 tools/atlas/build_videos.py
python3.13 tools/atlas/build_atlas.py
python3.13 tools/atlas/section_composition.py --check
python3.13 tools/atlas/build_atlas_3d.py --check
node tools/atlas/test_landing.cjs --static
node tools/atlas/test_landing.cjs
node tools/test_hero_effects.cjs
```

Also run each case generator and `build_atlas.py` with `--check`. The added 3D
`--check` validates landing freshness and the presence of the existing bundle;
it does not rebuild or compare the unchanged WebGL bundle. A viewer source edit
still requires the normal esbuild workflow documented in `build_atlas_3d.py`.

The browser test has a four-minute internal limit and closes contexts and its
Chromium browser in `finally`. It routes local assets without starting a server,
with production fallback for unchanged assets. Screenshots default to
`/Volumes/Lexar/GitHub/atlas-sections-landing-shots/`:
`{illustrations,3d,pathology,radiology,videos}-{desktop,phone}.png`.
`ATLAS_SHOTS` and `PLAYWRIGHT_PATH` can override the destination and package path.

`node tools/atlas/render_model_previews.cjs` captures five genuine model views.
Until those captures exist, the 3D hero explicitly labels its images as related
Atlas illustrations, not viewer screenshots. After capture, regenerate all
pages and the offline manifest with the commands above. See
[SECTION-LANDINGS-REVIEW.md](SECTION-LANDINGS-REVIEW.md) for this run's limits.

## Follow-up preview workflow

The renderer derives one representative per category from the model source, waits
for its labels and completed loading, and exports a branded 960×540 WebP under
300 KB to `images/atlas-thumbs/model-<id>.<sha1-8>.webp`. It honors
`PLAYWRIGHT_PATH`, uses Chromium, has a three-minute limit, and closes page,
context and browser in `finally`. Existing hashed files remain available.
The section adapter selects the newest matching preview, or retains the labeled
companion illustration when none exists. `build_atlas.py` refreshes the 3D
landing via `apply_3d()` without requiring an unchanged viewer bundle rebuild.

Run `node tools/atlas/render_model_previews.cjs`, then
`python3.13 tools/atlas/build_atlas.py`, followed by the freshness and browser
checks above. Inspect all five model previews as well as the landing screenshots.
The section navigation/notice has its own opaque foreground backing; other
landing waves are unchanged. The illustration search responds to width changes
and retains its full accessible label, with a short no-JavaScript placeholder.
