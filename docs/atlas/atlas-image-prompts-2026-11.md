# Nephrology Visual Atlas — Image Audit and GPT Production Pack

**Date:** November 29, 2026 · **Page:** `guides/nephrology-atlas.html` (139 plates)
**Skills applied:** williamriveromd-infographic-generator (Constitution v1.0), williamriveromd-algorithm-generator-skill, dialysis-circuit-schematic, tunneled-dialysis-catheter-path, medical-teaching-standard.

---

## 0. What was already done on the site (no GPT work needed)

| Item | Status |
|---|---|
| Teaching points | All 139 plates now carry 5 labeled teaching points (Big idea · Structure/Mechanism · Why it matters/Evidence · At the bedside · Pitfall), written to the medical-teaching-standard (intuition → physiology → evidence → application; verbs matched to evidence strength; guideline years named). Shown under each image; searchable. |
| Plate descriptions | 54 descriptions corrected (wrong numbers, outdated guidance, mislabeled anatomy, misquoted trials). All British spellings converted to American English. |
| Numbered keys | Plates a39, c29, c30, c31, p23, p24 now show their numbered callouts under a "Key to the figure" heading. |
| Attribution, masked in place | 98 images had "© williamriveromd.com" (or "© 2024 WilliamRiveroMD.com") replaced with "© renalcarematters.com", matched for color, size and position (PNG, WebP and 800-px phone copies). |
| Attribution, added | 4 images with no attribution and a clean corner received "© renalcarematters.com": a4, a12, a37, al6. |
| Already correct | 8 images already read renalcarematters.com: a39, c24, c29, c30, c31, p13, p23, p24. |
| Atlas footer | Now reads "renalcarematters.com · © 2026". |

Everything below needs the image generator.

---

## 1. How to use this pack

There are three kinds of jobs.

1. **EDIT** (Part A and Part C) — upload the current PNG (path given) to ChatGPT image generation **together with the prompt**, and ask for an edited version. These keep the existing layout and change only what is listed. Cheapest and most faithful.
2. **REBUILD** (Part B) — full Constitution v1.0 prompt; generate a new image from scratch. Used where whole panels are wrong.
3. **NEW** (Part D) — plates that fill gaps in the roster.

Universal rules for every job (repeat them if the generator drifts):

