# GPT image prompts — Addendum: Module 18, Reliever and Per Diem Nurses

**Site:** renalcarematters.com (Renal Care Academy) · **Prepared:** December 6, 2026 · **Images:** 5 (nothing generated yet)

Prompts follow Constitution v1.0 and the site house style (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md). All seven layers (A to G) and the QA checklist are written into every entry. Layers A and D state that no anatomy or imaging is depicted. The footer is specified in C, E, and G. The image plan blueprint (IMAGE-PLAN-BLUEPRINT-M18.md) comes first; these prompts follow it.

## How to produce

1. One image per chat; paste one prompt into a fresh ChatGPT image chat at the canvas size on the entry. Hand the job to Codex per the standing instruction.
2. Check every label against the verbatim list; ask for a one-word fix instead of regenerating.
3. Save the PNG (JPEG for the share card) under the exact filename and **always produce a WebP companion** with the same name and pixels.
4. **Care Loop v2 logo:** the approved mark is never AI-generated. After generation, composite the canonical SVG from `brand/care-loop-v2/` (rules in `brand/README.md`; the `care-loop-v2` folder is on the `feat/app-hub` family of branches and not yet on `main`) into the empty logo zone: top-left on the share card, bottom-left on figures. Never use the retired kidney-and-leaf mark. The hero and tile carry no logo.
5. After the files are in `images/`, run `python3 tools/nursing/build_figures.py <source folder>` (it reads `image-prompts-addendum5-manifest.json`), then the usual nursing rebuild and publish.

## Standing rules (written into every prompt)

- Light background; Inter; navy #0f1e2e, teal #1a6b72. Illustrated GPT-rendered look, never flat SVG.
- Footer `© renalcarematters.com`, bottom right, small, semi-transparent navy, on every figure and the share card (not the hero or tile).
- American English. No invented numbers, doses, alarm limits, or targets.

## Production checklist

| # | ID | Image | File | Canvas | Placement |
|---|---|---|---|---|---|
| 1 | 18-H0 | The shift-start check at the machine | `images/nephrology-nursing-18-reliever-per-diem-nurses-vignette-hero.png` (+ `images/nephrology-nursing-18-reliever-per-diem-nurses-vignette-hero.webp`) | 2048 × 2048, 1:1 | Module 18 hero circular vignette (`figure.hero-figure > .hero-vignette`) |
| 2 | 18-A | Four layers of orientation, and who owns each | `images/nephrology-nursing-18-reliever-per-diem-nurses-four-layers.png` (+ `images/nephrology-nursing-18-reliever-per-diem-nurses-four-layers.webp`) | 1792 × 1024, 16:9 | Module 18, section `layers` (The four layers of reliever orientation) |
| 3 | 18-B | The ten confirmations before your first connection | `images/nephrology-nursing-18-reliever-per-diem-nurses-ten-confirmations.png` (+ `images/nephrology-nursing-18-reliever-per-diem-nurses-ten-confirmations.webp`) | 1536 × 1152, 4:3 | Module 18, section `confirm` (Before your first connection: the ten confirmations) |
| 4 | 18-OG | Share card (Open Graph) | `images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.jpg` (+ `images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.webp`) | 1200 × 630 JPEG, plus images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.webp companion; art generated at 1536 × 1024 | Module 18 share card (`og:image`), 1200 × 630, picked up by the generator before the hero |
| 5 | 18-T | Module tile image | `images/nephrology-nursing-18-reliever-per-diem-nurses-card.png` (+ `images/nephrology-nursing-18-reliever-per-diem-nurses-card.webp`) | 1280 × 720, 16:9 master; 640 × 360 WebP card | Module 18 tile on the Nephrology Nursing hub (`tile_img.py` reads images/<slug>-card.webp, 640 × 360) |

Until the images exist the module builds without broken links: the generator shows a hero only when `images/<slug>-vignette-hero.png` exists, skips figures whose WebP is missing, and uses the share-card fallback chain.

---

