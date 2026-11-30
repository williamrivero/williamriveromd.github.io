# Image Plan Blueprint and GPT Prompt Pack — When Phosphate Leaks (Hypophosphatemia and Renal Phosphate Wasting)

> **v1.1 (Nov 30 2026): the guide is dual-mode.** Dr. Rivero adopted the Patients & Families tab inside the same guide. File stems no longer carry `-clinician`; P01–P03 are required; the hero vignette shows on the patient tab only.

**Guide:** `guides/hypophosphatemia-phosphate-wasting.html` (dual-mode: Patients & Families + Clinicians)
**Companion calculator:** `guides/calc-hypophosphatemia-workup.html`
**Source blueprint:** `blueprints/hypophosphatemia-phosphate-wasting-blueprint.md` (§F)
**Version:** 1.1 · November 30, 2026
**Production target:** ChatGPT image generation with the current GPT image model — https://chatgpt.com/ (do **not** use the retired "Image Generator" GPT link)
**Skills used:** `williamriveromd-hero-vignette` (001) · `williamriveromd-infographic-skill` (002, 008, 010, 015) · `williamriveromd-simple-figure` (003, 006, 009, 011, 012, P01–P03) · `williamriveromd-biomedical-mechanism-figure` (004, 013) · `williamriveromd-algorithm-generator-skill` (005, 007) · `williamriveromd-organ-crosstalk-sigil-graphic` (014) · Stage 2 schema from `williamriveromd-local-image-generator`
**Local folder:** `/Users/williamgregoryriveromd/Downloads/Hypophosphatemia/` — generated images go in `images/`

---

## Part A — Visual strategy

### A.1 The teaching problem the images must solve

Phosphate is invisible, its hormones are invisible, and the key test is a ratio. A clinician also has to keep three different questions apart: did phosphate move, fail to come in, or leak out? The plan uses one recurring visual language (shared with the `novel-regulators-mineral-metabolism` set, so the two guides look like siblings) and gives each image one job.

| Teaching job | Image |
|---|---|
| Mood and subject at a glance | 001 hero, 002 OG |
| Where phosphate lives | 003 |
| How the kidney decides (the toll gate) | 004 |
| Which door is open | 005 |
| The one calculation | 006 |
| Who turns the dial | 007 |
| Find the tumor | 008 |
| Iron infusion effect | 009 |
| CRRT and replacement fluid | 010 |
| Refeeding timeline | 011 |
| The DXA trap | 012 |
| Generalized proximal tubulopathy | 013 |
| After transplant | 014 |
| Calculator thumbnail | 015 |
| Patient tab | P01–P03 |

### A.2 Recurring visual grammar (paste-ready; already inside each relevant prompt)

