# Downloads landing composition

`build_handouts_index.py` generates `/downloads/`. The RCM hero, category totals,
real handout cover previews, and role scenarios are assembled by
`landing_composition.py` from the same published rows as the searchable library.
Each row belongs to one category; totals count handouts, including the printable
web form, rather than PDF files. No clinical handout content is changed.

Edit `assets/handout-landing.css` and `.js`; the builder embeds them so the
controller and its catalog data are deployed atomically. Shared navigation,
appearance, Care Loop branding, and sharing use the existing site shell.
The matching share image uses the approved reverse logo and an existing cover.

Build and verify (Python 3.12+ with Pillow/pypdf; Poppler `pdfinfo` available):

```sh
python3 tools/handouts/build_handouts_index.py
python3 tools/handouts/build_handouts_index.py --check
node tools/handouts/test_landing_motion.cjs
python3 patch_site_nav.py --check --page downloads/index.html
git diff --check
```

The controller stops automatic changes on hover, focus, hidden tabs, an offscreen
hero, reduced motion, E-paper, and data saver. Manual previous/next controls and
arrow keys remain available. Without JavaScript the first preview, final totals,
all category links, scenarios, and the complete library remain readable.

Browser verification: desktop and 320/390 px phone widths, keyboard selection,
search, category query links, the Prepare & print PDF load, and E-paper/Dark modes.
Keep catalog card markup unchanged when adjusting this composition.
