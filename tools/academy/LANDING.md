# Academy landing composition

The hand-maintained `academy/index.html` retains its course directory, clinical content, navigation, study tools and install drawers. `build_landing.py` refreshes only the marked landing block and its asset references. It derives each category count and preview links from the retained `.acad-tracks` directory; add or remove courses there and in the full Tracks section before rebuilding. These counts describe course homes, not modules.

The hero follows the RCM landing composition: Manrope content, Inter shared controls, system monospace count tiles, approved Care Loop identity, and a changing course preview. Auto changes stop for keyboard focus, hover, hidden/offscreen state, reduced motion and E-paper; previous/next remain available. All directory links and final counts are present without JavaScript.

Run from the repository root:

```sh
python3 tools/academy/build_landing.py
python3 -m http.server 8769 --bind 127.0.0.1
# In another terminal, with Playwright available:
node tools/academy/build_landing_og.cjs
python3 tools/academy/build_landing.py
mkdir -p outputs
node tools/academy/test_landing_browser.cjs
```

Set `PLAYWRIGHT_MODULE` to an installed Playwright module path if necessary. The browser test defaults to localhost:8769; set `RCM_BASE_URL` to override. Screenshots go into `outputs/`. The OG renderer uses localhost:8769. Rebuild the page after changing assets so their versioned references refresh.

Existing canonical `/academy/` and sitemap entry are retained. Publication requires authorization and public verification under the RCM landing composition skill.