### 18-H0 — The shift-start check at the machine
- **File:** images/nephrology-nursing-18-reliever-per-diem-nurses-vignette-hero.png (WebP companion: images/nephrology-nursing-18-reliever-per-diem-nurses-vignette-hero.webp)
- **Placement:** Module 18 hero circular vignette (`figure.hero-figure > .hero-vignette`)
- **Canvas:** 2048 × 2048, 1:1
- **Alt text:** A reliever nurse and the charge nurse stand beside a hemodialysis machine at the start of a shift, reviewing the alarm quick-reference card together.
- **Caption:** none (hero vignette; the page title sits beside it).

```text
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK (supreme override)
No kidney, vascular, ureteral, or pelvic anatomy is depicted in this image. Any person shown is clothed and covered: no anatomy visible through skin or clothing, no kidney inset, no kidney larger than a torso, no patient body diagram. Equipment is generic and unbranded; if a blood circuit is visible it is capped or empty and not connected to a patient (arterial line red, venous line blue, never reversed).

CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION BLOCK
Reading order and orientation are fixed as stated in the layout below; nothing is mirrored; text reads left to right; the logo zone and the footer sit in the corners named and never overlap content.

CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Not applicable: no ultrasound, CT, MRI, fluoroscopy, or nuclear image appears. If any screen or image appears it is unreadable and non-diagnostic (never a colored CT, never a hot-scale scan).

CONSTITUTION v1.0 — LAYERS C (render specifications, including footer) and E (negative constraints):
Square 1:1 photorealistic documentary-style editorial photograph on a 2048 × 2048 canvas, composed to be displayed inside a CIRCULAR vignette that fills 85–90% of the canvas diameter, with a visible plain WHITE margin all around. Nothing important touches the circle's edge. Camera: eye-level three-quarter view across the machine, shallow depth of field.

SCENE
Early morning in a bright, calm Philippine stand-alone hemodialysis unit, before the first patients are connected. A Filipino reliever nurse (new to this unit) and the unit's charge nurse stand side by side at a generic, unbranded hemodialysis machine with its screen turned slightly away from the camera. The charge nurse holds a laminated alarm quick-reference card (soft colored blocks, nothing readable) and points to it; the reliever leans in, listening, one hand on her clipboard, her expression attentive and relaxed. In soft focus behind them: empty treatment chairs with folded blankets, a wall-mounted crash cart, a water-log clipboard on a hook.

CAST (unique to this image)
- Reliever: woman, early 30s, slim, oval face, warm medium-brown skin, hair in a low bun, teal scrub top with a plain white undershirt, plain visitor-style lanyard with a blank card, surgical mask lowered under the chin.
- Charge nurse: man, late 40s, stocky, short graying hair, glasses, navy scrub top, blank name badge, calm and welcoming.

VISUAL HIERARCHY
The two nurses and the card occupy 60–70% of the circle, right of center; machine and background 20–30%. Reserve the LEFT 20–25% of the circle as a calm TITLE-SAFE ZONE of soft-focus pale wall and window light with no faces, hands, or objects.

STYLE
Bright, airy, natural light; gentle grade harmonizing with teal #1a6b72, navy #0f1e2e, renal green #1f7a4d, warm neutrals; one consistent grade with the other module heroes. Correct hands, five fingers; plausible generic equipment.

ABSOLUTELY NO TEXT: no title, caption, label, logo, watermark, brand name, readable screen, readable card, readable badge, or any letters or numbers anywhere (including no renalcarematters.com mark; hero has no footer).

NEGATIVE CONSTRAINTS
✗ No text, letters, numbers, logos, or watermark
✗ No cartoon or flat-vector look; no distorted hands
✗ No readable screen or alarm message; no patient connected; no blood visible
✗ No cast member resembling any other module hero

UNIVERSAL PROHIBITIONS: ✗ no mirrored anatomy ✗ no cartoon style ✗ no garbled text ✗ no prompt text or metadata visible ✗ no altered attribution (not "Renal Care Matters", not www, not any other domain) ✗ no footer overlapping content ✗ no kidneys larger than a torso ✗ no anatomy visible through skin ✗ no colored CT ✗ no hot-scale scan on a non-dark background ✗ no ureter-like arteries or artery-like ureters

CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Primary references: renalcarematters.com Academy module figures (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md for the house look), CJASN and Nature Reviews Nephrology figure clarity. Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #C9A84C accents; Care Loop v2 palette for the share card (navy #071B42, teal #008C82, ivory #FAF7F0). Typography: Inter for labels. Attribution footer, exact string: "© renalcarematters.com", bottom right, small, semi-transparent navy, clear of content (hero and tile: none).

CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Layer A respected: no anatomy depicted or visible through skin or clothing — confirmed
□ Layer B respected: reading order, corners, and logo zone as specified, nothing mirrored — confirmed
□ Layer D respected: no diagnostic image or colored CT present — confirmed
□ Image looks illustrated and photographic as briefed, not flat vector — confirmed
□ Circular-vignette composition with white margin; nothing touches the circle edge — confirmed
□ Left 20–25% title-safe zone empty — confirmed
□ No text, number, logo, or watermark anywhere — confirmed
□ Two clearly different people; hands correct — confirmed
□ Machine generic and unbranded; screen not readable — confirmed
□ Calm, welcoming mood; no patient connected — confirmed
```

