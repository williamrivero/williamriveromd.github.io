# Videos landing composition (/watch/)

`landing_composition.py` gives `watch/index.html` the RCM landing composition (Dec 7 2026): dark hero with the
group reel (prev / pause / next), lead, actions and meta line; the "screening room" right panel; count tiles (all
videos, the group on the reel, minutes in all); three "start here" scenarios. The video library in `<main>` (built by
`tools/academy/explainers/build_watch_pages.py` from `VIDEOS` / `GROUPS`) stays the source of truth: the composition
reads the groups, cards, posters and running times from it. `build_watch_pages.py` calls `apply()` after writing the
page, so a full rebuild keeps it; for a landing-only change run:

```
python3 tools/watch/landing_composition.py          # idempotent, WL-COMPOSITION markers
python3 tools/watch/landing_composition.py --check
```

Right panel ("screening room"): one screen showing each explainer's poster with a slow Ken Burns push-in while a
progress bar fills (7 s), then a cross-fade to the next video; group, title, length, tool link and an "Up next" queue
below. The screen is an `.xpl-thumb`, so a tap plays the video in the shared lightbox (`explainer_embed.py`); without
JavaScript it links to `/watch/<name>`. The bar's `animationend` advances the screen, so every CSS pause also stops the
timer: panel Pause (shared with the reel's Ⅱ), hover, keyboard focus, `.rcm-fx-still` ("Pause hero effects", off screen,
data saver). Reduced motion, Dim, E-paper and motion off show the first poster still; print shows it with the queue.
Short reel labels for long group headings: `SHORT`. Scenarios: `SCENARIOS` (each links to the group holding a video).
Edit `assets/watch-landing.css|js`, then rerun the script to refresh the `?v=` hashes. The hero is registered in
`assets/rcm-hero-effects.js` as `.wl-hero` / `.wl-visual`.