Calcium as small pearl-white spheres; phosphate as small amber (#b8860b) spheres; hormone messengers as small glowing capsules — FGF23 teal (#1a6b72), PTH coral (#c55a11), active vitamin D sun-yellow; Klotho as a small purple (#6c3d8e) latch on a receptor; established pathways as solid teal arrows; proposed or uncertain pathways as dashed purple arrows.

### A.3 Style decision: illustrated, not flat

Every figure asks for **soft semi-3D rendered illustration**, not flat vector clip-art, to match the site's GPT-rendered look. The two algorithms (005, 007) and the sigil (014) are the deliberate exceptions, because their skills are flowchart and line-art by design.

### A.4 What stays code-native (do not generate)

Effect sizes, confidence intervals, event rates, trial names and thresholds stay in the guide's HTML tables and Evidence Scorecard, because image generators garble digits and the numbers must match the cited sources exactly. **Only 006 contains numbers** (1.4 mg/dL · 31.9% · 0.681 · 0.95 mg/dL). Proofread it character by character.

### A.5 Image inventory and production order

| # | File (PNG + WebP twin) | Section | Audience | Skill / archetype | Size | Priority |
|---|---|---|---|---|---|---|
| 001 | `hypophosphatemia-phosphate-wasting-vignette-hero` | Hero (patient tab) | Patients and families | Hero vignette v3 — Scaffold C anatomy · F Anatomy · macro three-quarter | 2048×2048 | **P1** |
| 002 | `hypophosphatemia-phosphate-wasting-og` | `<head>` | Mixed | OG / social share card | 1200×630 | **P1** |
| 003 | `…-01-where-phosphate-lives` | `#md-physiology` | Clinicians | Simple figure — proportional pools | 1792×1024 | P2 |
| 004 | `…-02-proximal-tubule-gate` | `#md-physiology` | Clinicians | Biomedical mechanism figure | 1792×1024 | **P1** |
| 005 | `…-03-three-doors` | `#md-doors` | Clinicians | Clinical algorithm — house style (Mode C) | 1024×1536 | **P1** |
| 006 | `…-04-tmp-gfr-worked-example` | `#md-leak` | Clinicians | Simple figure — step sequence with numbers | 1792×1024 | **P1** |
| 007 | `…-05-fgf23-fork` | `#md-fork` | Clinicians | Clinical algorithm — journal style (Mode B) | 1024×1536 | **P1** |
| 008 | `…-06-tio-pathway` | `#md-tio` | Clinicians | Infographic — left-to-right clinical pathway | 1792×1024 | **P1** |
| 009 | `…-07-iv-iron-fgf23` | `#md-iron` | Clinicians | Simple figure — two-panel comparison | 1792×1024 | P2 |
| 010 | `…-08-crrt-phosphate` | `#md-icu` | Clinicians | Infographic — CVVHDF circuit (hemofilter anatomy rules) | 1792×1024 | P2 |
| 011 | `…-09-refeeding-timeline` | `#md-icu` | Clinicians | Simple figure — horizontal timeline | 1792×1024 | P2 |
| 012 | `…-10-osteomalacia-vs-osteoporosis` | `#md-bone` | Clinicians | Simple figure — side-by-side comparison | 1792×1024 | **P1** |
| 013 | `…-11-proximal-tubulopathy` | `#md-kidney` | Clinicians | Biomedical mechanism figure | 1792×1024 | P3 |
| 014 | `…-12-post-transplant-sigil` | `#md-kidney` | Clinicians | Organ crosstalk sigil | 1024×1024 | P3 |
| 015 | `calc-hypophosphatemia-workup-og` | calculator `<head>` | Clinicians | OG / social share card | 1200×630 | P2 |
| P01 | `…-p01-three-reasons` | `#p-why-low` | Patients and families | Simple figure — three panels | 1792×1024 | **P1** |
| P02 | `…-p02-paired-sample-steps` | `#p-tests` | Patients and families | Simple figure — step card | 1792×1024 | **P1** |
| P03 | `…-p03-kidney-disease-phosphate-warning` | `#p-food` | Patients and families | Reference card | 1792×1024 | **P1** |

`…` = `hypophosphatemia-phosphate-wasting`.

**Production order:** 001 → 002 → P01 → P02 → P03 → 004 → 005 → 006 → 007 → 008 → 012 → then P2 (003, 009, 010, 011, 015) → P3 (013, 014).

### A.6 Consistency anchors (repeated in every relevant prompt)

- Backgrounds white `#ffffff` / off-white `#fafafa`; cards `#f3f4f6` or `#eef6f7`. Never dark.
- Navy `#0f1e2e` text · teal `#1a6b72` established pathways and headings · green `#1f7a4d` safe/normal · amber `#b8860b` caution and phosphate · clinical red `#b91c1c` danger · coral `#c55a11` PTH · purple `#6c3d8e` proposed mechanisms and Klotho.
- Font: **Inter** for every image with text.
- Attribution `© renalcarematters.com`, small, semi-transparent navy, bottom-right (bottom-center on portrait).
- No journal names, trial names, guideline acronyms or drug brand names on any image. Generic drug names only where essential (009, 013).

---

## Part B — Copy-ready prompts

> Paste the block under **COPY-READY IMAGE GENERATOR GPT PROMPT** into ChatGPT. Add the negative instructions to the same message. Generate at the stated size or the nearest the model offers, then resize to the exact pixel dimensions.

---

### 001 — Hero vignette

IMAGE NUMBER: 001
SECTION PLACEMENT: Hero, patient tab — `figure.hero-figure.mode-patient > .hero-vignette`
FILE NAME: hypophosphatemia-phosphate-wasting-vignette-hero.png
ARCHETYPE: Circular vignette hero v3 — Scaffold C anatomy · Composition F (Anatomy) · camera: macro three-quarter view · skill: williamriveromd-hero-vignette
AUDIENCE: Patients and families (the clinician hero shows the Evidence Scorecard instead)
ASPECT RATIO: 1:1
PIXEL DIMENSIONS: 2048 × 2048
VISUAL MIX:
- photorealistic models: none (non-people hero; the novel-regulators hero was also non-people, so this one changes archetype and camera: F Anatomy, macro three-quarter instead of C Radial from slightly above)
- 2D infographic: none
- 3D component graphics: kidney cutaway, magnified proximal tubule segment, faint vertebra
- algorithm/flowchart: none
PURPOSE: Show in one glance that this guide is about phosphate escaping through the kidney and what that does to bone.
KEY CONCEPTS: Proximal tubule; amber phosphate spheres slipping into the urine; bone in the background, quiet and slightly weakened.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Square 1:1 semi-photorealistic 3D medical illustration on a 2048×2048 canvas, composed to be displayed inside a CIRCULAR vignette occupying 85–90% of the canvas diameter with a visible WHITE BORDER around the full circle (the circle never touches the canvas edges). Composition archetype: F Anatomy. Camera: close macro three-quarter view.

Subject: a single elegant cutaway of one human kidney in soft renal pink, placed in the lower-right two-thirds of the circle, with a gently magnified, translucent segment of proximal tubule drawn out of the cortex like a curved glass tube. Along the tube's inner brush border sit small transporter gates. A gentle stream of small amber (#b8860b) spheres (phosphate) slips past the gates and drifts down the tube toward the urine instead of being reclaimed; two or three small glowing teal (#1a6b72) capsules (the hormone FGF23) hover near the tube wall. Supporting element, in soft focus behind and to the left: a single lumbar vertebra in pale ivory with a slightly hazy, under-mineralized texture, calm and not broken. Gentle studio light from the upper left, soft shadow, light teal-tinted (#eef6f7) background.

Visual hierarchy: kidney and tubule 60–70% of the circle; vertebra and capsules 20–30%; reserve a 20–25% TITLE SAFE ZONE of empty soft teal gradient in the upper-left of the circle — no anatomy, spheres, capsules, labels or callouts there. Soft falloff toward the rim. Anatomically plausible, restrained clinical color, calm rather than alarming.

Absolutely NO text, labels, leader lines, callouts, titles, logos or watermark — clean render only. Full-bleed within the inscribed circle, no rectangular borders.
```
NEGATIVE INSTRUCTIONS: Busy layouts; collage overload; more than four supporting elements; dozens of icons; tiny unreadable labels; infographic clutter; cropped circle; cropped anatomy; objects touching the circular border; important content inside the title-safe zone; baked-in text, titles, captions, logos or watermarks; rectangular borders, frames or banners; dark, charcoal or black backgrounds; cartoon style, neon, HDR, over-saturation; gore; fractured or bloody bone; implausible anatomy.
QUALITY CHECK: Square 2048×2048; circle 85–90% of the canvas with a visible white margin, never cropped; kidney and tubule dominant (60–70%); amber spheres clearly leaving down the tubule; vertebra soft and secondary; upper-left title zone empty; wordless; light palette.
ALT TEXT: Semi-realistic illustration of a kidney with a magnified proximal tubule, small amber phosphate particles slipping past the tubule's gates into the urine, teal hormone capsules nearby and a softly focused vertebra in the background.
OG WIDTH: 2048
OG HEIGHT: 2048

---

### 002 — Open Graph share card

IMAGE NUMBER: 002
SECTION PLACEMENT: `<head>` — `og:image` / `twitter:image`
FILE NAME: hypophosphatemia-phosphate-wasting-og.png
ARCHETYPE: OG / social share card · skill: williamriveromd-infographic-skill
AUDIENCE: Mixed (Facebook, Messenger, Viber previews)
ASPECT RATIO: 1.91:1
PIXEL DIMENSIONS: 1200 × 630
VISUAL MIX:
- photorealistic models: none
- 2D infographic: title block
- 3D component graphics: the hero kidney and tubule, smaller
- algorithm/flowchart: none
PURPOSE: A readable link preview that tells a clinician what the guide solves.
KEY CONCEPTS: Low phosphate; the kidney leak; finding the cause.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clean editorial social-share card, exactly 1200×630 pixels, white (#ffffff) background with a very soft light-teal (#eef6f7) panel filling the left 56%. All text in Inter.
Left side, stacked and left-aligned with generous margins:
  Small teal (#1a6b72) uppercase label: "FOR PATIENTS AND CLINICIANS"
  Bold navy (#0f1e2e) title, two lines, large: "When Phosphate Leaks"
  Medium amber (#b8860b) subtitle: "Hypophosphatemia and renal phosphate wasting"
  Small navy line at 80% opacity: "From the ICU to the collapsed vertebra"
Right side: the same semi-photorealistic image as the hero — a kidney cutaway in soft renal pink with a magnified translucent proximal tubule, small amber spheres slipping down the tube and two small glowing teal capsules nearby — floating on soft light with a gentle shadow.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or the illustration.
Generous whitespace. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Dark backgrounds; serif or decorative fonts; misspelled or extra words; cluttered icons; neon; cartoon style; text crossing the illustration; cropped title; any numbers.
QUALITY CHECK: Exactly 1200×630; title readable at 600 px wide; four text lines spelled exactly as given; kidney and tubule match 001; attribution visible bottom-right.
ALT TEXT: Share card for patients and clinicians titled "When Phosphate Leaks: Hypophosphatemia and renal phosphate wasting," with an illustrated kidney tubule losing small amber phosphate particles.
OG WIDTH: 1200
OG HEIGHT: 630

---

### 003 — Where phosphate lives

IMAGE NUMBER: 003
SECTION PLACEMENT: `#md-physiology`, after the opening model paragraphs (figure 01)
FILE NAME: hypophosphatemia-phosphate-wasting-01-where-phosphate-lives.png
ARCHETYPE: Simple figure — proportional pools · skill: williamriveromd-simple-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: three labeled containers, arrows
- 3D component graphics: soft semi-3D glass vessels, bone segment, cells, blood tube
- algorithm/flowchart: none
PURPOSE: Show why serum phosphate is a small window on a large, mostly hidden store.
KEY CONCEPTS: Most phosphate in bone; most of the rest inside cells; only a sliver in blood; shifts between pools can move the blood level fast.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Single explanatory figure, soft semi-3D medical illustration (not flat clip-art), Inter font, white (#ffffff) background, generous whitespace. Title at top in bold navy (#0f1e2e): "Where the body keeps its phosphate". 
Three clear glass vessels standing side by side on a soft gray (#f3f4f6) shelf, filled with small amber (#b8860b) spheres:
  Left, by far the largest vessel, almost full, with a cutaway segment of healthy bone beside it; label under it: "Bone — most of it".
  Middle, a medium vessel, partly full, with a small cluster of soft round cells beside it; label: "Inside cells — most of the rest".
  Right, a very small vessel with only a thin layer of amber spheres, beside a single upright blood collection tube; label: "Blood — a small window".
A curved two-headed teal (#1a6b72) arrow runs between the middle vessel and the small right vessel, labeled "Shifts can change the blood level within hours".
One caption line at the bottom in navy: "A low blood level can mean movement, poor intake, or loss".
Do not print any numbers or percentages.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark, navy, charcoal or black backgrounds; neon, HDR or over-saturation; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers or percent signs; gore; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Vessel sizes clearly unequal (bone ≫ cells ≫ blood); five text items spelled exactly; no numerals anywhere.
ALT TEXT: Three glass vessels of amber phosphate spheres: a nearly full large vessel beside bone, a medium vessel beside cells, and a tiny vessel beside a blood tube, with a two-way arrow showing that shifts between cells and blood can change the blood level quickly.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 004 — The proximal tubule gate

IMAGE NUMBER: 004
SECTION PLACEMENT: `#md-physiology`, after the defense table (figure 02)
FILE NAME: hypophosphatemia-phosphate-wasting-02-proximal-tubule-gate.png
ARCHETYPE: Biomedical mechanism figure (organ → dashed inset → bottom flow) · skill: williamriveromd-biomedical-mechanism-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: callouts, bottom flow boxes
- 3D component graphics: kidney, proximal tubule cell, parathyroid glands, bone
- algorithm/flowchart: three-box bottom flow
PURPOSE: Show exactly how PTH and FGF23 make the kidney leak phosphate, and why FGF23 also lowers calcitriol.
KEY CONCEPTS: NaPi-2a and NaPi-2c on the brush border; PTH and FGF23 (with αKlotho) pull carriers off the membrane; FGF23 turns 1α-hydroxylase down and 24-hydroxylase up; less calcitriol means less gut absorption.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Publication-grade biomedical mechanism figure in scientific review-article style with soft semi-3D shading (not flat clip-art). White background, Inter font, muted clinical palette, thin dashed connector lines.
Left organ panel: a kidney cross-section in light gray-blue with the cortex lightly highlighted; a small dashed box on the cortex connects to the center panel. Above the kidney, small pale-amber parathyroid glands release coral (#c55a11) capsules labeled "PTH"; below it, a bone segment releases teal (#1a6b72) capsules labeled "FGF23". Both streams travel by solid arrows to the dashed box.
Center magnified panel in a dashed border: one proximal tubule cell, urine lumen on top with a brush border, blood side at the bottom. On the brush border sit carrier proteins labeled "NaPi-2a" and "NaPi-2c", each carrying small amber (#b8860b) spheres from the lumen into the cell. A teal FGF23 capsule docks on a basolateral receptor with a small purple (#6c3d8e) latch labeled "αKlotho". Short curved arrows show carriers being pulled from the brush border into small vesicles inside the cell, labeled "Fewer carriers at the surface". In the lumen, extra amber spheres continue downstream, labeled "Phosphate lost in urine". Inside the cell, a small enzyme icon labeled "1α-hydroxylase ↓" and another labeled "24-hydroxylase ↑", with a sun-yellow capsule fading, labeled "Less active vitamin D".
Bottom flow of three boxes with solid teal arrows: pale-pink box "PTH or FGF23 excess" → pale-lavender box "Carriers removed from the brush border" → pale-blue box "Urine phosphate stays high while blood phosphate falls".
Visual grammar (keep identical across the set): calcium as small pearl-white spheres, phosphate as small amber (#b8860b) spheres; hormone messengers as small glowing capsules — FGF23 teal (#1a6b72), PTH coral (#c55a11), active vitamin D sun-yellow; Klotho as a small purple (#6c3d8e) latch on a receptor; established pathways as solid teal arrows.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark, navy, charcoal or black backgrounds; neon, HDR or over-saturation; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers; implausible anatomy; gore; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Labels exactly: PTH, FGF23, NaPi-2a, NaPi-2c, αKlotho, Fewer carriers at the surface, Phosphate lost in urine, 1α-hydroxylase ↓, 24-hydroxylase ↑, Less active vitamin D, and the three bottom-flow boxes. The urine lumen is at the top and blood at the bottom of the cell. Arrows go from the glands and bone toward the kidney.
ALT TEXT: Mechanism figure: parathyroid hormone and FGF23 with its co-receptor αKlotho act on a proximal tubule cell, removing the sodium–phosphate carriers NaPi-2a and NaPi-2c from the brush border so phosphate is lost in the urine, while FGF23 also lowers 1α-hydroxylase and raises 24-hydroxylase, reducing active vitamin D.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 005 — Three doors (algorithm)

IMAGE NUMBER: 005
SECTION PLACEMENT: `#md-doors`, after the door descriptions (figure 03)
FILE NAME: hypophosphatemia-phosphate-wasting-03-three-doors.png
ARCHETYPE: Clinical algorithm — renalcarematters.com house style (Mode C) · skill: williamriveromd-algorithm-generator-skill
AUDIENCE: Clinicians
ASPECT RATIO: 2:3
PIXEL DIMENSIONS: 1024 × 1536
VISUAL MIX:
- photorealistic models: none
- 2D infographic: none
- 3D component graphics: none
- algorithm/flowchart: full figure
PURPOSE: A one-look triage keyed on urine phosphate. It must look different from the novel-regulators algorithm (013 there), which is a linear path; this one is a three-branch fan.
KEY CONCEPTS: Confirm fasting; urine phosphate low → shift or intake/gut; urine phosphate inappropriately high → renal leak → go to the FGF23 fork; ICU patients can have all three at once.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Create a clean publication-ready clinical algorithm flowchart in the renalcarematters.com house style. Portrait 1024×1536, bright white background, restrained navy (#0f1e2e) and teal (#1a6b72) typography set in Inter only (never a serif font), thin teal connector arrows, rounded rectangles for actions, diamonds for decisions, muted pastel fills, consistent node sizes, generous margins, centered and symmetrical.
Nodes, top to bottom:
1 (rectangle, pale teal): "Low serum phosphate"
2 (rectangle, pale teal): "Repeat fasting, early morning"
3 (diamond, pale lavender): "Urine phosphate?"
From the diamond, three branches fan out to three side-by-side doors drawn as tall rounded rectangles with a small door-handle dot:
  Left door (pale amber): header "Door 1 · Shift into cells"; lines: "Refeeding", "Insulin in DKA treatment", "Respiratory alkalosis", "Hungry bone after parathyroidectomy"; small tag under it: "Urine phosphate low".
  Middle door (pale amber): header "Door 2 · Too little in"; lines: "Poor intake or alcohol use", "Malabsorption or diarrhea", "Binders or antacids", "Vitamin D deficiency"; small tag: "Urine phosphate low".
  Right door (pale coral): header "Door 3 · Kidney leak"; lines: "Urine phosphate high despite low blood level"; small tag: "Measure TmP/GFR → FGF23 fork".
Below all three doors, a wide pale-gray side note box (not connected by arrows): "In the ICU, more than one door can be open at once."
Include a small professional footer reading "© renalcarematters.com" at the bottom center in subtle gray medical-publication styling.
No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Photorealistic people; cartoon styling; 3D or glossy icons; dark background; serif fonts; overlapping arrows; numbers or thresholds; misspelled abbreviations; decorative clutter.
QUALITY CHECK: Proofread every node; abbreviations exactly DKA and TmP/GFR; exactly three doors; no numerals anywhere; footer present.
ALT TEXT: Algorithm: confirm a low phosphate on a repeat fasting sample, then use urine phosphate to choose among three doors — shift into cells, too little coming in, or a kidney leak that leads to measuring TmP/GFR and the FGF23 fork — with a note that ICU patients can have more than one at once.
OG WIDTH: 1024
OG HEIGHT: 1536

---

### 006 — TmP/GFR worked example (numbers)

IMAGE NUMBER: 006
SECTION PLACEMENT: `#md-leak`, after the formulas (figure 04)
FILE NAME: hypophosphatemia-phosphate-wasting-04-tmp-gfr-worked-example.png
ARCHETYPE: Simple figure — horizontal step sequence with numbers · skill: williamriveromd-simple-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: five step cards
- 3D component graphics: small semi-3D blood and urine tubes on card 1
- algorithm/flowchart: left-to-right steps
PURPOSE: Show the calculation once, with the anchor case's own numbers, so the reader trusts it and can repeat it.
KEY CONCEPTS: Paired fasting sample → FEPO4 → TRP → branch at 0.86 → TmP/GFR → compare with reference.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clean step-sequence figure for clinicians, Inter font, white (#ffffff) background, five rounded cards in one horizontal row on soft gray (#f3f4f6), joined by solid teal (#1a6b72) arrows. Soft semi-3D touches only on card 1 (a small blood tube and a small urine cup, both unlabeled). Title at top in bold navy (#0f1e2e): "One paired sample, one answer".
Card 1 header "Paired fasting sample"; body "Blood and urine: phosphate and creatinine".
Card 2 header "FEPO4"; body "31.9%".
Card 3 header "TRP"; body "1 − 0.319 = 0.681".
Card 4 header "Branch"; body "TRP ≤ 0.86 → TmP/GFR = TRP × serum phosphate".
Card 5 header "TmP/GFR"; body "0.681 × 1.4 = 0.95 mg/dL"; a small amber (#b8860b) tag under it: "Far below the adult range".
Below the row, one caption line in navy: "Low blood phosphate with a low TmP/GFR means the kidney is leaking".
Large readable text, generous whitespace. Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a card or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word and every number exactly as given; add no other words or numbers.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any number not listed in the prompt; changed decimals; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: **Digit-by-digit proofread:** 31.9% · 1 − 0.319 = 0.681 · 0.86 · 0.681 × 1.4 = 0.95 mg/dL. Symbols exactly "−", "≤", "→", "×". Abbreviations exactly FEPO4, TRP, TmP/GFR. Reject the image if any number differs.
ALT TEXT: Five-step worked example: a paired fasting blood and urine sample gives a fractional excretion of phosphate of 31.9%, a tubular reabsorption of 0.681, the linear branch because TRP is at or below 0.86, and a TmP/GFR of 0.95 mg/dL, far below the adult range, meaning the kidney is leaking phosphate.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 007 — The FGF23 fork (algorithm)

IMAGE NUMBER: 007
SECTION PLACEMENT: `#md-fork`, before the pattern table (figure 05)
FILE NAME: hypophosphatemia-phosphate-wasting-05-fgf23-fork.png
ARCHETYPE: Clinical algorithm — journal style (Mode B) · skill: williamriveromd-algorithm-generator-skill
AUDIENCE: Clinicians
ASPECT RATIO: 2:3
PIXEL DIMENSIONS: 1024 × 1536
VISUAL MIX:
- photorealistic models: none
- 2D infographic: none
- 3D component graphics: none
- algorithm/flowchart: full figure
PURPOSE: Sort a confirmed renal leak by mechanism with widely available tests.
KEY CONCEPTS: Generalized tubulopathy first; then FGF23 and calcitriol; high FGF23 with low or normal calcitriol vs low FGF23 with high calcitriol and hypercalciuria vs high PTH.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Create a clean academic medical journal treatment algorithm flowchart on a white background, resembling a nephrology review figure: minimal, centered, symmetrical, publication-ready. Portrait 1024×1536. Clean black and navy text set in Inter only (never a serif font), thin black arrows, rounded rectangles for findings, diamonds for decisions, very light gray and pale pastel fills, consistent node sizes, generous margins.
Nodes, top to bottom:
1 (rectangle): "Renal phosphate leak — low TmP/GFR"
2 (diamond): "Other proximal tubule losses?" with a small note beside it: "glycosuria with normal glucose, low uric acid, acidosis"
  Yes → side box (pale coral): "Generalized proximal tubulopathy (Fanconi) — review drugs such as tenofovir disoproxil, ifosfamide; consider light chains"
  No ↓
3 (rectangle): "Isolated leak: check PTH, 25(OH)D, 1,25(OH)2D, urine calcium, intact FGF23"
4 (diamond): "PTH high?"
  Yes → side box (pale amber): "Primary, secondary, or tertiary hyperparathyroidism"
  No ↓
5 (diamond): "FGF23 pattern?"
  Left branch → box (pale teal): "FGF23 high · 1,25(OH)2D low or normal" → beneath it a list box: "Tumor-induced osteomalacia · XLH · ADHR (check iron) · ARHR · Fibrous dysplasia · Ferric carboxymaltose · Early after kidney transplant"
  Right branch → box (pale lavender): "FGF23 low · 1,25(OH)2D high · urine calcium high" → beneath it: "HHRH and other sodium–phosphate carrier defects — avoid calcitriol"
Bottom note box (pale gray, not connected): "Name the FGF23 assay: intact or C-terminal."
Include a small professional footer reading "© renalcarematters.com" at the bottom center in subtle gray medical-publication styling.
No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Photorealistic people; cartoon styling; 3D icons; dark background; serif fonts; overlapping arrows; numbers or cutoff values; misspelled abbreviations; decorative clutter.
QUALITY CHECK: Abbreviations exactly TmP/GFR, PTH, 25(OH)D, 1,25(OH)2D, FGF23, XLH, ADHR, ARHR, HHRH; drug names generic only (tenofovir disoproxil, ifosfamide, ferric carboxymaltose); no numerals other than those inside the vitamin D abbreviations; footer present. **Hold for Dr. Rivero's confirmation of "avoid calcitriol" in HHRH (blueprint §I item 11) before publishing.**
ALT TEXT: Algorithm for a renal phosphate leak: first look for other proximal tubule losses that suggest Fanconi syndrome; if isolated, check PTH, vitamin D and FGF23; high PTH points to hyperparathyroidism; high FGF23 with low or normal active vitamin D points to tumor-induced osteomalacia, XLH, ADHR, ARHR, fibrous dysplasia, ferric carboxymaltose or early post-transplant states; low FGF23 with high active vitamin D and high urine calcium points to HHRH.
OG WIDTH: 1024
OG HEIGHT: 1536

---

### 008 — Tumor-induced osteomalacia: the pathway

IMAGE NUMBER: 008
SECTION PLACEMENT: `#md-tio`, after the localization paragraph (figure 06)
FILE NAME: hypophosphatemia-phosphate-wasting-06-tio-pathway.png
ARCHETYPE: Infographic — left-to-right clinical pathway · skill: williamriveromd-infographic-skill
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: five stage panels
- 3D component graphics: vertebra, blood tube, PET scanner silhouette, small thigh soft-tissue mass, scalpel and ablation probe
- algorithm/flowchart: left-to-right stages
PURPOSE: Make the suspect → confirm → localize → treat sequence memorable.
KEY CONCEPTS: Bone pain, weakness, fractures; low phosphate and leak; high FGF23 with low calcitriol; functional imaging first, then anatomy; resection cures; ablation or medicines when it cannot be removed.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clinician infographic, clean graphical-abstract style with soft semi-3D rendered elements (not flat clip-art), Inter font, white (#ffffff) background. Title at top in bold navy (#0f1e2e): "Tumor-induced osteomalacia: from clue to cure". Five rounded panels in one horizontal row on soft gray (#f3f4f6), joined by solid teal (#1a6b72) arrows.
Panel 1 "Suspect": a softly rendered lumbar spine with one slightly compressed vertebra and a faint hip outline; lines: "Bone pain", "Muscle weakness", "Fractures from small strain".
Panel 2 "Confirm the leak": an upright blood tube and a urine cup; lines: "Low phosphate, twice", "Low TmP/GFR".
Panel 3 "Name the hormone": a teal capsule labeled "FGF23 high" beside a fading sun-yellow capsule labeled "Calcitriol low or normal".
Panel 4 "Find the tumor": a light PET-CT scanner silhouette, then a small human leg outline with one small glowing spot in the thigh soft tissue; lines: "Functional imaging first", "Then MRI or CT".
Panel 5 "Treat": a scalpel and a slim ablation probe; lines: "Complete removal cures", "Ablation if hard to reach", "Medicines if not found".
Under the row, one caption in amber (#b8860b): "Do not start an osteoporosis drug before the bone is remineralized".
Visual grammar: phosphate as small amber (#b8860b) spheres; FGF23 teal capsules; active vitamin D sun-yellow capsules.
Large readable labels, generous whitespace. Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; neon, HDR or over-saturation; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers; gore, blood, open wounds or surgical scenes; implausible anatomy; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Five panels in order Suspect → Confirm the leak → Name the hormone → Find the tumor → Treat; every line spelled exactly; tumor shown as a small calm spot, not a gory mass; no numerals.
ALT TEXT: Five-step pathway for tumor-induced osteomalacia: suspect it from bone pain, weakness and fractures; confirm a repeated low phosphate and low TmP/GFR; find a high FGF23 with low or normal calcitriol; locate the tumor with functional imaging and then MRI or CT; and treat by complete removal, ablation or medicines.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 009 — IV iron and FGF23

IMAGE NUMBER: 009
SECTION PLACEMENT: `#md-iron`, after the evidence list (figure 07)
FILE NAME: hypophosphatemia-phosphate-wasting-07-iv-iron-fgf23.png
ARCHETYPE: Simple figure — two-panel comparison · skill: williamriveromd-simple-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: two panels, short labels
- 3D component graphics: two IV bags, kidney tubule segments
- algorithm/flowchart: none
PURPOSE: Make the formulation difference intuitive without printing trial numbers.
KEY CONCEPTS: Ferric carboxymaltose raises intact FGF23 → tubule leaks phosphate; ferric derisomaltose rarely does; the mechanism for the difference is proposed, not settled.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Single comparison figure for clinicians, soft semi-3D medical illustration (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "Not all iron infusions act alike on phosphate". Two side-by-side rounded panels.
Left panel header in amber (#b8860b): "Ferric carboxymaltose". A clear IV bag of rust-brown iron solution drips into a vein; many glowing teal (#1a6b72) FGF23 capsules rise from the vein toward a short proximal tubule segment, where amber (#b8860b) phosphate spheres stream away down the tubule. Short label under the tubule: "More FGF23 → more phosphate lost".
Right panel header in green (#1f7a4d): "Ferric derisomaltose". The same IV bag and drip; only one or two teal capsules; the amber spheres stay inside the tubule wall being reclaimed. Short label: "Phosphate mostly kept".
Small dashed purple (#6c3d8e) note box across the bottom: "Why the formulations differ is still being worked out".
Caption line in navy: "Check phosphate before repeating an iron infusion that lowers it".
Do not print any numbers or percentages.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; neon, HDR or over-saturation; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers or percent signs; brand names; faces; gore; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Generic names spelled exactly "Ferric carboxymaltose" and "Ferric derisomaltose"; left panel clearly shows more teal capsules and escaping amber spheres; no numerals; purple dashed note present.
ALT TEXT: Two panels: after ferric carboxymaltose, many FGF23 messengers make a kidney tubule lose phosphate; after ferric derisomaltose, few messengers appear and phosphate is mostly kept; a note says the reason for the difference is still being worked out.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 010 — CRRT and phosphate

IMAGE NUMBER: 010
SECTION PLACEMENT: `#md-icu`, after the CRRT evidence (figure 08)
FILE NAME: hypophosphatemia-phosphate-wasting-08-crrt-phosphate.png
ARCHETYPE: Infographic — CVVHDF circuit with comparison inset · skill: williamriveromd-infographic-skill (mandatory HEMOFILTER / DIALYZER REFERENCE ANATOMY rules)
AUDIENCE: Clinicians, ICU and dialysis nurses
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: circuit lines, labels, comparison inset
- 3D component graphics: hollow-fiber hemofilter, fluid bags, blood pump
- algorithm/flowchart: none
PURPOSE: Show where phosphate leaves during CRRT and where a phosphate-containing replacement fluid puts it back.
KEY CONCEPTS: Phosphate removed into effluent; phosphate-free replacement fluid → falling serum phosphate; phosphate-containing replacement fluid enters the blood line; monitor glucose and acid–base.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clinician infographic, clean graphical-abstract style with soft semi-3D rendered components (not flat clip-art), Inter font, white (#ffffff) background. Title at top in bold navy (#0f1e2e): "CRRT removes phosphate around the clock".
Main panel, horizontal circuit map: patient silhouette on the left (simple light-gray outline, no face detail); the circuit forms a rectangular loop to the right. Arterial line from the patient: "Access pressure" gauge closest to the patient → blood pump → "Pre-filter pressure" gauge → a vertical hollow-fiber hemofilter cartridge with fine parallel fibers inside. Two END ports carry blood: blood in at the arterial end, blood out at the venous end. Two separate SIDE ports on the shell: "Dialysate in" near the venous (blood-out) end and "Effluent out" near the arterial (blood-in) end, showing countercurrent flow. Small amber (#b8860b) phosphate spheres cross the membrane into the shell and leave with the effluent into a collection bag labeled "Effluent". The venous return line runs back to the patient; a replacement fluid bag joins the BLOOD LINE (not the filter shell) with a label "Replacement fluid".
Right inset, two stacked comparison cards:
  Top card, amber outline: a replacement-fluid bag labeled "Phosphate-free fluid" and a small downward arrow beside a blood tube: "Serum phosphate falls".
  Bottom card, green (#1f7a4d) outline: a bag labeled "Phosphate-containing fluid" with a few amber spheres inside and a level arrow beside a blood tube: "Serum phosphate holds"; under it a small teal note: "Watch glucose and acid–base".
Bottom caption in navy: "Plan phosphate from day one of CRRT".
Do not print any numbers, pressures or flow rates.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Dialysate and replacement fluid merged into one input; replacement fluid entering the filter shell; both side ports at the same end; duplicate arterial or venous lines; pre-filter gauge placed before the pump; any numbers, pressures or flow rates; brand names; flat clip-art; dark backgrounds; serif fonts; AI gibberish text; misspelled or extra words; omitting the renalcarematters.com attribution.
QUALITY CHECK: Exactly one arterial and one venous line; end ports carry blood; side ports separate and countercurrent; replacement fluid joins the blood line; access gauge nearest the patient, pre-filter gauge after the pump; all labels spelled exactly; no numerals.
ALT TEXT: CRRT circuit diagram showing phosphate crossing the hemofilter into the effluent; an inset compares phosphate-free replacement fluid, with falling serum phosphate, and phosphate-containing replacement fluid, with stable phosphate and a reminder to watch glucose and acid–base.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 011 — Refeeding timeline

IMAGE NUMBER: 011
SECTION PLACEMENT: `#md-icu`, after the refeeding paragraphs (figure 09)
FILE NAME: hypophosphatemia-phosphate-wasting-09-refeeding-timeline.png
ARCHETYPE: Simple figure — horizontal timeline · skill: williamriveromd-simple-figure
AUDIENCE: Clinicians, dietitians, ICU nurses
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: timeline, checkpoints
- 3D component graphics: small semi-3D cell, feeding bag, insulin droplet
- algorithm/flowchart: none
PURPOSE: Show why phosphate falls after feeding restarts and when to look.
KEY CONCEPTS: Feeding → insulin → phosphate, potassium and magnesium move into cells; the risk window is the first days; thiamin, monitoring and electrolyte replacement.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Single explanatory timeline figure, soft semi-3D medical illustration (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "Refeeding: why phosphate falls after food returns".
Left: a small semi-3D enteral feeding bag and a small insulin droplet; a solid teal (#1a6b72) arrow leads to a large soft round cell. Amber (#b8860b) spheres labeled "Phosphate", and small violet and green spheres labeled "Potassium" and "Magnesium", flow from the blood into the cell. Label beside the cell: "Insulin drives minerals into cells".
Across the bottom, a horizontal timeline with six evenly spaced ticks labeled "Day 0", "Day 1", "Day 2", "Day 3", "Day 4", "Day 5". A soft amber shaded band covers Day 1 to Day 5 with the label "Highest-risk window".
Three checkpoint flags on the timeline, teal, with short labels: at Day 0 "Thiamin before feeding"; at Day 1 "Check phosphate, potassium, magnesium"; at Day 3 "Recheck and replace".
Caption in navy: "Look before the fall, not after it".
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words or numbers.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; numbers other than Day 0 to Day 5; faces; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Day labels 0–5 only; risk band spans Day 1–Day 5; three flags at Day 0, Day 1 and Day 3 with exact text. **Before publishing, confirm the checkpoint wording matches the guide's refeeding paragraph (ASPEN 2020 / AuSPEN 2025); adjust the flags if the guide text changes.**
ALT TEXT: Timeline of refeeding: feeding and insulin drive phosphate, potassium and magnesium into cells, with the highest-risk window from day 1 to day 5 and checkpoints for thiamin before feeding, early electrolyte checks and repeat replacement.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 012 — Osteomalacia vs osteoporosis: the DXA trap

IMAGE NUMBER: 012
SECTION PLACEMENT: `#md-bone`, after the first paragraph (figure 10)
FILE NAME: hypophosphatemia-phosphate-wasting-10-osteomalacia-vs-osteoporosis.png
ARCHETYPE: Simple figure — side-by-side comparison · skill: williamriveromd-simple-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: panels, labels, shared DXA bar
- 3D component graphics: magnified trabecular bone in both panels
- algorithm/flowchart: none
PURPOSE: Prevent the antiresorptive error.
KEY CONCEPTS: Osteoporosis = less bone, normally mineralized; osteomalacia = enough matrix, poorly mineralized (thick osteoid seams); DXA reads both as low; check phosphate, ALP and vitamin D first.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Single comparison figure for clinicians, soft semi-3D medical illustration of magnified trabecular bone (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "Two different bones, one low DXA result". Two side-by-side rounded panels.
Left panel header in teal (#1a6b72): "Osteoporosis". Thin, sparse trabeculae with wide spaces, each strut fully mineralized and ivory-white. Label: "Less bone, normally mineralized".
Right panel header in amber (#b8860b): "Osteomalacia". Trabeculae of normal number but each covered by thick, pale, translucent gray-blue seams of unmineralized matrix. Label: "Enough matrix, too little mineral".
Across both panels at the bottom, one shared horizontal gauge styled like a density meter with both pointers in the low zone, labeled "DXA reads both as low".
A red (#b91c1c) outlined note box at the bottom: "Check phosphate, alkaline phosphatase and vitamin D before any bone-blocking drug".
Do not print any numbers or T-scores.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; neon, HDR; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers or T-scores; brand names; gore; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Left struts thin and sparse but white; right struts normal in number with thick pale seams; shared gauge low for both; red note spelled exactly; no numerals.
ALT TEXT: Side-by-side magnified bone: osteoporosis with thin, sparse but normally mineralized struts, and osteomalacia with normal struts coated in thick unmineralized seams; a shared gauge shows that DXA reads both as low, with a reminder to check phosphate, alkaline phosphatase and vitamin D before any bone-blocking drug.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 013 — Generalized proximal tubulopathy (Fanconi pattern)

IMAGE NUMBER: 013
SECTION PLACEMENT: `#md-kidney`, tenofovir subsection (figure 11)
FILE NAME: hypophosphatemia-phosphate-wasting-11-proximal-tubulopathy.png
ARCHETYPE: Biomedical mechanism figure · skill: williamriveromd-biomedical-mechanism-figure
AUDIENCE: Clinicians
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: callouts, bottom flow
- 3D component graphics: kidney, injured proximal tubule cell
- algorithm/flowchart: three-box bottom flow
PURPOSE: Contrast an isolated phosphate leak with a whole-tubule leak.
KEY CONCEPTS: Glucose, amino acids, uric acid, bicarbonate and phosphate all lost; drug cause such as tenofovir disoproxil; what you see in the labs; switch the drug with the owning team.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Publication-grade biomedical mechanism figure in scientific review-article style with soft semi-3D shading (not flat clip-art). White background, Inter font, muted clinical palette, thin dashed connector lines.
Left organ panel: a kidney cross-section in light gray-blue with a small dashed box on the cortex connecting to the center panel; a small capsule-shaped tablet icon beside it labeled "Tenofovir disoproxil (one cause)".
Center magnified panel in a dashed border: one proximal tubule cell with a brush border on top and mitochondria that look swollen and dim. Five color-coded streams leave the lumen downstream instead of being reclaimed, each labeled: "Glucose", "Amino acids", "Uric acid", "Bicarbonate", "Phosphate" (phosphate as small amber #b8860b spheres).
Right panel, a short lab-slip card titled "What you see": "Glycosuria with normal blood glucose", "Low serum uric acid", "Normal-anion-gap acidosis", "Low phosphate".
Bottom flow of three boxes with solid teal arrows: pale-pink box "Tubular toxin or disease" → pale-lavender box "Whole proximal tubule leaks" → pale-blue box "Stop or switch the drug with the treating team".
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel or arrow. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; neon, HDR; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers; brand names; gore; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Five stream labels and four lab-slip lines spelled exactly; drug written only as "Tenofovir disoproxil (one cause)"; no numerals.
ALT TEXT: Mechanism figure of generalized proximal tubulopathy: an injured proximal tubule cell, for example from tenofovir disoproxil, loses glucose, amino acids, uric acid, bicarbonate and phosphate into the urine, seen as glycosuria with normal blood glucose, low uric acid, normal-anion-gap acidosis and low phosphate.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### 014 — After transplant (sigil)

IMAGE NUMBER: 014
SECTION PLACEMENT: `#md-kidney`, transplant subsection (figure 12)
FILE NAME: hypophosphatemia-phosphate-wasting-12-post-transplant-sigil.png
ARCHETYPE: Organ crosstalk sigil · skill: williamriveromd-organ-crosstalk-sigil-graphic
AUDIENCE: Clinicians
ASPECT RATIO: 1:1
PIXEL DIMENSIONS: 1024 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: monoline sigil
- 3D component graphics: none
- algorithm/flowchart: none
PURPOSE: A calm symbol for persistent hormone signals acting on a new kidney.
KEY CONCEPTS: Parathyroid glands and bone keep signaling to a transplanted kidney; phosphate leaves.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Create a simple medical organ-crosstalk sigil illustration featuring the parathyroid glands, a section of bone, and a single transplanted kidney.

RELATIONSHIP: Show persistent hormone signaling after kidney transplantation using dotted curved arrows: a coral (#c55a11) dotted arrow from the parathyroid glands down to the kidney, and a teal (#1a6b72) dotted arrow from the bone up to the kidney, forming a gentle triangular loop; from the lower pole of the kidney, a short dotted line of small amber (#b8860b) dots trails away to suggest phosphate leaving in the urine.

STYLE: Minimal clinical line-art, thin monoline strokes, soft teal-blue palette with the coral and amber accents only on the arrows and dots, white background, clean rounded organ shapes, balanced sigil-like composition, generous whitespace, no photorealism, no 3D, no text labels.

COMPOSITION: Place the transplanted kidney at the center slightly low, drawn in the right lower abdomen position style (a single kidney tilted slightly), the four small parathyroid glands as tiny ovals at the top center, and a bone segment at the lower left. Connect them with the dotted arrows into a calm triangle.

OUTPUT: Square image, clean margins, high-resolution, publication-grade medical icon aesthetic. Include a small, semi-transparent "renalcarematters.com" attribution in the bottom-right corner, not obscuring the sigil.
```
NEGATIVE INSTRUCTIONS: Photorealistic anatomy; surgical detail; scars; excessive labels; any text other than the attribution; dark background; neon colors; complex infographic; crowded arrows; thick cartoon outlines; 3D rendering; glossy icons; dramatic lighting; stock-photo style.
QUALITY CHECK: Three organ icons only; coral arrow from glands, teal arrow from bone, amber dots leaving the kidney; wordless except the attribution.
ALT TEXT: Line-art sigil of the parathyroid glands and bone sending dotted hormone signals to a transplanted kidney, with small amber dots leaving the kidney to suggest phosphate loss.
OG WIDTH: 1024
OG HEIGHT: 1024

---

### 015 — Calculator share card

IMAGE NUMBER: 015
SECTION PLACEMENT: `guides/calc-hypophosphatemia-workup.html` — `og:image` / `twitter:image`
FILE NAME: calc-hypophosphatemia-workup-og.png
ARCHETYPE: OG / social share card · skill: williamriveromd-infographic-skill
AUDIENCE: Clinicians
ASPECT RATIO: 1.91:1
PIXEL DIMENSIONS: 1200 × 630
VISUAL MIX:
- photorealistic models: none
- 2D infographic: title block
- 3D component graphics: semi-3D tablet with a calm stepped form
- algorithm/flowchart: none
PURPOSE: Give the new calculator its own thumbnail in the Latest Calculators carousel.
KEY CONCEPTS: TmP/GFR; FGF23 fork; step-by-step work-up.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clean editorial share card, exactly 1200×630, white (#ffffff) background with a light-teal (#eef6f7) panel on the left 56%. Inter font.
Left, stacked: small teal (#1a6b72) uppercase label "CLINICAL CALCULATOR"; bold navy (#0f1e2e) title "Hypophosphatemia Work-up"; medium amber (#b8860b) subtitle "TmP/GFR · FGF23 fork · Next tests".
Right: a semi-3D tablet on a soft shadow showing a calm three-step form with empty input boxes and a single result card; a few small amber spheres float beside it. No numbers on the screen.
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com", never inside a panel. No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the renalcarematters.com attribution. Spell every word exactly as given; add no other words.
```
NEGATIVE INSTRUCTIONS: Flat clip-art or plain vector look; cartoon style; dark backgrounds; neon, HDR; serif or decorative fonts (Inter only); tiny unreadable labels; AI gibberish text; misspelled or extra words; any numbers; clutter; omitting the renalcarematters.com attribution.
QUALITY CHECK: Exactly 1200×630; three text lines spelled exactly; no numerals on the tablet.
ALT TEXT: Share card for the Hypophosphatemia Work-up calculator showing a tablet with a simple three-step form.
OG WIDTH: 1200
OG HEIGHT: 630

---

### P01 — Three reasons phosphate drops (patient)

IMAGE NUMBER: P01
SECTION PLACEMENT: `#p-why-low`, end of section (patient figure 01)
FILE NAME: hypophosphatemia-phosphate-wasting-p01-three-reasons.png
ARCHETYPE: Simple figure — three panels · skill: williamriveromd-simple-figure
AUDIENCE: Patients and families (grade ~6 reading level)
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: three panels, short labels
- 3D component graphics: soft semi-3D everyday doors, cell, plate, kidney
- algorithm/flowchart: none
PURPOSE: Give families the three-door idea in plain words.
KEY CONCEPTS: Moves into cells; not enough comes in; kidneys let too much out.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Patient-education figure, soft semi-3D illustration (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "Three reasons phosphate can drop". Three tall rounded panels, each showing an open wooden-and-white Filipino-home-style door with a small scene through it:
Panel 1 label "It moves into the cells": through the door, a soft round cell gently pulling in small amber (#b8860b) spheres.
Panel 2 label "Not enough comes in": through the door, a nearly empty plate and a small bowl of rice.
Panel 3 label "The kidneys let too much out": through the door, a calm kidney with small amber spheres trickling out of its lower end.
Caption in navy: "Your doctor's tests show which door is open".
Large readable labels, generous whitespace. Bottom-right corner: small semi-transparent navy text "© renalcarematters.com". No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the attribution. Spell every word exactly as given; add no other words or numbers.
```
NEGATIVE INSTRUCTIONS: Flat clip-art; cartoon faces; dark backgrounds; serif fonts; tiny labels; gibberish or extra words; any numbers; frightening imagery; omitting the attribution.
QUALITY CHECK: Three panels with exact labels; no numerals; calm tone.
ALT TEXT: Three open doors showing the three reasons phosphate can drop: it moves into cells, not enough comes in from food, or the kidneys let too much out.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### P02 — How to give a paired sample (patient)

IMAGE NUMBER: P02
SECTION PLACEMENT: `#p-tests`, after the collection steps (patient figure 02)
FILE NAME: hypophosphatemia-phosphate-wasting-p02-paired-sample-steps.png
ARCHETYPE: Simple figure — step card · skill: williamriveromd-simple-figure
AUDIENCE: Patients and families
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: four step cards
- 3D component graphics: soft semi-3D clock, empty plate, urine cup, blood tube
- algorithm/flowchart: left-to-right steps
PURPOSE: Make the fasting, paired collection easy to follow.
KEY CONCEPTS: No breakfast; pass the first urine at home; collect the second urine at the lab; blood and urine at the same visit.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Patient-education step card, soft semi-3D illustration (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "How to give your blood and urine test together". Four rounded cards in a row on soft gray (#f3f4f6), joined by teal (#1a6b72) arrows, each with a large step badge:
Step 1 "No breakfast": a small morning clock and an empty plate with a glass of water.
Step 2 "Pass your first urine at home": a simple bathroom door icon.
Step 3 "Give your second urine at the lab": a clean urine cup.
Step 4 "Give blood at the same visit": a blood tube beside the urine cup.
Caption in navy: "Both samples must be taken together".
Large readable labels. Bottom-right corner: small semi-transparent navy text "© renalcarematters.com". No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the attribution. Spell every word exactly as given; add no other words. Step badges show only the digits 1, 2, 3 and 4.
```
NEGATIVE INSTRUCTIONS: Flat clip-art; faces; nudity or toilet detail; dark backgrounds; serif fonts; tiny labels; gibberish or extra words; numbers other than step badges 1–4; omitting the attribution.
QUALITY CHECK: Four steps in order with exact labels; badges 1–4 only; tasteful bathroom depiction. **Confirm with Dr. Rivero that this matches his laboratories' collection instructions before publishing.**
ALT TEXT: Four steps for a paired test: no breakfast, pass the first urine at home, give the second urine at the lab, and give blood at the same visit.
OG WIDTH: 1792
OG HEIGHT: 1024

---

### P03 — Kidney disease and phosphate warning (patient)

IMAGE NUMBER: P03
SECTION PLACEMENT: `#p-food`, directly under the red safety box (patient figure 03)
FILE NAME: hypophosphatemia-phosphate-wasting-p03-kidney-disease-phosphate-warning.png
ARCHETYPE: Reference card · skill: williamriveromd-simple-figure (reference card)
AUDIENCE: Patients and families
ASPECT RATIO: 16:9
PIXEL DIMENSIONS: 1792 × 1024
VISUAL MIX:
- photorealistic models: none
- 2D infographic: two-column card
- 3D component graphics: soft semi-3D kidney, dialysis chair silhouette, pill bottle, glass of milk
- algorithm/flowchart: none
PURPOSE: Stop CKD and dialysis patients from adding phosphate on their own.
KEY CONCEPTS: Kidney disease or dialysis → usually need less phosphate; never start phosphate foods or pills without the doctor; others follow their own doctor's plan.

COPY-READY IMAGE GENERATOR GPT PROMPT:
```
Clean patient reference card, soft semi-3D illustration (not flat clip-art), Inter font, white (#ffffff) background. Title in bold navy (#0f1e2e): "Low phosphate? First, ask about your kidneys".
Left column, red (#b91c1c) outlined card: a soft kidney and a dialysis chair silhouette; header "Kidney disease or on dialysis"; lines: "Most people need less phosphate, not more", "Do not add phosphate foods or pills on your own", "Ask your doctor or dietitian first".
Right column, green (#1f7a4d) outlined card: a glass of milk and a small unlabeled pill bottle; header "No kidney disease"; lines: "Follow the plan your doctor gives you", "Take phosphate pills only as prescribed".
Bottom-right corner: small semi-transparent navy text "© renalcarematters.com". No journal names, trial names, guideline acronyms, drug brand names, or watermarks other than the attribution. Spell every word exactly as given; add no other words or numbers.
```
NEGATIVE INSTRUCTIONS: Flat clip-art; cartoon faces; dark backgrounds; serif fonts; tiny labels; gibberish or extra words; any numbers; brand names or readable packaging; omitting the attribution.
QUALITY CHECK: Red card on the left, green on the right; every line spelled exactly; no numerals.
ALT TEXT: Reference card: people with kidney disease or on dialysis usually need less phosphate and should not add phosphate foods or pills on their own; people without kidney disease should follow the plan their doctor gives them.
OG WIDTH: 1792
OG HEIGHT: 1024

---

## Part C — Production and wiring checklist

1. **Generate** in the order in A.5. Save each output to `/Users/williamgregoryriveromd/Downloads/Hypophosphatemia/images/` using the exact FILE NAME (PNG).
2. **Proofread** every text-bearing image against its QUALITY CHECK. Reject any image with a misspelled word, an extra word, a brand name, or a wrong number. 006 needs a digit-by-digit check; 004, 005, 007, 010 and 013 need a label-by-label check.
3. **Regenerate** failures with a short correction note added to the same prompt (for example: "Fix: the label must read exactly 'NaPi-2c'"). Save replacements in `images/Corrected/` with the same file name.
4. **Convert** each accepted PNG to a WebP twin (quality ~82), same stem, in the same folder.
5. **Do not wire into the repo yet.** The guide HTML is not built. When it is, place PNG + WebP pairs in the repo's `images/`, reference them with `<picture>` (WebP source + PNG img), give every `<figure>` a `.fig-desc` and `.fig-abbrevs` (CLAUDE.md rule 11), then run `patch_hero_fetchpriority.py`, `patch_hero_fullwidth.py`, `patch_hero_maxwidth.py`, `patch_image_lightbox.py`, `generate_latest_guides.py`, and `generate_latest_calculators.py` (for 015).
6. **Dual-mode wiring:** 001 sits in `figure.hero-figure.mode-patient`; P01–P03 sit inside `mode-patient` sections and need a four-language `fig-desc` (en, tl, ceb, kap spans); clinician figures need an English `fig-desc`. On-image text stays English for every image.
7. **Abbreviations to list in `.fig-abbrevs` and the glossary:** PTH, FGF23, NaPi-2a, NaPi-2c, DKA, FEPO4, TRP, TmP/GFR, 25(OH)D, 1,25(OH)2D, XLH, ADHR, ARHR, HHRH, CRRT, DXA, PET-CT, MRI, CT.

## Part D — Stage 2 manifest rows (`image-manifest.csv`)

```
image_number,section_placement,file_name,archetype,audience,aspect_ratio,width,height,status,alt_text
001,"Hero (patient tab)",hypophosphatemia-phosphate-wasting-vignette-hero.png,"Circular vignette hero v3 — Scaffold C anatomy · F Anatomy · macro three-quarter","Patients and families",1:1,2048,2048,prompted,"Semi-realistic illustration of a kidney with a magnified proximal tubule, small amber phosphate particles slipping past the tubule's gates into the urine, teal hormone capsules nearby and a softly focused vertebra in the background."
002,"<head>",hypophosphatemia-phosphate-wasting-og.png,"OG / social share card","Mixed",1.91:1,1200,630,prompted,"Share card titled 'When Phosphate Leaks: Hypophosphatemia and renal phosphate wasting,' with an illustrated kidney tubule losing small amber phosphate particles."
003,"#md-physiology",hypophosphatemia-phosphate-wasting-01-where-phosphate-lives.png,"Simple figure — proportional pools","Clinicians",16:9,1792,1024,prompted,"Three glass vessels of amber phosphate spheres: a nearly full large vessel beside bone, a medium vessel beside cells, and a tiny vessel beside a blood tube, with a two-way arrow showing that shifts between cells and blood can change the blood level quickly."
004,"#md-physiology",hypophosphatemia-phosphate-wasting-02-proximal-tubule-gate.png,"Biomedical mechanism figure","Clinicians",16:9,1792,1024,prompted,"Mechanism figure: parathyroid hormone and FGF23 with αKlotho remove NaPi-2a and NaPi-2c from the proximal tubule brush border so phosphate is lost in the urine, while FGF23 lowers 1α-hydroxylase and raises 24-hydroxylase, reducing active vitamin D."
005,"#md-doors",hypophosphatemia-phosphate-wasting-03-three-doors.png,"Clinical algorithm — house style","Clinicians",2:3,1024,1536,prompted,"Algorithm: confirm a low phosphate on a repeat fasting sample, then use urine phosphate to choose among shift into cells, too little coming in, or a kidney leak that leads to TmP/GFR and the FGF23 fork."
006,"#md-leak",hypophosphatemia-phosphate-wasting-04-tmp-gfr-worked-example.png,"Simple figure — step sequence with numbers","Clinicians",16:9,1792,1024,prompted,"Worked example: FEPO4 31.9%, TRP 0.681, linear branch, TmP/GFR 0.95 mg/dL, far below the adult range, meaning the kidney is leaking phosphate."
007,"#md-fork",hypophosphatemia-phosphate-wasting-05-fgf23-fork.png,"Clinical algorithm — journal style","Clinicians",2:3,1024,1536,prompted,"Algorithm for a renal phosphate leak: exclude Fanconi syndrome, then sort by PTH, FGF23 and active vitamin D into hyperparathyroidism, FGF23-excess disorders, or HHRH."
008,"#md-tio",hypophosphatemia-phosphate-wasting-06-tio-pathway.png,"Infographic — clinical pathway","Clinicians",16:9,1792,1024,prompted,"Five-step pathway for tumor-induced osteomalacia: suspect, confirm the leak, name the hormone, find the tumor with functional imaging then MRI or CT, and treat by removal, ablation or medicines."
009,"#md-iron",hypophosphatemia-phosphate-wasting-07-iv-iron-fgf23.png,"Simple figure — two-panel comparison","Clinicians",16:9,1792,1024,prompted,"Two panels: ferric carboxymaltose raises FGF23 and a tubule loses phosphate; ferric derisomaltose rarely does; the reason for the difference is still being worked out."
010,"#md-icu",hypophosphatemia-phosphate-wasting-08-crrt-phosphate.png,"Infographic — CVVHDF circuit","Clinicians, ICU and dialysis nurses",16:9,1792,1024,prompted,"CRRT circuit showing phosphate crossing the hemofilter into the effluent, with an inset comparing phosphate-free and phosphate-containing replacement fluid."
011,"#md-icu",hypophosphatemia-phosphate-wasting-09-refeeding-timeline.png,"Simple figure — timeline","Clinicians, dietitians, ICU nurses",16:9,1792,1024,prompted,"Refeeding timeline: insulin drives phosphate, potassium and magnesium into cells, with a day 1 to day 5 risk window and checkpoints for thiamin, early electrolyte checks and replacement."
012,"#md-bone",hypophosphatemia-phosphate-wasting-10-osteomalacia-vs-osteoporosis.png,"Simple figure — side-by-side comparison","Clinicians",16:9,1792,1024,prompted,"Osteoporosis with thin sparse mineralized struts versus osteomalacia with thick unmineralized seams; DXA reads both as low."
013,"#md-kidney",hypophosphatemia-phosphate-wasting-11-proximal-tubulopathy.png,"Biomedical mechanism figure","Clinicians",16:9,1792,1024,prompted,"Generalized proximal tubulopathy: glucose, amino acids, uric acid, bicarbonate and phosphate lost into the urine, for example from tenofovir disoproxil."
014,"#md-kidney",hypophosphatemia-phosphate-wasting-12-post-transplant-sigil.png,"Organ crosstalk sigil","Clinicians",1:1,1024,1024,prompted,"Line-art sigil of parathyroid glands and bone signaling to a transplanted kidney, with phosphate leaving."
015,"calc <head>",calc-hypophosphatemia-workup-og.png,"OG / social share card","Clinicians",1.91:1,1200,630,prompted,"Share card for the Hypophosphatemia Work-up calculator showing a tablet with a simple three-step form."
P01,"#p-why-low",hypophosphatemia-phosphate-wasting-p01-three-reasons.png,"Simple figure — three panels","Patients and families",16:9,1792,1024,prompted,"Three open doors showing why phosphate can drop: it moves into cells, not enough comes in, or the kidneys let too much out."
P02,"#p-tests",hypophosphatemia-phosphate-wasting-p02-paired-sample-steps.png,"Simple figure — step card","Patients and families",16:9,1792,1024,prompted,"Four steps for a paired blood and urine test: no breakfast, first urine at home, second urine at the lab, blood at the same visit."
P03,"#p-food",hypophosphatemia-phosphate-wasting-p03-kidney-disease-phosphate-warning.png,"Reference card","Patients and families",16:9,1792,1024,prompted,"Card warning that people with kidney disease or on dialysis should not add phosphate on their own."
```