---

### 18-A — Four layers of orientation, and who owns each
- **File:** images/nephrology-nursing-18-reliever-per-diem-nurses-four-layers.png (WebP companion: images/nephrology-nursing-18-reliever-per-diem-nurses-four-layers.webp)
- **Placement:** Module 18, section `layers` (The four layers of reliever orientation)
- **Canvas:** 1792 × 1024, 16:9
- **Alt text:** Four stacked layers of reliever orientation: credentialing, two paired shifts, a briefing every shift, and keeping current, each with its owner and proof on file.
- **Caption:** Orientation is four layers, each with an owner and a proof on file. If one is missing, ask for it before you take an assignment.

```text
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK (supreme override)
No kidney, vascular, ureteral, or pelvic anatomy is depicted in this image. Any person shown is clothed and covered: no anatomy visible through skin or clothing, no kidney inset, no kidney larger than a torso, no patient body diagram. Equipment is generic and unbranded; if a blood circuit is visible it is capped or empty and not connected to a patient (arterial line red, venous line blue, never reversed).

CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION BLOCK
Reading order and orientation are fixed as stated in the layout below; nothing is mirrored; text reads left to right; the logo zone and the footer sit in the corners named and never overlap content.

CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Not applicable: no ultrasound, CT, MRI, fluoroscopy, or nuclear image appears. If any screen or image appears it is unreadable and non-diagnostic (never a colored CT, never a hot-scale scan).

CONSTITUTION v1.0 — LAYERS C (render specifications, including footer) and E (negative constraints):
Horizontal 16:9 illustrated infographic, 1792 × 1024, light background (#ffffff to #f4f8f9), a polished GPT-rendered illustrated look with soft shadows and subtle depth (not flat vector). Inter type, navy #0f1e2e text, teal #1a6b72 accent.

LAYOUT
Title at top left: "Four layers of reliever orientation". Beneath it, four horizontal bands stacked like steps of a staircase rising left to right, each band a rounded card with a round numbered badge (1 to 4), a bold layer name, and two small columns "Owner" and "Proof on file". A small illustrated icon per layer at the card's left (a license card; two nurses side by side at a machine; a clipboard at a briefing; a calendar with a looped arrow).
Verbatim text:
1  "Credentialing (once, before the first shift)" · Owner: "Head nurse and compliance staff" · Proof: "License, training, life support, hepatitis B record, file opened"
2  "Supervised orientation (before you work alone)" · Owner: "A named preceptor" · Proof: "Two paired shifts; signed checklist"
3  "Shift-start briefing (every shift)" · Owner: "The charge nurse" · Proof: "Assignment matched to your sign-offs"
4  "Keeping current (ongoing)" · Owner: "Head nurse and you" · Proof: "A shift every 3 months; yearly recheck"
A slim teal callout strip at the bottom: "Credentials get you on the list. Sign-offs decide what you may do on the day."
A small side note, right edge, in an amber #C9A84C rounded tag: "New machine model: re-orientation. 3 months with no shift: one paired shift on return."
Footer bottom right: "© renalcarematters.com". Reserve an empty 14% × 8% logo zone bottom left.

NEGATIVE CONSTRAINTS
✗ No mirrored or garbled text; every label spelled exactly as listed
✗ No cartoon, clip-art, or flat-vector style; a GPT-rendered illustrated look only
✗ No prompt text or metadata visible in the image
✗ No dark background (light background, navy #0f1e2e text, teal #1a6b72 accent)
✗ No invented numbers, doses, alarm limits, or targets
✗ No retired kidney-and-leaf mark and no invented logo; leave the logo zone empty (the approved Care Loop mark is composited afterward)
✗ No footer other than the exact string © renalcarematters.com, bottom right, small, semi-transparent navy, clear of all content
✗ No named hospital, brand-name machine, or readable manufacturer text
✗ No patient anatomy visible through skin; no blood visible in any line
✗ No other numbers than 1, 2, 3, 4, 3 months, and "two paired shifts" as written

UNIVERSAL PROHIBITIONS: ✗ no mirrored anatomy ✗ no cartoon style ✗ no garbled text ✗ no prompt text or metadata visible ✗ no altered attribution (not "Renal Care Matters", not www, not any other domain) ✗ no footer overlapping content ✗ no kidneys larger than a torso ✗ no anatomy visible through skin ✗ no colored CT ✗ no hot-scale scan on a non-dark background ✗ no ureter-like arteries or artery-like ureters

CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Primary references: renalcarematters.com Academy module figures (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md for the house look), CJASN and Nature Reviews Nephrology figure clarity. Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #C9A84C accents; Care Loop v2 palette for the share card (navy #071B42, teal #008C82, ivory #FAF7F0). Typography: Inter for labels. Attribution footer, exact string: "© renalcarematters.com", bottom right, small, semi-transparent navy, clear of content (hero and tile: none).

CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Layer A respected: no anatomy depicted or visible through skin or clothing — confirmed
□ Layer B respected: reading order, corners, and logo zone as specified, nothing mirrored — confirmed
□ Layer D respected: no diagnostic image or colored CT present — confirmed
□ Image looks illustrated and photographic as briefed, not flat vector — confirmed
□ Four layers in the correct order 1 to 4, each with owner and proof — confirmed
□ Text matches the verbatim list exactly, including "3 months" and "two paired shifts" — confirmed
□ Credential layer does not name any specific certification — confirmed
□ Staircase rises left to right; icons match layers — confirmed
□ Attribution footer present bottom right and reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Footer legible, navy, not overlapping labels — confirmed
□ Logo zone left empty for the Care Loop v2 composite — confirmed
□ No garbled labels; every label matches the verbatim list — confirmed
□ No prompt text visible; no invented numbers — confirmed
□ Light background, palette navy #0f1e2e / teal #1a6b72, Inter type — confirmed
```

