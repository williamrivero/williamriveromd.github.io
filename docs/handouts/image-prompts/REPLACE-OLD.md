# Replace the old handout images — Codex brief (December 1, 2026)

Audit of every image embedded in `downloads/*.html` and their PDFs (46 old site images; the new `images/handouts/` set is excluded). **29 to replace** (29 prompts below), **12 to drop** (merged or not needed), **5 to keep** (photos only, each re-checked at print scale; attribution fixed by a retouched copy in `images/downloads/attr/`).

## Print-scale rules (Dr. Rivero, December 1, 2026)

Handout figures are planned at A4 print scale, never reused web art shrunk onto the page.

1. **Aspect ratio follows the placement.** Full column width (one column, 174 mm) → 3:2 landscape, 1536 × 1024. Half column in a two-column row (84 mm) → 1:1 square, 1024 × 1024 (or 4:5 portrait). Full-page figure → 2:3 portrait, 1024 × 1536, placed 150 mm wide on its own page.
2. **Legible at the placed size.** Every label at least 9 pt equivalent when printed (about 28 px text at 1536 px for a 174 mm figure; 38 px at 1024 px for an 84 mm figure; 23 px at 1024 px for a 150 mm full-page figure). Few words, large labels, no microtext. Each prompt states its print width.
3. **Resolution ≥ 250 dpi at the placed size.** Generate at 1536 px on the long side (1024 for squares) and deliver a 2× upscale.
4. **HTML sizing.** Images are sized by their placed width in mm (`fl-fig w174`, `fl-fig w84`, `fl-fig page`), with `height:auto` so the aspect ratio is kept; never by native pixels, never squashed by a fixed height. No site images (web heroes, OG cards, guide figures) go into a handout unless re-cropped and checked at print scale.

Save each PNG with the exact FILE NAME into `images/handouts/`. The handout agent places them (the source files in `docs/handouts/src/`) and rebuilds the PDFs.

## Audit summary

