# Renal Arcade landing composition

The existing `renal-arcade.html` game cards remain the content source. `build_landing.py` derives four category counts and featured artwork/copy from those cards, validates that each game belongs to exactly one category, and replaces only the landing sections. Add new games to `GROUPS` before rebuilding. Keep IDs stable for deep links.

Run from the repository root:

```
python3 tools/arcade/build_landing.py
node tools/arcade/build_landing_og.cjs
python3 tools/arcade/build_landing.py
```

The OG renderer and browser check require Playwright (`NODE_PATH` may point to an existing installation). The last build refreshes the image URL hash. Preview with a static server on port 8765, then run `node tools/arcade/test_landing.cjs`; `ARCADE_URL` overrides the test URL. The script checks the category controls, catalog counts, favorite controls, keyboard activation, pause/resume, reduced motion, E-paper, no-JavaScript fallback, and overflow at 320/390/768/1440 px.

Rotation pauses during hero hover/focus, while offscreen, and in hidden tabs. Reduced motion and E-paper disable rotation and show final counts immediately. All destinations remain ordinary links without JavaScript. Existing game descriptions, play URLs, favorites, shared navigation and Appearance controls are retained.