---

### 18-B — The ten confirmations before your first connection
- **File:** images/nephrology-nursing-18-reliever-per-diem-nurses-ten-confirmations.png (WebP companion: images/nephrology-nursing-18-reliever-per-diem-nurses-ten-confirmations.webp)
- **Placement:** Module 18, section `confirm` (Before your first connection: the ten confirmations)
- **Canvas:** 1536 × 1152, 4:3
- **Alt text:** A numbered grid of the ten things a reliever confirms before her first connection, from the machine's alarm screens to an assignment matched to her sign-offs.
- **Caption:** If you cannot answer one of the ten, ask before you connect, not during the alarm.

```text
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK (supreme override)
No kidney, vascular, ureteral, or pelvic anatomy is depicted in this image. Any person shown is clothed and covered: no anatomy visible through skin or clothing, no kidney inset, no kidney larger than a torso, no patient body diagram. Equipment is generic and unbranded; if a blood circuit is visible it is capped or empty and not connected to a patient (arterial line red, venous line blue, never reversed).

CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION BLOCK
Reading order and orientation are fixed as stated in the layout below; nothing is mirrored; text reads left to right; the logo zone and the footer sit in the corners named and never overlap content.

CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Not applicable: no ultrasound, CT, MRI, fluoroscopy, or nuclear image appears. If any screen or image appears it is unreadable and non-diagnostic (never a colored CT, never a hot-scale scan).

CONSTITUTION v1.0 — LAYERS C (render specifications, including footer) and E (negative constraints):
4:3 illustrated reference graphic, 1536 × 1152, light background, polished GPT-rendered illustrated look (soft shadows, small illustrated icons, not flat vector). Inter type, navy #0f1e2e text, teal #1a6b72 accent.

LAYOUT
Title: "Before your first connection: ten confirmations". A 2-column by 5-row grid of ten rounded cards, each with a teal numbered circle, a small icon, and the verbatim text below (no other words):
1 "Machine model, alarm screens, alarm limits (per order)"
2 "Water and disinfection log signed today"
3 "Crash cart and my code role"
4 "Isolation stations and dedicated HBV and HCV machines (DOH rules)"
5 "Dialyzer reuse labels, or single use"
6 "Anticoagulation standing orders"
7 "Medication policy: heparin, ESA, iron"
8 "Charting system and treatment sheet"
9 "Escalation numbers: charge nurse, physician on duty, Attending Nephrologist"
10 "My assignment matches my sign-offs"
Bottom banner (navy, white text): "If you cannot answer one, ask before you connect, not during the alarm."
Footer bottom right: "© renalcarematters.com". Empty 14% × 8% logo zone bottom left.

NEGATIVE CONSTRAINTS
✗ No mirrored or garbled text; every label spelled exactly as listed
✗ No cartoon, clip-art, or flat-vector style; a GPT-rendered illustrated look only
✗ No prompt text or metadata visible in the image
✗ No dark background (light background, navy #0f1e2e text, teal #1a6b72 accent)
✗ No invented numbers, doses, alarm limits, or targets
✗ No retired kidney-and-leaf mark and no invented logo; leave the logo zone empty (the approved Care Loop mark is composited afterward)
✗ No footer other than the exact string © renalcarematters.com, bottom right, small, semi-transparent navy, clear of all content
✗ No named hospital, brand-name machine, or readable manufacturer text
✗ No patient anatomy visible through skin; no blood visible in any line
✗ No alarm limit values, no machine model name, no numbers other than the card numbers 1 to 10

UNIVERSAL PROHIBITIONS: ✗ no mirrored anatomy ✗ no cartoon style ✗ no garbled text ✗ no prompt text or metadata visible ✗ no altered attribution (not "Renal Care Matters", not www, not any other domain) ✗ no footer overlapping content ✗ no kidneys larger than a torso ✗ no anatomy visible through skin ✗ no colored CT ✗ no hot-scale scan on a non-dark background ✗ no ureter-like arteries or artery-like ureters

CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Primary references: renalcarematters.com Academy module figures (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md for the house look), CJASN and Nature Reviews Nephrology figure clarity. Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #C9A84C accents; Care Loop v2 palette for the share card (navy #071B42, teal #008C82, ivory #FAF7F0). Typography: Inter for labels. Attribution footer, exact string: "© renalcarematters.com", bottom right, small, semi-transparent navy, clear of content (hero and tile: none).

CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Layer A respected: no anatomy depicted or visible through skin or clothing — confirmed
□ Layer B respected: reading order, corners, and logo zone as specified, nothing mirrored — confirmed
□ Layer D respected: no diagnostic image or colored CT present — confirmed
□ Image looks illustrated and photographic as briefed, not flat vector — confirmed
□ Exactly ten cards numbered 1 to 10 in order — confirmed
□ Every card text matches the verbatim list — confirmed
□ Icons fit each item (machine, water drop, cart, isolation sign, dialyzer, syringe, pill, chart, phone, assignment board) — confirmed
□ No alarm values or brand names anywhere — confirmed
□ Attribution footer present bottom right and reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Footer legible, navy, not overlapping labels — confirmed
□ Logo zone left empty for the Care Loop v2 composite — confirmed
□ No garbled labels; every label matches the verbatim list — confirmed
□ No prompt text visible; no invented numbers — confirmed
□ Light background, palette navy #0f1e2e / teal #1a6b72, Inter type — confirmed
```