| # | Old image | Handout | Verdict | Why |
|---|---|---|---|---|
| 1 | `lipid-panel-reference-card-pdf.jpg` | wgmr-cholesterol-diet-guide | Replace → C1 | 1100 px (too small for print); old williamriveromd.com credit; 'risk categories by LDL' are not a guideline scheme. |
| 2 | `filipino-foods-avoid-vs-embrace-pdf.jpg` | wgmr-cholesterol-diet-guide | Replace → C2 | 1100 px; microtext; old credit. |
| 3 | `dietary-fats-comparison-pdf.jpg` | wgmr-cholesterol-diet-guide | Replace → C3 | 1100 px; old credit; molecule row adds nothing. |
| 4 | `heart-healthy-filipino-day-pdf.jpg` | wgmr-cholesterol-diet-guide | Drop | Merged into C2; serif title, 1100 px. |
| 5 | `filipino-glycemic-plate-diagram-pdf.jpg` | wgmr-diabetic-diet-guide | Replace → D1 | 1100 px; dense side panels; no attribution. |
| 6 | `filipino-food-gi-master-chart-pdf.jpg` | wgmr-diabetic-diet-guide | Replace → D2 | 1100 px; dark green footer band; GI numbers per Filipino food not sourced. |
| 7 | `filipino-dishes-modify-vs-limit-pdf.jpg` | wgmr-diabetic-diet-guide | Replace → D3 | 1100 px; dark footer band; microtext. |
| 8 | `7-day-diabetic-meal-plan-filipino-pdf.jpg` | wgmr-diabetic-diet-guide | Drop | Duplicates the 7-day table already in the text; unreadable at print size; dark footer band. |
| 9 | `fiber-patient-education-two-types-infographic.webp` | wgmr-fiber-food-guide | Replace → FB1 | Web 16:9 art: labels ≈ 5 pt at handout width; no attribution. |
| 10 | `fiber-patient-education-three-jobs-infographic.webp` | wgmr-fiber-food-guide | Drop | Merged into FB1; labels ≈ 5 pt at print width. |
| 11 | `fiber-patient-education-fiber-vs-vegetables-infographic.webp` | wgmr-fiber-food-guide | Replace → FB2 | Web art: small labels in print; no attribution. |
| 12 | `fiber-patient-education-filipino-food-matrix-infographic.webp` | wgmr-fiber-food-guide | Replace → F1 | Dark tiles with white text; wrong values (black beans 15 g and chickpeas 12 g per ½ cup; USDA ≈ 7.5 g and 6 g). |
| 13 | `gout-what-uric-acid.webp` | wgmr-gout-uric-acid-guide | Replace → G1 | Says febuxostat 80 mg is 'preferred in CKD' (ACR 2020: allopurinol first line); dark target bar; old credit. |
| 14 | `gout-mechanism.webp` | wgmr-gout-uric-acid-guide | Drop | Merged into G1; serif title. |
| 15 | `gout-diet.webp` | wgmr-gout-uric-acid-guide | Replace → G2 | Serif title; '2–3 liters daily' conflicts with fluid limits; no attribution. |
| 16 | `gout-hidden-ua.webp` | wgmr-gout-uric-acid-guide | Drop | Merged into G2; '2–3 liters' advice; old attribution. |
| 17 | `gout-acute-flare.webp` | wgmr-gout-uric-acid-guide | Replace → G3 | Serif title; '3 liters daily'; product bottles with drug names. |
| 18 | `gout-medications.webp` | wgmr-gout-uric-acid-guide | Drop | Dropped: dose errors (colchicine 0.5 mg every 8 h; febuxostat 'preferred in CKD and Filipinos'). Doses stay in the text only. |
| 19 | `gout-kidney-damage.webp` | wgmr-gout-uric-acid-guide | Drop | Merged into G1; says febuxostat is preferred and cites KDIGO 2024 for the urate target (both wrong). |
| 20 | `holiday-kidney-syndrome-party-food.webp` | wgmr-holiday-kidney-syndrome-guide | Drop | Merged into H1; web 16:9 art, labels ≈ 5 pt in print; old credit. |
| 21 | `holiday-kidney-syndrome-fiesta-plate.webp` | wgmr-holiday-kidney-syndrome-guide | Replace → H1 | Web 16:9 art: labels ≈ 5 pt in print; old williamriveromd.com credit. |
| 22 | `holiday-kidney-syndrome-fruit-trap.webp` | wgmr-holiday-kidney-syndrome-guide | Replace → H2 | Web art: small labels in print; old credit. |
| 23 | `holiday-kidney-syndrome-long-gap.webp` | wgmr-holiday-kidney-syndrome-guide | Replace → H3 | Web art: small labels in print; old credit. |
| 24 | `ketoanalogue-transamination-mechanism-visual-aid-hybrid-v2.webp` | wgmr-lpd-vlpd-diet-plan-ckd | Replace → K1 | Misspelled 'TRANAMINATION'; navy header bars; unsourced nitrogen numbers. |
| 25 | `ketoanalogue-filipino-protein-portion-lpd-vlpd-visual-aid-hybrid-v2.webp` | wgmr-lpd-vlpd-diet-plan-ckd | Replace → K2 | Tablet ranges conflict with the label (1 tablet per 5 kg a day); navy footer; microtext. |
| 26 | `meal-prep-fastfood-ckd-overview-infographic.webp` | wgmr-meal-prep-fastfood-ckd | Drop | Too dense to read in print; per-stage mg numbers; dark bars. Covered by M1 and the text. |
| 27 | `meal-prep-fastfood-ckd-plate-method-infographic.webp` | wgmr-meal-prep-fastfood-ckd | Replace → M1 | Serif type; per-stage potassium/fluid numbers that Dr. Rivero removed. |
| 28 | `meal-prep-sunday-batch-cook.webp` | wgmr-meal-prep-fastfood-ckd | Keep | Keep (photo, 1024 × 1024): place at 84 mm half column (≈ 310 dpi); container labels stay legible; add attribution via the retouched copy in images/downloads/attr/. |
| 29 | `meal-prep-cooking-methods.webp` | wgmr-meal-prep-fastfood-ckd | Replace → M3 | Body labels ≈ 6 pt at half-column width; no attribution. |
| 30 | `meal-prep-fastfood-order.webp` | wgmr-meal-prep-fastfood-ckd | Replace → M2 | Real restaurant brand and logo in the photo. |
| 31 | `meal-prep-carinderia-ordering.webp` | wgmr-meal-prep-fastfood-ckd | Keep | Keep (photo, 1024 × 1024): place at 84 mm half column; add attribution (attr copy). |
| 32 | `phosphorus-ckd-overview-infographic.webp` | wgmr-phosphorus-food-guide | Replace → P1 | Navy header; doctor portrait and name; uncited '18% more cardiovascular events' banner; microtext. |
| 33 | `potassium-hyperkalemia-overview.webp` | wgmr-potassium-food-guide | Replace → KP1 | 1024 px wide portrait with microtext; navy bars; personal name. |
| 34 | `sodium-targets.webp` | wgmr-sodium-food-guide | Replace → S1 | Serif type; WR logo and old credit. |
| 35 | `sodium-filipino-foods.webp` | wgmr-sodium-food-guide | Replace → S2 | Real product brands (noodles, sardines, sinigang mix); serif; navy footer. |
| 36 | `sodium-cooking-swaps.webp` | wgmr-sodium-food-guide | Drop | Merged into S2; serif fonts. |
| 37 | `sodium-hidden.webp` | wgmr-sodium-food-guide | Drop | Merged into S1; serif fonts. |
| 38 | `typhoon-signals-prepare.webp` | wgmr-typhoon-disaster-preparedness-dialysis | Replace → T1 | Two posters in one; microtext; navy footer. |
| 39 | `typhoon-gobag-during.webp` | wgmr-typhoon-disaster-preparedness-dialysis | Drop | Merged into T1; microtext; typo 'STAY STAFE'. |
| 40 | `typhoon-missed-dialysis.webp` | wgmr-typhoon-disaster-preparedness-dialysis | Replace → T2 | Dark navy background; hour-by-hour timeline that Dr. Rivero removed. |
| 41 | `typhoon-recovery.webp` | wgmr-typhoon-disaster-preparedness-dialysis | Replace → T3 | Navy bars; microtext. |
| 42 | `ckd-vaccine-seroconversion-decline.webp` | wgmr-viral-infections-vaccinations-ckd | Replace → V1 | Unsourced percentages (95/80/65/55/50%); no attribution. |
| 43 | `live-vs-nonlive-vaccine-ckd-safety.webp` | wgmr-viral-infections-vaccinations-ckd | Keep | Keep for now at 174 mm full column (labels ≈ 9 pt at that width; 1672 px ≈ 244 dpi); add attribution. Zostavax is discontinued: replace on the next revision. |
| 44 | `pre-transplant-vaccination-checklist-ckd.webp` | wgmr-viral-infections-vaccinations-ckd | Keep | Keep (photo; its tiny clipboard text is decorative): re-crop to 3:2 and place at 120 mm wide or less; add attribution. |
| 45 | `influenza-household-cocooning-philippines.webp` | wgmr-viral-infections-vaccinations-ckd | Keep | Keep (photo, no text): place at 120 mm wide or less; add attribution. |
| 46 | `dialysis-coinfection-protocol.webp` | wgmr-viral-infections-vaccinations-ckd | Replace → V2 | Typo 'Dedanced'; contradictory HBV+HCV+HIV row; navy footer; old credit. |

## House-style block (already inside every prompt)

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

## Prompts

