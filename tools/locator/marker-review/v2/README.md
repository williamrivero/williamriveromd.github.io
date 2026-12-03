# Standalone marker review — December 3, 2026

Open `sheet.html` directly. It embeds all SVG and CSS, makes no external requests, and does not load any locator assets. No browser was launched. No build, data, existing sprite, or site file was changed by this track. No commit or push.

The final 17:55–17:56 addendum supersedes earlier shapes and letters. The supplied reference was visually inspected; all geometry here was authored independently on a 24 px grid. `pins/` contains 17 colored teardrops; `glyphs/` contains 17 black standalone glyphs. P/G are drawn paths, not font dependencies. E-paper uses the black glyph key, without gradients or color. All pin bodies share a teardrop; glyph silhouettes carry category differences.

## Reproduce and check

```sh
python3 tools/locator/marker-review/render_review.py
python3 tools/locator/marker-review/check_marker_palette.py --write
```

`refine_palette.py` is an optional constrained hue search using a fixed seed; `refined-colors.json` freezes the selected result for rendering. It is not a locator data generator. The checker uses WCAG relative luminance, Machado 2009 severity-100 matrices in linear sRGB with gamut clipping, and Euclidean CIELAB D65 ΔE76 (not ΔE2000). Threshold 12 is a review heuristic, not proof of perception. All 136 pairs are evaluated in normal vision and both simulations for Light, Dim, and Dark. E-paper is black/white, 21:1, distinguished by glyph rather than hue. Flags are warnings; failing white contrast exits nonzero. A successful checker exit does not mean color-only distinction passes.

White glyph contrast is measured against the flat fill. The gradient adds only dark shading, so it cannot lower that ratio; the white highlight is confined to the outer rim above the glyph. Pin/map contrast is reported against background, earth, water, and park surfaces. Many dark-theme fills fall below 3:1; the SVG includes a white outer and dark inner rim. This is a proposed boundary treatment, not a verified whole-basemap contrast pass. Verify boundary visibility on actual tiles before approval.

The phone mock is schematic geometry, not a geographic screenshot. Colors come from the local `work/tiles/styles/2026-12-02/{light,dark}.json` earth/water/park layers. The configured 2026-12-03 remote endpoint returned HTTP 403; current deployed colors remain unverified. Dim uses the locator's dark basemap selection. Site `--teal` (#1A6B72) is retained for private HD; `--navy` (#1F3864) is retained as the cluster rim. Other fills are review-specific to meet contrast and hue constraints.

## Later wiring — only after approval

- Keep this directory isolated until approved. No integration is authorized by these files.
- MapLibre sprite geometry: 24 × 24 logical cells, with exports at 1×, 2×, and 3× (24/48/72 physical pixels). Display at 28–32 CSS px as reviewed; use a single 40 px selected DOM overlay. If sprite padding is introduced, record the content box and offset precisely.
- Anchor every teardrop at bottom center: SVG (12,24), normalized (0.5,1). Use `icon-anchor: bottom`; a DOM overlay uses bottom anchoring and `transform-origin: 50% 100%`. No shadow may move the location anchor. The E-paper glyph key is not a map-pin replacement without a separately reviewed location treatment.
- Keep at least 44 × 44 CSS px hit areas independent of visual size. Announce the full type and label; do not depend on hue. Supply a text Key in E-paper.
- Cluster stays circular: 65% fill opacity, crisp 2 px navy ring, opaque navy count. It never rotates. Do not reuse the cluster symbol for PD. Check the composited count against actual underlying map colors.
- Only one selected pin rotates (4 seconds) with two 2-second beacon rings at its location. The sheet has a Pause motion checkbox and reduced-motion disables rotation and rings. Later integration must stop/pause on deselection, closed panel, hidden document, and offscreen map bounds; those lifecycle hooks are intentionally absent in this static mock.
- Proposed incremental production budget: <=25 KB gzip for all marker sprites and metadata combined, <=2 KB gzip for selected-marker CSS, no new requests before optional services activate. Raster exports must be measured separately; this SVG sheet is not the production payload. Avoid one DOM element per result. Reuse static sprites; retain only one animated overlay.
- Before release: human review of 28/32 px glyphs, real Light/Dim/Dark/E-paper tile checks, touch-target checks, and the locator performance harness. No browser rendering or phone validation was performed here. An attempted ImageMagick MSVG raster preview did not resolve CSS `currentColor`/gradient opacity reliably and is not acceptance evidence.

## Palette

All fills below are identical in Light, Dim, and Dark; E-paper glyphs are #000000 on #FFFFFF. Shape is teardrop for every colored pin.

| Type | Glyph | Color | White contrast |
|---|---|---|---|
| HD private | machine-p | #1A6B72 | 6.20:1 |
| HD government | machine-g | #456A51 | 6.12:1 |
| PD First | bag | #026CA3 | 5.71:1 |
| Transplant | kidney | #4C205B | 12.61:1 |
| YAKAP | house-cross | #8E7106 | 4.65:1 |
| GAMOT | capsule | #4C7D7C | 4.63:1 |
| TB-DOTS | lungs | #7D292F | 9.42:1 |
| Hospital | cross | #005BAC | 6.79:1 |
| Laboratory | flask | #36475C | 9.49:1 |
| Blood services | drop | #5E1D30 | 12.39:1 |
| Ambulance | ambulance | #9A6B33 | 4.64:1 |
| DSWD | people | #2B05A5 | 12.59:1 |
| PCSO | hand-rays | #9B2B09 | 7.66:1 |
| Malasakit | hands-heart | #660D43 | 12.33:1 |
| CSWDO / MSWDO | person-arc | #4D2806 | 12.95:1 |
| Mayor’s desk | city-hall | #577D51 | 4.71:1 |
| District office | document-pin | #020BD4 | 10.49:1 |

## Before / after

- hospital: #009BA5 → #005BAC. Illustrative reference teal; image does not specify an exact hex.
- pd: #1F3864 → #026CA3. Earlier spec cluster-navy PD, not a sampled image color.
- dswd: #0072B2 → #2B05A5. 17:50 written spec DSWD blue.

## Remaining collisions

- normal: minimum ΔE76 10.78; hd-private / gamot (10.78).
- deuteranopia: minimum ΔE76 10.92; hd-private / gamot (10.92); hd-private / laboratory (10.95); laboratory / malasakit (11.89).
- protanopia: minimum ΔE76 9.65; hd-private / gamot (9.65).

These are shared across all three color themes. Distinguish the remaining pairs by machine/capsule/flask/hands-with-heart geometry and the text Key. Hospital/PD/DSWD and ambulance/PCSO all clear ΔE76 12 in both simulations. Full surface contrast and pair details are in `palette-report.json`. Color-only distinction is not approved.