---

### 18-OG — Share card (Open Graph)
- **File:** images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.jpg (WebP companion: images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.webp)
- **Placement:** Module 18 share card (`og:image`), 1200 × 630, picked up by the generator before the hero
- **Canvas:** 1200 × 630 JPEG, plus images/og/nephrology-nursing-18-reliever-per-diem-nurses-og.webp companion; art generated at 1536 × 1024
- **Alt text:** Share card for Module 18: Reliever and Per Diem Nurses, Working Safely in an Unfamiliar Unit, with the Care Loop mark.
- **Caption:** none

```text
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK (supreme override)
No kidney, vascular, ureteral, or pelvic anatomy is depicted in this image. Any person shown is clothed and covered: no anatomy visible through skin or clothing, no kidney inset, no kidney larger than a torso, no patient body diagram. Equipment is generic and unbranded; if a blood circuit is visible it is capped or empty and not connected to a patient (arterial line red, venous line blue, never reversed).

CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION BLOCK
Reading order and orientation are fixed as stated in the layout below; nothing is mirrored; text reads left to right; the logo zone and the footer sit in the corners named and never overlap content.

CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Not applicable: no ultrasound, CT, MRI, fluoroscopy, or nuclear image appears. If any screen or image appears it is unreadable and non-diagnostic (never a colored CT, never a hot-scale scan).

CONSTITUTION v1.0 — LAYERS C (render specifications, including footer) and E (negative constraints):
Landscape illustrated share-card art, 1536 × 1024 (cropped later to 1200 × 630, safe area the central 1200 × 600), light ivory #FAF7F0 background with soft teal #008C82 and navy #071B42 shapes, polished GPT-rendered illustrated look (not flat vector).

LAYOUT
Left 55%: text block, verbatim, in Inter bold navy:
 small teal eyebrow: "RENAL CARE ACADEMY · NEPHROLOGY NURSING · MODULE 18"
 title (large, 3 lines max): "Reliever and Per Diem Nurses"
 subtitle (medium): "Working Safely in an Unfamiliar Unit"
 small line: "Ten confirmations. Two paired shifts. One handover before you leave."
Right 45%: an illustrated vignette of a nurse at a hemodialysis machine, a door and a clipboard checklist beside her, soft light, no readable screens.
Footer bottom right: "© renalcarematters.com" (small, semi-transparent navy).
Top-left corner: leave an EMPTY clear rectangle (18% × 10%) for the approved Care Loop v2 mark, which is composited afterward from brand/care-loop-v2/ (reverse or color variant to suit the background). Do NOT draw any logo.

NEGATIVE CONSTRAINTS
✗ No mirrored or garbled text; every label spelled exactly as listed
✗ No cartoon, clip-art, or flat-vector style; a GPT-rendered illustrated look only
✗ No prompt text or metadata visible in the image
✗ No dark background (light background, navy #0f1e2e text, teal #1a6b72 accent)
✗ No invented numbers, doses, alarm limits, or targets
✗ No retired kidney-and-leaf mark and no invented logo; leave the logo zone empty (the approved Care Loop mark is composited afterward)
✗ No footer other than the exact string © renalcarematters.com, bottom right, small, semi-transparent navy, clear of all content
✗ No named hospital, brand-name machine, or readable manufacturer text
✗ No patient anatomy visible through skin; no blood visible in any line
✗ No text other than the verbatim lines; nothing outside the central safe area that matters

UNIVERSAL PROHIBITIONS: ✗ no mirrored anatomy ✗ no cartoon style ✗ no garbled text ✗ no prompt text or metadata visible ✗ no altered attribution (not "Renal Care Matters", not www, not any other domain) ✗ no footer overlapping content ✗ no kidneys larger than a torso ✗ no anatomy visible through skin ✗ no colored CT ✗ no hot-scale scan on a non-dark background ✗ no ureter-like arteries or artery-like ureters

CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Primary references: renalcarematters.com Academy module figures (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md for the house look), CJASN and Nature Reviews Nephrology figure clarity. Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #C9A84C accents; Care Loop v2 palette for the share card (navy #071B42, teal #008C82, ivory #FAF7F0). Typography: Inter for labels. Attribution footer, exact string: "© renalcarematters.com", bottom right, small, semi-transparent navy, clear of content (hero and tile: none).

CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Layer A respected: no anatomy depicted or visible through skin or clothing — confirmed
□ Layer B respected: reading order, corners, and logo zone as specified, nothing mirrored — confirmed
□ Layer D respected: no diagnostic image or colored CT present — confirmed
□ Image looks illustrated and photographic as briefed, not flat vector — confirmed
□ Text reads exactly as listed, no misspellings — confirmed
□ Title and subtitle inside the central safe area — confirmed
□ Top-left logo zone empty — confirmed
□ Attribution footer present bottom right and reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Footer legible, navy, not overlapping labels — confirmed
□ Logo zone left empty for the Care Loop v2 composite — confirmed
□ No garbled labels; every label matches the verbatim list — confirmed
□ No prompt text visible; no invented numbers — confirmed
□ Light background, palette navy #0f1e2e / teal #1a6b72, Inter type — confirmed
□ After compositing: the Care Loop v2 mark from brand/care-loop-v2/ is the canonical artwork, never the retired kidney+leaf mark; WebP companion saved — confirmed
```