### C1 · handout-lipid-panel-card

- **FILE NAME:** `images/handouts/handout-lipid-panel-card.png`
- **Target handout:** `downloads/wgmr-cholesterol-diet-guide.html` (source `docs/handouts/src/wgmr-cholesterol-diet-guide.html`)
- **Placement:** Section "Know your numbers", full width, before the lipid table
- **Replaces:** `lipid-panel-reference-card-pdf.jpg`
- **Archetype / audience:** Reference card · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show what each lipid test measures and which direction is better, without risk categories.

```text
Clean reference card titled "Your lipid panel, in plain words". Five horizontal rows, each with a simple 3D icon on the left and two short lines of text: "Total cholesterol — all the cholesterol in your blood"; "LDL — the 'bad' cholesterol that builds up in artery walls · lower is better"; "HDL — the 'good' cholesterol that carries fat away · higher is better"; "Triglycerides — fat from food and sugar · lower is better"; "Non-HDL — total minus HDL · lower is better". Down/up arrows in green show the better direction. A teal footer card on a light background: "Your doctor sets your own LDL goal from your heart and kidney risk." No numbers, no risk categories.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### C2 · handout-heart-healthy-filipino-swaps

- **FILE NAME:** `images/handouts/handout-heart-healthy-filipino-swaps.png`
- **Target handout:** `downloads/wgmr-cholesterol-diet-guide.html` (source `docs/handouts/src/wgmr-cholesterol-diet-guide.html`)
- **Placement:** Section "Cholesterol in Filipino foods", full width (replaces two old figures)
- **Replaces:** `filipino-foods-avoid-vs-embrace-pdf.jpg + heart-healthy-filipino-day-pdf.jpg`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show four everyday Filipino swaps from saturated fat to heart-healthier choices.

```text
Four swap pairs in a 2 × 2 grid, each a realistic overhead food photo on a white plate, left item with a small amber tag "less often", right item with a small green tag "more often", a teal arrow between them: crispy pata or lechon kawali → grilled bangus; fried chicken skin → skinless chicken tinola; longganisa and tocino → boiled egg with tomato; buttered pandesal → oatmeal with sliced banana. Title: "Heart-healthier Filipino swaps". Bottom line: "Grill, steam, boil or bake. Use a little vegetable oil instead of lard or butter."

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### C3 · handout-dietary-fats-compared

- **FILE NAME:** `images/handouts/handout-dietary-fats-compared.png`
- **Target handout:** `downloads/wgmr-cholesterol-diet-guide.html` (source `docs/handouts/src/wgmr-cholesterol-diet-guide.html`)
- **Placement:** Section "Know your fats", full width
- **Replaces:** `dietary-fats-comparison-pdf.jpg`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Compare the four types of dietary fat by source and effect on LDL.

```text
Four equal columns with soft tinted headers (not dark): "Saturated fat" (amber), "Monounsaturated" (green), "Polyunsaturated" (green), "Trans fat" (red). Each column: a realistic food cluster (butter, lard, coconut oil, fatty pork | olive and canola oil, avocado, peanuts | fish such as sardines and tilapia, corn and soybean oil, walnuts | margarine, packaged pastries, deep-fried snacks) and one short effect line: "Raises LDL — eat less" | "Lowers LDL — good choice" | "Lowers LDL — good choice" | "Raises LDL, lowers HDL — avoid". Title: "Not all fats are the same". No molecule drawings.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### D1 · handout-filipino-diabetes-plate

- **FILE NAME:** `images/handouts/handout-filipino-diabetes-plate.png`
- **Target handout:** `downloads/wgmr-diabetic-diet-guide.html` (source `docs/handouts/src/wgmr-diabetic-diet-guide.html`)
- **Placement:** Section "The Filipino plate", full width
- **Replaces:** `filipino-glycemic-plate-diagram-pdf.jpg`
- **Archetype / audience:** Food plate diagram · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Teach the half-quarter-quarter plate with Filipino foods and hand portions.

```text
Large realistic overhead photo of a white 23 cm plate divided by thin teal lines: half non-starchy vegetables (pechay, sitaw, ampalaya, talong, sayote), a quarter protein (grilled fish and tokwa), a quarter carbohydrate (about ½ to 1 cup rice or a boiled kamote). Callout labels: "½ vegetables", "¼ protein", "¼ rice or root crop". Right side: three hand-portion icons — palm = protein, fist = rice, two open hands = vegetables. A glass of water beside the plate labeled "Water as your drink". Title: "The Filipino plate for steadier blood sugar".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### D2 · handout-carb-swaps-blood-sugar

- **FILE NAME:** `images/handouts/handout-carb-swaps-blood-sugar.png`
- **Target handout:** `downloads/wgmr-diabetic-diet-guide.html` (source `docs/handouts/src/wgmr-diabetic-diet-guide.html`)
- **Placement:** Section "Glycemic index", full width (replaces the GI master chart)
- **Replaces:** `filipino-food-gi-master-chart-pdf.jpg`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show carbohydrate swaps that raise blood sugar more slowly, without printing GI numbers.

