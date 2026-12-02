# Normal Kidney Physiology — image prompt pack

Course: `guides/normal-kidney-physiology.html` (home), Module 0 = `guides/kidney-physiology.html` (the existing guided tour, unchanged), Modules 1–12 = `guides/normal-kidney-physiology-NN-<slug>.html`, tool = `guides/calc-kidney-balance-explorer.html`.

Generated from `tools/physiology/figures.py` by `tools/physiology/build_prompts.py`. Edit the data file, not this page.

## For Codex: how to produce and deliver

1. Generate each image below with your image tool (GPT image model). Paste the **whole prompt block** for that image, including the series look and the format rules; they are part of the prompt.
2. Save every result as **PNG** with the **exact file name** shown, into `~/Downloads/Physiology/images/` (flat folder, no subfolders).
3. Check each image against its QA list before saving. Regenerate when any label is misspelled, any extra word appears, or the anatomy contradicts the description. Do not fix text by hand-painting.
4. Order: Part A heroes, then Part B figures, then Part C share-card art. Tiles (Part D) need no generation.
5. When done, run `python3 tools/physiology/build_images.py --status` from the repo to list anything missing, then `python3 tools/physiology/build_images.py` and `python3 tools/physiology/build_course.py --pipeline`.

Every figure carries `© renalcarematters.com` (bottom-right). Heroes and share-card art carry no text at all; the share-card title and attribution are typeset afterwards by `build_images.py`, so no title can be misspelled.

## Design intent

One bespoke visual language across the whole course, so a learner recognizes "Normal Kidney Physiology" at a glance: luminous, translucent glass-like anatomy on light porcelain backgrounds, flow drawn as thin threads of warm gold light, indigo and teal structure, and Filipino people and places when people appear. The heroes aim for quiet awe (the moment of seeing what has always been inside you); the figures aim for clarity (each one teaches exactly one idea from its section, using only words from the module). Every figure has a plain-language caption and an abbreviation list on the page, which the image lightbox shows.

**Series look (prepend to every prompt):** Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

**Totals:** 12 heroes · 22 teaching figures · 14 share-card art pieces = **48 images to generate**; 12 tiles and 14 share cards are then built locally.

## Index

| # | File | Type | Where it appears |
|---|---|---|---|
| A1 | `normal-kidney-physiology-01-balance-vignette-hero.png` | Hero vignette (I · Object hero) | Module 1 hero |
| A2 | `normal-kidney-physiology-02-blood-and-filtrate-vignette-hero.png` | Hero vignette (F · Anatomy) | Module 2 hero |
| A3 | `normal-kidney-physiology-03-four-processes-vignette-hero.png` | Hero vignette (B · Journey) | Module 3 hero |
| A4 | `normal-kidney-physiology-04-filtration-and-feedback-vignette-hero.png` | Hero vignette (C · Radial) | Module 4 hero |
| A5 | `normal-kidney-physiology-05-sodium-and-volume-vignette-hero.png` | Hero vignette (A · Editorial portrait) | Module 5 hero |
| A6 | `normal-kidney-physiology-06-water-and-concentration-vignette-hero.png` | Hero vignette (D · Panorama) | Module 6 hero |
| A7 | `normal-kidney-physiology-07-potassium-vignette-hero.png` | Hero vignette (I · Object hero) | Module 7 hero |
| A8 | `normal-kidney-physiology-08-acid-base-and-metabolism-vignette-hero.png` | Hero vignette (F · Anatomy) | Module 8 hero |
| A9 | `normal-kidney-physiology-09-minerals-and-hormones-vignette-hero.png` | Hero vignette (C · Radial) | Module 9 hero |
| A10 | `normal-kidney-physiology-10-nutrients-and-wastes-vignette-hero.png` | Hero vignette (J · Environmental storytelling) | Module 10 hero |
| A11 | `normal-kidney-physiology-11-tests-vignette-hero.png` | Hero vignette (H · Clinical) | Module 11 hero |
| A12 | `normal-kidney-physiology-12-integrate-vignette-hero.png` | Hero vignette (E · Lifestyle) | Module 12 hero |
| B1·balance-sheet | `normal-kidney-physiology-01-balance-balance-sheet.png` | Figure (simple) | Module 1, section `#p-balance` |
| B1·sensors | `normal-kidney-physiology-01-balance-sensors.png` | Figure (infographic) | Module 1, section `#md-sensors` |
| B2·barrier | `normal-kidney-physiology-02-blood-and-filtrate-barrier.png` | Figure (mechanism) | Module 2, section `#md-barrier` |
| B2·nephron-map | `normal-kidney-physiology-02-blood-and-filtrate-nephron-map.png` | Figure (simple) | Module 2, section `#p-filtrate` |
| B3·four-processes | `normal-kidney-physiology-03-four-processes-four-processes.png` | Figure (infographic) | Module 3, section `#p-filtered` |
| B4·starling | `normal-kidney-physiology-04-filtration-and-feedback-starling.png` | Figure (mechanism) | Module 4, section `#md-answer` |
| B4·autoregulation | `normal-kidney-physiology-04-filtration-and-feedback-autoregulation.png` | Figure (mechanism) | Module 4, section `#md-auto` |
| B5·doorways | `normal-kidney-physiology-05-sodium-and-volume-doorways.png` | Figure (mechanism) | Module 5, section `#md-segments` |
| B5·salt-day | `normal-kidney-physiology-05-sodium-and-volume-salt-day.png` | Figure (simple) | Module 5, section `#p-salty` |
| B6·countercurrent | `normal-kidney-physiology-06-water-and-concentration-countercurrent.png` | Figure (mechanism) | Module 6, section `#md-gradient` |
| B6·aqp2 | `normal-kidney-physiology-06-water-and-concentration-aqp2.png` | Figure (mechanism) | Module 6, section `#md-answer` |
| B7·two-steps | `normal-kidney-physiology-07-potassium-two-steps.png` | Figure (infographic) | Module 7, section `#p-steps` |
| B7·switch | `normal-kidney-physiology-07-potassium-switch.png` | Figure (mechanism) | Module 7, section `#md-switch` |
| B8·ammoniagenesis | `normal-kidney-physiology-08-acid-base-and-metabolism-ammoniagenesis.png` | Figure (mechanism) | Module 8, section `#md-answer` |
| B8·liver-kidney | `normal-kidney-physiology-08-acid-base-and-metabolism-liver-kidney.png` | Figure (sigil) | Module 8, section `#md-liver` |
| B9·bone-kidney | `normal-kidney-physiology-09-minerals-and-hormones-bone-kidney.png` | Figure (sigil) | Module 9, section `#md-axis` |
| B9·oxygen-epo | `normal-kidney-physiology-09-minerals-and-hormones-oxygen-epo.png` | Figure (mechanism) | Module 9, section `#p-epo` |
| B10·glucose | `normal-kidney-physiology-10-nutrients-and-wastes-glucose.png` | Figure (mechanism) | Module 10, section `#md-answer` |
| B10·secretion | `normal-kidney-physiology-10-nutrients-and-wastes-secretion.png` | Figure (mechanism) | Module 10, section `#md-secretion` |
| B11·four-measures | `normal-kidney-physiology-11-tests-four-measures.png` | Figure (simple) | Module 11, section `#md-answer` |
| B11·same-creatinine | `normal-kidney-physiology-11-tests-same-creatinine.png` | Figure (infographic) | Module 11, section `#p-start` |
| B12·six-cases | `normal-kidney-physiology-12-integrate-six-cases.png` | Figure (infographic) | Module 12, section `#md-answer` |
| C | `normal-kidney-physiology-og-art.png` | Share-card art | link previews for `normal-kidney-physiology` |
| C | `calc-kidney-balance-explorer-og-art.png` | Share-card art | link previews for `calc-kidney-balance-explorer` |
| C | `normal-kidney-physiology-01-balance-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-01-balance` |
| C | `normal-kidney-physiology-02-blood-and-filtrate-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-02-blood-and-filtrate` |
| C | `normal-kidney-physiology-03-four-processes-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-03-four-processes` |
| C | `normal-kidney-physiology-04-filtration-and-feedback-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-04-filtration-and-feedback` |
| C | `normal-kidney-physiology-05-sodium-and-volume-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-05-sodium-and-volume` |
| C | `normal-kidney-physiology-06-water-and-concentration-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-06-water-and-concentration` |
| C | `normal-kidney-physiology-07-potassium-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-07-potassium` |
| C | `normal-kidney-physiology-08-acid-base-and-metabolism-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-08-acid-base-and-metabolism` |
| C | `normal-kidney-physiology-09-minerals-and-hormones-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-09-minerals-and-hormones` |
| C | `normal-kidney-physiology-10-nutrients-and-wastes-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-10-nutrients-and-wastes` |
| C | `normal-kidney-physiology-11-tests-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-11-tests` |
| C | `normal-kidney-physiology-12-integrate-og-art.png` | Share-card art | link previews for `normal-kidney-physiology-12-integrate` |