---

### 18-T — Module tile image
- **File:** images/nephrology-nursing-18-reliever-per-diem-nurses-card.png (WebP companion: images/nephrology-nursing-18-reliever-per-diem-nurses-card.webp)
- **Placement:** Module 18 tile on the Nephrology Nursing hub (`tile_img.py` reads images/<slug>-card.webp, 640 × 360)
- **Canvas:** 1280 × 720, 16:9 master; 640 × 360 WebP card
- **Alt text:** (decorative; empty alt)
- **Caption:** none

```text
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK (supreme override)
No kidney, vascular, ureteral, or pelvic anatomy is depicted in this image. Any person shown is clothed and covered: no anatomy visible through skin or clothing, no kidney inset, no kidney larger than a torso, no patient body diagram. Equipment is generic and unbranded; if a blood circuit is visible it is capped or empty and not connected to a patient (arterial line red, venous line blue, never reversed).

CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION BLOCK
Reading order and orientation are fixed as stated in the layout below; nothing is mirrored; text reads left to right; the logo zone and the footer sit in the corners named and never overlap content.

CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Not applicable: no ultrasound, CT, MRI, fluoroscopy, or nuclear image appears. If any screen or image appears it is unreadable and non-diagnostic (never a colored CT, never a hot-scale scan).

CONSTITUTION v1.0 — LAYERS C (render specifications, including footer) and E (negative constraints):
Landscape 16:9 illustrated tile image, 1280 × 720, NO TEXT, light airy scene, polished GPT-rendered illustrated look (soft light, gentle depth, not flat vector). Subject: a Filipino reliever nurse in teal scrubs walking into a bright dialysis unit, a charge nurse greeting her with an open hand, a clipboard checklist in her arm, treatment chairs and a hanging blue unit sign (blank) behind them. Palette: teal #1a6b72, navy #0f1e2e, warm neutrals, soft green accent. Keep the lower third calm for card overlays.

NEGATIVE CONSTRAINTS
✗ No text, letters, numbers, logos, or watermark of any kind
✗ No retired kidney-and-leaf mark; no logo
✗ No readable screens or signs; no blood visible; no brand names
✗ No cartoon or flat-vector look; correct hands

UNIVERSAL PROHIBITIONS: ✗ no mirrored anatomy ✗ no cartoon style ✗ no garbled text ✗ no prompt text or metadata visible ✗ no altered attribution (not "Renal Care Matters", not www, not any other domain) ✗ no footer overlapping content ✗ no kidneys larger than a torso ✗ no anatomy visible through skin ✗ no colored CT ✗ no hot-scale scan on a non-dark background ✗ no ureter-like arteries or artery-like ureters

CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Primary references: renalcarematters.com Academy module figures (see GPT-IMAGE-PROMPTS-ADDENDUM-M13.md for the house look), CJASN and Nature Reviews Nephrology figure clarity. Palette: navy #0f1e2e, teal #1a6b72, renal green #1f7a4d, amber #C9A84C accents; Care Loop v2 palette for the share card (navy #071B42, teal #008C82, ivory #FAF7F0). Typography: Inter for labels. Attribution footer, exact string: "© renalcarematters.com", bottom right, small, semi-transparent navy, clear of content (hero and tile: none).

CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Layer A respected: no anatomy depicted or visible through skin or clothing — confirmed
□ Layer B respected: reading order, corners, and logo zone as specified, nothing mirrored — confirmed
□ Layer D respected: no diagnostic image or colored CT present — confirmed
□ Image looks illustrated and photographic as briefed, not flat vector — confirmed
□ No text, letter, or number anywhere; no logo — confirmed
□ Lower third calm — confirmed
□ Two distinct people; hands correct — confirmed
□ WebP card (640 × 360) cut from the master — confirmed
```