- Output **1672 × 941 px landscape** for anatomy/conditions/procedures/landmarks/embryology; **1024 × 1536 portrait** for resuscitation and algorithm plates that are already portrait (match the uploaded file's size for EDIT jobs).
- American English in every label (hemodialysis, anemia, edema, color, center, liter, fiber).
- Attribution footer: **`© renalcarematters.com`** — bottom-right, small, navy #1F3864 (or medium gray #6b7280 on algorithm plates), DM Sans; exact lowercase string, no `www.`, no `https://`, never overlapping content.
- No garbled text, no placeholder text, no prompt text visible in the image.
- Save the result with the **same file name** as the image it replaces (paths given), PNG; I will make the WebP and phone copies and update the cache-busting version on the page.

---

## 2. Audit summary

| Category | Plates | Images needing GPT work | Reason |
|---|---|---|---|
| Anatomy & physiology | 39 | 1 content edit (a13) + 18 attribution-only | a13 "~50× higher UTI" figure is unsupported |
| Conditions | 31 | 1 content edit (c6) + 2 attribution-only | c6 labels renal vein invasion as T3b (it is T3a) |
| Algorithms & maps | 12 | 3 content edits (al2, al5, al12) | Ca×P product, calcium gluconate dose, bicarbonate target |
| Resuscitation | 14 | 4 content edits (rx4, rx5, rx12, rx14) | 2020 targets and energies; 2025 AHA values |
| Procedures | 24 | 5 rebuilds (p8, p9, p17, p18, p20) + 3 attribution-only | Wrong panels pasted from other procedures; catheter size/tip errors |
| Landmark trials | 11 | 3 rebuilds (lm9, lm10, lm11) + 3 edits (lm2, lm7, lm8) + 1 attribution-only | Wrong trial details |
| Embryology | 8 | 2 content edits (e7, e8) + 1 attribution-only | Nephron-number range |
| **Roster gaps** | — | **30 new plates** | See Part D |

---

## Part A — Content EDITS (upload the current image with each prompt)

Shared preamble for every Part A job — paste first:

> Edit the uploaded medical illustration. Keep the layout, colors, typography, drawings and every label that is not listed below exactly as they are. Change only the text or element listed. Render all new text crisply in the same font, size and color as the surrounding labels, spelled exactly as given, in American English. The footer must read exactly "© renalcarematters.com" in the bottom-right corner, small and navy (replace any other attribution). Do not add, remove or move anything else.

### A1 · a13 — Urinary tract, male vs female · `images/urinary-tract-male-female-normal-anatomy-hybrid.png`
- Replace "Anatomic basis for ~50x higher UTI incidence" with: **"Anatomic basis for much higher UTI incidence in women (about half of women have at least one UTI)"**.
- Wherever American spelling differs, correct it.

### A2 · c6 — Renal cell carcinoma, TNM · `images/renal-cell-carcinoma-cross-section-3d.png`
- Every "T3b" attached to **renal vein** invasion becomes **"T3a"**.
- Replace "pT3a (Perinephric Fat invasion) + pT3b (Renal Vein Tumor Thrombus)" with **"pT3a: renal vein or its branches, or perirenal / renal sinus fat · pT3b: vena cava below the diaphragm · pT3c: vena cava above the diaphragm"**.
- Replace "Fuhrman grade" anywhere with **"WHO/ISUP grade"**.

### A3 · al2 — CKD-MBD cascade · `images/ckd-mbd-mechanism-infographic.png`
- Remove every "Ca × P product" label and arrow. Replace the "high Ca × P product" line with **"High phosphate and calcium load"**; replace the "Manage … Ca × P product" box text with **"Judge calcium and phosphate separately and follow trends (KDIGO 2017)"**.
- In the KDIGO targets strip, replace "Phosphate: 2.5–4.5 mg/dL" with **"Phosphate: lower elevated levels toward normal"**, and "Corrected calcium: 8.4–10.2" with **"Calcium: avoid hypercalcemia"**; keep "PTH ~2–9 × upper limit of normal (dialysis)".
- Add a short note near the FGF23 node: **"FGF23 rises first (from CKD G2–G3)"**.

### A4 · al5 — Hyperkalemia algorithm · `images/hyperkalemia-management-algorithm.png`
- "Calcium Gluconate 10%: 10 mL IV over 2–5 min" → **"Calcium gluconate 10%: 30 mL IV over 5–10 min; repeat if ECG changes persist"**.
- "Calcium Chloride 10%: 5–10 mL IV over 2–5 min" → **"Calcium chloride 10%: 10 mL IV via central line"**.
- Under insulin: add **"Use 5 units in kidney failure to limit hypoglycemia · check glucose hourly for 4–6 h"**.
- "Sodium Bicarbonate 50 mEq IV" → **"Sodium bicarbonate only if metabolic acidosis"**.
- Add one caution chip in the elimination row: **"Avoid sodium polystyrene sulfonate in sorbitol (intestinal necrosis)"**.

### A5 · al12 — Metabolic acidosis in CKD · `images/metabolic-acidosis-mechanism.png`
- "(Target serum HCO₃⁻ 22–26 mEq/L)" → **"(KDIGO 2024: prevent HCO₃⁻ staying below 18 mmol/L; do not exceed the normal range)"**.
- If any box claims alkali "slows eGFR decline", change it to **"Kidney benefit unproven in large trials (VALOR-CKD, BiCARB)"**.

### A6 · rx4 — Adult tachycardia with a pulse · `images/acls-adult-tachycardia-algorithm.png`
Replace the energy list ("Narrow regular 50–100 J / Narrow irregular 120–200 J / Wide regular 100 J / Wide irregular 120–200 J") with:
**"Synchronized cardioversion (AHA 2025): atrial fibrillation 200 J · atrial flutter 200 J · narrow regular 100 J · monomorphic VT 100 J — or the device's recommended energy; use maximum if unknown. Polymorphic VT: unsynchronized defibrillation."**

### A7 · rx5 — Adult post-cardiac-arrest care · `images/acls-adult-post-rosc-algorithm.png`
- Every "SpO₂ 92–98%" → **"SpO₂ 90–98%"**.
- "temperature 32–36 °C" / "If comatose: 32–36 °C" → **"If comatose: deliberate temperature control (32–37.5 °C) and prevent fever for at least 72 h"**.
- Add if room allows: **"PaCO₂ 35–45 mmHg · MAP ≥ 65 mmHg"** and **"Multimodal neuroprognostication, no earlier than 72 h after normothermia"**.
- Title footer note: **"AHA 2025"**.

### A8 · rx12 — PALS post-cardiac-arrest care · `images/pals-post-rosc-algorithm.png`
- "SpO₂ 94–98%" → **"SpO₂ 94–99%"**.
- "start targeted temperature management 32–36 °C" / "32–36 °C (if TTM)" → **"Continuous temperature monitoring; prevent fever (≤ 37.5 °C)"**.
- "Perform only in patients who remain comatose after rewarming (if TTM used)" → **"Multimodal, multi-timepoint neuroprognostication (new in 2025)"**.
- Add attribution footer (this image currently has none).

### A9 · rx14 — Dialysis-unit code blue · `images/dialysis-code-blue-acls-algorithm.png`
- "SpO₂ 94–98%" → **"SpO₂ 90–98%"**; "Targeted temperature management" → **"Temperature control; prevent fever"**.
- "Biphasic: 120–200 J" → **"Defibrillate at the device's recommended energy (maximum if unknown)"**.
- Add the step **"Stop UF and blood pump; return blood unless air embolism or contamination suspected"** if not present.
- Add attribution footer (this image currently has none).

### A10 · lm2 — REIN, RENAAL, IDNT · `images/landmark-acei-arb-revolution-rein-renaal-idnt.png`
- "REIN — 1993" → **"REIN — 1997"**.
- Any RENAAL "35% reduction in ESKD" → **"28% reduction in ESKD"**; any "25% heart failure" → **"32% fewer first heart failure hospitalizations"**.
- IDNT: show **"20% vs placebo · 23% vs amlodipine"**.

### A11 · lm7 — FLOW trial · `images/landmark-glp1-kidney-flow-trial.png`
- Both "UACR 200–5,000 mg/g" → **"eGFR 50–75 with UACR > 300 to < 5,000 mg/g, or eGFR 25–< 50 with UACR > 100 to < 5,000 mg/g"**.
- Any "20% ↓MACE" → **"18% ↓MACE (HR 0.82)"**; add **"Only 15.6% on an SGLT2 inhibitor at baseline"** to the background-care box.

### A12 · lm8 — CHOIR, CREATE, TREAT · `images/landmark-anemia-trials-choir-create-treat.png`
- CHOIR: "Darbepoetin alfa to target Hgb 13.5 g/dL" → **"Epoetin alfa to target Hgb 13.5 vs 11.3 g/dL"**.
- CREATE: "Epoetin alfa to target Hgb 13–15 g/dL" → **"Epoetin beta to target Hgb 13–15 vs 10.5–11.5 g/dL"**.
- TREAT stays darbepoetin alfa (13 g/dL vs placebo; stroke HR 1.92).
- Any "KDIGO 2012 target 10–11.5" → **"KDIGO 2026: do not use ESAs to keep Hgb ≥ 11.5 g/dL"**; any "TSAT > 20%, ferritin > 200" → **"Give iron when TSAT ≤ 30% and ferritin ≤ 500 ng/mL"**.

### A13 · e7 and e8 — Nephron number · `images/embryo-stage8-anomaly-failure-map.png` and `images/embryo-stage7-fetal-kidney-mature.png`
- "~700,000 – 1,000,000 nephrons per kidney" (both images) → **"~210,000 – 2.7 million nephrons per kidney (average about 900,000)"**.
- e8 Week 4–6 mesonephros label → **"Week 4–8"**.

---

## Part B — REBUILDS (Constitution v1.0, generate from scratch)

### B1 · p8 — Temporary non-tunneled IJ hemodialysis catheter · save as `images/ijcath-temporary-insertion-v2.png`

```
Hybrid procedural plate, 1672×941 landscape, white background — Ultrasound-guided temporary (non-tunneled) right internal jugular hemodialysis catheter, Seldinger technique.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK
- Right internal jugular vein (IJV) lies lateral and slightly anterior to the common carotid artery in the carotid sheath; on ultrasound the IJV is larger, thin-walled, compressible and expands with Valsalva; the carotid is round, pulsatile, non-compressible.
- Non-tunneled catheter: NO tunnel, NO cuff. The catheter exits the skin directly at the neck venotomy, secured by sutured wings. Dual-lumen, about 11–14 French, RED (arterial, blood out) and BLUE (venous, blood return) limbs with clamps and caps.
- Intravascular path: right IJV → right brachiocephalic vein → superior vena cava; TIP at the cavoatrial junction / lower SVC. Never in the right ventricle, never in an artery.
- Anterior view: patient's right = image left.
- Veins thin-walled blue; arteries thick-walled muted red with circular lumen.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION
Five panels left→right in a row (each ~19% width), plus a bottom strip.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER C: RENDER SPECIFICATIONS
Panel 1 "Position & prepare": supine, slight head-down tilt, head turned slightly to the left; full sterile barrier. Clinical scene — no anatomy through the skin.
Panel 2 "Ultrasound view (transverse)": grayscale ultrasound — compressible oval IJV (anechoic, black) lateral to round pulsatile carotid; needle tip as a bright echogenic dot entering the IJV. Label "IJV (vein — compresses)", "Carotid artery (pulses, does not compress)".
Panel 3 "Needle → guidewire": needle with venous aspiration, J-tip guidewire threaded; callout "Confirm the wire is in the vein on ultrasound BEFORE dilating".
Panel 4 "Dilate → catheter": serial dilator over the wire, then the dual-lumen catheter advanced over the wire; wire removed.
Panel 5 "Tip check": small labeled inset (≤12% of panel, "NOT TO SCALE") of the chest showing the catheter course right IJV → brachiocephalic → SVC with tip at the cavoatrial junction; chest radiograph thumbnail with tip marked.
Bottom strip, four callout chips: "Right IJV first choice" · "Avoid the subclavian vein — causes central stenosis that can ruin future arm fistulas (KDOQI 2019)" · "Remove as soon as possible; convert to a tunneled catheter if dialysis will continue beyond about 1–2 weeks" · "Typical insertion depth: right IJV 12–15 cm, left IJV 15–20 cm".
Every medical term with a plain-English gloss. Attribution footer "© renalcarematters.com" bottom-right, small, navy #1F3864, DM Sans, clear of all content.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Ultrasound grayscale only: vein lumen anechoic black, vessel walls bright; needle bright with reverberation. Chest radiograph grayscale; catheter radiopaque white line.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER E: NEGATIVE CONSTRAINTS
✗ No tunnel, no cuff, no chest-wall exit site (this is the temporary catheter)
✗ No peritoneal dialysis catheter, no abdominal content anywhere
✗ No catheter entering the subclavian vein or carotid artery
✗ No tip in the right ventricle or high SVC
✗ No 7–8 French size label
✗ No red/blue limb colors swapped
✗ No anatomy drawn through opaque skin outside the labeled inset
✗ No mirrored anatomy; no carotid medial-lateral swap
✗ No colored ultrasound or colored radiograph
✗ No garbled labels; no prompt text visible
✗ No missing or altered attribution "© renalcarematters.com"

════════════════════════════════════
CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Netter-style clean anatomy, Daugirdas Handbook of Dialysis, KDOQI 2019 Vascular Access. Palette NAVY #1F3864 · TEAL #1A6B72 · RED #C00000 · BLUE #1F6FC0 · AMBER #C9A84C. DM Sans labels, DM Mono terms. Footer "© renalcarematters.com".

════════════════════════════════════
CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ No tunnel or cuff; catheter exits at the neck — confirmed
□ IJV lateral to carotid on ultrasound; vein compressible — confirmed
□ Wire-in-vein check shown before dilation — confirmed
□ Tip at cavoatrial junction / lower SVC — confirmed
□ Catheter size labeled 11–14 French — confirmed
□ Subclavian shown only as "avoid" — confirmed
□ No PD or abdominal content — confirmed
□ Red = arterial, blue = venous — confirmed
□ Ultrasound and radiograph grayscale — confirmed
□ Inset ≤12% labeled NOT TO SCALE — confirmed
□ No garbled labels; no prompt text visible — confirmed
□ Attribution footer present in bottom-right corner — confirmed
□ Attribution reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Attribution footer legible, navy #1F3864, and not overlapping anatomy or labels — confirmed
```

### B2 · p9 — Tunneled cuffed hemodialysis catheter (right IJV) · save as `images/permcath-tunneled-insertion-v2.png`

```
Hybrid anatomical plate, 1672×941 landscape, white background — Tunneled cuffed hemodialysis catheter via the right internal jugular vein: path, cuff and tip.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER A: ANATOMICAL TRUTH BLOCK
ANATOMY LOCK — CATHETER PATH (follow exactly; overrides style):
Anterior view, so the patient's RIGHT side is on the IMAGE LEFT. The whole catheter is on the patient's right (image left) and never crosses the midline.
1. EXIT SITE: right upper anterior chest wall, below the clavicle, a few finger-breadths lateral to the sternum, above the nipple line. Below it a hub splits into two short external limbs hanging downward — RED clamp and cap (arterial, draws blood out) and BLUE clamp and cap (venous, returns blood).
2. CUFF: a small textured cream-white Dacron cuff band INSIDE the subcutaneous tunnel just above the exit site — under the skin, never outside it.
3. TUNNEL: from the cuff the catheter runs UPWARD beneath the skin of the anterior chest wall in a gentle line, passing OVER (in front of) the medial clavicle in subcutaneous fat — never beneath the clavicle.
4. VENOTOMY AND LOOP: just above the clavicle at the base of the neck it makes ONE smooth gentle U-shaped turn (shepherd's-crook curve, no kink, no sharp angle) and enters the LOW right internal jugular vein, lateral to the common carotid artery.
5. INTRAVASCULAR COURSE: straight DOWN the right internal jugular vein → right brachiocephalic vein → superior vena cava → RIGHT ATRIUM.
6. TIP: upper-to-mid right atrium, on the patient's right side of the heart — not in the right ventricle, not high in the SVC, not in any artery. The venous lumen tip extends slightly beyond the arterial lumen tip.
Central veins in soft translucent blue; arteries faint muted red in the background; catheter smooth white-to-pale-gray silicone, continuous along its whole length.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER B: SPATIAL ORIENTATION
Main panel (62% width, left): ghosted translucent anterior torso, cropped below the chin (no face), heart and great veins visible as a schematic. Right column (38%): three stacked panels.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER C: RENDER SPECIFICATIONS
Main panel numbered markers with plain-English glosses: (1) "Tip in the right atrium (best blood flow)", (2) "Venotomy into the internal jugular vein", (3) "Subcutaneous tunnel (keeps bacteria away from the vein)", (4) "Dacron cuff (anchors the catheter and seals the tunnel against infection)". Label "Schematic — not to scale".
Right panel 1 "Tunneled vs temporary": side-by-side mini icons — tunneled (chest exit, cuff, tip in right atrium) vs non-tunneled (neck exit, no cuff, tip at cavoatrial junction).
Right panel 2 "Why tip position matters": three small tips — high SVC (red ✗ "poor flow, thrombosis"), right atrium (green ✓), right ventricle (red ✗ "arrhythmia").
Right panel 3 "Care and the plan": chips — "Aseptic hub care every session", "Check the exit site every session", "Dysfunction: thrombolytic lock (alteplase) → exchange over wire", "A bridge to a fistula or graft — follow an individualized ESKD Life-Plan (KDOQI 2019)".
Attribution footer "© renalcarematters.com" bottom-right, small, navy #1F3864, DM Sans, clear of content.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER D: IMAGING PHYSICS
Optional fluoroscopy thumbnail: grayscale, catheter radiopaque white, tip at right atrium.

════════════════════════════════════
CONSTITUTION v1.0 — LAYER E: NEGATIVE CONSTRAINTS
Never: mirrored anatomy or catheter on the wrong side for the stated route; catheter passing UNDER the clavicle (subclavian route) or entering the subclavian vein, carotid artery or aorta; right-IJV catheter crossing the midline; exit site in the neck (for a tunneled catheter) or below the nipple / on the abdomen; external cuff, cuff inside the vein, or missing cuff; sharp kink or double loop at the venotomy; tip in the right ventricle, left heart or high SVC; catheter floating outside the veins in the chest; red/blue clamp colors swapped; right atrium drawn on the image right in an anterior view.
✗ No tip labeled at T4–T5 or "SVC–RA junction" for the tunneled catheter (tip is in the right atrium)
✗ No face; no photorealistic patient
✗ No invented tunnel lengths or catheter sizes
✗ No garbled labels; no prompt text visible
✗ No missing or altered attribution "© renalcarematters.com"

════════════════════════════════════
CONSTITUTION v1.0 — LAYER F: STYLE REFERENCE
Netter's Atlas; KDOQI 2019 Vascular Access; Daugirdas. Palette NAVY #1F3864 · BLUE #1F6FC0 · RED #C00000 · TEAL #1A6B72 · GREEN #2E6B3E. DM Sans / DM Mono. Footer "© renalcarematters.com".

════════════════════════════════════
CONSTITUTION v1.0 — LAYER G: QA CHECKLIST
□ Path reads in order: chest-wall exit → cuff inside tunnel → tunnel OVER clavicle → one smooth loop into the LOW IJV → brachiocephalic → SVC → tip in right atrium
□ Right-IJV catheter entirely on image left (patient's right); never crosses midline
□ Cuff under the skin, just inside the exit site
□ Exit site infraclavicular, paramedian, above nipple line
□ Red = arterial, blue = venous limbs, both exiting below the hub
□ Tip in upper-to-mid right atrium, not RV, not high SVC
□ Veins blue and thin-walled; arteries muted and in background
□ No kink at the venotomy loop
□ Tunneled vs temporary comparison correct
□ No garbled labels; no prompt text visible — confirmed
□ Attribution footer present in bottom-right corner — confirmed
□ Attribution reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Attribution footer legible, navy #1F3864, and not overlapping anatomy or labels — confirmed
```

### B3 · p17 — TURBT · save as `images/turbt-transurethral-resection-hybrid-v2.png`

```
Hybrid procedural plate, 1672×941 landscape, white background — Transurethral resection of bladder tumor (TURBT): technique, specimen and staging.

LAYER A — ANATOMICAL TRUTH BLOCK
- Bladder wall layers from lumen outward: urothelium → lamina propria → detrusor muscle (muscularis propria) → perivesical fat. Ureteral orifices at the trigone, posterolateral.
- Resectoscope enters via the urethra; loop electrode (monopolar with glycine or sorbitol irrigation, or bipolar with saline irrigation).
- Staging: Ta (papillary, mucosa only), Tis (flat carcinoma in situ), T1 (lamina propria), T2 (detrusor muscle) — muscle-invasive from T2.
- Male anatomy in the scene panel: prostate surrounds the proximal urethra below the bladder neck.

LAYER B — SPATIAL ORIENTATION
Four panels left→right (25% each) plus a bottom strip.

LAYER C — RENDER SPECIFICATIONS
Panel 1 "Approach": sagittal schematic of the male pelvis — resectoscope through the urethra into the bladder; papillary tumor on the lateral wall; irrigation inflow/outflow arrows.
Panel 2 "Resect with muscle": magnified wall cross-section; loop shaving the tumor down INTO detrusor muscle; label "Include detrusor muscle in the specimen". Optional en bloc inset.
Panel 3 "Stage by depth": wall layer diagram with Ta, Tis, T1, T2 tumors side by side; dashed line "muscle-invasive below this line".
Panel 4 "After resection": chips "Single postoperative intravesical chemotherapy instillation (low-risk tumors)", "BCG for high-risk non-muscle-invasive disease", "Repeat resection if no detrusor in specimen or T1 disease".
Bottom strip: "Painless visible hematuria in an adult → cystoscopy + upper-tract imaging" · "Main risk factor: smoking" · "Obturator nerve reflex with lateral-wall tumors — risk of perforation".
Every term glossed in plain English. Footer "© renalcarematters.com" bottom-right, small, navy, DM Sans.

LAYER D — IMAGING PHYSICS
Cystoscopic view inset (if used): pink mucosa, frond-like papillary tumor; endoscopic color allowed (not radiology).

LAYER E — NEGATIVE CONSTRAINTS
✗ No prostatectomy steps, no robotic ports, no Anderson–Hynes pyeloplasty — this plate is TURBT only
✗ No heading containing "Anderson–Hynes"
✗ No external incision
✗ No tumor resected only superficially when labeled "with muscle"
✗ No staging that calls T1 muscle-invasive
✗ No ureter entering the bladder dome
✗ No garbled labels; no prompt text visible
✗ No missing or altered attribution "© renalcarematters.com"

LAYER F — STYLE REFERENCE
Campbell-Walsh Urology; Hinman's Atlas of Urologic Surgery; AUA/SUO and EAU non-muscle-invasive bladder cancer guidelines. Palette NAVY · TEAL · RED · AMBER. DM Sans / DM Mono.

LAYER G — QA CHECKLIST
□ Every panel is about TURBT — confirmed
□ Resectoscope through urethra, no skin incision — confirmed
□ Detrusor muscle shown in the specimen — confirmed
□ Ta / Tis / T1 / T2 depths correct; T2 = muscle-invasive — confirmed
□ Post-resection options correct — confirmed
□ Ureteral orifices at trigone — confirmed
□ No garbled labels; no prompt text visible — confirmed
□ Attribution footer present in bottom-right corner — confirmed
□ Attribution reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Attribution footer legible, navy #1F3864, and not overlapping anatomy or labels — confirmed
```

### B4 · p18 — Robot-assisted radical prostatectomy · save as `images/robotic-radical-prostatectomy-hybrid-v2.png`

```
Hybrid procedural plate, 1672×941 landscape, white background — Robot-assisted radical prostatectomy (RARP): ports, key steps, nerve sparing, outcomes.

LAYER A — ANATOMICAL TRUTH BLOCK
- Prostate below the bladder neck, surrounding the proximal urethra; seminal vesicles posterior-superior to the prostate; rectum posterior (Denonvilliers fascia between).
- Neurovascular bundles run posterolateral to the prostate at about the 5 and 7 o'clock positions.
- Dorsal venous complex anterior to the prostate.
- Reconstruction: vesicourethral anastomosis (bladder neck to urethral stump) over a urinary catheter.

LAYER B — SPATIAL ORIENTATION
Left 30%: abdomen port map (patient supine, steep head-down). Center 45%: four-step sequence. Right 25%: outcomes.

LAYER C — RENDER SPECIFICATIONS
Port map: camera port at or above the umbilicus; robotic arm ports laterally; one to two assistant ports. Clinical scene — no organs through the skin.
Steps (sagittal pelvic schematics): (1) Develop the space of Retzius, drop the bladder; (2) Divide the bladder neck and dissect the seminal vesicles; (3) Nerve-sparing dissection close to the prostatic capsule, preserving the neurovascular bundles when cancer allows; (4) Vesicourethral anastomosis over a catheter.
Axial inset: prostate with neurovascular bundles at 5 and 7 o'clock, labeled "Nerve sparing protects erectile function".
Outcomes column: "Continence returns over months — pelvic floor exercises help", "Erectile recovery may take up to 2 years", "Watch kidney function: an anastomotic urine leak can raise creatinine (peritoneal reabsorption)", "Robotic vs open: less blood loss and shorter stay; long-term cancer and function outcomes broadly similar".
Glossed labels. Footer "© renalcarematters.com" bottom-right, small, navy, DM Sans.

LAYER D — N/A (schematic).

LAYER E — NEGATIVE CONSTRAINTS
✗ No Anderson–Hynes pyeloplasty, no kidney or ureteropelvic junction panels — this plate is RARP only
✗ No TURBT steps
✗ No neurovascular bundles drawn anterior to the prostate
✗ No seminal vesicles anterior to the bladder
✗ No organs visible through the abdominal skin in the port map
✗ No garbled labels; no prompt text visible
✗ No missing or altered attribution "© renalcarematters.com"

LAYER F — STYLE REFERENCE
Campbell-Walsh Urology; Hinman's Atlas; AUA/EAU prostate cancer guidelines. Palette NAVY · TEAL · RED · GREEN. DM Sans / DM Mono.

LAYER G — QA CHECKLIST
□ All panels are prostatectomy — confirmed
□ Port map plausible; no visible organs — confirmed
□ Neurovascular bundles posterolateral (5 and 7 o'clock) — confirmed
□ Seminal vesicles posterior-superior to prostate — confirmed
□ Anastomosis bladder neck to urethra over catheter — confirmed
□ Outcome statements match the text above — confirmed
□ No garbled labels; no prompt text visible — confirmed
□ Attribution footer present in bottom-right corner — confirmed
□ Attribution reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Attribution footer legible, navy #1F3864, and not overlapping anatomy or labels — confirmed
```

### B5 · p20 — Peritoneal membrane and the three-pore model · save as `images/peritoneal-membrane-layers-hybrid.png`

```
Hybrid mechanism plate, 1672×941 landscape, white background — The peritoneal membrane: layers, three-pore transport, and the peritoneal equilibration test.

LAYER A — TRUTH BLOCK
- Layers from dialysate to blood: dialysate → mesothelium (single cell layer with microvilli) → interstitium (matrix, lymphatics) → capillary endothelium. The CAPILLARY ENDOTHELIUM is the main transport barrier.
- Three pores in the capillary wall: ULTRASMALL (aquaporin-1; water only — sodium sieving early in a hypertonic dwell); SMALL (~4–5 nm radius; urea, creatinine, glucose, electrolytes and most water); LARGE (~20–25 nm, rare; proteins such as albumin).
- Glucose creates an osmotic gradient drawing water into the dialysate; glucose is absorbed over the dwell, so ultrafiltration falls with time. Icodextrin works by colloid osmosis across small pores and sustains ultrafiltration in long dwells.
- PET: 4-hour dialysate-to-plasma creatinine ratio (D/P creatinine). High (fast) transport ≈ 0.81 or more; low (slow) transport at the other end.

LAYER B — SPATIAL ORIENTATION
Left 45%: layered cross-section, dialysate on the left, capillary on the right. Center 30%: three-pore close-up. Right 25%: PET curve and transporter types.

LAYER C — RENDER SPECIFICATIONS
Cross-section labeled with glosses: "Mesothelium (lining cells)", "Interstitium (supporting tissue and lymph vessels)", "Capillary wall (the real barrier)".
Three-pore close-up: three channel icons with what passes: water molecules only (aquaporin-1, labeled "free water"), small solutes + water, proteins (rare). Arrows: solutes from blood → dialysate (diffusion); water blood → dialysate (osmosis/ultrafiltration); lymphatic absorption arrow dialysate → interstitium.
PET panel: D/P creatinine curves over 0–4 h for high, high-average, low-average and low transporters; label high "fast: short dwells / automated PD; poorer ultrafiltration", low "slow: longer dwells; better ultrafiltration".
Bottom chips: "Icodextrin for the long dwell", "Peritonitis and long glucose exposure scar the membrane", "Rare: encapsulating peritoneal sclerosis".
Footer "© renalcarematters.com" bottom-right, small, navy, DM Sans.

LAYER D — N/A.

LAYER E — NEGATIVE CONSTRAINTS
✗ No papillary necrosis, no analgesic nephropathy, no CT urography of the papilla — this plate is the peritoneal membrane only
✗ No statement that caffeine inhibits aquaporin-1
✗ No PET cutoff "0.65"
✗ No mesothelium drawn as the main barrier
✗ No large pores drawn as common
✗ No garbled labels; no prompt text visible
✗ No missing or altered attribution "© renalcarematters.com"

LAYER F — Brenner & Rector; Nolph and Gokal's Textbook of Peritoneal Dialysis; ISPD guidelines. Palette TEAL · NAVY · GREEN · AMBER. DM Sans / DM Mono.

LAYER G — QA CHECKLIST
□ Layer order correct; capillary wall labeled the main barrier — confirmed
□ Three pores sized and labeled correctly — confirmed
□ Diffusion, osmosis and lymphatic arrows in correct directions — confirmed
□ PET high transport ≈ 0.81 or more — confirmed
□ Nothing about papillae or analgesics — confirmed
□ No garbled labels; no prompt text visible — confirmed
□ Attribution footer present in bottom-right corner — confirmed
□ Attribution reads exactly "© renalcarematters.com" (lowercase, no www, no https://) — confirmed
□ Attribution footer legible, navy #1F3864, and not overlapping anatomy or labels — confirmed
```

### B6 · lm9 — HEMO, MPO and EVOLVE · save as `images/landmark-dialysis-trials-hemo-mpo-evolve.png`

```
Landmark-trial plate, 1536×1024 landscape, white background, journal style — "HEMO · MPO · EVOLVE: lessons that shaped hemodialysis".

Three equal columns, each with: trial name + year + journal, population, comparison, primary result (large), one-line lesson. Use ONLY these facts:

HEMO (2002, NEJM) — 1,846 prevalent hemodialysis patients. 2×2 design: higher vs standard dose (spKt/V about 1.71 vs 1.32) AND high- vs low-flux membrane. Result: no survival difference for either comparison. Secondary: possible lower cardiovascular death with high flux in patients on dialysis > 3.7 years. Lesson: "More dose beyond adequacy did not save lives."

MPO (2009, JASN) — 738 incident hemodialysis patients. High-flux vs low-flux membrane. Result: no overall survival difference; survival benefit in patients with serum albumin ≤ 4 g/dL (and in diabetes, post hoc). Lesson: "High flux may help sicker patients."

EVOLVE (2012, NEJM) — 3,883 hemodialysis patients with moderate-to-severe secondary hyperparathyroidism. Cinacalcet vs placebo. Result: primary composite (death, MI, unstable angina, heart failure, peripheral vascular event) HR 0.93 (95% CI 0.85–1.02), not significant; prespecified covariate-adjusted HR 0.88. Lesson: "Better PTH control; survival benefit uncertain."

Bottom band: "Today: minimum delivered spKt/V 1.2 per session, target about 1.4 (KDOQI 2015)".

Style: navy headers, teal accents, small forest plot icon for EVOLVE only. DM Sans / DM Mono. Footer "© renalcarematters.com" bottom-right, small, navy.

Negative: ✗ no nocturnal or frequent hemodialysis trial (that is the Frequent Hemodialysis Network, not MPO or EVOLVE) ✗ no "339 patients" or "1,569 patients" ✗ no numbers other than those given ✗ no garbled text ✗ no prompt text.
QA: □ three trials only, facts exactly as given □ EVOLVE shows both HR 0.93 (unadjusted, NS) and 0.88 (adjusted) □ attribution exact, bottom-right.
```

### B7 · lm10 — ELITE-Symphony and BENEFIT · save as `images/landmark-transplant-milestones-symphony-benefit.png`

```
Landmark-trial plate, 1536×1024 landscape, white background, journal style — "Transplant immunosuppression: ELITE-Symphony and BENEFIT".

Left half — ELITE-Symphony (2007, NEJM): 1,645 de novo kidney transplant recipients, FOUR parallel arms (not factorial), all with mycophenolate mofetil + corticosteroids: (1) standard-dose cyclosporine, no induction; (2) daclizumab + low-dose cyclosporine; (3) daclizumab + low-dose tacrolimus; (4) daclizumab + low-dose sirolimus. Results at 12 months, low-dose tacrolimus arm: eGFR 65.4 mL/min (best), biopsy-proven acute rejection 12.3% (lowest), graft survival 94.2% (best). Lesson: "Low-dose tacrolimus + MMF became standard maintenance."

Right half — BENEFIT (2010, AJT; 7-year results NEJM 2016): 686 randomized to more-intensive belatacept, less-intensive belatacept, or cyclosporine. Better kidney function with belatacept; more early acute rejection; at 7 years 43% lower risk of death or graft loss (HR 0.57). Belatacept US approval 2011. Safety badge: "Contraindicated in EBV-seronegative recipients (PTLD risk)."

Mechanism strip: calcineurin inhibitors block IL-2 transcription; belatacept blocks CD80/86–CD28 costimulation.

Style: navy/teal, two-column, DM Sans / DM Mono. Footer "© renalcarematters.com" bottom-right, small, navy.
Negative: ✗ no MMF-vs-azathioprine trial ✗ no "factorial" wording ✗ no "666 patients" as the randomized number ✗ no other numbers ✗ no garbled text.
QA: □ four arms listed exactly □ numbers exactly as given □ attribution exact.
```

### B8 · lm11 — Hemodiafiltration trials · save as `images/landmark-hdf-trials-contrast-eshol-turkish-convince.png`

```
Landmark-trial plate, 1536×1024 landscape, white background, journal style — "Online hemodiafiltration: CONTRAST, Turkish HDF, ESHOL, CONVINCE".

Four columns in date order. Use ONLY these facts:
CONTRAST (2012) — 714 patients; online HDF vs LOW-flux HD. Primary: no difference in all-cause mortality (HR 0.95). Post hoc: highest convection volume (> ~22 L/session) associated with lower mortality (HR ~0.6). Tag: "Primary negative".
Turkish HDF (2013) — 782 patients; online HDF vs HIGH-flux HD. Primary: no difference. Post hoc: convection > 17.4 L associated with lower all-cause and cardiovascular mortality. Tag: "Primary negative".
ESHOL (2013) — 906 Spanish patients; high-volume HDF vs high-flux HD. All-cause mortality −30%; cardiovascular −33%; infection-related −55%. Tag: "Primary positive".
CONVINCE (2023, NEJM) — 1,360 patients, 61 centers, 8 countries; high-dose HDF (convection ≥ 23 L/session) vs high-flux HD. All-cause mortality HR 0.77 (95% CI 0.65–0.93). Tag: "Primary positive".
Bottom band: "Benefit appears dose-dependent — aim for ≥ 23 L convection per session with ultrapure water and good access · Post hoc volume analyses are prone to confounding (healthier patients achieve higher volumes) · UK H4RT results awaited".
Small inset: convection volume = replacement volume + net ultrafiltration.

Style: navy/teal; DM Sans / DM Mono. Footer "© renalcarematters.com" bottom-right, small, navy.
Negative: ✗ no "46% reduction" for CONTRAST or Turkish ✗ no "widespread adoption as standard" claim ✗ no other numbers ✗ no garbled text.
QA: □ primary-negative vs positive tags correct □ CONVINCE HR 0.77 (0.65–0.93) □ attribution exact.
```

---

## Part C — ATTRIBUTION-ONLY EDITS (25 images)

These images have either no attribution or the old one on a background I could not cleanly mask (photographic texture, gradients, or busy corners). Upload each image with this prompt:

> Edit the uploaded medical illustration. Do not change anything except the attribution. Remove any existing "williamriveromd.com" or "WilliamRiveroMD.com" text completely, restoring the background beneath it. Add a small footer reading exactly "© renalcarematters.com" (all lowercase, no www, no https://) in the position given below, in DM Sans, navy #1F3864 on light backgrounds or light gray #C8D0DE on dark backgrounds, sized to roughly 1% of the image width, clear of every label, arrow and drawing. Keep the image size identical.

| Plate | Title (short) | Where to put the footer |
|---|---|---|
| a1 | Gross Kidney Anatomy — Coronal Cross-Section — `images/kidney-gross-anatomy-2d.png` | bottom-right |
| a3 | Renal Arterial Tree — Hierarchical 2D Schematic — `images/kidney-vascular-supply-2d.png` | bottom-right |
| a9 | Retroperitoneal Relations — Bilateral 3D Spatial Render — `images/kidney-retroperitoneal-3d.png` | bottom-right on the dark background (light gray) |
| a11 | Urinary System — Full Anatomy & Physiology Overview — `images/urinary-system-anatomy-physiology-overview-hybrid.png` | bottom-right |
| a15 | Juxtaglomerular Apparatus — RAAS Trigger & Renin Release — `images/juxtaglomerular-apparatus-detailed-hybrid.png` | replace old text, bottom-right |
| a19 | Urine Acidification — Proximal & Distal Mechanisms — `images/urine-acidification-visual-aid-hybrid.png` | replace old text, bottom-right |
| a21 | MRI Urography — Sequences, Advantages & Clinical Indications — `images/mri-urography-visual-aid.png` | replace old text, bottom-right |
| a25 | Oxygen Sensing — The PHD–HIF–VHL Molecular Switch — `images/kidney-functions-oxygen-sensing.png` | bottom-right |
| a26 | Vitamin D Activation — Renal 1-α-Hydroxylase (Calcitriol Synthesis) — `images/kidney-functions-vitamin-d.png` | bottom-right |
| a27 | Klotho–FGF23 Axis — Phosphate Regulation & Vascular Protection — `images/kidney-functions-klotho-fgf23.png` | bottom-right |
| a28 | Mineral Homeostasis — Calcium & Phosphate Handling Axis — `images/kidney-functions-bone-mineral-axis.png` | bottom-right |
| a29 | Bone Protection — The Skeleton–Kidney Endocrine Conversation — `images/kidney-functions-bone-protection.png` | bottom-right |
| a31 | Magnesium Handling — TAL Paracellular & DCT TRPM6 — `images/kidney-functions-magnesium.png` | bottom-right |
| a32 | Potassium Secretion — Distal Nephron & Cardiac Protection — `images/kidney-functions-potassium-secretion.png` | bottom-right |
| a33 | Water Balance — Vasopressin & Aquaporin Trafficking — `images/kidney-functions-water-balance.png` | bottom-right |
| a35 | Tubular Secretion of Drugs & Toxins — OAT/OCT/P-gp — `images/kidney-functions-tubular-secretion.png` | bottom-right |
| a36 | Immune & Inflammatory Signaling — The Kidney as Immune Organ — `images/kidney-functions-immune.png` | bottom-right |
| a38 | Homeostatic Integration — The Kidney as Master Regulator — `images/kidney-functions-homeostasis.png` | bottom-right |
| c13 | Vesicoureteral Reflux — VUR Grading I–V & Management — `images/vesicoureteral-reflux-grading-hybrid.png` | replace old text, bottom-right |
| c14 | Renal Papilla & Papillary Necrosis — Causes, Staging & Imaging — `images/renal-papilla-papillary-necrosis-hybrid.png` | replace old text in the red banner (white text) |
| p10 | AV Fistula — Creation, Maturation & Cannulation — `images/av-fistula-creation-maturation-v2.png` | replace old text, bottom-right |
| p16 | Laparoscopic Renal Cyst Ablation & Anderson-Hynes Pyeloplasty — `images/laparoscopic-cyst-ablation-pyeloplasty-hybrid-v2.png` | bottom-right |
| p21 | Forearm AVF — Balloon Angioplasty (PTA) for Stenosis — `images/forearm-avf-ballon-angioplasty.png` | bottom-right |
| lm1 | Landmark CKD Progression Trials — MDRD, AASK & SPRINT — `images/landmark-ckd-progression-mdrd-aask-sprint.png` | replace old text, bottom-right |
| e3 | Ureteric Bud Emergence & MM Induction — Week 5–6 — `images/embryo-stage3-ureteric-bud-induction.png` | replace old text, bottom-right |

(rx12, rx14, p17 and p20 also lack a correct footer; their Part A or Part B jobs already add it.)

---

## Part D — ROSTER GAPS: 30 NEW PLATES

Each prompt below inherits the universal rules in Section 1. For Constitution plates, the full seven layers are given in compact form; for algorithm plates, the algorithm-generator style mode is named. Every plate pairs a medical term with a plain-English gloss.

### Anatomy and physiology

**D1 · Diuretic sites of action along the nephron** — file `diuretic-sites-of-action-hybrid.png`
```
Hybrid 2D nephron schematic, 1672×941 landscape, white background — Where each diuretic acts.
LAYER A: Nephron left→right: glomerulus → proximal tubule → descending limb → thick ascending limb (TAL) → distal convoluted tubule (DCT) → connecting tubule → collecting duct. Transporters: proximal tubule SGLT2 and carbonic anhydrase; TAL NKCC2 (Na-K-2Cl) with ROMK; DCT NCC (Na-Cl); collecting duct principal cell ENaC, mineralocorticoid receptor, V2 receptor and aquaporin-2. Loop diuretics act from the LUMEN (they are secreted into the proximal tubule via OATs, bound to albumin in blood).
LAYER B: Nephron across the middle 60% of the height; five drug callout cards above and below pointing to their sites.
LAYER C: Cards — (1) Acetazolamide: carbonic anhydrase, proximal tubule, "~3–5% of filtered sodium"; (2) SGLT2 inhibitors: SGLT2, proximal tubule, "mild natriuresis, glucosuria"; (3) Loop diuretics (furosemide, bumetanide, torsemide): NKCC2, TAL, "up to ~25% of filtered sodium — strongest"; (4) Thiazides (hydrochlorothiazide, chlorthalidone, indapamide): NCC, DCT, "~5%"; (5) Potassium-sparing: amiloride/triamterene block ENaC; spironolactone/eplerenone/finerenone block the mineralocorticoid receptor. Side strip "Sequential nephron blockade": loop + thiazide overcomes distal hypertrophy in diuretic resistance; watch potassium, sodium and magnesium. Glossed labels. Footer "© renalcarematters.com" bottom-right.
LAYER D: N/A.
LAYER E: ✗ no thiazide at TAL ✗ no loop diuretic at DCT ✗ no ENaC in proximal tubule ✗ no vaptans labeled as diuretics acting on sodium (if shown, "aquaretic: V2 receptor") ✗ no garbled text ✗ no prompt text ✗ no missing/altered attribution.
LAYER F: Brenner & Rector; Netter. Palette NAVY · TEAL · GREEN · AMBER · RED. DM Sans / DM Mono.
LAYER G: □ each drug at the correct segment □ transporter names correct □ fractions as given □ loop diuretic reaches lumen by secretion □ attribution exact, bottom-right, navy.
```

**D2 · Estimating GFR — creatinine and cystatin C** — file `egfr-creatinine-cystatin-c-hybrid.png`
```
Hybrid 2D plate, 1672×941, white — How we estimate kidney function.
LAYER A: Creatinine comes from muscle; it is filtered and partly secreted (about 10–15% of excretion is tubular secretion, more at low GFR); trimethoprim, cimetidine and some kinase inhibitors block secretion and raise creatinine without changing GFR. Cystatin C is made by all nucleated cells, filtered freely, not secreted; levels are affected by inflammation, thyroid status and steroids. CKD-EPI 2021 equations (race-free) for creatinine, cystatin C and combined; combined is most accurate.
LAYER B: Three columns: creatinine · cystatin C · decision box.
LAYER C: Column 1 icons: muscle → blood → filtered + secreted; "Low muscle mass (amputation, frailty, cirrhosis) overestimates GFR; high muscle mass, creatine supplements or cooked meat underestimate". Column 2: all cells → blood → filtered only; "Affected by inflammation, thyroid disease, glucocorticoids". Column 3: "Use combined creatinine–cystatin C eGFR (CKD-EPI 2021) when creatinine-based eGFR may be inaccurate or when decisions depend on it — KDIGO 2024"; "Measured GFR (iohexol or iothalamate clearance) when precision is critical"; "Drug dosing: many labels use Cockcroft–Gault creatinine clearance". Footer "© renalcarematters.com".
LAYER E: ✗ no race coefficient ✗ no MDRD equation presented as current ✗ no "creatinine is not secreted" ✗ no garbled text ✗ no missing attribution.
LAYER F: KDIGO 2024 CKD guideline; NKF–ASN Task Force 2021. Palette NAVY · TEAL · AMBER. DM Sans / DM Mono.
LAYER G: □ secretion shown for creatinine only □ confounders listed correctly □ CKD-EPI 2021 race-free □ attribution exact.
```

### Conditions

**D3 · Kidney stones — types and how they form** — file `kidney-stones-types-pathogenesis-hybrid.png`
```
Hybrid plate, 1672×941, white — Kidney stones: five types, why they form, how to prevent them.
LAYER A: Stone types with approximate share: calcium oxalate (most common, ~70–80% of stones contain it), calcium phosphate, uric acid (~5–10%; forms in acidic urine, radiolucent on plain film, visible on CT), struvite (magnesium ammonium phosphate; urease-producing bacteria such as Proteus; alkaline urine; staghorn), cystine (cystinuria; hexagonal crystals). Supersaturation, low urine volume, low citrate, high urinary calcium, oxalate or uric acid drive formation; Randall's plaque at the papilla anchors calcium oxalate stones.
LAYER B: Top row five stone cards; middle a papilla close-up showing Randall's plaque; bottom row prevention.
LAYER C: Each card: photo-style stone, crystal shape, urine pH tendency, imaging appearance (CT: all stones bright except some drug stones such as indinavir). Prevention row: "Fluid for ≥2.5 L urine/day", "Normal calcium diet (low calcium raises oxalate absorption)", "Less sodium and animal protein", "Citrate (potassium citrate) for low citrate or uric acid stones", "Thiazide for high urinary calcium", "Treat infection for struvite". Footer "© renalcarematters.com".
LAYER D: Non-contrast CT: stones >300 HU, bright white with no colored CT; ultrasound: echogenic focus with posterior acoustic shadowing.
LAYER E: ✗ no "restrict dietary calcium" advice ✗ no uric acid stone shown as radiopaque on plain film ✗ no colored CT ✗ no garbled text ✗ no missing attribution.
LAYER F: AUA medical management of kidney stones guideline; Brenner & Rector. Palette AMBER · NAVY · TEAL · GREEN.
LAYER G: □ five types correct □ pH tendencies correct □ prevention statements as given □ CT grayscale; ultrasound shadowing □ attribution exact.
```

**D4 · Rapidly progressive glomerulonephritis — ANCA and anti-GBM** — file `rpgn-anca-anti-gbm-mechanism.png` (use williamriveromd-biomedical-mechanism-figure style)
```
Biomedical mechanism figure, 1672×941, white — Crescentic glomerulonephritis: ANCA vasculitis vs anti-GBM disease.
LAYER A: ANCA vasculitis: ANCA (anti-PR3 or anti-MPO) activate primed neutrophils → degranulation and necrosis of small-vessel walls → pauci-immune (little or no immunofluorescence) necrotizing crescentic GN. Anti-GBM disease: IgG against the α3 chain of type IV collagen (NC1 domain) → LINEAR IgG along the GBM; lungs affected when the alveolar basement membrane is exposed (pulmonary hemorrhage). Crescents = proliferating parietal epithelial cells and macrophages in Bowman's space after capillary wall rupture.
LAYER B: Left organ panel (kidneys + lungs), center dashed magnified glomerulus with crescent, right two IF micrograph-style circles (granular-absent vs linear), bottom flow injury → intervention → benefit.
LAYER C: Bottom flow: "Glomerular capillary rupture → crescent → scarring" → "Glucocorticoids + rituximab or cyclophosphamide (ANCA, KDIGO 2024); plasma exchange + cyclophosphamide + glucocorticoids (anti-GBM)" → "Recovery of kidney function if treated early". Badge: "Double-positive (ANCA + anti-GBM): treat like anti-GBM". Badge: "Emergency — send ANCA, anti-GBM, complements at once". Footer "© renalcarematters.com".
LAYER E: ✗ no granular IgG in anti-GBM ✗ no "plasma exchange for all ANCA" ✗ no garbled text ✗ no missing attribution.
LAYER F: KDIGO 2024 ANCA vasculitis guideline; Jennette & Falk reviews. Muted clinical palette.
LAYER G: □ PR3/MPO and α3(IV) NC1 labels □ linear vs pauci-immune correct □ treatments as given □ attribution exact.
```

**D5 · Minimal change disease** — file `minimal-change-disease-hybrid.png`
```
Hybrid plate, 1672×941, white — Minimal change disease: normal under the light microscope, broken under the electron microscope.
LAYER A: Light microscopy normal glomeruli; immunofluorescence negative; electron microscopy diffuse foot process effacement. Anti-nephrin antibodies identified in a subset (recent studies). Most common cause of nephrotic syndrome in children; ~10–15% in adults. Secondary causes: NSAIDs, Hodgkin lymphoma, lithium. Usually steroid-sensitive.
LAYER B: Three microscope panels (LM, IF, EM) left; clinical course timeline right.
LAYER C: Timeline: "Nephrotic syndrome (sudden edema, very low albumin, heavy proteinuria)" → "Glucocorticoids — most remit within weeks (children faster than adults)" → "Relapses common; frequently relapsing or steroid-dependent disease: rituximab, calcineurin inhibitors or cyclophosphamide". Risk chips: "AKI from hypovolemia or tubular injury", "Thrombosis", "Infection". Footer "© renalcarematters.com".
LAYER D: EM grayscale.
LAYER E: ✗ no immune deposits on EM ✗ no sclerosis on LM ✗ no colored EM ✗ no garbled text ✗ no missing attribution.
LAYER F: KDIGO 2021 GN guideline; Robbins. Palette NAVY · TEAL · AMBER.
LAYER G: □ LM normal, IF negative, EM effacement □ course and treatments as given □ attribution exact.
```

**D6 · Thrombotic microangiopathy — TTP and complement-mediated aHUS** — file `thrombotic-microangiopathy-ttp-ahus.png`
```
Biomedical mechanism figure, 1672×941, white — Thrombotic microangiopathy (TMA): two ways to clot the small vessels.
LAYER A: TMA triad: microangiopathic hemolytic anemia (schistocytes), thrombocytopenia, organ injury. TTP: severe ADAMTS13 deficiency (activity <10%) → ultra-large von Willebrand factor multimers → platelet-rich microthrombi (brain, heart; kidney often mild). Complement-mediated aHUS: uncontrolled alternative complement pathway (factor H, I, MCP variants or anti-factor H antibodies) → endothelial injury, kidney-dominant. STEC-HUS: Shiga toxin after diarrhea.
LAYER B: Left shared triad; center split arteriole panels; right decision.
LAYER C: Decision: "Send ADAMTS13 before plasma" → "<10%: TTP — plasma exchange + glucocorticoids ± caplacizumab, rituximab" / "≥10%, no Shiga toxin, secondary causes excluded: complement-mediated aHUS — C5 inhibitor (eculizumab or ravulizumab)". Secondary causes chip: drugs (calcineurin inhibitors, gemcitabine, VEGF inhibitors), malignant hypertension, pregnancy, infection, scleroderma. PLASMIC score mention optional. Footer "© renalcarematters.com".
LAYER E: ✗ no "TTP is kidney-dominant" ✗ no platelet transfusion as routine ✗ no garbled text ✗ no missing attribution.
LAYER F: KDIGO 2017 controversies conference on aHUS/C3G; ISTH 2020 TTP guidelines.
LAYER G: □ triad □ ADAMTS13 threshold <10% □ treatments as given □ attribution exact.
```

**D7 · Acute interstitial nephritis** — file `acute-interstitial-nephritis-hybrid.png`
```
Hybrid plate, 1672×941, white — Acute interstitial nephritis (AIN).
LAYER A: Interstitial edema and inflammatory infiltrate (lymphocytes, macrophages, eosinophils) with tubulitis; glomeruli spared. Causes: drugs (~70%: proton pump inhibitors, NSAIDs, beta-lactams, sulfonamides, rifampin, immune checkpoint inhibitors), infections, autoimmune (sarcoidosis, Sjögren, TINU, IgG4).
LAYER B: Left histology panel; center causes wheel; right clinical box.
LAYER C: Clinical box: "Classic triad (fever, rash, eosinophilia) is uncommon", "Urine: white cells, white cell casts, mild proteinuria", "Urine eosinophils are unreliable", "Diagnosis by biopsy", "Stop the culprit drug; glucocorticoids may help if no improvement within days (evidence observational)", "Delay in stopping the drug is associated with incomplete recovery". Footer "© renalcarematters.com".
LAYER E: ✗ no "urine eosinophils confirm AIN" ✗ no glomerular crescents ✗ no garbled text ✗ no missing attribution.
LAYER F: Robbins; Perazella reviews. Palette AMBER · NAVY · TEAL.
LAYER G: □ histology correct □ causes as listed □ evidence wording calibrated □ attribution exact.
```

**D8 · Myeloma cast nephropathy and MGRS** — file `myeloma-cast-nephropathy-mgrs.png`
```
Biomedical mechanism figure, 1672×941, white — When light chains injure the kidney.
LAYER A: Free light chains filtered; in the distal tubule they bind uromodulin (Tamm–Horsfall protein) → obstructive casts with giant-cell reaction (cast nephropathy). Other lesions: AL amyloidosis (glomerular, Congo red), light chain deposition disease, proximal tubulopathy (Fanconi). MGRS: monoclonal gammopathy of renal significance — a small clone causing kidney damage.
LAYER B: Organ panel (marrow → blood → kidney), magnified distal tubule with cast, lesion tiles, bottom flow.
LAYER C: Flow: "Light chain cast obstructs tubule" → "Lower light chains fast: bortezomib-based anti-myeloma therapy; fluids; avoid NSAIDs and contrast where possible; correct hypercalcemia" → "Kidney recovery more likely when light chains fall early". Tests chip: "Serum free light chains + serum and urine immunofixation". Footer "© renalcarematters.com".
LAYER E: ✗ no casts in the glomerulus ✗ no "urine dipstick detects light chains" ✗ no garbled text ✗ no missing attribution.
LAYER F: International Myeloma Working Group; Leung MGRS consensus.
LAYER G: □ uromodulin binding in distal tubule □ lesion tiles correct □ attribution exact.
```

**D9 · Hepatorenal syndrome–AKI** — file `hepatorenal-syndrome-aki-mechanism.png` (organ-crosstalk sigil style allowed)
```
Mechanism plate, 1672×941, white — Hepatorenal syndrome (HRS-AKI): a functional kidney failure of cirrhosis.
LAYER A: Portal hypertension → splanchnic vasodilation (nitric oxide) → low effective arterial volume → RAAS, sympathetic and vasopressin activation → intense renal vasoconstriction; kidneys structurally normal. ICA criteria: cirrhosis with ascites; AKI by ICA-AKI criteria; no response after 2 days of diuretic withdrawal and albumin 1 g/kg; no shock, nephrotoxins or structural kidney disease.
LAYER B: Liver → gut vessels → heart/circulation → kidney arrows in a loop; right treatment column.
LAYER C: Treatment: "Stop diuretics and nephrotoxins; give albumin" → "Vasoconstrictor + albumin: terlipressin (CONFIRM trial) or norepinephrine; midodrine + octreotide if others unavailable" → "Definitive: liver transplantation". Caution: "Terlipressin: watch oxygenation — respiratory failure risk with volume overload". Footer "© renalcarematters.com".
LAYER E: ✗ no tubular necrosis drawn as the cause ✗ no garbled text ✗ no missing attribution.
LAYER F: International Club of Ascites 2015/2024 criteria; AASLD.
LAYER G: □ splanchnic vasodilation → renal vasoconstriction chain □ diagnostic criteria as given □ attribution exact.
```

**D10 · Pigment and crystal AKI — rhabdomyolysis and tumor lysis** — file `rhabdomyolysis-tumor-lysis-aki.png`
```
Hybrid plate, 1672×941, white — Rhabdomyolysis and tumor lysis syndrome: two floods the kidney cannot clear.
LAYER A: Rhabdomyolysis: myoglobin filtered → heme-iron oxidative injury, cast formation with acidic urine, vasoconstriction; CK typically >5× normal (risk rises with very high levels); dipstick positive for blood with few red cells. Tumor lysis: release of potassium, phosphate, uric acid; uric acid and calcium phosphate crystals in tubules; hyperkalemia, hyperphosphatemia, hypocalcemia.
LAYER B: Two halves with a shared bottom strip.
LAYER C: Rhabdo prevention: "Early, generous isotonic fluids targeting high urine output; bicarbonate and mannitol not proven". TLS prevention: "Hydration; allopurinol (prevents new uric acid) or rasburicase (breaks down uric acid; contraindicated in G6PD deficiency)". Shared: "Dialysis for refractory hyperkalemia, acidosis, volume overload". Footer "© renalcarematters.com".
LAYER E: ✗ no "bicarbonate proven" ✗ no rasburicase without the G6PD warning ✗ no garbled text ✗ no missing attribution.
LAYER F: Cairo–Bishop TLS definitions; Bosch NEJM rhabdomyolysis review.
LAYER G: □ dipstick-blood/no-RBC clue □ electrolyte pattern of TLS □ G6PD warning □ attribution exact.
```

**D11 · Kidney transplant rejection — Banff patterns** — file `transplant-rejection-banff.png`
```
Hybrid pathology plate, 1672×941, white — Kidney transplant rejection in three patterns.
LAYER A: T cell–mediated rejection: interstitial inflammation and tubulitis (i, t), arteritis (v) in higher grades. Antibody-mediated rejection: donor-specific antibodies (DSA), microvascular inflammation (glomerulitis g, peritubular capillaritis ptc), C4d along peritubular capillaries (may be negative). Chronic active AMR: transplant glomerulopathy (GBM double contours). Hyperacute rejection (preformed antibodies) rare with crossmatching.
LAYER B: Three microscope tiles + one timeline.
LAYER C: Timeline of rising creatinine after transplant with the differential: rejection, calcineurin inhibitor toxicity, obstruction, urine leak, vascular thrombosis, BK virus nephropathy, recurrent disease. Treatment chips: "TCMR: pulse glucocorticoids ± T-cell depletion", "AMR: plasma exchange, IVIG, optimize maintenance; no approved therapy proven to change long-term outcome". Footer "© renalcarematters.com".
LAYER E: ✗ no "C4d required for AMR" ✗ no colored IF misrepresented ✗ no garbled text ✗ no missing attribution.
LAYER F: Banff 2022 classification.
LAYER G: □ lesion codes correct □ differential list complete □ treatment wording calibrated □ attribution exact.
```

### Algorithms (williamriveromd-algorithm-generator-skill)

Use **Style Mode C (renalcarematters.com house style)**, portrait 1024 × 1536, Inter typeface, navy #0f1e2e text, teal #1a6b72 decisions and arrows, green #1f7a4d actions, amber #b8860b cautions; white background; rounded rectangles, diamonds for decisions; footer "© renalcarematters.com" bottom-right in gray #6b7280. Never invent thresholds beyond those given.

**D12 · Hypokalemia** — file `hypokalemia-algorithm.png`
Content: Confirm K⁺ < 3.5 mmol/L; exclude pseudohypokalemia (high white count) → Urgent? (K⁺ < 2.5, ECG changes, weakness, digoxin) → IV KCl with monitoring (max ~10–20 mmol/h via peripheral line per protocol) → Shift (insulin, beta-agonists, alkalosis, refeeding) or loss? → Urine K⁺ (spot K/creatinine: < 13 mmol/g suggests extrarenal loss) → Renal loss: check blood pressure and acid-base → High BP: primary aldosteronism, renin-secreting tumor, Cushing, licorice → Normal/low BP with metabolic alkalosis: vomiting, diuretics, Bartter, Gitelman; with acidosis: RTA types 1 and 2, DKA → Always correct magnesium.

**D13 · Hypernatremia** — file `hypernatremia-algorithm.png`
Content: Na⁺ > 145 mmol/L = water deficit relative to sodium → Assess volume → Hypovolemic (extrarenal or renal losses) → isotonic saline first if unstable, then free water → Euvolemic → urine osmolality: < 300 mOsm/kg = diabetes insipidus (desmopressin test: central vs nephrogenic); > 600 = insensible losses or no access to water → Hypervolemic (hypertonic saline or bicarbonate) → free water + loop diuretic → Correction: chronic (> 48 h) ≤ 10–12 mmol/L per 24 h; water-deficit formula 0.5–0.6 × weight × (Na/140 − 1). Caution chip: "Lithium causes nephrogenic diabetes insipidus".

**D14 · Hypercalcemia** — file `hypercalcemia-algorithm.png`
Content: Confirm with ionized or albumin-corrected calcium → PTH → High/inappropriately normal: primary hyperparathyroidism (check 24-h urine calcium to exclude familial hypocalciuric hypercalcemia), lithium, tertiary hyperparathyroidism → Suppressed PTH: PTHrP (malignancy), 1,25-vitamin D (granulomatous disease, lymphoma), 25-vitamin D (intoxication), myeloma (SPEP, free light chains), thyroid, immobilization, milk-alkali → Severe (> 14 mg/dL or symptomatic): isotonic saline, calcitonin, IV bisphosphonate (dose-adjust/avoid in low GFR) or denosumab; dialysis if kidney failure.

**D15 · Hematuria evaluation** — file `hematuria-evaluation-algorithm.png`
Content: Dipstick positive → microscopy (≥ 3 RBC/hpf) → exclude benign causes (menstruation, exercise, infection — repeat after treatment) → Glomerular features? (dysmorphic RBCs/acanthocytes, RBC casts, proteinuria, rising creatinine) → yes: nephrology (serology, biopsy) → no: urologic risk assessment (AUA/SUFU microhematuria risk strata: age, sex, smoking, degree of hematuria) → cystoscopy + imaging (CT urography for high risk; renal ultrasound for low/intermediate) → Gross hematuria in an adult: always urologic evaluation.

**D16 · Proteinuria and nephrotic syndrome** — file `proteinuria-nephrotic-algorithm.png`
Content: Quantify (ACR or PCR) → transient vs persistent → orthostatic test in young adults → Persistent → A2 vs A3 (≥ 300 mg/g ACR / ≥ 500 mg/g PCR) → Nephrotic syndrome (PCR ≥ 3.5 g/g + albumin < 3.0 g/dL + edema) → workup: diabetes, anti-PLA2R, ANA/complements, hepatitis B/C, HIV, SPEP/free light chains → biopsy unless PLA2R-positive with typical features → supportive care for all: RAAS inhibitor, SGLT2 inhibitor where indicated, diuretic, statin, consider anticoagulation in membranous with very low albumin.

**D17 · Starting kidney replacement therapy in AKI** — file `aki-krt-initiation-algorithm.png`
Content: AKI in ICU → urgent indications? (refractory hyperkalemia, severe acidosis, refractory volume overload, uremic complications, dialyzable toxin) → yes: start KRT → no: watchful waiting with daily reassessment (STARRT-AKI, AKIKI: no benefit from accelerated start; accelerated start raised KRT dependence) → beware excessive delay (AKIKI2) → modality: hemodynamically unstable → CKRT (effluent 20–25 mL/kg/h delivered); stable → intermittent hemodialysis → anticoagulation: regional citrate preferred for CKRT if no contraindication (KDIGO).

**D18 · Diuretic resistance** — file `diuretic-resistance-algorithm.png`
Content: Inadequate natriuresis → check adherence, sodium intake, NSAIDs → spot urine sodium 2 h after loop dose (< 50–70 mmol/L = inadequate response) → double the IV loop dose → add thiazide-type (sequential nephron blockade) or acetazolamide (ADVOR) or SGLT2 inhibitor → consider ultrafiltration or dialysis if refractory. Cautions: hypokalemia, hyponatremia, hypomagnesemia, worsening creatinine during effective decongestion is not a reason to stop.

**D19 · Intradialytic hypotension** — file `intradialytic-hypotension-algorithm.png` (Style Mode A)
Content: Symptoms or SBP fall → stop UF, Trendelenburg, saline bolus per protocol → assess for bleeding, sepsis, arrhythmia, ischemia, air embolism, dialyzer reaction → prevention: reassess dry weight, limit interdialytic weight gain, longer/more frequent sessions, cool dialysate, avoid antihypertensives before dialysis, midodrine; consider blood volume monitoring.

**D20 · PD peritonitis** — file `pd-peritonitis-algorithm.png`
Content: Cloudy effluent or abdominal pain → effluent cell count (WBC > 100/µL, > 50% neutrophils after ≥ 2 h dwell), Gram stain, culture in blood-culture bottles → start empiric intraperitoneal antibiotics covering gram-positive (vancomycin or first-generation cephalosporin) and gram-negative (aminoglycoside or third-generation cephalosporin) organisms → adjust to culture → refractory (no clearing after 5 days of appropriate antibiotics) → remove catheter → fungal peritonitis → remove catheter promptly (ISPD 2022).

**D21 · Catheter-related bloodstream infection in hemodialysis** — file `hd-catheter-bloodstream-infection-algorithm.png`
Content: Fever or rigors on dialysis → blood cultures from catheter and periphery (or dialysis circuit) before antibiotics → empiric vancomycin + gram-negative coverage → unstable, tunnel infection, metastatic infection or persistent bacteremia (> 72 h) → remove catheter → stable, uncomplicated → catheter exchange over wire or salvage with antibiotic lock per organism (avoid salvage for S. aureus, Pseudomonas, Candida) → duration by organism; echocardiography for S. aureus.

### Procedures

**D22 · CKRT modalities — SCUF, CVVH, CVVHD, CVVHDF** — file `ckrt-modalities-comparison.png`
Use the dialysis-circuit-schematic skill as a four-quadrant comparison, one modality per quadrant, each quadrant obeying RULE ZERO (bags, ports and the mechanism inset all agree):
```
Flat 2D medical schematic, 1672×941 landscape — Four CKRT modalities side by side, same machine and filter, different connections.
LAYER A (applies to every quadrant): RED = blood leaving patient (arterial), BLUE = blood returning; blood pump on the red side; blood ENTERS the filter at the BOTTOM END CAP and LEAVES at the TOP END CAP; end caps are for blood only, side ports for fluid only. Replacement fluid (GREEN) tees into the BLOOD line only (pre- OR post-dilution, one route), never a side port. Dialysate (TEAL) enters the UPPER side port and runs countercurrent; effluent (TEAL) leaves the LOWER side port. Air detector is the LAST component before the patient, beside the blue hub; venous pressure gauge at the filter outlet.
Quadrant 1 SCUF: no bags except effluent; upper side port capped; inset "water removal only".
Quadrant 2 CVVH: replacement bag only; upper side port capped "Dialysate port — capped, not used in CVVH"; inset convection arrows crossing the fiber wall outward.
Quadrant 3 CVVHD: dialysate bag only into the upper side port; no replacement; inset countercurrent diffusion.
Quadrant 4 CVVHDF: dialysate (upper side port) AND replacement (blood-line tee); inset countercurrent plus solvent-drag callout.
Bottom caption: "Same machine, same filter. What changes is which port the fluid connects to." KDIGO dose chip: "Deliver 20–25 mL/kg/h effluent (prescribe ~25–30)". Footer "© renalcarematters.com" bottom-right, small, navy, DM Sans.
LAYER E: ✗ no replacement fluid into a side port ✗ no dialysate bag in SCUF or CVVH ✗ no blood line touching a filter side wall ✗ no blood pump on the blue side ✗ no air detector before the venous gauge ✗ no green line replacing any stretch of blood line ✗ no garbled labels ✗ no missing attribution.
LAYER G: □ each quadrant's bags match its mechanism inset □ ends = blood, sides = fluid in all four □ air detector last □ attribution exact.
```
(Attach the skill's `catheter-hub-connection-reference.png` when generating.)

**D23 · Cannulation techniques — rope ladder, buttonhole, area puncture** — file `avf-cannulation-techniques.png`
```
Hybrid plate, 1672×941, white — Three ways to needle a fistula.
LAYER A: Rope ladder: sites rotated along the whole usable length, about 2 cm or more apart. Buttonhole: same site and angle each session through a healed track, blunt needles. Area puncture: repeated needling in a small zone → aneurysm. Arterial needle points toward or away from the anastomosis per unit policy; venous needle points toward the heart, downstream.
LAYER B: Three forearm fistula panels side by side; bottom comparison table.
LAYER C: Table rows: aneurysm risk (rope ladder lower; area puncture highest), infection risk (buttonhole higher — strict aseptic scab removal), pain (buttonhole may be less), best for (rope ladder: most patients; buttonhole: selected patients, self-cannulation, short segments). Footer "© renalcarematters.com".
LAYER E: ✗ no venous needle pointing toward the hand ✗ no claim that buttonhole has fewer infections ✗ no garbled text ✗ no missing attribution.
LAYER F: KDOQI 2019 Vascular Access. 
LAYER G: □ needle directions □ risk comparisons calibrated □ attribution exact.
```

### Landmark trials (journal style; use only the numbers given)

**D24 · Timing of KRT in AKI — STARRT-AKI, AKIKI, AKIKI2, IDEAL-ICU** — file `landmark-aki-krt-timing.png`
AKIKI (2016, NEJM): 620 ICU patients; early vs delayed; 60-day mortality 48.5% vs 49.7%; 49% of the delayed group never needed KRT. IDEAL-ICU (2018, NEJM): 488 with septic shock; 90-day mortality 58% vs 54%; stopped for futility. STARRT-AKI (2020, NEJM): 3,019 patients; 90-day mortality 43.9% vs 43.7%; KRT dependence at 90 days 10.4% vs 6.0% (worse with accelerated start). AKIKI2 (2021, Lancet): 278 randomized; a more-delayed strategy gave no benefit and was associated with harm. Bottom line band: "Start for urgent indications; watchful waiting is safe, but do not wait indefinitely."

**D25 · IgA nephropathy trials — TESTING, NefIgArd, PROTECT** — file `landmark-igan-trials.png`
TESTING (2022, JAMA): 503 patients; oral methylprednisolone reduced the kidney composite (HR 0.53) with more serious adverse events, mainly infections; reduced-dose regimen with Pneumocystis prophylaxis. NefIgArd (2023, Lancet): targeted-release budesonide 9 months; eGFR better by about 5 mL/min/1.73 m² over 2 years vs placebo. PROTECT (2023, Lancet): sparsentan vs irbesartan, 404 patients; proteinuria fell 49.8% vs 15.1% at 36 weeks; total eGFR slope difference not statistically significant. Band: "KDIGO 2025 goal: proteinuria < 0.5 g/day (ideally < 0.3)."

**D26 · Lupus nephritis trials — BLISS-LN, AURORA 1, REGENCY** — file `landmark-lupus-nephritis-trials.png`
BLISS-LN (2020, NEJM): 448 patients; belimumab added to standard therapy; primary efficacy renal response 43% vs 32% at week 104. AURORA 1 (2021, Lancet): 357 patients; voclosporin added to mycophenolate + low-dose steroids; complete renal response 41% vs 23% at 52 weeks. REGENCY (2025, NEJM): 271 patients; obinutuzumab added to standard therapy; complete renal response 46.4% vs 33.1% at week 76; US approval October 2025. Band: "KDIGO 2024: glucocorticoids + mycophenolate or low-dose cyclophosphamide; consider add-on belimumab or a calcineurin inhibitor; hydroxychloroquine for all."

**D27 · Renovascular disease — ASTRAL and CORAL** — file `landmark-renovascular-trials.png`
ASTRAL (2009, NEJM): 806 patients; stenting + medical therapy vs medical therapy; no difference in kidney function decline, blood pressure, events or death. CORAL (2014, NEJM): 947 patients; stenting added nothing to medical therapy for cardiovascular and kidney events. Band: "Consider revascularization only for flash pulmonary edema, rapidly declining function, or resistant hypertension with significant stenosis; fibromuscular dysplasia responds to angioplasty."

**D28 · Fluids and contrast — SMART and PRESERVE** — file `landmark-fluids-contrast-trials.png`
SMART (2018, NEJM): 15,802 ICU adults; balanced crystalloids vs saline; major adverse kidney events within 30 days 14.3% vs 15.4%. PRESERVE (2018, NEJM): 5,177 patients undergoing angiography; sodium bicarbonate vs saline and acetylcysteine vs placebo; no difference in death, dialysis or persistent kidney decline. Band: "Prefer balanced crystalloids; for contrast, isotonic fluid for high-risk patients — no bicarbonate, no acetylcysteine."

**D29 · Membranous nephropathy and advanced CKD — MENTOR and STOP-ACEi** — file `landmark-mentor-stopacei.png`
MENTOR (2019, NEJM): 130 patients; rituximab vs cyclosporine; complete or partial remission at 24 months 60% vs 20%. STOP-ACEi (2022, NEJM): 411 patients with eGFR < 30; stopping RAAS inhibitors did not change eGFR at 3 years. Band: "Use anti-PLA2R titers to follow membranous nephropathy; do not routinely stop ACE inhibitors or ARBs in advanced CKD."

**D30 · Intravenous iron in hemodialysis — PIVOTAL** — file `landmark-pivotal-iv-iron.png`
PIVOTAL (2019, NEJM): 2,141 incident hemodialysis patients; proactive high-dose IV iron sucrose vs reactive low-dose; noninferior and superior for the composite of death, MI, stroke or heart failure hospitalization (HR 0.85); lower ESA doses and fewer transfusions; no increase in infections. Band: "KDIGO 2026: correct iron deficiency before and during ESA therapy."

For D24–D30 use this shared style: journal landmark plate, 1536 × 1024 landscape, white background, one column per trial (name · year · journal · population · comparison · primary result in large type · one-line lesson), navy headers, teal accents, Inter/DM Sans, no numbers other than those given, no logos, no garbled text, footer "© renalcarematters.com" bottom-right in small navy text.

---

## 3. After the images come back

Drop the finished PNGs into a folder I can reach (or attach them). I will:
1. check each image against its QA list (and OCR the attribution);
2. make WebP and 800-px phone copies;
3. add the 30 new plates to the atlas with descriptions and teaching points in the same format;
4. bump the image version on the page so browsers fetch the new files.
