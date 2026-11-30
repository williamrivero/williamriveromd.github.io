# Loop Diuretics: How the Water Pill Works, and Why It Stops — Image Plan and GPT Prompt Pack

**Guide:** `guides/loop-diuretics.html` · **Tool:** `guides/calc-loop-diuretic-response.html`
**Blueprint:** `docs/loop-diuretics/GUIDE-BLUEPRINT-v2.md` (Section 7)
**Version:** 1.0 · November 30, 2026
**Produce in:** ChatGPT image generation (current GPT image model), one image per turn.
**Save to:** `~/Downloads/Loop Diuretics/images/` with the **exact file names** below (PNG).
**Skills and rules applied:** williamriveromd-hero-vignette v3 (F0, T1), williamriveromd-biomedical-mechanism-figure (F2, F3), williamriveromd-algorithm-generator-skill Mode B (F8), williamriveromd-simple-figure (F1, F4, F5, F6), williamriveromd-infographic-skill (F7, F9, F10, OG1, OG2), Constitution v1.0 Layers A, B and E for nephron anatomy (F1, F2, F3, F4).

## Why these images

| Image | Teaching job | Understanding · Application · Appreciation |
|---|---|---|
| F0 hero | The daily habit that runs diuretic care: the morning weight | Appreciation + application |
| F1 nephron map | Each diuretic class has its own segment; sequential blockade | Understanding |
| F2 TAL cell, classic | One transporter, five consequences | Understanding |
| F3 three TAL cell types | The 2026 view, honestly labeled as mouse data | Understanding + appreciation |
| F4 drug journey | The drug must be posted into the tubule; where it gets stuck | Understanding |
| F5 dose–response | Threshold and ceiling; why CKD needs more | Understanding + application |
| F6 dose-day timeline | Six hours of natriuresis, then retention; salt refills | Application |
| F7 why it stops | Causes of resistance matched to fixes | Application |
| F8 algorithm | The ESC 2026 stepped decongestion pathway on one page | Application |
| F9 daily record | What the patient writes each morning, and when to call | Application |
| F10 side effects | What to watch, what to check | Application |
| OG1, OG2 | Share cards for the guide and the new calculator | — |
| T1 tile | Wordless square tile | — |

## House rules for every prompt (already embedded below)

