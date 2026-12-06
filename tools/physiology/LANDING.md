# Physiology course landing

`landing.py` adapts the course home to the shared RCM landing composition. It is called by `build_course.home_page`; running it directly refreshes the decorated home without regenerating clinical sections or stripping shared chrome. Group membership and reading estimates come from `course.MODULES` (0–3, 4–10, 11–12). No clinical counts are inferred.

Edit `assets/physiology-landing.css` and `.js`, then run:

```
python3 tools/physiology/landing.py
python3 tools/refresh_hero_effects.py --only physiology
node tools/test_hero_effects.cjs
PLAYWRIGHT_MODULE=/path/to/playwright node tools/physiology/test_landing.cjs
```

The browser test expects a local HTTP server on port 8873; set `PHYSIOLOGY_ORIGIN` to override. The full course builder needs Python 3.12 or later for its existing f-string syntax.

Rebuild the share card with `PLAYWRIGHT_MODULE=/path/to/playwright node tools/physiology/build_landing_og.cjs`. It uses canonical Care Loop artwork and the existing Module 0 concept tile. The share-image path is unique to this landing refresh.

The shared effects renderer recognizes `.pl-hero` / `.pl-visual`. This entrypoint requests the new renderer version; existing landing entrypoints remain compatible. The visual receives a decorative halo, never image disintegration. Rotation stops with keyboard focus, hover, hidden tabs, offscreen content, reduced motion, low-motion appearance modes and Data Saver. All path destinations and final counts remain native links/text without JavaScript.