## Part A — Hero vignettes (2048 × 2048, wordless)

Skill: `williamriveromd-hero-vignette` (v3). Archetypes rotate so no two neighboring modules share one; people appear in Modules 5, 11 and 12 only, each a different cast.

### A1 · Module 1 · The kidney keeps your inside world steady

- **File:** `normal-kidney-physiology-01-balance-vignette-hero.png` · 2048 × 2048 · archetype I · Object hero
- **Module question:** What must stay stable inside you, and who keeps it stable?
- **Alt text on the page:** A glass kidney balanced on a brass scale against a glass of water, a pinch of salt and a saba banana

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: A tall antique brass apothecary balance stands on a pale linen surface in soft morning window light. On the left pan: a clear glass of water, a small heap of sea-salt crystals and one ripe saba banana. On the right pan: an anatomically accurate human kidney sculpted from clear glass, its interior showing a delicate tree of renal arteries and a few nephron loops traced in thin gold light. The beam is perfectly level: intake and output in balance. Shallow depth of field, warm-neutral palette with indigo shadows. No people.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A2 · Module 2 · Follow the blood and the filtrate

- **File:** `normal-kidney-physiology-02-blood-and-filtrate-vignette-hero.png` · 2048 × 2048 · archetype F · Anatomy
- **Module question:** Where does each fluid travel inside your kidney?
- **Alt text on the page:** A translucent glomerulus inside its capsule, with blood flowing in and clear filtrate flowing into the tubule

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Macro 3D cutaway of a single renal corpuscle floating against porcelain white: a translucent glass-like Bowman capsule cradles a ball-of-yarn glomerular capillary tuft. Blood enters through a rose-tinted afferent arteriole and leaves through a narrower efferent arteriole; a clear, faintly blue stream of filtrate gathers in the capsule and flows away into the beginning of the proximal tubule, lit from within by gold light threads. In the soft background, out of focus, a second capillary bed wraps the tubule (the second circulation). Elegant, scientifically faithful, museum-specimen calm.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A3 · Module 3 · Four processes that make urine

- **File:** `normal-kidney-physiology-03-four-processes-vignette-hero.png` · 2048 × 2048 · archetype B · Journey
- **Module question:** What enters the tubule, what leaves it, and what is left?
- **Alt text on the page:** One glowing tubule winding across the frame, with light leaving and returning along its length

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: A single luminous renal tubule winds through the circle like a river seen from above, from a small glowing glomerulus at lower right to a final clear droplet of urine at lower left. Along its course, fine gold threads arc OUT of the tubule into a surrounding rose-tinted capillary (reabsorption) and a few teal threads arc INTO it from the capillary (secretion). Three gentle milestones of light mark the journey. Soft depth of field, light porcelain background, no people.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A4 · Module 4 · Filtration, blood flow and feedback

- **File:** `normal-kidney-physiology-04-filtration-and-feedback-vignette-hero.png` · 2048 × 2048 · archetype C · Radial
- **Module question:** How does the kidney hold filtration steady when blood pressure changes?
- **Alt text on the page:** The macula densa at the center of the juxtaglomerular apparatus, sending signals to the arteriole

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Close-up 3D rendering of the juxtaglomerular apparatus: a small plaque of tall, closely packed macula densa cells in the wall of the distal tubule sits at the center, glowing softly like a cluster of neurons, with fine branching processes reaching toward the neighboring afferent arteriole and its renin-granule cells. Around this center, four quiet supporting elements: the glomerular tuft, the afferent arteriole with smooth muscle rings, the efferent arteriole, and a faint stream of tubular fluid. Gold signal threads radiate from the center. Light background, deep indigo and gold accents.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A5 · Module 5 · Sodium and the fluid outside your cells

- **File:** `normal-kidney-physiology-05-sodium-and-volume-vignette-hero.png` · 2048 × 2048 · archetype A · Editorial portrait
- **Module question:** What happens to a salty meal?
- **Alt text on the page:** A jeepney driver drinks from his tumbler after a salty lunch, a hint of salt crystals in the light

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Editorial photograph: a Filipino jeepney driver, about 58, broad build, short salt-and-pepper hair, clean-shaven, mustard-yellow work polo, small towel over one shoulder, stands beside his parked jeepney at midday and drinks from a stainless steel tumbler, eyes half-closed in relief. Three-quarter profile from slightly below, bright natural daylight, shallow depth of field. In the soft-focus background a roadside carinderia counter with a plate of dried fish. A faint, tasteful scatter of glowing salt crystals floats in the sunlit air near the tumbler. Warm, dignified, unposed.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A6 · Module 6 · Water and urine concentration

- **File:** `normal-kidney-physiology-06-water-and-concentration-vignette-hero.png` · 2048 × 2048 · archetype D · Panorama
- **Module question:** Why is morning urine dark and urine after a big drink pale?
- **Alt text on the page:** A mangrove estuary where river meets sea, with a hairpin loop of light drawn across the channels

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Golden-hour aerial panorama of a Philippine mangrove estuary where a fresh river winds into the salty sea through braided channels; the water shifts from clear blue-green upstream to deeper turquoise toward the sea, suggesting a gradient. Drawn delicately across the channels in thin gold light is one hairpin loop (a loop of Henle) with a parallel second hairpin of rose light beside it (the vasa recta). Vast calm sky in the upper left as the title-safe zone. No people.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A7 · Module 7 · Potassium as a coordinated system