- Light background only (white #ffffff, off-white #fafafa, soft gray #f3f4f6, light teal #eef6f7). Never navy or black backgrounds.
- Font: **Inter** (named in each prompt). No serif or decorative fonts.
- Attribution **© renalcarematters.com**, small, navy, bottom right (bottom center for portrait). **Not** on the wordless hero (F0) or tile (T1).
- American English. Every number in a prompt is in the guide and its cited source; do not add numbers. Doses appear only on F8 (clinician algorithm), exactly as the 2026 ESC guideline states them.
- Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #b8860b, clinical red #b91c1c, soft purple #6c3d8e; blood vessels red (arterial) and blue (venous) only.
- Nephron anatomy (Constitution v1.0 Layer A, applies to F1–F4): glomerulus and Bowman's capsule in the cortex → proximal convoluted tubule (cortex) → proximal straight tubule → thin descending limb into the medulla → hairpin bend (loop of Henle) → thick ascending limb rising back to the cortex → macula densa touching its own glomerulus's vascular pole → distal convoluted tubule (cortex) → connecting tubule → collecting duct descending through the medulla to the papilla. The thick ascending limb is the **rising** limb, thicker-walled and water-impermeable. Never draw the thick limb descending, never make the loop return to a different glomerulus, never send the collecting duct upward.
- Cell polarity (F2, F3, F4): the **lumen (urine side)** is apical; the **blood (interstitium) side** is basolateral. NKCC2 and ROMK are apical; Na⁺/K⁺-ATPase, ClC-Kb and Kir4.1 are basolateral; claudins sit in the tight junctions between cells. Loop diuretics bind NKCC2 **from the lumen**.

---

## F0 · Patient hero (circular vignette)

```
FILE NAME: loop-diuretics-vignette-hero.png
IMAGE TYPE: Circular vignette hero v3 — Scaffold A people (environmental portrait)
ASPECT RATIO: 1:1 (square — displayed inside an 85–90% inscribed circle with white margin)
PIXEL DIMENSIONS: 2048 × 2048
COMPOSITION ARCHETYPE: E Lifestyle (one cohesive home scene)
CAMERA: side profile, waist-up, eye level, slightly wide
HUMAN VARIATION (vs. previous guide, CAKUT: hands of a young woman, top-down still-life): a whole person instead of hands; an older man in his late sixties instead of a woman in her twenties; side profile instead of top-down; bathroom-hallway at dawn instead of a desk by a window; gray close-cropped hair with a receding hairline, square jaw, salt-and-pepper mustache, deep-set eyes, broad nose, darker brown Filipino skin, stocky build with a rounded belly, faded white sando under an open blue-and-white checked polo, reading glasses pushed up on his forehead, a steel wristwatch, calm focused expression, one hand holding a small spiral notebook and a pen
AUDIENCE: patients and families
VISUAL GOAL: A man starting his day the right way: stepping on the scale before breakfast, ready to write the number down. The water pill works best with a daily record.

PROMPT:
Square 1:1 photorealistic editorial photograph on a 2048×2048 canvas, composed to be displayed inside a CIRCULAR vignette occupying 85–90% of the canvas diameter with a visible WHITE BORDER around the full circle (the circle must never touch the canvas edges). Composition archetype E, lifestyle. Camera: side profile, waist-up, eye level, slightly wide.

Subject: a Filipino man in his late sixties with darker brown skin, close-cropped gray hair and a receding hairline, a square jaw, a salt-and-pepper mustache, deep-set eyes and a broad nose; stocky build with a rounded belly; a faded white sando under an open blue-and-white checked short-sleeved polo; reading glasses pushed up on his forehead; a steel wristwatch. He stands on a simple white digital bathroom scale in the doorway between a small tiled bathroom and a bedroom hallway in a modest, clean Philippine home at dawn, looking down at the scale with a calm, focused expression. In one hand he holds a small spiral notebook and a ballpoint pen, ready to write. On a narrow shelf beside him: a small white pill organizer box and a glass of water. Soft early-morning daylight from a high window, warm and gentle, shallow depth of field.

Visual hierarchy: the man and the scale occupy 60–70% of the circle; notebook, pill box and glass 20–30%; reserve a 20–25% TITLE SAFE ZONE of plain, softly lit wall in the upper right of the circle (no objects, no window frame details there).

Calm, reassuring, documentary-realistic color grade harmonizing with clinical teal #1a6b72 and navy #0f1e2e on a light background. Full-bleed within the inscribed circle, no rectangular borders.

Absolutely NO text anywhere: no title, caption, label, logo, watermark; no readable numbers on the scale display (show it softly out of focus), no readable writing in the notebook or on the pill box.

NEGATIVE: young people, women, families, hands-only composition, top-down view, desk scene, readable digits on the scale, text or watermark, cropped circle, objects touching the circular border, content in the title safe zone, dark background, cartoon style, neon, HDR, over-saturation, distorted hands or faces, extra fingers, hospital setting, visible swelling or illness imagery.

QUALITY CHECK: circle fully inside the canvas with a white margin; man in side profile on a scale; notebook and pen in hand; pill box and glass visible; scale display unreadable; no text anywhere; title-safe wall in the upper right.
```

---

## F1 · Where each diuretic works: the nephron map (`p-what`, `md-tal`)

```
FILE NAME: loop-diuretics-01-nephron-diuretic-map.png
IMAGE TYPE: Simple figure, labeled anatomical schematic
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: patients and clinicians
VISUAL GOAL: One nephron, with each diuretic class pinned to the segment it blocks; loop diuretics highlighted at the thick ascending limb.

PROMPT:
Clean, publication-grade educational figure on a white (#ffffff) background, typography in Inter (bold navy #0f1e2e headings, regular labels), semi-realistic soft 3D medical illustration style with restrained colors, generous margins.

ANATOMY LOCK (follow exactly): a single nephron drawn large in the center. A pale horizontal band across the upper third labeled "Cortex"; the lower two-thirds labeled "Medulla". Order of segments: glomerulus with Bowman's capsule in the cortex → proximal convoluted tubule coiling in the cortex → straight segment and thin descending limb going DOWN into the medulla → the hairpin bend → thick ascending limb going UP, drawn visibly thicker-walled, back into the cortex → macula densa touching the vascular pole of the same glomerulus → distal convoluted tubule coiling in the cortex → collecting duct running DOWN through the medulla to the bottom edge. Afferent arteriole red, efferent arteriole red, peritubular capillaries faint red-blue.

Five color-coded drug pins with leader lines, each a small rounded label:
1 (soft purple #6c3d8e) at the proximal convoluted tubule: "Acetazolamide; SGLT2 inhibitors".
2 (teal #1a6b72, larger, highlighted with a soft glow along the whole thick ascending limb): "Loop diuretics: furosemide, bumetanide, torsemide".
3 (renal green #1f7a4d) at the distal convoluted tubule: "Thiazides: hydrochlorothiazide, chlorthalidone, metolazone".
4 (amber #b8860b) at the collecting duct: "Amiloride; spironolactone, eplerenone, finerenone".
Segment labels in gray: "Proximal tubule", "Thick ascending limb", "Distal convoluted tubule", "Collecting duct", "Macula densa".

Bottom strip (light teal #eef6f7): "Blocking two segments at once (sequential nephron blockade) is used when one diuretic is not enough."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: thick ascending limb drawn going down, loop returning to a different glomerulus, collecting duct going up, macula densa far from the glomerulus, dark background, cartoon faces, doses, extra numbers, tiny unreadable labels, serif fonts, misspellings.

QUALITY CHECK: one continuous nephron in the correct order; thick ascending limb rising and highlighted in teal; four drug pins at the right segments with names spelled exactly; bottom strip present; attribution present; white background.
```

---

## F2 · The thick ascending limb cell and how furosemide blocks it (`p-where`, `md-tal`)

```
FILE NAME: loop-diuretics-02-tal-cell-classic.png
IMAGE TYPE: Biomedical mechanism figure (review-article schematic)
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: patients (top half) and clinicians (whole figure)
VISUAL GOAL: One transporter, five consequences: how the thick ascending limb moves salt, makes a voltage that carries calcium and magnesium, and what happens when furosemide blocks NKCC2.

PROMPT:
Clean, publication-grade biomedical mechanism figure in a scientific review-article style on a white background, flat vector with soft shading, muted clinical colors, thin dashed connector lines, typography in Inter (bold navy headings, gray labels).

Top left, small organ panel (about 20% width): a kidney outline with a single nephron; the thick ascending limb highlighted in teal; a dashed magnifier box leads to the main inset. Label: "Thick ascending limb (TAL)".

Main center panel, inside a dashed box: two neighboring epithelial cells side by side. LEFT edge of the panel labeled "Lumen (urine)", RIGHT edge "Blood". A tight junction between the two cells labeled "Claudins 10b, 16, 19".
On the apical (lumen) membrane of the main cell:
- "NKCC2" carrier with three arrows into the cell: "1 Na⁺", "1 K⁺", "2 Cl⁻".
- "ROMK" channel with a K⁺ arrow going back OUT into the lumen, curved, labeled "K⁺ recycles".
On the basolateral (blood) membrane:
- "Na⁺/K⁺-ATPase" pump: Na⁺ out to blood, K⁺ in.
- "ClC-Kb" channel: Cl⁻ out to blood.
Between the cells (paracellular path), arrows from lumen to blood: "Na⁺" (through claudin 10b) and "Ca²⁺, Mg²⁺" (through claudins 16 and 19). A large "+" sign in the lumen with a small label "Lumen-positive voltage".
A small red furosemide molecule shape (simple hexagon-and-ring icon) docked on NKCC2 from the lumen side, labeled "Furosemide blocks NKCC2 from the urine side".
A water droplet with a red "no" stroke at the apical membrane labeled "No water passes".

Right column, five small result rows with icons, heading "Block NKCC2 and you change five things":
"Salt and water out (natriuresis)"; "Urine cannot be concentrated or diluted"; "Calcium and magnesium lost (voltage gone)"; "Potassium lost downstream"; "Renin released (macula densa)".

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: NKCC2 on the blood side, Na⁺/K⁺-ATPase on the lumen side, furosemide entering from the blood, water crossing the cell, arrows in the wrong direction, dark background, photorealism, extra numbers, serif fonts, misspellings ("NKCC2", "ROMK", "ClC-Kb", "claudin" exact).

QUALITY CHECK: lumen on the left, blood on the right; NKCC2 and ROMK apical; pump and ClC-Kb basolateral; paracellular Na⁺ and Ca²⁺/Mg²⁺ arrows; plus sign in the lumen; furosemide on the lumen side; five result rows; attribution present.
```

---

## F3 · The 2026 view: three thick ascending limb cell types (`md-new`)

```
FILE NAME: loop-diuretics-03-tal-three-cell-types.png
IMAGE TYPE: Biomedical mechanism figure (review-article schematic)
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: clinicians
VISUAL GOAL: Show the mosaic of TAL-α, TAL-β and TAL-γ cells along the TAL, with their potassium channels and claudin rings, honestly labeled as mostly mouse data.

PROMPT:
Clean, publication-grade biomedical mechanism figure in a review-article style on a white background, flat vector with soft shading, muted clinical colors, typography in Inter (bold navy headings, gray labels).

Left panel (about 25% width): a vertical thick ascending limb running from "Inner stripe of the outer medulla" at the bottom, through "Outer stripe", to "Cortex" at the top, with "Macula densa" at its upper end touching a glomerulus. Two dashed magnifier boxes: one from the cortex/outer stripe region, one from the inner stripe.

Top-right panel, dashed box titled "Cortex and outer stripe": an en-face mosaic (viewed from the lumen) of about ten polygonal cells. Teal cells labeled "TAL-α": each shows a small apical "ROMK" dot, cell borders drawn in teal labeled "Claudin 10b". Purple cells labeled "TAL-β": each shows a basolateral "Kir4.1" marker, entire border drawn in purple labeled "Claudins 16 and 19". Where a teal cell touches a purple cell, the shared border is purple. Small side notes: TAL-α "salt and potassium secretion"; TAL-β "calcium and magnesium (parathyroid hormone receptor, calcium-sensing receptor)".

Bottom-right panel, dashed box titled "Inner stripe": a mosaic of teal TAL-α cells and amber cells labeled "TAL-γ": basolateral "Kir4.1", no apical ROMK, borders in teal "Claudin 10b"; side note "likely potassium absorption". No purple cells in this panel.

Footer band in light gray: "Mostly mouse data (immunofluorescence, single-nucleus RNA sequencing, function); similar genes in human kidney. Ellison, Edwards & Bachmann, Kidney International 2026."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: purple (claudin 16/19) cells in the inner stripe panel, ROMK drawn on TAL-β or TAL-γ, Kir4.1 drawn on TAL-α, a single uniform cell type, dark background, photorealism, extra numbers, serif fonts, misspellings ("Kir4.1", "claudin", "TAL-α", "TAL-β", "TAL-γ" exact).

QUALITY CHECK: three named cell types with correct channels and border colors; inner stripe panel has no TAL-β; mouse-data footer present; attribution present.
```

---

## F4 · The journey of a loop diuretic (`md-pk`)

```
FILE NAME: loop-diuretics-04-drug-journey.png
IMAGE TYPE: Simple figure, left-to-right pathway
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: clinicians (readable by patients)
VISUAL GOAL: The drug must be absorbed, carried on albumin, secreted into the proximal tubule and carried downstream to the TAL; show where each step fails.

PROMPT:
Clean educational pathway figure on a white background, four stations left to right joined by a thick teal (#1a6b72) arrow, typography in Inter, semi-realistic soft 3D style with restrained colors.

Station 1 "Gut": a small tablet entering a segment of intestine. Red-tinted failure tag below: "Swollen gut wall absorbs less; oral furosemide absorption varies".
Station 2 "Blood": drug molecules (small teal dots) attached to larger albumin shapes (soft yellow ovals) in a red blood vessel. Label: "Bound to albumin, so little is filtered". Failure tag: "Low albumin: more drug outside the vessels".
Station 3 "Proximal tubule": a proximal tubule cell with a basolateral carrier labeled "Organic anion transporter (OAT)" moving teal dots from blood into the lumen. Small gray "competitor" molecules crowding the same carrier. Failure tag: "In CKD, retained organic anions compete; fewer nephrons share the dose".
Station 4 "Thick ascending limb": teal dots in the lumen docking on NKCC2 on the apical membrane. Label: "Acts from the urine side". Failure tag (soft amber): "In nephrotic syndrome, urine albumin may bind some drug (disputed)".

Top banner: "A loop diuretic works only if it reaches the urine inside the tubule."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: drug acting from the blood side of the TAL, drug filtered freely at the glomerulus, dark background, doses, numbers, serif fonts, misspellings, clutter.

QUALITY CHECK: four stations in order; OAT on the blood side of the proximal tubule cell; drug enters the lumen there; acts on NKCC2 from the lumen; four failure tags; attribution present.
```

---

## F5 · Threshold and ceiling: the dose–response curve (`md-pk`)

```
FILE NAME: loop-diuretics-05-dose-response-curve.png
IMAGE TYPE: Simple figure, conceptual chart
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: clinicians
VISUAL GOAL: Why kidney disease needs a larger dose and why heart failure has a lower maximum: three sigmoid curves.

PROMPT:
Clean conceptual chart on a white background, typography in Inter, flat vector, generous margins. X axis labeled "Loop diuretic dose (log scale)" with no numbers; Y axis labeled "Sodium excretion" with no numbers.

Three smooth S-shaped curves:
1 Teal solid, "Healthy kidneys": rises early and plateaus high.
2 Amber solid, "Chronic kidney disease: shifted right" — same height of plateau as teal but starts rising further right. A short horizontal double-headed amber arrow between teal and amber at mid-height labeled "Larger dose needed to cross the threshold".
3 Purple dashed, "Heart failure or nephrotic syndrome: lower ceiling" — rises at a similar dose to teal but plateaus lower. A vertical purple arrow between the teal plateau and the purple plateau labeled "Lower maximum response".
Mark on the teal curve: a small dot at the start of the rise labeled "Threshold" and a dot at the start of the plateau labeled "Ceiling". A light red shaded zone to the right of the ceiling labeled "Beyond the ceiling: more side effects, not more salt out".

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: numbers on axes, drug names with doses, straight lines, dark background, serif fonts, misspellings, clutter.

QUALITY CHECK: three labeled curves with the right shapes; threshold and ceiling marked; two arrows explained; no numbers; attribution present.
```

---

## F6 · A dose day: six hours out, then the kidney holds on (`p-day`, `p-salt`)

```
FILE NAME: loop-diuretics-06-dose-day-timeline.png
IMAGE TYPE: Simple figure, 24-hour timeline
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: patients and families
VISUAL GOAL: Natriuresis lasts about six hours after each dose; then the kidney retains salt; a salty meal refills the tank; two doses give two windows.

PROMPT:
Friendly but clean educational timeline on a white background, typography in Inter, flat vector with soft color fills.

Top half, titled "One dose in the morning": a horizontal 24-hour axis with clock icons at "6 AM", "12 NOON", "6 PM", "12 MIDNIGHT", "6 AM". A teal (#1a6b72) hill rises after a small pill icon at 7 AM and falls back by about 1 PM, labeled "About six hours: salt and water leave". After it, a long low amber (#b8860b) band labeled "The kidney holds on to salt". At 7 PM, a small plate icon of fried dried fish and rice with a bowl of noodles and a patis bottle, with an arrow pouring salt crystals back up, labeled "A salty dinner refills what the pill removed".

Bottom half, titled "Two doses, as your doctor may prescribe": the same axis with two teal hills (after a pill at 7 AM and a pill at 1 PM) and a shorter amber band; at 7 PM a plate of rice, vegetables and grilled fish seasoned with calamansi and garlic, labeled "Less salt, less refilling".

Footer note in gray: "Take the pill at the times your doctor sets. Do not move or skip a dose without asking."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: doses in milligrams, salt amounts in grams, a bedtime pill, dark background, cartoon faces, serif fonts, misspellings.

QUALITY CHECK: two timelines; teal hills of about six hours; amber retention bands; salty dinner in the top panel and a low-salt dinner in the bottom; no doses or salt numbers; attribution present.
```

---

## F7 · Why the water pill stops working (`p-stop`, `md-resist`)

```
FILE NAME: loop-diuretics-07-why-it-stops-working.png
IMAGE TYPE: Infographic, five-cause pathway with fixes
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
AUDIENCE: patients and clinicians
VISUAL GOAL: Five causes of diuretic resistance, each placed where it happens and paired with its fix.

PROMPT:
Clean educational infographic on a white background with a very light teal (#eef6f7) path running left to right from a mouth to a kidney, typography in Inter, flat vector icons, restrained colors.

Title at top: "Why the water pill stops working, and what helps".

Five numbered stations along the path, each a card with a red-tinted "Cause" line and a green-tinted "What helps" line:
1 Icon: a salt shaker and a missed-pill calendar. Cause: "Too much salt, or doses missed". What helps: "Less salt; take every dose".
2 Icon: a swollen intestine. Cause: "A swollen gut absorbs less of the tablet". What helps: "Medicine by vein until the swelling settles".
3 Icon: a small kidney with fewer filters. Cause: "Weak kidneys deliver less pill into the urine". What helps: "A larger dose, given often enough".
4 Icon: a tube segment growing thicker. Cause: "The next part of the tube grows and grabs the salt". What helps: "A second diuretic that blocks that part".
5 Icon: a hormone droplet and a heart. Cause: "The body's salt-saving hormones push back". What helps: "Combine medicines; check the urine two hours after a dose".
Side box in amber: "Pain relievers such as ibuprofen and mefenamic acid also weaken the pill."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: doses, numbers, drug brand names, dark background, cartoon faces, serif fonts, misspellings ("ibuprofen", "mefenamic" exact), clutter.

QUALITY CHECK: five cause–fix pairs in order; amber side box present; spelling exact; attribution present.
```

---

## F8 · Stepped decongestion: the ESC 2026 algorithm (clinician tab, `md-step`)

```
FILE NAME: loop-diuretics-08-stepped-decongestion-algorithm.png
IMAGE TYPE: Clinical algorithm, journal style (Mode B)
ASPECT RATIO: 2:3 portrait
PIXEL DIMENSIONS: 1024 × 1536
AUDIENCE: clinicians
VISUAL GOAL: The 2026 ESC decongestion pathway on one page, with the response thresholds and the add-on choices.

PROMPT:
Create a clean academic medical journal treatment algorithm flowchart on a white background, top-down, centered, publication-ready, clean sans-serif typography set in Inter. Beige rounded rectangles for assessment, pale blue for decision diamonds-as-boxes, pale green for actions, thin muted teal arrows, balanced left-right branching, consistent box widths.

Title: "Decompensated heart failure with fluid overload: stepped decongestion (ESC 2026)".

1 (beige) "Start IV loop diuretic: diuretic-naive, 40 mg IV furosemide or equivalent; on chronic oral therapy, 2 × the usual oral dose IV (higher in CKD)".
2 (pale blue) "Assess response: spot urine sodium at 2 h AND urine output over the first 6 h".
3 (pale blue decision) "Urine sodium ≥70 mmol/L at 2 h, or urine output ≥100 mL/h?"
Yes branch (left) → 4 (pale green) "Continue; reassess daily until decongested".
No branch (right) → 5 (pale green) "Double the IV loop dose and/or add a non-loop diuretic" → two side-by-side boxes:
 5a "Acetazolamide 500 mg IV once daily (may be preferable in advanced CKD)"
 5b "Hydrochlorothiazide by eGFR: >50: 25 mg · 20–50: 50 mg · <20: 100 mg daily"
→ 6 (pale blue) "Reassess after 2–6 h".
7 (pale green, wide, bottom) "Ceiling: furosemide 600 mg IV per day (up to 1,000 mg in severe kidney impairment). Check potassium, magnesium and creatinine; potassium or an MRA for hypokalemia. Start an SGLT2 inhibitor after stabilization."

Footer in small gray text: "Køber et al., 2026 ESC Guidelines for the management of heart failure (IV loop diuretics Class I A; acetazolamide or HCTZ add-on IIa B1; urinary sodium-guided therapy IIb B1; in-hospital SGLT2 inhibitor I B1)."
Include a small professional footer reading "© renalcarematters.com" at the bottom center in subtle gray.

NEGATIVE: dark background, any dose or threshold not written above, icons, clutter, serif fonts, misspellings ("acetazolamide", "hydrochlorothiazide" exact).

QUALITY CHECK: seven nodes plus 5a and 5b; thresholds exactly ≥70 mmol/L and ≥100 mL/h; doses exactly 40 mg, 2 ×, 500 mg, 25/50/100 mg, 600 mg, 1,000 mg; eGFR bands >50, 20–50, <20; yes branch left, no branch right; footer and attribution present.
```

---

## F9 · My daily record (`p-track`)

```
FILE NAME: loop-diuretics-09-daily-record.png
IMAGE TYPE: Infographic, printable-style diary page
ASPECT RATIO: 4:3
PIXEL DIMENSIONS: 1536 × 1152
AUDIENCE: patients and families
VISUAL GOAL: A simple diary layout a patient can copy into a notebook, plus the reasons to call.

PROMPT:
Clean infographic styled like a neat notebook page on an off-white (#fafafa) background, typography in Inter, light teal (#1a6b72) ruled lines, friendly flat icons.

Title: "My daily water-pill record".
A small icon row at top showing the morning routine in four steps: "Wake up" → "Urinate" → "Weigh before breakfast" → "Write it down".
A table with seven empty rows (days of the week, "Mon" to "Sun") and five columns with icon headers: "Morning weight", "Swelling (less / same / more)", "Breathing at night (pillows)", "Urine (less / same / more)", "Doses taken". Cells are empty (no numbers written in).
Right-side box in amber (#b8860b) titled "Call your team when": three bullet lines: "Your weight rises by the amount your team told you", "Breathing is harder or you wake up breathless", "You feel dizzy, are vomiting or have diarrhea".
Footer line: "Bring this page to every visit."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: numbers written in the cells, specific weight thresholds, doses, dark background, cartoon faces, serif fonts, misspellings.

QUALITY CHECK: empty diary table with five labeled columns and seven day rows; amber call box with three lines; no numbers; attribution present.
```

---

## F10 · Side effects to watch, and the tests that keep it safe (`p-safety`, `md-safety`)

```
FILE NAME: loop-diuretics-10-side-effects-map.png
IMAGE TYPE: Infographic, body map
ASPECT RATIO: 4:3
PIXEL DIMENSIONS: 1536 × 1152
AUDIENCE: patients and clinicians
VISUAL GOAL: Where loop diuretic side effects show up in the body, and what to check.

PROMPT:
Clean infographic on a white background, typography in Inter, a simple light-gray standing human silhouette in the center (gender-neutral, front view, no facial features), six callout cards linked by thin teal leader lines.

Callouts:
Head: "Dizzy when standing; very dry mouth (too much fluid removed)".
Ears: "Ringing or hearing change (very large injected doses)".
Heart and muscles: "Cramps, weakness, a skipping heartbeat (low potassium or magnesium)".
Big toe: "Gout flare".
Hand holding a blister pack of generic tablets with a red caution symbol: "Ibuprofen, naproxen and mefenamic acid weaken the pill and strain the kidneys".
Arm with a small blood-draw tube: "Blood tests: kidney function, sodium, potassium, magnesium".
Bottom banner in light teal: "Most people take loop diuretics for years without trouble. Tell your team early."

Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: realistic nude anatomy, facial features, blood or gore, brand names, doses, numbers, dark background, serif fonts, misspellings ("mefenamic", "naproxen", "ibuprofen" exact).

QUALITY CHECK: six callouts at the right body locations; NSAID warning present; reassuring banner; no numbers; attribution present.
```

---

## OG1 · Guide share card

```
FILE NAME: loop-diuretics-og.png
IMAGE TYPE: OG social share card
ASPECT RATIO: 1.91:1
PIXEL DIMENSIONS: 1200 × 630
AUDIENCE: mixed
VISUAL GOAL: A calm, legible share card that reads at thumbnail size.

PROMPT:
Social share card on a white background with a very light teal (#eef6f7) panel on the right third. Typography in Inter. Left: small teal eyebrow "RENALCAREMATTERS GUIDE"; large bold navy title on two lines "Loop Diuretics:" / "How the Water Pill Works"; subtitle in teal "and why it stops working". Right panel: a clean, semi-realistic illustration of a single kidney tubule making a U-turn, its rising limb glowing teal, with tiny white salt crystals leaving the tube and a single water droplet following them. Thin teal rule under the title. Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: dark background, photos of people, pills with brand names, extra text, serif fonts, misspellings, clutter.

QUALITY CHECK: 1200 × 630; title, subtitle and eyebrow spelled exactly; readable at 300 px wide; attribution present.
```

## OG2 · Calculator share card

```
FILE NAME: calc-loop-diuretic-response-og.png
IMAGE TYPE: OG social share card (tool)
ASPECT RATIO: 1.91:1
PIXEL DIMENSIONS: 1200 × 630
AUDIENCE: clinicians
VISUAL GOAL: A share card that says "calculator" and "urine sodium" at a glance.

PROMPT:
Social share card on a white background with a very light teal (#eef6f7) panel on the right third. Typography in Inter. Left: small teal eyebrow "CLINICAL CALCULATOR"; large bold navy title on two lines "Loop Diuretic Response" / "Spot Urine Sodium"; subtitle in teal "Is the dose working? Check at 2 hours." Right panel: a clean flat illustration of a clear urine specimen cup with a pale yellow sample, a small clock face beside it showing two hours elapsed (hands only, no numerals), and a semicircular gauge with three colored zones (red, amber, teal) and a needle pointing into the teal zone. Small attribution "© renalcarematters.com" in navy at 70% opacity, bottom right.

NEGATIVE: numbers on the gauge or clock, dark background, photos of people, extra text, serif fonts, misspellings.

QUALITY CHECK: 1200 × 630; title, subtitle and eyebrow spelled exactly; no numerals; attribution present.
```

## T1 · Index tile (wordless)

```
FILE NAME: loop-diuretics-tile.png
IMAGE TYPE: Square tile, wordless (hero-vignette tile variant)
ASPECT RATIO: 1:1
PIXEL DIMENSIONS: 1024 × 1024
AUDIENCE: mixed
VISUAL GOAL: A calm, recognizable tile for the guides index and Latest strip.

PROMPT:
Square 1:1 semi-photorealistic 3D medical illustration on a soft off-white background: a single loop of Henle shown as a graceful translucent U-shaped tube, the descending side pale and thin, the rising thick side glowing softly in teal, with tiny white salt crystals drifting out through its wall and a few clear water droplets beside the descending side. Centered with generous margins, soft studio light, subtle shadow. Calm, clean, restrained colors.

Absolutely no text, labels, logo or watermark.

NEGATIVE: text, watermark, dark background, gore, neon, clutter, cropped tube.

QUALITY CHECK: one U-shaped tube fully inside the frame with the rising limb thicker and teal; no text.
```