```text
Five horizontal swap rows, realistic food photos in white bowls, teal arrows: white rice → brown or red rice (or half-and-half); pandesal → whole wheat bread; malagkit and puto → boiled saba or kamote; sweetened juice or soft drink → water or unsweetened tea; halo-halo → fresh fruit in a small bowl. Small labels "raises blood sugar faster" (amber) and "raises it more slowly" (green). Title: "Slower carbohydrate swaps". Footer: "Portion size still matters." No GI numbers.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### D3 · handout-filipino-dishes-modify-limit

- **FILE NAME:** `images/handouts/handout-filipino-dishes-modify-limit.png`
- **Target handout:** `downloads/wgmr-diabetic-diet-guide.html` (source `docs/handouts/src/wgmr-diabetic-diet-guide.html`)
- **Placement:** Section "Filipino dishes: modify or limit", full width
- **Replaces:** `filipino-dishes-modify-vs-limit-pdf.jpg`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show which favorite dishes can be modified and which to keep occasional.

```text
Two light panels. Left, green header "Modify": chicken adobo ("less soy sauce, skinless"), sinigang ("more vegetables, less rice"), pinakbet ("less bagoong"), lumpiang gulay ("bake, don't deep-fry"). Right, amber header "Keep occasional": lechon kawali, kare-kare, pancit canton, halo-halo, banana turon — each with a two-word note ("small portion", "rare treat"). Realistic dish photos in white bowls. Title: "Filipino dishes: modify or keep occasional".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### F1 · handout-filipino-fiber-foods

- **FILE NAME:** `images/handouts/handout-filipino-fiber-foods.png`
- **Target handout:** `downloads/wgmr-fiber-food-guide.html` (source `docs/handouts/src/wgmr-fiber-food-guide.html`)
- **Placement:** Section "Filipino foods ranked by fiber", full width
- **Replaces:** `fiber-patient-education-filipino-food-matrix-infographic.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Rank common Filipino foods by fiber per serving with correct values.

```text
Light grid of 12 rounded cards (white cards, thin colored top edge — no dark tiles), each with a realistic food photo, the food name, the serving and the fiber value in large Inter Bold: monggo ½ cup cooked 8 g; black beans ½ cup cooked 7.5 g; chickpeas ½ cup cooked 6 g; chia seeds 2 tbsp 10 g; guava 1 medium 5 g; saluyot 1 cup cooked 5 g; oatmeal 1 cup cooked 4 g; kamote 1 medium 3.8 g; brown rice 1 cup 3.5 g; malunggay 1 cup 3.5 g; okra 1 cup 3.2 g; white rice 1 cup 0.6 g. A small potassium dot (green low, amber moderate, red high) on each card with a legend: monggo amber, black beans red, chickpeas red, chia green, guava amber, saluyot green, oatmeal green, kamote amber, brown rice green, malunggay green, okra green, white rice green. Footer: "If your potassium is high, choose the green-dot foods." Title: "Filipino foods ranked by fiber".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### G1 · handout-gout-uric-acid-cycle

- **FILE NAME:** `images/handouts/handout-gout-uric-acid-cycle.png`
- **Target handout:** `downloads/wgmr-gout-uric-acid-guide.html` (source `docs/handouts/src/wgmr-gout-uric-acid-guide.html`)
- **Placement:** Section "What is uric acid?", full width (replaces three old figures)
- **Replaces:** `gout-what-uric-acid.webp + gout-mechanism.webp + gout-kidney-damage.webp`
- **Archetype / audience:** Circular workflow · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Explain the gout cycle and its link with kidney disease in one picture.

```text
A calm circular diagram with four 3D-rendered stations connected by teal arrows: (1) "Purines from food and the body become uric acid"; (2) "Uric acid builds up when the kidneys clear less"; (3) "Needle-shaped crystals form in a joint" with a magnified inset of crystals in the big-toe joint; (4) "The immune system attacks the crystals: a painful flare" with a red, swollen big toe. In the center a realistic kidney with the line "Lower kidney function raises uric acid". Bottom bar on a light background: "Treatment goal: keep uric acid below 6 mg/dL, as your doctor advises." Title: "How gout builds up". No drug names.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### G2 · handout-gout-food-guide

- **FILE NAME:** `images/handouts/handout-gout-food-guide.png`
- **Target handout:** `downloads/wgmr-gout-uric-acid-guide.html` (source `docs/handouts/src/wgmr-gout-uric-acid-guide.html`)
- **Placement:** Section "Filipino foods — purine and uric acid", full width (replaces two old figures)
- **Replaces:** `gout-diet.webp + gout-hidden-ua.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show which foods and drinks trigger flares and which are safe, in Filipino terms.

```text
Three light columns with realistic food photos. Red header "Limit — flare triggers": organ meats (atay, dinuguan), beer and gin, soft drinks and sweetened juices, bagoong and dried fish. Amber header "Smaller portions": shellfish (tahong, hipon), red meat, monggo. Green header "Good everyday choices": eggs, low-fat milk, most vegetables, rice, coffee without sugar, water. Footer line: "Drink enough water to keep urine pale — unless your doctor limits your fluids." Title: "Gout and Filipino food". No liter amounts.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### G3 · handout-gout-flare-steps

- **FILE NAME:** `images/handouts/handout-gout-flare-steps.png`
- **Target handout:** `downloads/wgmr-gout-uric-acid-guide.html` (source `docs/handouts/src/wgmr-gout-uric-acid-guide.html`)
- **Placement:** Section "Acute gout flare", full width
- **Replaces:** `gout-acute-flare.webp`
- **Archetype / audience:** Step-by-step infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Give four flare steps without doses.

```text
Four numbered horizontal cards with realistic photos: (1) "Start your prescribed flare medicine early" — a hand holding a pill organizer, no labels or brand; (2) "Rest and raise the joint; ice wrapped in cloth" — foot on a pillow with an ice pack; (3) "Keep taking your uric-acid medicine" — a pill organizer with a green check; (4) "Avoid alcohol and sugary drinks" — beer and soft drink with a red line through them. A red warning card: "No pain relievers like mefenamic acid or ibuprofen without asking your kidney doctor." Title: "During a gout flare". No drug doses, no liter amounts.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### K1 · handout-ketoanalogue-mechanism