- **File:** `normal-kidney-physiology-07-potassium-vignette-hero.png` · 2048 × 2048 · archetype I · Object hero
- **Module question:** How does blood potassium stay steady after a potassium-rich meal?
- **Alt text on the page:** Saba bananas and leafy vegetables on a woven tray, with fine gold particles drifting into a translucent hand

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Overhead still life on a woven bamboo bilao: a hand of ripe saba bananas, a bundle of malunggay, a few slices of camote and a halved papaya, crisp and real in bright daylight on a pale wood table. From the food, a gentle stream of tiny gold particles drifts toward the edge of the circle where a softly translucent human hand and forearm reveal muscle fibers glowing as they take the particles in (potassium moving into cells). Clean, appetizing, scientific.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A8 · Module 8 · Acid, base and the kidney's metabolism

- **File:** `normal-kidney-physiology-08-acid-base-and-metabolism-vignette-hero.png` · 2048 × 2048 · archetype F · Anatomy
- **Module question:** How does the kidney keep your blood from turning acidic after a protein-rich meal?
- **Alt text on the page:** Translucent tubule cells turning one amino acid into two streams, one back to the blood and one into the urine

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: 3D cross-section of a few proximal tubule cells rendered in frosted glass, brush border facing a central lumen. Inside one cell, a small glowing amber molecule-like form splits into two streams of light: a cool blue stream crosses the back of the cell into a rose-tinted capillary (new bicarbonate returning to the blood) and a warm amber stream crosses the brush border into the lumen (ammonium leaving in the urine). Calm, precise, quietly astonishing, light background, no people.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A9 · Module 9 · Minerals and hormones

- **File:** `normal-kidney-physiology-09-minerals-and-hormones-vignette-hero.png` · 2048 × 2048 · archetype C · Radial
- **Module question:** How does the kidney talk to bone and bone marrow?
- **Alt text on the page:** A glass kidney at the center, linked by threads of light to bone, parathyroid glands, gut and bone marrow

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: A small clear-glass kidney floats at the center. Around it, evenly spaced, four supporting forms rendered as delicate translucent specimens: a cross-section of a long bone with trabeculae, the four tiny parathyroid glands on the back of a faint thyroid, a ribbon of intestinal villi, and a cluster of bone-marrow cells releasing red blood cells. Fine gold threads connect each form to the kidney in both directions, like a quiet conversation. Porcelain background, indigo shadows.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A10 · Module 10 · Nutrient recovery and waste handling

- **File:** `normal-kidney-physiology-10-nutrients-and-wastes-vignette-hero.png` · 2048 × 2048 · archetype J · Environmental storytelling
- **Module question:** Why do kidneys return sugar but remove urea?
- **Alt text on the page:** Inside a tubule: a forest of microvilli gathering bright glucose crystals back toward the blood

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: An immersive view from inside the lumen of a proximal tubule, like standing in a sunlit glass forest: the brush border microvilli rise as slender translucent columns; small bright crystalline glucose forms float in the clear fluid and are drawn by gentle gold threads down between the microvilli and out through the cells toward a rose-tinted capillary beyond. A few dark grains (wastes) drift on, untouched, toward the far end of the tunnel. Serene, wondrous, scientifically plausible.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A11 · Module 11 · What blood and urine tests can tell you

- **File:** `normal-kidney-physiology-11-tests-vignette-hero.png` · 2048 × 2048 · archetype H · Clinical
- **Module question:** What does a number really say about your kidneys?
- **Alt text on the page:** A young nephrologist explains a lab result to an older woman and her grandson in a bright clinic

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Editorial photograph in a bright, uncluttered Philippine outpatient clinic: a young male nephrologist, early 30s, slim, undercut black hair, rimless glasses, white coat over a navy shirt, sits at a small round table and points with a pen to a printed lab sheet (text not legible). Across from him a slight Filipina woman of about 78, silver hair in a low bun, pale-green floral blouse, listens with a thoughtful half-smile; her teenage grandson, 16, curly hair, gray hoodie, leans in beside her. A blood tube and a urine cup sit on a tray at the table edge. Camera at eye level, soft window light.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

### A12 · Module 12 · Integrate, predict and teach back

- **File:** `normal-kidney-physiology-12-integrate-vignette-hero.png` · 2048 × 2048 · archetype E · Lifestyle
- **Module question:** Can you predict the response before you see the result?
- **Alt text on the page:** A medical student draws the kidney for her father on a bamboo porch, teaching what she learned

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, bright daylight), each one a visibly different individual from every other hero in this series.

SUBJECT: Late-afternoon editorial photograph on the bamboo porch of a rural Filipino house: a young woman medical student, about 23, long hair in a single braid, maroon scrubs, sketches a simple kidney and nephron on a sheet of paper (drawing visible, no words) and explains it with her hands; her father, mid-50s, lean farmer with sun-browned arms, buri hat set aside, white sando, listens closely and points at the sketch with a question. Rice fields glow softly behind them. Warm, proud, real.

NEGATIVE: no text of any kind, no watermark, no logo, no frame or border other than the white margin, no dark or moody background, no neon, no cartoon or clip-art, no extra limbs or distorted hands, no anatomically wrong organs, no blood or gore, no stock-photo poses, nothing placed inside the upper-left title-safe zone.
```
QA: Circle 85–90% of the canvas, fully visible, white margin all round · Upper-left of the circle is quiet negative space · One dominant subject; anatomy faithful · No text, numbers, logo or watermark anywhere · Light, bright, calm; gold flow threads only where described

## Part B — Teaching figures (1792 × 1024)

Each figure teaches one idea from one section. Labels are the only words allowed. The page caption (below each prompt) is what the learner reads next to the figure, so the drawing must agree with it.

### B1·balance-sheet · Module 1 · The kidney keeps your inside world steady

- **File:** `normal-kidney-physiology-01-balance-balance-sheet.png` · 1792 × 1024 · skill `williamriveromd-simple-figure`
- **Placed in:** section `#p-balance`
- **Caption on the page:** Over a day or more, what you take in equals what you lose. The kidneys are the part of output your body can turn up or down, so they keep the balance.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A clean two-column balance sheet drawn as two trays on a level beam. Left tray "Intake" with three small icons: a bowl of rice and fish ("Food"), a glass of water ("Drink"), a tiny glowing cell ("Made by the body"). Right tray "Output" with four icons: a droplet ("Urine"), a soft brown shape ("Stool"), sweat beads on skin ("Sweat"), a breath cloud ("Breath"). The "Urine" icon is larger, highlighted in gold, with a small dial beside it and the note "The kidneys adjust this one". The beam is exactly level.

LABELS (exact, and no other words):
  - "Intake"
  - "Food"
  - "Drink"
  - "Made by the body"
  - "Output"
  - "Urine"
  - "Stool"
  - "Sweat"
  - "Breath"
  - "The kidneys adjust this one"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B1·sensors · Module 1 · The kidney keeps your inside world steady

