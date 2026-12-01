# Placing the December 1, 2026 Journal Club art

Prompts: `HANDOFF.md` in this folder (OG13–OG16 share cards, VA13–VA16 visual abstracts). Run everything from the repo
root. Dr. Rivero reviews the art before it is committed (same rule as the earlier batches).

## 0. Before placing: check the art

- Read `~/Downloads/Journal Club Images Dec 1/images/AUDIT.md`.
- Open each PNG and read every word and number back against HANDOFF.md (the VA numbers were copied from the pages on
  December 1, 2026; if a page was edited since, re-check them against the page, not the prompt).
- Check that nothing important sits in the crop margins: cards lose the top and bottom ~109 px of a 1536 × 1024 image,
  visual abstracts lose ~80 px. If something would be cut, ask Codex for a regeneration rather than editing the script.

## 1. Place (one command)

```bash
python3 tools/journal_club/place_dec1.py --src "$HOME/Downloads/Journal Club Images Dec 1/images" --status
python3 tools/journal_club/place_dec1.py --src "$HOME/Downloads/Journal Club Images Dec 1/images"
# one entry only:  ... --only majesty-obinutuzumab-membranous
```

What it does, per slug whose PNG is present (idempotent; tested on a scratch copy with dummy PNGs):

| Input | Output |
|---|---|
| `journal-club-<slug>.png` | `images/og/journal-club-<slug>.jpg` (1200 × 630, ≤ 300 KB) + `.webp` + `.final` marker (so `make_placeholders.py` never overwrites it) |
| (same card) | `images/journal-club/tiles/<slug>.webp` (320 × 320), cut from the card's illustration panel, replacing the placeholder tile |
| (same card) | `journal-club/<slug>.html` `og:image` → `…jpg?v=2`; `journal-club/index.html` tile src → `…webp?v=2` (the placeholder art was live under the same names) |
| `journal-club-va-<slug>.png` | center-cropped to 16:9, then `tools/journal_club/wire_visual_abstracts.py --src` writes `images/journal-club/va/<slug>.webp` (1600), `-800.webp`, `.jpg` and inserts the "Visual abstract" figure right after the "In plain words" box (VA-START/END markers), with the alt text already added to `ALT` in that script |

No HTML needs to be pasted by hand: the four ALT entries are already in `wire_visual_abstracts.py` (they do nothing until
the image files exist), and the figure markup comes from its `figure()` template, identical to VA1–VA12. (So no
commented-out blocks were added to the pages: the wiring script strips and rewrites the VA block on every run, and a
hand-written commented copy would sit beside the real one.)

**Tile crop:** the default box is `(820, 120, 1180, 480)` on the 1200 × 630 card, the middle of the right-hand panel. Look
at the four tiles (`images/journal-club/tiles/<slug>.webp`); if the motif is cut badly, change `TILE_BOX[<slug>]` in
`place_dec1.py` and run it again for that slug with `--only`.

## 2. Re-run the section patchers

```bash
python3 tools/journal_club/apply_study_tools.py --no-index   # drop --no-index if pagefind is installed
python3 patch_theme_modes.py
python3 tools/journal_club/apply_study_tools.py --check
python3 tools/journal_club/wire_visual_abstracts.py           # expect "0 page(s) changed" (idempotent)
python3 tools/journal_club/make_placeholders.py               # must print nothing for the four slugs (.final present)
```

## 3. Check

- Open each of the four pages at 1280 and 390 px in Light and Dark: the visual abstract sits after "In plain words",
  fits the column, and "Download the visual abstract" works.
- Landing page: the four tiles show the new art.
- Share-card size: `ls -l images/og/journal-club-{bicaricu-2-bicarbonate-severe-acidemia,icraki-intermittent-vs-continuous-rrt,find-ckd-finerenone-without-diabetes,majesty-obinutuzumab-membranous}.jpg` (each ≤ 300 KB).
- Optional: add a What's new entry in `data/site-updates.json` ("Illustrated share cards and visual abstracts for the
  four December appraisals") and run `python3 tools/updates/build_updates.py`.

## Files to commit

`images/og/journal-club-<slug>.{jpg,webp,final}` × 4, `images/journal-club/tiles/<slug>.webp` × 4,
`images/journal-club/va/<slug>{.webp,-800.webp,.jpg}` × 4, the four `journal-club/<slug>.html` pages,
`journal-club/index.html`, `tools/journal_club/place_dec1.py`, `tools/journal_club/wire_visual_abstracts.py`,
and anything the patchers in step 2 changed. Do not commit the source PNGs or AUDIT.md.