- **FILE NAME:** `images/handouts/handout-ketoanalogue-mechanism.png`
- **Target handout:** `downloads/wgmr-lpd-vlpd-diet-plan-ckd.html` (source `docs/handouts/src/wgmr-lpd-vlpd-diet-plan-ckd.html`)
- **Placement:** Section "How ketoanalogues work", full width
- **Replaces:** `ketoanalogue-transamination-mechanism-visual-aid-hybrid-v2.webp`
- **Archetype / audience:** Mechanism figure · patients and clinicians
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Explain nitrogen recycling by ketoanalogues on a low-protein diet, with no numbers.

```text
Two light side-by-side panels. Left "Usual protein intake": plate of meat and eggs → amino acids → liver → urea → kidneys working hard (amber). Right "Low-protein diet + ketoanalogues": small protein portion plus a plain white tablet → the tablet's carbon skeleton picks up nitrogen (NH₂ shown as a small blue tag moving from a spare amino acid to the skeleton) → an essential amino acid is formed → less urea (green). Labels: "carbon skeleton", "picks up nitrogen", "essential amino acid", "less urea". Bottom note: "Works only with a low-protein diet and enough calories." Title: "How ketoanalogues help". Spell "transamination" correctly if used.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### K2 · handout-lpd-vlpd-protein-portions

- **FILE NAME:** `images/handouts/handout-lpd-vlpd-protein-portions.png`
- **Target handout:** `downloads/wgmr-lpd-vlpd-diet-plan-ckd.html` (source `docs/handouts/src/wgmr-lpd-vlpd-diet-plan-ckd.html`)
- **Placement:** Section "Filipino protein portions", full width
- **Replaces:** `ketoanalogue-filipino-protein-portion-lpd-vlpd-visual-aid-hybrid-v2.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show what about 6 to 7 g of protein looks like in Filipino foods.

```text
Row of six realistic food photos on white saucers, each labeled with the portion and about how much protein: tilapia 30 g cooked — about 6 g; bangus 30 g — about 6 g; chicken breast 30 g — about 7 g; 1 large egg — about 6 g; tokwa ½ cup — about 6 g; 1 cup cooked rice — about 4 g. Below, two plates side by side: "Low-protein day (LPD)" and "Very-low-protein day (VLPD)" showing smaller protein portions with lots of vegetables, rice and oil. Footer: "Your dietitian sets your protein and tablet amounts." Title: "Protein portions, Filipino style". No tablet table.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### M1 · handout-ckd-plate-by-stage

- **FILE NAME:** `images/handouts/handout-ckd-plate-by-stage.png`
- **Target handout:** `downloads/wgmr-meal-prep-fastfood-ckd.html` (source `docs/handouts/src/wgmr-meal-prep-fastfood-ckd.html`)
- **Placement:** Section "The CKD plate", full width
- **Replaces:** `meal-prep-fastfood-ckd-plate-method-infographic.webp`
- **Archetype / audience:** Food plate diagram · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show how the plate changes from early CKD to dialysis, without nutrient numbers.

```text
Three realistic overhead plates in a row with soft colored labels: "Early CKD" — half vegetables, quarter whole grain, quarter lean protein; "Advanced CKD, not on dialysis" — smaller protein portion, more rice and low-potassium vegetables (sayote, upo, repolyo); "On dialysis" — a larger protein portion (egg, fish, chicken), low-potassium vegetables, rice, a small glass of water. Under each plate one short line: "Balanced", "Less protein", "More protein, watch fluid and salt". Footer: "Your kidney team sets your own targets." Title: "The CKD plate changes with your stage". No mg or g/kg numbers.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### M2 · handout-fastfood-order-ckd

- **FILE NAME:** `images/handouts/handout-fastfood-order-ckd.png`
- **Target handout:** `downloads/wgmr-meal-prep-fastfood-ckd.html` (source `docs/handouts/src/wgmr-meal-prep-fastfood-ckd.html`)
- **Placement:** Section "Fast food and carinderia ordering", half width
- **Replaces:** `meal-prep-fastfood-order.webp`
- **Archetype / audience:** Photorealistic editorial · patients
- **Aspect ratio:** 1:1 square
- **Pixel dimensions:** 1024 × 1024; deliver a 2× upscale, 2048 × 2048 (≈ 620 dpi at 84 mm)
- **Placed size:** Half column in a two-column row: placed at 84 × 84 mm (CSS class `fl-fig w84`)
- **Visual goal:** Show a kidney-smarter fast-food order without any real brand.

```text
Bright, natural-light photo of a Filipino man in his sixties at a generic fast-food counter with a plain unbranded menu board (no logos, no readable brand text). On his tray: grilled chicken without skin, one cup of plain rice, a glass of water, no sauce cups. A clean overlay card: "Grilled, not fried · plain rice · water · skip the sauce and soup." Light, airy, no dark corners.

Print scale: designed to be printed at 84 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 38 px tall at 1024 px wide); about 15 words of text in total, large labels, no microtext. Composition is 1:1 square; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### P1 · handout-phosphorus-overview

- **FILE NAME:** `images/handouts/handout-phosphorus-overview.png`
- **Target handout:** `downloads/wgmr-phosphorus-food-guide.html` (source `docs/handouts/src/wgmr-phosphorus-food-guide.html`)
- **Placement:** Opening section, full width
- **Replaces:** `phosphorus-ckd-overview-infographic.webp`
- **Archetype / audience:** Multi-panel infographic · patients
- **Aspect ratio:** 2:3 portrait
- **Pixel dimensions:** 1024 × 1536; deliver a 2× upscale, 2048 × 3072 (≈ 347 dpi at 150 mm)
- **Placed size:** Full-page figure: placed at 150 × 225 mm on its own page (CSS class `fl-fig page`)
- **Visual goal:** Explain why phosphorus matters in CKD and the three ways to control it.

```text
Three light panels. (1) "Why it matters": 3D bone, blood vessel and parathyroid icons with "High phosphorus weakens bones and stiffens blood vessels." (2) "Where it hides": processed meats, cola drinks, instant noodles, processed cheese, with a magnifier over an ingredient list showing the word "phosphate" — "Additive phosphorus is absorbed almost completely." (3) "Three ways to control it": fresh food over processed, binders with the first bite of meals if prescribed, keep dialysis sessions. Title: "Phosphorus and your kidneys". No percentages, no risk statistics, no doctor portrait.