- **File:** `normal-kidney-physiology-01-balance-sensors.png` · 1792 × 1024 · skill `williamriveromd-infographic-skill`
- **Placed in:** section `#md-sensors`
- **Caption on the page:** Each body variable the kidney defends has its own sensor and signal: concentration through vasopressin, volume through the renin system and natriuretic peptides, potassium through aldosterone, calcium through parathyroid hormone, acidity through the tubule itself, and oxygen through erythropoietin-producing cells.
- **Abbreviations on the page:** ADH = Antidiuretic hormone (vasopressin); RAAS = Renin–angiotensin–aldosterone system; ANP = Atrial natriuretic peptide; PTH = Parathyroid hormone; EPO = Erythropoietin

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A six-row, four-column matrix of rounded cards, each row with a small icon at left (water drop, blood vessel, banana, bone, flask, red cell). Columns headed "Variable", "Sensor", "Signal", "Kidney response", linked left to right by thin gold arrows. Fill the cells with the labels in order, one row per variable. Calm indigo headers, teal arrows, plenty of white space.

LABELS (exact, and no other words):
  - "Variable"
  - "Sensor"
  - "Signal"
  - "Kidney response"
  - "Water concentration"
  - "Osmoreceptors"
  - "Vasopressin (ADH)"
  - "Keeps or releases water"
  - "Volume"
  - "Stretch and pressure sensors"
  - "RAAS and ANP"
  - "Keeps or releases salt"
  - "Potassium"
  - "Adrenal gland"
  - "Aldosterone"
  - "Secretes potassium"
  - "Calcium"
  - "Parathyroid glands"
  - "PTH"
  - "Keeps calcium"
  - "Acidity"
  - "Tubule cells"
  - "Cell acidity"
  - "Makes ammonium and new bicarbonate"
  - "Oxygen"
  - "Perivascular kidney cells"
  - "EPO"
  - "Calls for red blood cells"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B2·barrier · Module 2 · Follow the blood and the filtrate

- **File:** `normal-kidney-physiology-02-blood-and-filtrate-barrier.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-barrier`
- **Caption on the page:** The filter is three layers that work as one: a fenestrated endothelium coated with glycocalyx, the glomerular basement membrane, and podocyte foot processes joined by slit diaphragms. Water and small molecules pass; albumin and blood cells mostly do not.
- **Abbreviations on the page:** GBM = Glomerular basement membrane

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Review-article mechanism figure. Left: a small glomerulus inside Bowman capsule with a dashed magnifier box on one capillary loop. Right (large inset in the dashed box): a horizontal cross-section of the three-layer barrier from top (capillary lumen with two red cells and a few albumin spheres) to bottom (Bowman space): a fuzzy glycocalyx coat, endothelial cells with round fenestrae, a dense gray-indigo GBM band, and interdigitating podocyte foot processes bridged by thin slit diaphragms. Small blue water droplets and tiny solute dots pass downward with gold arrows; albumin spheres bounce back (curved arrow). Label each structure with leader lines.

LABELS (exact, and no other words):
  - "Capillary lumen"
  - "Glycocalyx"
  - "Fenestrated endothelium"
  - "GBM"
  - "Podocyte foot processes"
  - "Slit diaphragm"
  - "Bowman space"
  - "Water and small solutes pass"
  - "Albumin mostly held back"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B2·nephron-map · Module 2 · Follow the blood and the filtrate

- **File:** `normal-kidney-physiology-02-blood-and-filtrate-nephron-map.png` · 1792 × 1024 · skill `williamriveromd-simple-figure`
- **Placed in:** section `#p-filtrate`
- **Caption on the page:** One nephron, from the filter to the collecting duct. Each segment has its own cell type and its own job, and a second capillary bed wraps the tubule so what is reabsorbed returns to the blood.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A single elegant nephron drawn as a smooth tube on a light background, divided into a cortex band (top, pale indigo tint) and medulla band (bottom, deeper tint) by a dashed line. Segments colored distinctly: glomerulus (rose), proximal tubule (teal), thin loop of Henle (light blue), thick ascending limb (indigo), distal convoluted tubule (gold), collecting duct (slate) running down to an arrow "To the bladder". A faint rose capillary mesh hugs the tubule. Leader-line labels.

LABELS (exact, and no other words):
  - "Cortex"
  - "Medulla"
  - "Glomerulus"
  - "Proximal tubule"
  - "Loop of Henle"
  - "Thick ascending limb"
  - "Distal convoluted tubule"
  - "Collecting duct"
  - "Peritubular capillaries"
  - "To the bladder"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B3·four-processes · Module 3 · Four processes that make urine

- **File:** `normal-kidney-physiology-03-four-processes-four-processes.png` · 1792 × 1024 · skill `williamriveromd-infographic-skill`
- **Placed in:** section `#p-filtered`
- **Caption on the page:** Four processes decide what leaves in the urine: filtration into the tubule, reabsorption back to the blood, secretion from the blood into the tubule, and excretion of what remains.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A horizontal tubule runs across the figure above a parallel rose blood capillary. Four numbered stations along it: 1 "Filtration" (blood droplets entering the tubule start from a glomerulus at left), 2 "Reabsorption" (gold arrows from tubule down to blood), 3 "Secretion" (teal arrows from blood up into tubule), 4 "Excretion" (a droplet leaving at right into "Urine"). Row labels "Blood" and "Tubule". Bottom center, in a soft rounded box, the single equation text exactly as given.

LABELS (exact, and no other words):
  - "Filtration"
  - "Reabsorption"
  - "Secretion"
  - "Excretion"
  - "Blood"
  - "Tubule"
  - "Urine"
  - "Excreted = filtered − reabsorbed + secreted"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B4·starling · Module 4 · Filtration, blood flow and feedback

- **File:** `normal-kidney-physiology-04-filtration-and-feedback-starling.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-answer`
- **Caption on the page:** Filtration depends on the balance of forces across the glomerular capillary wall. Capillary pressure pushes fluid out; pressure in Bowman space and the oncotic pull of plasma proteins push back. Their sum is the net filtration pressure.
- **Abbreviations on the page:** GFR = Glomerular filtration rate; Kf = Filtration coefficient; PGC = Glomerular capillary hydrostatic pressure; PBS = Bowman space hydrostatic pressure; πGC = Glomerular capillary oncotic pressure

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Schematic of one glomerular capillary loop running left (afferent arteriole) to right (efferent arteriole) inside Bowman space. Three arrows across the wall: a large rose arrow outward "PGC pushes out", a smaller blue arrow inward "PBS pushes back", and an indigo arrow inward "πGC pulls back" drawn with small protein dots. A gold resultant arrow outward "Net filtration pressure". Below, a clean rounded box with the equation exactly as given. No numbers.

LABELS (exact, and no other words):
  - "Afferent arteriole"
  - "Efferent arteriole"
  - "PGC pushes out"
  - "PBS pushes back"
  - "πGC pulls back"
  - "Net filtration pressure"
  - "GFR = Kf × net filtration pressure"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B4·autoregulation · Module 4 · Filtration, blood flow and feedback

