# Marker review v3

Approved v3 artwork, now integrated into `assets/locator.js` and `assets/locator.css`. Open `sheet.html` manually to review; no browser was used during generation. Archived v2 files are preserved in `v2/`.

Regenerate: `python3 tools/locator/marker-review/render_review.py`

Check: `python3 tools/locator/marker-review/check_marker_palette.py --write`

Edit `marker-palette.json` as the palette source. `refine_palette.py` and `refined-colors.json` belong to the historical v2 exploration and are not used by v3.

White glyphs retain original geometry; hue-matched underpainting adds approximately 1.11 px of visible outline per edge at 32 px (scales with marker size). Soft gradient, highlight, shadow, dual pin rim, bottom-tip anchor, and selected turn/beacon remain. E-paper SVGs are byte-identical to v2. Dark has a subtle additional glow.

Contrast is flat white versus opaque outline, not a claim about fill contrast or guaranteed small-size human readability. Thin rasterized edges may antialias. CVD uses Machado severity 100, clipped linear sRGB, D65 Lab and ΔE76 <12 flags; this is a screening heuristic, not a color-only safety certification. The sheet includes every v2/v3 color comparison, both CVD strips, all theme/size panels, per-type collisions and two 390 px schematic maps. No external requests.

| Type | Fill | Outline | Glyph/outline | Fill/white |
|---|---|---|---:|---:|
| HD private | #009C9A | #003837 | 12.96 | 3.38 |
| HD government | #398B39 | #153215 | 14.01 | 4.26 |
| PD First | #299FE5 | #0F3952 | 12.16 | 2.92 |
| Transplant | #9E32A8 | #39123C | 15.84 | 6.04 |
| YAKAP | #E0AC00 | #513E00 | 10.30 | 2.08 |
| GAMOT | #23CED1 | #0D4A4B | 10.01 | 1.94 |
| TB-DOTS | #E13243 | #511218 | 14.49 | 4.43 |
| Hospital | #0864B8 | #032442 | 15.73 | 5.96 |
| Laboratory | #59616B | #202327 | 15.78 | 6.27 |
| Blood services | #AE1551 | #3F081D | 16.62 | 6.94 |
| Ambulance | #E38A00 | #523200 | 11.57 | 2.66 |
| DSWD | #4434BA | #181343 | 17.31 | 8.59 |
| PCSO | #ED5B16 | #552108 | 13.06 | 3.44 |
| Malasakit | #ED3994 | #551535 | 13.59 | 3.74 |
| CSWDO / MSWDO | #774722 | #2B1A0C | 16.72 | 7.75 |
| Mayor’s desk | #79AB79 | #2C3E2C | 11.46 | 2.65 |
| District office | #7660E4 | #2A2352 | 14.38 | 4.60 |

deuteranopia: minimum 7.4; flagged: hd-government / tbdots (9.09); yakap / ambulance (7.4); ambulance / pcso (8.2).

protanopia: minimum 7.28; flagged: transplant / hospital (7.28); laboratory / blood (11.07).

## Production wiring

`markerArtwork` embeds the approved pin and black glyph SVGs without artwork network requests. Runtime aliases: hd-private → hd, hd-government → hd-public, transplant → kt, hospital → hospitals, laboratory → laboratories, district → congressional. `assist-local` uses its own heart-in-hand glyph for its category chip (Dec 7 2026, Dr. Rivero). Individual assistance locations use their own subtype glyph.

`markerSvg` supplies Key, Show/More services, assistance filters, list tiles, and card headers. Shade changes replace inline glyphs even before map activation. CSS `--lc-marker-*` tokens supply card header tints. `spriteSvg` preserves a bottom-tip anchor in a 48×48 CSS-pixel hit box with a 32×32 pin, rasterized at 144×144 / pixelRatio 3. `spriteTypes(true)` limits rasterization to activated layers. Multi-service badges occupy the top of that box, preserving the primary pin tip. Precision labels remain authoritative for approximate locations.

The selected `.lc-selected-marker` uses the same sprite with `anchor: "bottom"`; turn and beacon stop for reduced motion and E-paper. Clusters remain circles with 0.65 fill opacity. `test_marker_v3.cjs` checks approved artwork, anchors, lazy sprites, monochrome, motion, and the 30 KiB gzip sprite ceiling. All variants total 3,176 gzip bytes (Node zlib default), up 1,671 bytes from the prior 1,505. See `../DESIGN-PALETTE.md` for contrast and retained CVD flags.
