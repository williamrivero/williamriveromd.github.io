# Academy landing composition

Dec 26 2026: `data/academy-groups.json` is the source for role groups and their tracks. Add or remove a track there (the old `wire_landing.py` scripts no longer apply to the home page), then run both builders:

- `build_regulations.py` (`--check`) writes `academy/dialysis-regulations.html` (Dialysis Rules and Laws) from `data/dialysis-regulations.json`: edit the JSON, move `checked` only after opening the links again. Linked from the physicians, administrative-staff and staff-requirements pages, the home page and three track homes.
- `build_groups.py` (`--check`) writes `academy/physicians.html`, `technicians.html`, `ancillary-staff.html`, `administrative-staff.html`, and the requirements, onboarding and new-role block in `nephrology-nursing.html`.
- `build_landing.py` refreshes the marked landing block in `academy/index.html`: hero, Book of Tracks, the "Which one is you?" picture (person positions in `SPOTS`, phone faces in `images/academy/landing/group-faces.webp`), and the folded list of all tracks.

Old addresses (`/academy/#track-physicians`, `#nursing-role`, ...) are forwarded to the group pages by a small script in the landing block (`MOVED`), because the site menu still uses them. The picture and every link work without JavaScript.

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