- **File:** `normal-kidney-physiology-04-filtration-and-feedback-autoregulation.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-auto`
- **Caption on the page:** Two local mechanisms hold filtration steady when blood pressure changes: the afferent arteriole tightens when stretched (myogenic response), and the macula densa senses salt delivery and signals the same arteriole (tubuloglomerular feedback).
- **Abbreviations on the page:** TGF = Tubuloglomerular feedback

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Two side-by-side panels sharing one drawing of a glomerulus with its afferent arteriole and the returning distal tubule touching the vascular pole. Left panel header "Myogenic response": the arteriole wall stretches (outward arrows "Stretch") then its smooth-muscle ring tightens ("Arteriole narrows"). Right panel header "Tubuloglomerular feedback (TGF)": macula densa cells in the distal tubule glow, a gold signal arrow "Salt delivery sensed" runs to the arteriole, which narrows.

LABELS (exact, and no other words):
  - "Myogenic response"
  - "Tubuloglomerular feedback (TGF)"
  - "Afferent arteriole"
  - "Macula densa"
  - "Distal tubule"
  - "Glomerulus"
  - "Stretch"
  - "Salt delivery sensed"
  - "Arteriole narrows"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B5·doorways · Module 5 · Sodium and the fluid outside your cells

- **File:** `normal-kidney-physiology-05-sodium-and-volume-doorways.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-segments`
- **Caption on the page:** Sodium crosses into tubule cells through a different doorway in each segment, but every cell pumps it out the back with the same sodium–potassium pump. Each doorway is the target of a different class of medicine.
- **Abbreviations on the page:** NHE3 = Sodium–hydrogen exchanger 3; NKCC2 = Sodium–potassium–2-chloride cotransporter; NCC = Sodium chloride cotransporter; ENaC = Epithelial sodium channel

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Left: a small nephron outline with four colored dots marking the four segments. Right: four stacked magnified cell cartoons (one per segment, matching colors) each showing the luminal side on the left and the blood side on the right; on each apical membrane a distinct transporter shape labeled NHE3, NKCC2, NCC or ENaC with a sodium ion entering; on every basolateral membrane the same pump labeled "Na⁺/K⁺-ATPase". Column headers "Lumen" and "Blood".

LABELS (exact, and no other words):
  - "Proximal tubule"
  - "Thick ascending limb"
  - "Distal convoluted tubule"
  - "Collecting duct"
  - "NHE3"
  - "NKCC2"
  - "NCC"
  - "ENaC"
  - "Na⁺/K⁺-ATPase"
  - "Lumen"
  - "Blood"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B5·salt-day · Module 5 · Sodium and the fluid outside your cells

- **File:** `normal-kidney-physiology-05-sodium-and-volume-salt-day.png` · 1792 × 1024 · skill `williamriveromd-simple-figure`
- **Placed in:** section `#p-salty`
- **Caption on the page:** After a salty meal, thirst and the kidneys keep water with the salt, so blood sodium changes little. The fluid outside your cells grows a little, and the kidneys let the extra salt go over the next day or longer.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A horizontal five-step strip with rounded panels and gold connector arrows: a plate of dried fish and rice ("Salty meal"); a person drinking from a glass ("Thirst: drink water"); a droplet hugging a salt crystal ("Water kept with salt"); a body silhouette with a slightly fuller blue outline ("Fluid outside cells grows a little"); a kidney releasing small salt crystals into a droplet ("Kidneys release extra salt"). A thin timeline under the strip labeled "Over a day or more".

LABELS (exact, and no other words):
  - "Salty meal"
  - "Thirst: drink water"
  - "Water kept with salt"
  - "Fluid outside cells grows a little"
  - "Kidneys release extra salt"
  - "Over a day or more"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B6·countercurrent · Module 6 · Water and urine concentration

- **File:** `normal-kidney-physiology-06-water-and-concentration-countercurrent.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-gradient`
- **Caption on the page:** The loop of Henle builds a salt and urea gradient deep in the medulla, the vasa recta keep it from washing away, and vasopressin opens water channels in the collecting duct so water can leave toward that gradient.
- **Abbreviations on the page:** AQP2 = Aquaporin-2

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Vertical schematic on a background shaded from pale (top, cortex) to deeper indigo-blue (bottom, inner medulla) with a slim scale arrow at the side "Concentration rises with depth" (no numbers). A hairpin loop of Henle: descending limb with blue "Water follows" arrows out, thick ascending limb with gold "Salt pumped out" arrows; beside it a rose hairpin "Vasa recta"; to the right a straight "Collecting duct" with small channel icons "Vasopressin opens AQP2" letting water exit; a curved teal arrow "Urea recycling" near the bottom.

LABELS (exact, and no other words):
  - "Cortex"
  - "Outer medulla"
  - "Inner medulla"
  - "Loop of Henle"
  - "Vasa recta"
  - "Collecting duct"
  - "Salt pumped out"
  - "Water follows"
  - "Urea recycling"
  - "Vasopressin opens AQP2"
  - "Concentration rises with depth"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B6·aqp2 · Module 6 · Water and urine concentration

- **File:** `normal-kidney-physiology-06-water-and-concentration-aqp2.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-answer`
- **Caption on the page:** Vasopressin binds its receptor on the blood side of a collecting-duct cell. Cyclic AMP rises, and vesicles carrying aquaporin-2 water channels fuse with the urine-facing membrane, so water can cross the cell.
- **Abbreviations on the page:** V2 = Vasopressin type 2 receptor; cAMP = Cyclic adenosine monophosphate; AQP2 = Aquaporin-2; AQP3/4 = Aquaporins 3 and 4

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: One large principal cell in cross-section, lumen on the left, blood on the right. On the right membrane a vasopressin molecule docks on a receptor "V2 receptor"; a gold arrow to a "cAMP" burst in the cytoplasm; small vesicles studded with channels "AQP2 vesicles" move left and fuse into the apical membrane ("AQP2 in membrane"). Blue water droplets pass left to right through the cell, exiting through basolateral channels "AQP3/4".

LABELS (exact, and no other words):
  - "Lumen (urine side)"
  - "Blood side"
  - "Vasopressin"
  - "V2 receptor"
  - "cAMP"
  - "AQP2 vesicles"
  - "AQP2 in membrane"
  - "AQP3/4"
  - "Water"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B7·two-steps · Module 7 · Potassium as a coordinated system

- **File:** `normal-kidney-physiology-07-potassium-two-steps.png` · 1792 × 1024 · skill `williamriveromd-infographic-skill`
- **Placed in:** section `#p-steps`
- **Caption on the page:** After a potassium-rich meal, insulin moves most of the potassium into muscle and liver cells within minutes. Over the next hours, the kidneys excrete the extra in the urine.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Two-stage horizontal flow. Left: a woven tray with saba bananas and leafy greens ("Potassium-rich meal"). Middle panel "Minutes: into the cells": a small insulin key icon ("Insulin") unlocking gold particles into a muscle fiber ("Muscle") and a liver lobule ("Liver"). Right panel "Hours: out through the kidneys": a kidney sending gold particles into a droplet ("Urine"). A soft clock icon above each stage.

LABELS (exact, and no other words):
  - "Potassium-rich meal"
  - "Minutes: into the cells"
  - "Insulin"
  - "Muscle"
  - "Liver"
  - "Hours: out through the kidneys"
  - "Urine"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B7·switch · Module 7 · Potassium as a coordinated system

