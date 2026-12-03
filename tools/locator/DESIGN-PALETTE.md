# Approved v3 marker palette

All map pins are teardrops with a bottom-tip anchor. Clusters remain lighter circles (0.65 fill opacity). Light, Dim, and Dark share fills; E-paper uses the approved black glyphs. White glyph contrast is measured against the hue-matched outline, not the bright fill.

| Type | Shape | Glyph | Fill | Outline | Glyph/outline contrast | Fill vs white | Flagged CVD collisions |
|---|---|---|---|---|---:|---:|---|
| HD private | teardrop | machine-p | #009C9A | #003837 | 12.96:1 | 3.38:1 | None flagged |
| HD government | teardrop | machine-g | #398B39 | #153215 | 14.01:1 | 4.26:1 | deuteranopia: tbdots (9.09) |
| PD First | teardrop | bag | #299FE5 | #0F3952 | 12.16:1 | 2.92:1 | None flagged |
| Transplant | teardrop | kidney | #9E32A8 | #39123C | 15.84:1 | 6.04:1 | protanopia: hospital (7.28) |
| YAKAP | teardrop | house-cross | #E0AC00 | #513E00 | 10.30:1 | 2.08:1 | deuteranopia: ambulance (7.4) |
| GAMOT | teardrop | capsule | #23CED1 | #0D4A4B | 10.01:1 | 1.94:1 | None flagged |
| TB-DOTS | teardrop | lungs | #E13243 | #511218 | 14.49:1 | 4.43:1 | deuteranopia: hd-government (9.09) |
| Hospital | teardrop | cross | #0864B8 | #032442 | 15.73:1 | 5.96:1 | protanopia: transplant (7.28) |
| Laboratory | teardrop | flask | #59616B | #202327 | 15.78:1 | 6.27:1 | protanopia: blood (11.07) |
| Blood services | teardrop | drop | #AE1551 | #3F081D | 16.62:1 | 6.94:1 | protanopia: laboratory (11.07) |
| Ambulance | teardrop | ambulance | #E38A00 | #523200 | 11.57:1 | 2.66:1 | deuteranopia: yakap (7.4); deuteranopia: pcso (8.2) |
| DSWD | teardrop | people | #4434BA | #181343 | 17.31:1 | 8.59:1 | None flagged |
| PCSO | teardrop | hand-rays | #ED5B16 | #552108 | 13.06:1 | 3.44:1 | deuteranopia: ambulance (8.2) |
| Malasakit | teardrop | hands-heart | #ED3994 | #551535 | 13.59:1 | 3.74:1 | None flagged |
| CSWDO / MSWDO | teardrop | person-arc | #774722 | #2B1A0C | 16.72:1 | 7.75:1 | None flagged |
| Mayor’s desk | teardrop | city-hall | #79AB79 | #2C3E2C | 11.46:1 | 2.65:1 | None flagged |
| District office | teardrop | document-pin | #7660E4 | #2A2352 | 14.38:1 | 4.60:1 | None flagged |

CVD screening: Machado severity 100, clipped linear sRGB, D65 Lab, ΔE76 <12. Colors alone do not distinguish every type; original glyphs and HD P/G tags provide the independent cue. See `marker-review/check_marker_palette.py` and its approved report.

Sprites: 144×144 raster pixels at pixelRatio 3 = 48×48 CSS pixels; drawn pin 32×32, tip at (24,48), icon-anchor bottom. No SVG URLs or additional artwork requests. Approximate locations retain their precision labels; they use the same approved pin identity.
