# Journal Club visual abstracts

All 26 abstracts share the approved three-column structure, with a separate stacked phone composition. Trial, crossover, cohort, case-report, mechanism, modeling and evidence-review layouts retain the actual study design. Purple header bars, a softly tinted analysis/intervention column, informative original vector pictograms, scaled data graphics, a slim trust row and outlined conclusion form the house template. No publisher artwork or reference image is included.

Regenerate from the repository root:

```sh
python3 tools/journal_club/render_visual_abstracts.py
python3 tools/journal_club/wire_visual_abstracts.py
python3 tools/journal_club/render_visual_abstracts.py --check
```

`content.json` retains the clinical wording and every existing number. `layout.json` assigns every content item to a panel, records study design, meaningful arm labels, trust markers, and exact page-sourced confidence intervals. Verdict labels and badge colors are read from each appraisal page on regeneration. Supplemental dose/follow-up phrases are supported by the current pages. Crossover and observational comparisons never imply parallel random assignment.

The desktop type scale is Inter: title 46 px Bold 700, header 34 px Bold, label 24 px Bold, key value 34 px ExtraBold 800, body 21 px Medium 500, arm labels 21 px Bold, small/citation/trust 18 px Medium. Leading is 1.35. Phone layouts use a 480 px native width, 38 px titles and 30 px headers, with the same body, number and minimum sizes; they stack all content without cutting words. Embedded Inter Medium, Bold and ExtraBold subsets and exact advance metrics make wrapping reproducible without network access or installed fonts. SIL OFL licensing is included. Earlier Regular/Semibold subsets remain for compatibility.

The palette comes from Journal Club: purple #4B3280 / pale purple #efeaf8; teal #1A6B72 / light teal #e3f1f0; navy #1e2a38; complementary coral #c45c45. Treatment/comparator colors match bar colors. Comparisons of models, regions, trial size or planned versus observed effects use purple outline/solid bars to avoid implying treatment groups. All paired bars start at zero and share one linear scale within a comparison. Forest plots use a shared logarithmic scale within each abstract, exact page CIs and a no-effect reference. No intervals are estimated. Coverage bars use 0–100% and retain the distinct travel-time thresholds.

The public-domain Philippines country geometry is from Natural Earth (https://www.naturalearthdata.com/about/terms-of-use/); it is a locator outline, not a reproduced journal map. No coverage shading or measured routes are invented. All other diagrams are original editable SVG primitives, with separate SVG text labels, no photos, gradients or 3D effects.

The four full-text paths remain `-fulltext.svg`; the other 22 are `-calm.svg`. Phone companions are `-calm-mobile.svg`. Content-hash URLs prevent stale graphics. Wiring preserves page alt text, captions and abbreviations. The 640 px page cap remains; the full-screen lightbox uses the desktop companion and retains zoom and Escape closure. No review or sign-off tag is added.

Column-header number badges were removed at final approval. WebP companions are rendered at 2× from the final SVGs, quality 88; desktop JPEG fallbacks are refreshed from the same render. Run `node tools/journal_club/render_visual_abstract_rasters.cjs --scratch /path/to/work/rasters`, then rerun wiring. `--check` verifies source/output hashes and pixel dimensions against `raster-manifest.json`. Requires Playwright Chromium, cwebp and ImageMagick. Pages prefer phone SVG then phone WebP at phone widths; desktop SVG then WebP otherwise; img uses the current JPEG fallback. The lightbox and download target the sharp vector SVG.