- **File:** `normal-kidney-physiology-07-potassium-switch.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-switch`
- **Caption on the page:** In mouse and cell studies, low blood potassium changes the voltage of distal convoluted tubule cells, lowers their chloride, and switches on the WNK–SPAK pathway and the sodium chloride cotransporter, so sodium is kept and less reaches the potassium-secreting segments.
- **Abbreviations on the page:** K⁺ = Potassium; Cl⁻ = Chloride; WNK = With-no-lysine kinase; SPAK = STE20/SPS1-related proline/alanine-rich kinase; NCC = Sodium chloride cotransporter

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A single distal convoluted tubule cell, lumen on the left, blood on the right. Right edge: a downward gold arrow "Low blood K⁺" and a basolateral potassium channel. Inside, a vertical cascade of rounded nodes linked by arrows: "Cell voltage more negative" → "Cl⁻ inside falls" → "WNK" → "SPAK" → apical transporter glowing "NCC switched on". Below the cell two outcome tags: "More sodium kept" and "Less sodium reaches potassium-secreting cells". Small gray caption box bottom-left: "Mouse and cell studies".

LABELS (exact, and no other words):
  - "Low blood K⁺"
  - "Cell voltage more negative"
  - "Cl⁻ inside falls"
  - "WNK"
  - "SPAK"
  - "NCC switched on"
  - "More sodium kept"
  - "Less sodium reaches potassium-secreting cells"
  - "Mouse and cell studies"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B8·ammoniagenesis · Module 8 · Acid, base and the kidney's metabolism

- **File:** `normal-kidney-physiology-08-acid-base-and-metabolism-ammoniagenesis.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-answer`
- **Caption on the page:** Tubule cells break down glutamine into ammonium and bicarbonate. The ammonium is carried into the urine; the bicarbonate returns to the blood. Each ammonium excreted means one new bicarbonate gained.
- **Abbreviations on the page:** NH₄⁺ = Ammonium; HCO₃⁻ = Bicarbonate; NAE = Net acid excretion; TA = Titratable acid

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A proximal tubule cell in cross-section (lumen with brush border on the left, rose capillary on the right). A "Glutamine" molecule enters from the blood side, splits inside the cell into two streams: amber "NH₄⁺ to urine" crossing into the lumen and blue "New HCO₃⁻ to blood" crossing into the capillary. Below, a rounded equation box with the exact text given (no numbers).

LABELS (exact, and no other words):
  - "Glutamine"
  - "NH₄⁺ to urine"
  - "New HCO₃⁻ to blood"
  - "Proximal tubule cell"
  - "Lumen"
  - "Blood"
  - "NAE = NH₄⁺ + TA − HCO₃⁻"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B8·liver-kidney · Module 8 · Acid, base and the kidney's metabolism

- **File:** `normal-kidney-physiology-08-acid-base-and-metabolism-liver-kidney.png` · 1792 × 1024 · skill `williamriveromd-organ-crosstalk-sigil-graphic`
- **Placed in:** section `#md-liver`
- **Caption on the page:** Nitrogen from protein can leave as urea, made in the liver, or as ammonium, made in the kidney with a gain of bicarbonate. In acidosis the liver sends more glutamine to the kidney.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Minimal monoline organ-sigil diagram: a liver line icon at left and a kidney line icon at right, connected by a dotted gold arrow "Glutamine". From the liver a downward arrow to a small "Urea" droplet; from the kidney a downward arrow to "Ammonium" and an upward arrow "New bicarbonate". A small hormone node "Glucagon" above, with thin dotted lines to both organs. Generous white space.

LABELS (exact, and no other words):
  - "Liver"
  - "Kidney"
  - "Urea"
  - "Glutamine"
  - "Ammonium"
  - "New bicarbonate"
  - "Glucagon"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B9·bone-kidney · Module 9 · Minerals and hormones

- **File:** `normal-kidney-physiology-09-minerals-and-hormones-bone-kidney.png` · 1792 × 1024 · skill `williamriveromd-organ-crosstalk-sigil-graphic`
- **Placed in:** section `#md-axis`
- **Caption on the page:** Calcium and phosphate are kept in balance by a conversation between organs: parathyroid hormone from the parathyroid glands, FGF23 from bone acting with Klotho in the kidney, and active vitamin D (calcitriol) made by the kidney acting on the gut and bone.
- **Abbreviations on the page:** PTH = Parathyroid hormone; FGF23 = Fibroblast growth factor 23

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Minimal organ-sigil crosstalk diagram: a kidney line icon at the center; around it bone (top-left), parathyroid glands (top-right), gut (bottom). Dotted arrows: parathyroid → kidney "PTH"; bone → kidney "FGF23 + Klotho"; kidney → gut and kidney → bone "Calcitriol". Two small outcome tags by the kidney: "Phosphate out" and "Calcium kept". Thin monoline icons in indigo and teal.

LABELS (exact, and no other words):
  - "Kidney"
  - "Bone"
  - "Parathyroid glands"
  - "Gut"
  - "PTH"
  - "FGF23 + Klotho"
  - "Calcitriol"
  - "Phosphate out"
  - "Calcium kept"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B9·oxygen-epo · Module 9 · Minerals and hormones

- **File:** `normal-kidney-physiology-09-minerals-and-hormones-oxygen-epo.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#p-epo`
- **Caption on the page:** Special cells around the small blood vessels of the kidney sense oxygen. When oxygen delivery falls, a signal called HIF rises, the cells make erythropoietin, and the bone marrow makes more red blood cells.
- **Abbreviations on the page:** HIF = Hypoxia-inducible factor; EPO = Erythropoietin

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Left: kidney outline with a dashed magnifier box in the cortex-medulla junction. Center (inset): a peritubular capillary with fewer red cells ("Low oxygen"), a branching fibroblast-like "Perivascular cell" wrapped around it, its nucleus glowing "HIF rises", releasing small gold particles "EPO". A long gold arrow to the right leads to a bone cross-section "Bone marrow" releasing red cells ("More red blood cells").

LABELS (exact, and no other words):
  - "Kidney"
  - "Peritubular capillary"
  - "Perivascular cell"
  - "Low oxygen"
  - "HIF rises"
  - "EPO"
  - "Bone marrow"
  - "More red blood cells"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B10·glucose · Module 10 · Nutrient recovery and waste handling

- **File:** `normal-kidney-physiology-10-nutrients-and-wastes-glucose.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-answer`
- **Caption on the page:** Early in the proximal tubule, SGLT2 takes back most filtered glucose; SGLT1 takes back the rest further along; GLUT2 carries it out to the blood. The system has a maximum rate, so very high blood sugar spills into the urine.
- **Abbreviations on the page:** SGLT2 = Sodium–glucose cotransporter 2; SGLT1 = Sodium–glucose cotransporter 1; GLUT2 = Glucose transporter 2

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Main panel: a proximal tubule drawn left to right with two cell zones "Early proximal tubule" (transporter shapes "SGLT2", many glucose hexagons moving out) and "Late proximal tubule" (fewer, "SGLT1"); all cells carry basolateral "GLUT2" toward "Blood". Small inset at top-right: a simple graph, x-axis "Filtered glucose", rising line "Reabsorbed" that flattens at a dashed level "Transport maximum", with a second line "Spills into urine" rising after it. No numbers on axes.