Print scale: designed to be printed at 150 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 23 px tall at 1024 px wide); about 70 words of text in total, large labels, no microtext. Composition is 2:3 portrait; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### KP1 · handout-potassium-lower-higher-foods

- **FILE NAME:** `images/handouts/handout-potassium-lower-higher-foods.png`
- **Target handout:** `downloads/wgmr-potassium-food-guide.html` (source `docs/handouts/src/wgmr-potassium-food-guide.html`)
- **Placement:** Opening section, full width (replaces the potassium overview)
- **Replaces:** `potassium-hyperkalemia-overview.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show lower- and higher-potassium Filipino foods to use when the team asks to limit potassium.

```text
Two light panels with realistic food photos. Green header "Lower in potassium": white rice, pandesal, upo, sayote, repolyo, pipino, apple, pear, pineapple, boiled egg, chicken. Red header "Higher in potassium": banana (lakatan, saba), avocado, langka, kamote tops, malunggay, kalabasa, monggo, buko water, tomato sauce, chocolate drinks, salt substitutes. Footer: "Limit potassium only if your team says so — your blood test decides." Title: "Potassium in Filipino foods". No mg numbers.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### S1 · handout-sodium-day-and-hidden

- **FILE NAME:** `images/handouts/handout-sodium-day-and-hidden.png`
- **Target handout:** `downloads/wgmr-sodium-food-guide.html` (source `docs/handouts/src/wgmr-sodium-food-guide.html`)
- **Placement:** Opening section, full width (replaces two old figures)
- **Replaces:** `sodium-targets.webp + sodium-hidden.webp`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show the daily sodium limit in kitchen terms and where hidden sodium comes from.

```text
Left half: "About 2,000 mg sodium a day" with three realistic spoons: 1 level teaspoon of salt, 2 tablespoons of patis, 3 tablespoons of toyo — each labeled "≈ a whole day". Right half: "Hidden sodium": instant noodles, broth cubes and seasoning mixes, canned and cured meats, bread and pandesal, bottled sauces — plain unbranded packages. Footer: "Taste adjusts in 2 to 4 weeks." Title: "Your daily sodium, in spoons". Use these exact numbers only.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### S2 · handout-sodium-filipino-swaps

- **FILE NAME:** `images/handouts/handout-sodium-filipino-swaps.png`
- **Target handout:** `downloads/wgmr-sodium-food-guide.html` (source `docs/handouts/src/wgmr-sodium-food-guide.html`)
- **Placement:** Section "Smart cooking swaps", full width (replaces two old figures)
- **Replaces:** `sodium-filipino-foods.webp + sodium-cooking-swaps.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show five Filipino low-salt flavor swaps.

```text
Five horizontal swap rows with realistic ingredients, teal arrows: patis → calamansi and garlic; broth cube → homemade unsalted broth with onion and ginger; toyo → half the toyo plus vinegar; instant sinigang mix → fresh sampaloc; tocino or longganisa → fresh grilled chicken or fish. Plain unbranded containers only. Title: "Low-salt Filipino flavor swaps". No numbers.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### T1 · handout-typhoon-dialysis-go-bag

- **FILE NAME:** `images/handouts/handout-typhoon-dialysis-go-bag.png`
- **Target handout:** `downloads/wgmr-typhoon-disaster-preparedness-dialysis.html` (source `docs/handouts/src/wgmr-typhoon-disaster-preparedness-dialysis.html`)
- **Placement:** Section "Dialysis go-bag", full width (replaces two old figures)
- **Replaces:** `typhoon-signals-prepare.webp + typhoon-gobag-during.webp`
- **Archetype / audience:** Photorealistic flat-lay · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show what goes into a dialysis go-bag.

```text
Bright overhead flat-lay on a light wooden table: an open waterproof bag surrounded by labeled items — a 7-day supply of medicines in a pill organizer, a printed card "My dialysis unit · nephrologist · schedule", copies of ID and PhilHealth card in a zip bag, recent lab results, a flashlight, power bank, whistle, bottled water, low-potassium low-salt food (white crackers, canned fruit drained, rice cakes), a small notebook. Short labels in Inter beside each group. Title: "My dialysis go-bag". Footer: "Pack it before typhoon season. Keep it by the door." No brand names.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### T2 · handout-missed-dialysis-plan

- **FILE NAME:** `images/handouts/handout-missed-dialysis-plan.png`
- **Target handout:** `downloads/wgmr-typhoon-disaster-preparedness-dialysis.html` (source `docs/handouts/src/wgmr-typhoon-disaster-preparedness-dialysis.html`)
- **Placement:** Section "If you miss a session", full width
- **Replaces:** `typhoon-missed-dialysis.webp`
- **Archetype / audience:** Clinical algorithm · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Give the never-skip / call-same-day / emergency-diet / ER plan, with no hour thresholds.

```text
Light left-to-right flow of four rounded cards: (1) green "Never skip a session on your own"; (2) teal "Session missed or unit closed? Call your unit the same day to reschedule — or find another unit"; (3) amber "Until you are dialyzed: follow the 3-day emergency kidney diet — little salt, little potassium, little fluid"; (4) red "Go to the ER now for: breathlessness · chest pain · weakness or a racing heartbeat · confusion". Each card with a simple 3D icon (phone, calendar, plate, ambulance). Title: "If you miss dialysis". Absolutely no hour counts or timelines.

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### T3 · handout-after-typhoon-dialysis

- **FILE NAME:** `images/handouts/handout-after-typhoon-dialysis.png`
- **Target handout:** `downloads/wgmr-typhoon-disaster-preparedness-dialysis.html` (source `docs/handouts/src/wgmr-typhoon-disaster-preparedness-dialysis.html`)
- **Placement:** Section "After the typhoon", full width
- **Replaces:** `typhoon-recovery.webp`
- **Archetype / audience:** Step-by-step infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show four safe steps back to routine dialysis after a typhoon.

```text
Four numbered light cards with realistic photos: (1) "Call your unit before you travel"; (2) "Avoid floodwater — cover any cuts and your access"; (3) "Tell the team about missed sessions, weight gain or symptoms"; (4) "Restock medicines and your go-bag". A Filipino patient arriving at a bright dialysis unit greeted by a nurse in the header photo. Title: "After the typhoon".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### V1 · handout-vaccines-work-better-early

- **FILE NAME:** `images/handouts/handout-vaccines-work-better-early.png`
- **Target handout:** `downloads/wgmr-viral-infections-vaccinations-ckd.html` (source `docs/handouts/src/wgmr-viral-infections-vaccinations-ckd.html`)
- **Placement:** Opening section, half width
- **Replaces:** `ckd-vaccine-seroconversion-decline.webp`
- **Archetype / audience:** Simple concept figure · patients
- **Aspect ratio:** 1:1 square
- **Pixel dimensions:** 1024 × 1024; deliver a 2× upscale, 2048 × 2048 (≈ 620 dpi at 84 mm)
- **Placed size:** Half column in a two-column row: placed at 84 × 84 mm (CSS class `fl-fig w84`)
- **Visual goal:** Convey that vaccine responses weaken as kidney disease advances, without invented percentages.

```text
A simple left-to-right gradient bar from teal to soft red with five 3D kidneys getting smaller and paler: "Healthy", "CKD stage 3", "Stage 4", "Stage 5", "Dialysis". Above the bar, shield icons shrink from large to small labeled "Vaccine response". One line beneath: "Vaccines work best when given early — get them before dialysis or transplant." Title: "Vaccinate early". No percentages or axis numbers.

Print scale: designed to be printed at 84 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 38 px tall at 1024 px wide); about 15 words of text in total, large labels, no microtext. Composition is 1:1 square; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### V2 · handout-dialysis-bloodborne-isolation

- **FILE NAME:** `images/handouts/handout-dialysis-bloodborne-isolation.png`
- **Target handout:** `downloads/wgmr-viral-infections-vaccinations-ckd.html` (source `docs/handouts/src/wgmr-viral-infections-vaccinations-ckd.html`)
- **Placement:** Section "Key viral infections in CKD", clinician box
- **Replaces:** `dialysis-coinfection-protocol.webp`
- **Archetype / audience:** Clinician reference card · dialysis staff
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Summarize machine assignment for hepatitis B, hepatitis C and HIV in hemodialysis, per the Philippine local standard. Ready to generate (decided by Dr. Rivero).

```text
Light reference card, three rows, each with a simple 3D dialysis machine icon (no logos): "Hepatitis B (HBsAg positive)" — red tag "Dedicated machine in a separate room or area; dedicated staff and supplies"; "Hepatitis C" — amber tag "Philippine standard: dedicated hepatitis C machine, never used for other patients; strict cleaning between sessions"; "HIV" — teal tag "Standard precautions". Bottom strip: "More than one infection: manage by the most transmissible — hepatitis B first." Small footnote line inside the image: "International guidelines allow standard precautions; this unit follows the Philippine local standard." No references printed. Title: "Bloodborne viruses and machine assignment".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### FB1 · handout-fiber-two-types

- **FILE NAME:** `images/handouts/handout-fiber-two-types.png`
- **Target handout:** `downloads/wgmr-fiber-food-guide.html` (source `docs/handouts/src/wgmr-fiber-food-guide.html`)
- **Placement:** Section "Two types of fiber", full column (replaces two old figures)
- **Replaces:** `fiber-patient-education-two-types-infographic.webp + fiber-patient-education-three-jobs-infographic.webp`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show soluble and insoluble fiber and what each does, with Filipino foods.

```text
Two light panels. Left, teal header "Soluble fiber — forms a gel": oatmeal, okra, monggo, guava; two short benefits "Steadier blood sugar" and "Lower LDL". Right, green header "Insoluble fiber — adds bulk": brown rice, kamote with skin, kangkong stems, corn; benefit "Softer, regular stools". Center: a simple 3D gut outline with a small label "Gut bacteria feed on fiber". Footer: "Most plants have both — eat a variety." Title: "Two kinds of fiber".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### FB2 · handout-fiber-salad-vs-beans

- **FILE NAME:** `images/handouts/handout-fiber-salad-vs-beans.png`
- **Target handout:** `downloads/wgmr-fiber-food-guide.html` (source `docs/handouts/src/wgmr-fiber-food-guide.html`)
- **Placement:** Section "Fiber foods", full column
- **Replaces:** `fiber-patient-education-fiber-vs-vegetables-infographic.webp`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show that legumes and whole grains give far more fiber than a lettuce salad.

```text
Two realistic overhead bowls on white. Left: a big lettuce, tomato and cucumber salad, amber tag "about 2–3 g fiber". Right: ½ cup monggo, ½ cup brown rice and a serving of pinakbet, green tag "about 12–15 g fiber". A teal not-equal sign between them. Footer: "Beans, whole grains and vegetables together." Title: "Where the fiber really is".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### H1 · handout-holiday-fiesta-plate