LABELS (exact, and no other words):
  - "Early proximal tubule"
  - "Late proximal tubule"
  - "SGLT2"
  - "SGLT1"
  - "GLUT2"
  - "Glucose"
  - "Blood"
  - "Filtered glucose"
  - "Reabsorbed"
  - "Spills into urine"
  - "Transport maximum"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B10·secretion · Module 10 · Nutrient recovery and waste handling

- **File:** `normal-kidney-physiology-10-nutrients-and-wastes-secretion.png` · 1792 × 1024 · skill `williamriveromd-biomedical-mechanism-figure`
- **Placed in:** section `#md-secretion`
- **Caption on the page:** Some wastes and medicines travel stuck to albumin and are hardly filtered. Transporters on the blood side of the proximal tubule cell (OAT1, OAT3, OCT2) pull them in, and other transporters push them into the urine.
- **Abbreviations on the page:** OAT1/3 = Organic anion transporters 1 and 3; OCT2 = Organic cation transporter 2

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A proximal tubule cell between a rose capillary (right) and lumen (left). In the capillary, large albumin spheres carry small dark solute dots ("Albumin-bound solute"); a few free dots ("Free fraction") are picked up by basolateral transporters "OAT1/3" and "OCT2", cross the cell, and are pushed by an apical transporter ("Apical efflux") into the lumen ("Into the urine").

LABELS (exact, and no other words):
  - "Peritubular capillary"
  - "Albumin-bound solute"
  - "Free fraction"
  - "OAT1/3"
  - "OCT2"
  - "Apical efflux"
  - "Lumen"
  - "Into the urine"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B11·four-measures · Module 11 · What blood and urine tests can tell you

- **File:** `normal-kidney-physiology-11-tests-four-measures.png` · 1792 × 1024 · skill `williamriveromd-simple-figure`
- **Placed in:** section `#md-answer`
- **Caption on the page:** Four numbers that are often confused: measured GFR uses an injected marker, eGFR is estimated from blood markers, creatinine clearance includes secreted creatinine, and indexed GFR is scaled to a standard body size.
- **Abbreviations on the page:** GFR = Glomerular filtration rate; eGFR = Estimated glomerular filtration rate

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Four equal rounded cards in a row, each with a simple icon and two lines of text: syringe + clock ("Measured GFR" / "Injected marker"); blood tube + small formula glyph ("eGFR" / "Equation from blood markers"); urine jug + tube ("Creatinine clearance" / "Includes secreted creatinine"); two body silhouettes of different sizes ("Indexed GFR" / "Scaled to 1.73 m²" on one, "Absolute GFR" / "Your own body size" on the other, sharing the fourth card).

LABELS (exact, and no other words):
  - "Measured GFR"
  - "Injected marker"
  - "eGFR"
  - "Equation from blood markers"
  - "Creatinine clearance"
  - "Includes secreted creatinine"
  - "Indexed GFR"
  - "Scaled to 1.73 m²"
  - "Absolute GFR"
  - "Your own body size"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B11·same-creatinine · Module 11 · What blood and urine tests can tell you

- **File:** `normal-kidney-physiology-11-tests-same-creatinine.png` · 1792 × 1024 · skill `williamriveromd-infographic-skill`
- **Placed in:** section `#p-start`
- **Caption on the page:** Creatinine comes from muscle. The same creatinine result can mean different kidney function in a slight 78-year-old woman and a muscular 26-year-old man, which is why age, sex and sometimes cystatin C are added.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: Two side-by-side editorial portraits in soft rounded frames on a light background: left, a slight Filipina woman of about 78 in a floral blouse ("Less muscle"); right, a muscular Filipino man of about 26 in a gym shirt ("More muscle"). Between them a single blood-tube icon with an equals sign and the tag "Same creatinine". Under the left portrait the tag "Lower filtration"; under the right "Higher filtration". A small teal note at the bottom "Cystatin C can help".

LABELS (exact, and no other words):
  - "Same creatinine"
  - "Less muscle"
  - "More muscle"
  - "Lower filtration"
  - "Higher filtration"
  - "Cystatin C can help"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

### B12·six-cases · Module 12 · Integrate, predict and teach back

- **File:** `normal-kidney-physiology-12-integrate-six-cases.png` · 1792 × 1024 · skill `williamriveromd-infographic-skill`
- **Placed in:** section `#md-answer`
- **Caption on the page:** The six integrative cases of Module 12: a glass of water, a salty lunch, a potassium-rich meal, an overnight fast, the same creatinine in two people, and acidic urine after a protein-rich meal.

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. No title banner, no paragraph text, no invented numbers, no logos.

CONTENT: A 3 × 2 grid of rounded tiles, each with one clean line icon and a one-word label: glass of water ("Water"), dried fish plate ("Salt"), saba bananas ("Potassium"), moon over an empty plate ("Fasting"), two figures of different build ("Creatinine"), urine cup with a pH strip ("Acid"). Across the top, two pill-shaped steps linked by an arrow: "Predict" → "Check". Indigo and gold accents.

LABELS (exact, and no other words):
  - "Water"
  - "Salt"
  - "Potassium"
  - "Fasting"
  - "Creatinine"
  - "Acid"
  - "Predict"
  - "Check"

NEGATIVE: no words other than the listed labels, no misspellings, no numbers or units that are not in the labels, no serif fonts, no dark background, no 3D clutter, no decorative icons beyond those described, no anatomy that contradicts the description.
```
QA: Every listed label present, spelled exactly, in Inter · No other words or numbers · Arrows point the way the caption says · Readable on a phone (labels not tiny) · "© renalcarematters.com" small at bottom-right · White or off-white background

## Part C — Share-card art (1200 × 630, wordless)

`build_images.py` lays a soft panel over the left side and typesets the course eyebrow, the module title, the module question and `renalcarematters.com` in Inter, then saves `images/og/<page>-og.jpg` (≤ 300 KB, so Messenger, Viber and WhatsApp show the card). Until the art arrives, a typeset placeholder card is already live.

### C · Course home

- **File:** `normal-kidney-physiology-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: A clear-glass human kidney floats at right, softly lit; thirteen small points of gold light orbit it on a thin elliptical path, one brighter than the rest (the starting point). Faint gold threads trace a nephron inside the glass. Calm, wondrous, editorial.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Kidney Balance Explorer

- **File:** `calc-kidney-balance-explorer-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: At right, a precise brass-and-glass instrument: three slim slider tracks and a round gauge, beside a translucent glass nephron whose tubule glows gold where fluid flows. Scientific-instrument elegance, light porcelain background, no numbers on the gauge.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 1 · The kidney keeps your inside world steady

- **File:** `normal-kidney-physiology-01-balance-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: A tall antique brass apothecary balance stands on a pale linen surface in soft morning window light. On the left pan: a clear glass of water, a small heap of sea-salt crystals and one ripe saba banana. On the right pan: an anatomically accurate human kidney sculpted from clear glass, its interior showing a delicate tree of renal arteries and a few nephron loops traced in thin gold light. The beam is perfectly level: intake and output in balance. Shallow depth of field, warm-neutral palette with indigo shadows. No people.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 2 · Follow the blood and the filtrate