- **FILE NAME:** `images/handouts/handout-holiday-fiesta-plate.png`
- **Target handout:** `downloads/wgmr-holiday-kidney-syndrome-guide.html` (source `docs/handouts/src/wgmr-holiday-kidney-syndrome-guide.html`)
- **Placement:** Section "The CKD fiesta plate", full column (replaces two old figures)
- **Replaces:** `holiday-kidney-syndrome-party-food.webp + holiday-kidney-syndrome-fiesta-plate.webp`
- **Archetype / audience:** Food plate diagram · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show a kidney-friendlier fiesta plate beside the usual party spread.

```text
Left: a realistic party table with ham, spaghetti, lumpia, fruit salad and soft drinks, small amber tags "salt", "potassium", "phosphorus". Right: one white plate with a small portion of grilled fish, plain rice, sayote and cabbage, and a glass of water, green tag "kidney-friendlier plate". Three short tips under the plate: "Small plate" · "Grilled, not fried" · "Water, not soft drinks". Title: "The fiesta plate".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### H2 · handout-holiday-fruit-trap

- **FILE NAME:** `images/handouts/handout-holiday-fruit-trap.png`
- **Target handout:** `downloads/wgmr-holiday-kidney-syndrome-guide.html` (source `docs/handouts/src/wgmr-holiday-kidney-syndrome-guide.html`)
- **Placement:** Section "The fruit trap", half column
- **Replaces:** `holiday-kidney-syndrome-fruit-trap.webp`
- **Archetype / audience:** Food matrix · patients
- **Aspect ratio:** 1:1 square
- **Pixel dimensions:** 1024 × 1024; deliver a 2× upscale, 2048 × 2048 (≈ 620 dpi at 84 mm)
- **Placed size:** Half column in a two-column row: placed at 84 × 84 mm (CSS class `fl-fig w84`)
- **Visual goal:** Show the high-potassium holiday fruits.

```text
Square layout: four realistic fruits on white — rambutan, lanzones, a bowl of fruit salad, a banana — each with a small red tag "high potassium". One line at the bottom: "Ask your team how much is safe." Title: "The fruit trap".

Print scale: designed to be printed at 84 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 38 px tall at 1024 px wide); about 15 words of text in total, large labels, no microtext. Composition is 1:1 square; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### H3 · handout-holiday-long-gap

- **FILE NAME:** `images/handouts/handout-holiday-long-gap.png`
- **Target handout:** `downloads/wgmr-holiday-kidney-syndrome-guide.html` (source `docs/handouts/src/wgmr-holiday-kidney-syndrome-guide.html`)
- **Placement:** Section "Long holiday dialysis gap", full column
- **Replaces:** `holiday-kidney-syndrome-long-gap.webp`
- **Archetype / audience:** Photorealistic editorial with labels · patients
- **Aspect ratio:** 3:2 landscape
- **Pixel dimensions:** 1536 × 1024; deliver a 2× upscale, 3072 × 2048 (≈ 448 dpi at 174 mm)
- **Placed size:** Full column width: placed at 174 × 116 mm (CSS class `fl-fig w174`)
- **Visual goal:** Show why a longer gap between dialysis sessions is risky over the holidays.

```text
Bright photo of a Filipino man in his sixties at home in December, looking at a large wall calendar with his three weekly dialysis days circled in teal and one holiday week with a gap marked in amber. Three large labels beside him: "Extra fluid", "High potassium", "Heart strain". Footer: "Keep every session. Plan holiday dialysis early with your unit." Title: "The long gap".

Print scale: designed to be printed at 174 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 40 words of text in total, large labels, no microtext. Composition is 3:2 landscape; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

### M3 · handout-ckd-cooking-methods

- **FILE NAME:** `images/handouts/handout-ckd-cooking-methods.png`
- **Target handout:** `downloads/wgmr-meal-prep-fastfood-ckd.html` (source `docs/handouts/src/wgmr-meal-prep-fastfood-ckd.html`)
- **Placement:** Section "CKD-safe cooking methods", half column
- **Replaces:** `meal-prep-cooking-methods.webp`
- **Archetype / audience:** Comparison infographic · patients
- **Aspect ratio:** 1:1 square
- **Pixel dimensions:** 1024 × 1024; deliver a 2× upscale, 2048 × 2048 (≈ 620 dpi at 84 mm)
- **Placed size:** Half column in a two-column row: placed at 84 × 84 mm (CSS class `fl-fig w84`)
- **Visual goal:** Show three kidney-friendlier ways to cook.

```text
Square layout, three stacked rows, each with a realistic dish and one large label: "Steam" (tilapia with ginger), "Boil and drain" (chicken with sayote), "Grill" (fish with vinegar dip). Title: "Cook it kidney-friendly".

Print scale: designed to be printed at 84 mm wide on an A4 handout; minimum label size equivalent to 9 pt at that width (text at least 38 px tall at 1024 px wide); about 15 words of text in total, large labels, no microtext. Composition is 1:1 square; do not use a 16:9 web layout.

House style (renalcarematters.com): light background only (white #ffffff or off-white #fafafa; cards in soft gray #f3f4f6 or light teal tint #eef6f7). Navy #0f1e2e for text and thin rules only, never as a fill behind text; clinical teal #1a6b72 headings; green #1f7a4d = good/safe, amber #b8860b = caution, red #b91c1c = warning. All text in Inter (bold for titles, regular for labels), sentence case, American English spelling, large print-readable labels (no microtext; no more than about 60 words of text in the whole image). Rounded cards, generous white space, calm publication-grade look, realistic food and objects where shown. No dark header or footer bands, no serif fonts, no brand names, logos or packaging text of real products, no doctor portrait or personal name. Attribution: the single small line "© renalcarematters.com" in navy at 70% opacity, bottom-right (bottom-center if portrait). No other URL, logo, QR code or watermark.

Avoid: dark or navy backgrounds and bars, serif fonts, cartoon or clip-art style, clutter, tiny text, misspelled or gibberish words, British spelling, invented numbers, drug doses, real brand logos, any text other than the text listed.
```