- **File:** `normal-kidney-physiology-02-blood-and-filtrate-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Macro 3D cutaway of a single renal corpuscle floating against porcelain white: a translucent glass-like Bowman capsule cradles a ball-of-yarn glomerular capillary tuft. Blood enters through a rose-tinted afferent arteriole and leaves through a narrower efferent arteriole; a clear, faintly blue stream of filtrate gathers in the capsule and flows away into the beginning of the proximal tubule, lit from within by gold light threads. In the soft background, out of focus, a second capillary bed wraps the tubule (the second circulation). Elegant, scientifically faithful, museum-specimen calm.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 3 · Four processes that make urine

- **File:** `normal-kidney-physiology-03-four-processes-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: A single luminous renal tubule winds through the circle like a river seen from above, from a small glowing glomerulus at lower right to a final clear droplet of urine at lower left. Along its course, fine gold threads arc OUT of the tubule into a surrounding rose-tinted capillary (reabsorption) and a few teal threads arc INTO it from the capillary (secretion). Three gentle milestones of light mark the journey. Soft depth of field, light porcelain background, no people.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 4 · Filtration, blood flow and feedback

- **File:** `normal-kidney-physiology-04-filtration-and-feedback-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Close-up 3D rendering of the juxtaglomerular apparatus: a small plaque of tall, closely packed macula densa cells in the wall of the distal tubule sits at the center, glowing softly like a cluster of neurons, with fine branching processes reaching toward the neighboring afferent arteriole and its renin-granule cells. Around this center, four quiet supporting elements: the glomerular tuft, the afferent arteriole with smooth muscle rings, the efferent arteriole, and a faint stream of tubular fluid. Gold signal threads radiate from the center. Light background, deep indigo and gold accents.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 5 · Sodium and the fluid outside your cells

- **File:** `normal-kidney-physiology-05-sodium-and-volume-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Editorial photograph: a Filipino jeepney driver, about 58, broad build, short salt-and-pepper hair, clean-shaven, mustard-yellow work polo, small towel over one shoulder, stands beside his parked jeepney at midday and drinks from a stainless steel tumbler, eyes half-closed in relief. Three-quarter profile from slightly below, bright natural daylight, shallow depth of field. In the soft-focus background a roadside carinderia counter with a plate of dried fish. A faint, tasteful scatter of glowing salt crystals floats in the sunlit air near the tumbler. Warm, dignified, unposed.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 6 · Water and urine concentration

- **File:** `normal-kidney-physiology-06-water-and-concentration-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Golden-hour aerial panorama of a Philippine mangrove estuary where a fresh river winds into the salty sea through braided channels; the water shifts from clear blue-green upstream to deeper turquoise toward the sea, suggesting a gradient. Drawn delicately across the channels in thin gold light is one hairpin loop (a loop of Henle) with a parallel second hairpin of rose light beside it (the vasa recta). Vast calm sky in the upper left as the title-safe zone. No people.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 7 · Potassium as a coordinated system

- **File:** `normal-kidney-physiology-07-potassium-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Overhead still life on a woven bamboo bilao: a hand of ripe saba bananas, a bundle of malunggay, a few slices of camote and a halved papaya, crisp and real in bright daylight on a pale wood table. From the food, a gentle stream of tiny gold particles drifts toward the edge of the circle where a softly translucent human hand and forearm reveal muscle fibers glowing as they take the particles in (potassium moving into cells). Clean, appetizing, scientific.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 8 · Acid, base and the kidney's metabolism

- **File:** `normal-kidney-physiology-08-acid-base-and-metabolism-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: 3D cross-section of a few proximal tubule cells rendered in frosted glass, brush border facing a central lumen. Inside one cell, a small glowing amber molecule-like form splits into two streams of light: a cool blue stream crosses the back of the cell into a rose-tinted capillary (new bicarbonate returning to the blood) and a warm amber stream crosses the brush border into the lumen (ammonium leaving in the urine). Calm, precise, quietly astonishing, light background, no people.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 9 · Minerals and hormones

- **File:** `normal-kidney-physiology-09-minerals-and-hormones-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: A small clear-glass kidney floats at the center. Around it, evenly spaced, four supporting forms rendered as delicate translucent specimens: a cross-section of a long bone with trabeculae, the four tiny parathyroid glands on the back of a faint thyroid, a ribbon of intestinal villi, and a cluster of bone-marrow cells releasing red blood cells. Fine gold threads connect each form to the kidney in both directions, like a quiet conversation. Porcelain background, indigo shadows.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 10 · Nutrient recovery and waste handling

- **File:** `normal-kidney-physiology-10-nutrients-and-wastes-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: An immersive view from inside the lumen of a proximal tubule, like standing in a sunlit glass forest: the brush border microvilli rise as slender translucent columns; small bright crystalline glucose forms float in the clear fluid and are drawn by gentle gold threads down between the microvilli and out through the cells toward a rose-tinted capillary beyond. A few dark grains (wastes) drift on, untouched, toward the far end of the tunnel. Serene, wondrous, scientifically plausible.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 11 · What blood and urine tests can tell you

- **File:** `normal-kidney-physiology-11-tests-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Editorial photograph in a bright, uncluttered Philippine outpatient clinic: a young male nephrologist, early 30s, slim, undercut black hair, rimless glasses, white coat over a navy shirt, sits at a small round table and points with a pen to a printed lab sheet (text not legible). Across from him a slight Filipina woman of about 78, silver hair in a low bun, pale-green floral blouse, listens with a thoughtful half-smile; her teenage grandson, 16, curly hair, gray hoodie, leans in beside her. A blood tube and a urine cup sit on a tray at the table edge. Camera at eye level, soft window light.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

### C · Module 12 · Integrate, predict and teach back

- **File:** `normal-kidney-physiology-12-integrate-og-art.png` · 1200 × 630

```text
Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. Never dark or moody backgrounds, never neon, never cartoon, never clip-art.

FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark (the title and attribution are added afterwards). Light background only.

SUBJECT: Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: Late-afternoon editorial photograph on the bamboo porch of a rural Filipino house: a young woman medical student, about 23, long hair in a single braid, maroon scrubs, sketches a simple kidney and nephron on a sheet of paper (drawing visible, no words) and explains it with her hands; her father, mid-50s, lean farmer with sun-browned arms, buri hat set aside, white sando, listens closely and points at the sketch with a question. Rice fields glow softly behind them. Warm, proud, real.

NEGATIVE: no text, letters, numbers, logos or watermark; no dark background; nothing in the left 46% of the frame except calm negative space.
```

## Part D — Module tiles

The course cards prefer dedicated `images/<page>-concept-tile.webp` artwork (640 × 360), including Module 0. These topic-specific illustrations are independent of the vignette heroes. See `MODULE-TILE-PROMPTS.json` for the exact built-in imagegen prompts. Optimize generated `module-00.png` through `module-12.png` with `python3 tools/physiology/build_module_tiles.py --src <folder>`. Older hero-crop tiles remain a fallback.
