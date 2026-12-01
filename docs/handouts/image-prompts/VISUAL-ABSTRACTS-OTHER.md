# Visual abstracts for the non-diet handouts, December 1, 2026 (Codex handoff)

**Codex: generate each image, save the PNG with the exact FILE NAME into `~/Downloads/Visual Abstracts Other Dec 1/images/`; spell-check every word against the prompt and regenerate on any typo.**

40 figures in total: one visual abstract per handout (25, including the new Know Your CKD Stage), a how-to figure for every log, tracker, form and checklist (11), and three blood pressure figures (posture, devices, device check).

Placement: copy each PNG to `images/handouts/<FILE NAME>`, then rebuild that handout:

- engine handouts: `python3 docs/handouts/clinical_b/apply_engine.py <slug>` then `python3 docs/handouts/engine/build.py --pdf <slug>` (the figure block is in the source already; the engine drops it while the file is missing and shows it once it exists);
- new handouts: `python3 docs/handouts/new/build_new_handouts.py <slug>` (adds a figure page, image 174 mm wide, after page 1 when the file exists, renumbers footers and contents, checks pages, refreshes the thumbnail).

House rules for every image: light background only (white #ffffff or off-white #fafafa; cards #f3f4f6 or #eef6f7), Inter font for every word, American English, navy #0f1e2e text, teal #1a6b72 headings, green #1f7a4d "do", amber #b8860b "ask your team", red #b91c1c "avoid", flat rounded cards with simple line icons (no photographs of real people needed), no paragraph text, attribution `© renalcarematters.com` small, navy, 70% opacity, bottom-right. Never `williamriveromd.com`. Labels ≥ 9 pt at the placed width; ≥ 250 dpi; never upscale smaller art. **Use only the words and numbers given below: they are printed in the handout. Do not add numbers, doses or targets.**

Layout of every visual abstract (one-glance summary): (1) title bar; (2) one-line key message; (3) a row (landscape) or grid (portrait) of icon blocks, each an icon plus its label; (4) three side-by-side cards "DO" (green check), "AVOID" (red cross), "ASK YOUR TEAM" (amber question mark), each holding its one line; (5) a bottom-line strip in light teal (#eef6f7) with navy text.

---

## 1. Your Lab Result Changed: What To Do Next

FILE NAME: images/handouts/va-wgmr-lab-to-action-guide.png
HANDOUT / PLACEMENT: `wgmr-lab-to-action-guide` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Your Lab Result Changed: What To Do Next". Under it, one line in teal (#1a6b72): "Never change a prescription because of one lab number: read it, then act by color.". Then 6 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Potassium high" (icon: flask)
   - "Bicarbonate low" (icon: flask)
   - "ACR worse" (icon: urine cup)
   - "Hemoglobin down" (icon: blood drop)
   - "Phosphorus up" (icon: bone)
   - "Creatinine jumps" (icon: kidney)
Then three cards side by side: green (#1f7a4d) check "DO: Green: routine follow-up"; red (#b91c1c) cross "AVOID: Amber: call your doctor today"; amber (#b8860b) question mark "ASK YOUR TEAM: Red: go to the ER now".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Six labs, one system: bring your results and ask your team what they mean for you". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 2. Move Right, Kidneys Right

FILE NAME: images/handouts/va-wgmr-physical-activity-guide.png
HANDOUT / PLACEMENT: `wgmr-physical-activity-guide` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Move Right, Kidneys Right". Under it, one line in teal (#1a6b72): "Most people with kidney disease can move safely once their team says yes.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "150 minutes a week of moderate activity" (icon: walking person)
   - "Strength work 2 times a week" (icon: dumbbell)
   - "Borg effort 11–13: talk but cannot sing" (icon: speech bubble)
   - "Warm up and cool down" (icon: clock)
Then three cards side by side: green (#1f7a4d) check "DO: Walk, stretch, light weights"; red (#b91c1c) cross "AVOID: Stop if chest pain, dizziness or breathlessness"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask your team before you start".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Start low, go slow, and keep moving on most days". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 3. Typhoon Ready on Dialysis

FILE NAME: images/handouts/va-wgmr-typhoon-disaster-preparedness-dialysis.png
HANDOUT / PLACEMENT: `wgmr-typhoon-disaster-preparedness-dialysis` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Typhoon Ready on Dialysis". Under it, one line in teal (#1a6b72): "Plan your dialysis before the storm arrives.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Watch PAGASA signals" (icon: storm signal)
   - "Pack your go-bag" (icon: backpack)
   - "Call your unit the same day" (icon: phone)
   - "Follow the emergency diet" (icon: bowl)
Then three cards side by side: green (#1f7a4d) check "DO: Keep the go-bag ready all season"; red (#b91c1c) cross "AVOID: Do not skip dialysis if you can reach a unit"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask where to dialyze if your unit closes".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Call first: your dialysis center is your first contact". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 4. Vaccines Protect Kidney Patients

FILE NAME: images/handouts/va-wgmr-viral-infections-vaccinations-ckd.png
HANDOUT / PLACEMENT: `wgmr-viral-infections-vaccinations-ckd` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Vaccines Protect Kidney Patients". Under it, one line in teal (#1a6b72): "Kidney disease weakens the immune response, so vaccines matter more.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Hepatitis B: the number 1 priority vaccine" (icon: shield)
   - "Flu vaccine every year" (icon: calendar)
   - "Pneumococcal vaccine" (icon: lungs)
   - "Vaccinate the household too" (icon: family)
Then three cards side by side: green (#1f7a4d) check "DO: Keep a vaccine record"; red (#b91c1c) cross "AVOID: No live vaccines after a transplant"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask which vaccines you are due for".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Protect yourself and everyone around you". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 5. After AKI: Your 90-Day Recovery Plan

FILE NAME: images/handouts/va-aki-akd-90-day-recovery-planner.png
HANDOUT / PLACEMENT: `aki-akd-90-day-recovery-planner` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "After AKI: Your 90-Day Recovery Plan". Under it, one line in teal (#1a6b72): "Acute kidney injury does not end at discharge.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Know your baseline" (icon: chart)
   - "Repeat blood and urine tests" (icon: flask)
   - "Every medicine has a restart plan" (icon: pill)
   - "Day 90: check function and damage" (icon: calendar)
Then three cards side by side: green (#1f7a4d) check "DO: Keep this planner with you"; red (#b91c1c) cross "AVOID: Do not restart paused medicines on your own"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask who checks your kidneys and when".
Bottom: a full-width light teal (#eef6f7) strip with navy text "0 to 90 days: the recovery window". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 6. Anemia in Kidney Disease

FILE NAME: images/handouts/va-ckd-anemia-kdigo-2026-handout.png
HANDOUT / PLACEMENT: `ckd-anemia-kdigo-2026-handout` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Anemia in Kidney Disease". Under it, one line in teal (#1a6b72): "Damaged kidneys make less of the hormone that tells the body to make red cells.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Tired, short of breath, pale" (icon: person resting)
   - "Check iron first" (icon: flask)
   - "ESA injections when needed" (icon: syringe)
   - "Treatment reviewed regularly" (icon: calendar)
Then three cards side by side: green (#1f7a4d) check "DO: Keep your lab dates"; red (#b91c1c) cross "AVOID: Do not start iron pills on your own"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask what your hemoglobin result means".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Iron and EPO are dosed by your team, not by a chart". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 7. CKD Anemia: Iron Decisions at a Glance

FILE NAME: images/handouts/va-ckd-anemia-kdigo-2026-reference.png
HANDOUT / PLACEMENT: `ckd-anemia-kdigo-2026-reference` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "CKD Anemia: Iron Decisions at a Glance". Under it, one line in teal (#1a6b72): "Starting treatment and continuing it are different decisions.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Find reversible causes" (icon: magnifier)
   - "Iron by population" (icon: flask)
   - "ESA: lowest effective dose" (icon: syringe)
   - "Review every month on HD" (icon: calendar)
Then three cards side by side: green (#1f7a4d) check "DO: Correct iron before escalating the ESA"; red (#b91c1c) cross "AVOID: Do not use an ESA to keep hemoglobin at or above 115 g/L"; amber (#b8860b) question mark "ASK YOUR TEAM: Check reversible causes first".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Individualize: there is no single hemoglobin trigger". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 8. Unit Vaccination Tracker

FILE NAME: images/handouts/va-wgmr-dialysis-vaccination-tracker.png
HANDOUT / PLACEMENT: `wgmr-dialysis-vaccination-tracker` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Unit Vaccination Tracker". Under it, one line in teal (#1a6b72): "Track four vaccines for every eligible patient, every quarter.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Hepatitis B" (icon: shield)
   - "Influenza" (icon: calendar)
   - "Pneumococcal" (icon: lungs)
   - "COVID-19" (icon: virus)
Then three cards side by side: green (#1f7a4d) check "DO: Update the roster every quarter"; red (#b91c1c) cross "AVOID: Do not count ineligible patients in the denominator"; amber (#b8860b) question mark "ASK YOUR TEAM: Target: 90% or more of eligible patients".
Bottom: a full-width light teal (#eef6f7) strip with navy text "The rollup feeds the QAPI Scorecard infection line". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 9. Listening to Our Patients

FILE NAME: images/handouts/va-wgmr-ich-cahps-patient-experience-survey.png
HANDOUT / PLACEMENT: `wgmr-ich-cahps-patient-experience-survey` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Listening to Our Patients". Under it, one line in teal (#1a6b72): "About 5 minutes, anonymous, six experience domains.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Nephrologist communication" (icon: doctor)
   - "Staff communication" (icon: nurse)
   - "Being kept informed" (icon: info)
   - "Global ratings 0–10" (icon: stars)
Then three cards side by side: green (#1f7a4d) check "DO: Offer the survey to every patient"; red (#b91c1c) cross "AVOID: Do not ask staff to fill it in for patients"; amber (#b8860b) question mark "ASK YOUR TEAM: Review results at the QAPI meeting".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Local tracking between official surveys". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 10. Monthly QAPI Data Pack

FILE NAME: images/handouts/va-wgmr-qapi-data-pack-workbook.png
HANDOUT / PLACEMENT: `wgmr-qapi-data-pack-workbook` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Monthly QAPI Data Pack". Under it, one line in teal (#1a6b72): "Collect once at the chair-side, type once into the Scorecard.". Then 5 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Adequacy and dose" (icon: gauge)
   - "Vascular access" (icon: arm)
   - "Anemia and CKD-MBD" (icon: flask)
   - "Infection and water" (icon: droplet)
   - "Outcomes and experience" (icon: chart)
Then three cards side by side: green (#1f7a4d) check "DO: Close the month's charts first"; red (#b91c1c) cross "AVOID: Do not change the denominator between months"; amber (#b8860b) question mark "ASK YOUR TEAM: Bring the pack to the QAPI meeting".
Bottom: a full-width light teal (#eef6f7) strip with navy text "9 domains, 35 fields, about 10 minutes". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 11. Every Complaint Counts

FILE NAME: images/handouts/va-wgmr-qapi-grievance-complaint-log.png
HANDOUT / PLACEMENT: `wgmr-qapi-grievance-complaint-log` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Every Complaint Counts". Under it, one line in teal (#1a6b72): "One form per incident: intake, investigation, resolution.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Intake" (icon: clipboard)
   - "Investigation" (icon: magnifier)
   - "Corrective action" (icon: wrench)
   - "Monthly rolling log" (icon: calendar)
Then three cards side by side: green (#1f7a4d) check "DO: Acknowledge the patient"; red (#b91c1c) cross "AVOID: Never retaliate against a patient who complains"; amber (#b8860b) question mark "ASK YOUR TEAM: Review trends monthly".
Bottom: a full-width light teal (#eef6f7) strip with navy text "The rollup feeds the QAPI Scorecard grievance line". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 12. Two Numbers That Tell Your Kidney Story

FILE NAME: images/handouts/va-wgmr-know-your-ckd-stage.png
HANDOUT / PLACEMENT: `wgmr-know-your-ckd-stage` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Two Numbers That Tell Your Kidney Story". Under it, one line in teal (#1a6b72): "eGFR from a blood test and urine albumin from a urine test, read together.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "eGFR: how well the kidneys filter" (icon: blood drop)
   - "UACR: how much albumin leaks into urine" (icon: urine cup)
   - "Find your box on the chart" (icon: grid)
   - "The color shows your risk" (icon: traffic light)
Then three cards side by side: green (#1f7a4d) check "DO: Get both tests, not just one"; red (#b91c1c) cross "AVOID: Do not judge your stage from a single test"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask your team which box you are in".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Stage needs 2 results at least 3 months apart". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 13. Sick-Day Rules for Your Medicines

FILE NAME: images/handouts/va-wgmr-sick-day-medicine-card.png
HANDOUT / PLACEMENT: `wgmr-sick-day-medicine-card` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Sick-Day Rules for Your Medicines". Under it, one line in teal (#1a6b72): "Vomiting, diarrhea, fever or not eating: some medicines need a pause.". Then 7 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "S: sulfonylureas" (icon: pill)
   - "A: ACE inhibitors" (icon: pill)
   - "D: diuretics" (icon: droplet)
   - "M: metformin" (icon: pill)
   - "A: ARBs" (icon: pill)
   - "N: NSAIDs" (icon: no sign)
   - "S: SGLT2 inhibitors" (icon: pill)
Then three cards side by side: green (#1f7a4d) check "DO: Call your doctor the same day"; red (#b91c1c) cross "AVOID: Never stop insulin; no NSAIDs"; amber (#b8860b) question mark "ASK YOUR TEAM: Restart after 24–48 hours of normal eating and drinking, or as your doctor says".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Make the plan with your doctor before you get sick". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 14. When to Get Emergency Help

FILE NAME: images/handouts/va-wgmr-emergency-red-flag-card.png
HANDOUT / PLACEMENT: `wgmr-emergency-red-flag-card` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "When to Get Emergency Help". Under it, one line in teal (#1a6b72): "Seven signs cannot wait for the next clinic visit.". Then 7 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Severe breathlessness" (icon: lungs)
   - "Chest pain or pressure" (icon: heart)
   - "Fainting" (icon: person falling)
   - "New confusion" (icon: head)
   - "New weakness of face, arm or leg" (icon: arm)
   - "Heavy access bleeding" (icon: drop)
   - "Seizure" (icon: lightning)
Then three cards side by side: green (#1f7a4d) check "DO: Call 911 or go to the ER"; red (#b91c1c) cross "AVOID: Never wait for an online reply"; amber (#b8860b) question mark "ASK YOUR TEAM: Say where, what, when and your kidney treatment".
Bottom: a full-width light teal (#eef6f7) strip with navy text "911: the Philippine emergency hotline". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 15. One List for Every Doctor

FILE NAME: images/handouts/va-wgmr-medication-list-wallet-card.png
HANDOUT / PLACEMENT: `wgmr-medication-list-wallet-card` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "One List for Every Doctor". Under it, one line in teal (#1a6b72): "Write everything you take, and update it at every visit.". Then 5 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Prescription medicines" (icon: pill bottle)
   - "Over-the-counter medicines" (icon: box)
   - "Vitamins and supplements" (icon: capsule)
   - "Herbal remedies" (icon: leaf)
   - "Allergies" (icon: alert)
Then three cards side by side: green (#1f7a4d) check "DO: Use the generic name and the brand"; red (#b91c1c) cross "AVOID: Do not erase a stopped medicine: cross it out and date it"; amber (#b8860b) question mark "ASK YOUR TEAM: Show the list before any new prescription or scan".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Keep the wallet card behind your ID". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 16. Your Fluid and Weight Log

FILE NAME: images/handouts/va-wgmr-fluid-weight-log-dialysis.png
HANDOUT / PLACEMENT: `wgmr-fluid-weight-log-dialysis` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Your Fluid and Weight Log". Under it, one line in teal (#1a6b72): "Your team sets your fluid allowance and target weight.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Weigh before and after dialysis" (icon: scale)
   - "Count every drink" (icon: glass)
   - "Less salt, less thirst" (icon: salt shaker)
   - "Note swelling and breathlessness" (icon: ankle)
Then three cards side by side: green (#1f7a4d) check "DO: Bring the log to every session"; red (#b91c1c) cross "AVOID: Do not go over the allowance your team sets"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask what weight gain is safe for you".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Breathless lying flat: go to the ER now". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 17. Your Access Is Your Lifeline

FILE NAME: images/handouts/va-wgmr-av-fistula-graft-self-care.png
HANDOUT / PLACEMENT: `wgmr-av-fistula-graft-self-care` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Your Access Is Your Lifeline". Under it, one line in teal (#1a6b72): "Look, listen and feel every day, and protect the arm.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Look" (icon: eye)
   - "Listen" (icon: ear)
   - "Feel the buzz" (icon: fingertips)
   - "Protect the arm" (icon: shield)
Then three cards side by side: green (#1f7a4d) check "DO: Check every day"; red (#b91c1c) cross "AVOID: No blood pressure cuffs, needles or IV lines on the access arm"; amber (#b8860b) question mark "ASK YOUR TEAM: Report any change to your team the same day".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Buzz gone or heavy bleeding: go to the ER now". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 18. PD: Clean Hands, Clear Bags

FILE NAME: images/handouts/va-wgmr-pd-exchange-exit-site-log.png
HANDOUT / PLACEMENT: `wgmr-pd-exchange-exit-site-log` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "PD: Clean Hands, Clear Bags". Under it, one line in teal (#1a6b72): "Write down every exchange and check your exit site every day.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Wash hands" (icon: hands)
   - "Check the drain bag" (icon: bag)
   - "Weight and blood pressure" (icon: scale)
   - "Exit-site check" (icon: magnifier)
Then three cards side by side: green (#1f7a4d) check "DO: Bring the log to every visit"; red (#b91c1c) cross "AVOID: Do not throw away a cloudy bag"; amber (#b8860b) question mark "ASK YOUR TEAM: Cloudy bag: call your PD unit now".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Clean technique prevents peritonitis". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 19. Home Blood Pressure the Right Way

FILE NAME: images/handouts/va-wgmr-home-bp-weight-log.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Home Blood Pressure the Right Way". Under it, one line in teal (#1a6b72): "Correct technique matters as much as the number.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Rest 5 minutes, seated" (icon: chair)
   - "Arm supported at heart level" (icon: arm)
   - "Two readings, morning and evening" (icon: sun and moon)
   - "Write them down" (icon: notebook)
Then three cards side by side: green (#1f7a4d) check "DO: Use a validated upper-arm device"; red (#b91c1c) cross "AVOID: No coffee, exercise or smoking for 30 minutes before"; amber (#b8860b) question mark "ASK YOUR TEAM: Your doctor sets your target and reads the trend".
Bottom: a full-width light teal (#eef6f7) strip with navy text "14 days of readings tell the story". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 20. Kidney Alert: Contrast Dye and NSAIDs

FILE NAME: images/handouts/va-wgmr-contrast-nsaid-alert-card.png
HANDOUT / PLACEMENT: `wgmr-contrast-nsaid-alert-card` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Kidney Alert: Contrast Dye and NSAIDs". Under it, one line in teal (#1a6b72): "The test you need should not be skipped: plan it with your kidney team.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Show this card first" (icon: card)
   - "Scan with dye: plan it" (icon: scanner)
   - "Avoid NSAID pain relievers" (icon: no sign)
   - "Ask your pharmacist" (icon: pharmacist)
Then three cards side by side: green (#1f7a4d) check "DO: Tell every doctor, dentist and pharmacist"; red (#b91c1c) cross "AVOID: No ibuprofen or mefenamic acid unless your doctor says so"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask: is my kidney function checked before the scan?".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Planned, not skipped". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 21. Travel on Dialysis

FILE NAME: images/handouts/va-wgmr-travel-transient-dialysis-checklist.png
HANDOUT / PLACEMENT: `wgmr-travel-transient-dialysis-checklist` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Travel on Dialysis". Under it, one line in teal (#1a6b72): "Book dialysis first, everything else second.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Start 6–8 weeks before" (icon: calendar)
   - "PSN endorsement form" (icon: form)
   - "Confirm in writing" (icon: envelope)
   - "Pack medicines" (icon: bag)
Then three cards side by side: green (#1f7a4d) check "DO: Get your nephrologist's clearance"; red (#b91c1c) cross "AVOID: Do not travel without a confirmed unit"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask the receiving unit what tests it needs".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Plan early, confirm everything". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 22. PhilHealth for Dialysis and Transplant

FILE NAME: images/handouts/va-wgmr-philhealth-dialysis-transplant-benefits.png
HANDOUT / PLACEMENT: `wgmr-philhealth-dialysis-transplant-benefits` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "PhilHealth for Dialysis and Transplant". Under it, one line in teal (#1a6b72): "Rules and amounts change: always confirm with PhilHealth.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Hemodialysis: ₱6,350 per session" (icon: chair)
   - "156 sessions a year" (icon: calendar)
   - "Peritoneal dialysis Z benefit" (icon: bag)
   - "Kidney transplant Z benefit" (icon: kidney)
Then three cards side by side: green (#1f7a4d) check "DO: Keep copies of every form"; red (#b91c1c) cross "AVOID: Do not assume last year's amount"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask your center's PhilHealth desk".
Bottom: a full-width light teal (#eef6f7) strip with navy text "As announced, as of December 1, 2026". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 23. Getting Ready for a Kidney Transplant

FILE NAME: images/handouts/va-wgmr-pre-transplant-workup-checklist.png
HANDOUT / PLACEMENT: `wgmr-pre-transplant-workup-checklist` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Getting Ready for a Kidney Transplant". Under it, one line in teal (#1a6b72): "Your transplant center's list comes first.". Then 5 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Matching tests" (icon: dna)
   - "Infection screening" (icon: shield)
   - "Heart check" (icon: heart)
   - "Cancer screening" (icon: magnifier)
   - "Vaccines and dental" (icon: tooth)
Then three cards side by side: green (#1f7a4d) check "DO: Keep every result in one folder"; red (#b91c1c) cross "AVOID: Do not let tests expire while you wait"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask which tests need repeating and when".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Keep your work-up up to date". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 24. Pregnancy and Kidney Disease: Plan Ahead

FILE NAME: images/handouts/va-wgmr-pregnancy-and-ckd.png
HANDOUT / PLACEMENT: `wgmr-pregnancy-and-ckd` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Pregnancy and Kidney Disease: Plan Ahead". Under it, one line in teal (#1a6b72): "Many women with kidney disease have healthy babies; planning makes the biggest difference.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Plan before you try" (icon: calendar)
   - "Review medicines first" (icon: pill)
   - "Low-dose aspirin as prescribed" (icon: tablet)
   - "Close checks during pregnancy" (icon: stethoscope)
Then three cards side by side: green (#1f7a4d) check "DO: Plan with your nephrologist and obstetrician"; red (#b91c1c) cross "AVOID: Do not stop or start medicines on your own"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask which medicines must change before pregnancy".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Plan together, before conception". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 25. Natural Does Not Always Mean Safe

FILE NAME: images/handouts/va-wgmr-herbal-supplement-safety-card.png
HANDOUT / PLACEMENT: `wgmr-herbal-supplement-safety-card` (placed full column width, 174 mm: engine handouts as a figure block right after the contents box on page 1 (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Visual abstract (one-glance summary panel)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean visual-abstract infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout, light rounded cards, simple teal line icons. Top: a navy (#0f1e2e) title bar text "Natural Does Not Always Mean Safe". Under it, one line in teal (#1a6b72): "Show every product you take to your doctor, without fear of judgment.". Then 4 icon blocks in one row (wrap to two rows if needed), each a rounded #eef6f7 card with a line icon and this navy label:
   - "Herbal teas" (icon: cup)
   - "Capsules and powders" (icon: capsule)
   - "Traditional remedies" (icon: leaf)
   - "Products from abroad" (icon: globe)
Then three cards side by side: green (#1f7a4d) check "DO: List everything you take"; red (#b91c1c) cross "AVOID: Do not start anything new before asking"; amber (#b8860b) question mark "ASK YOUR TEAM: Ask: is this registered with the FDA Philippines?".
Bottom: a full-width light teal (#eef6f7) strip with navy text "Your kidneys clear less, so products build up". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark, navy, charcoal or black backgrounds. Inter only; no serif or handwritten type. No words, numbers or doses other than the quoted labels. No AI gibberish text. No photographs of needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable when printed at the placed size; attribution bottom-right.

---

## 26. How to Fill In Your Fluid and Weight Log

FILE NAME: images/handouts/howto-wgmr-fluid-weight-log-dialysis.png
HANDOUT / PLACEMENT: `wgmr-fluid-weight-log-dialysis` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Fill In Your Fluid and Weight Log". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Weigh yourself before and after each session"
   2. "Write the weight your team set as your target"
   3. "Write every drink, including soup and ice"
   4. "Tick if you had swelling or breathlessness"
   5. "Bring the log to your next session"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 27. How to Fill In Your PD Log

FILE NAME: images/handouts/howto-wgmr-pd-exchange-exit-site-log.png
HANDOUT / PLACEMENT: `wgmr-pd-exchange-exit-site-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Fill In Your PD Log". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Wash your hands first"
   2. "Write the bag strength, fill and drain volumes"
   3. "Look at the drain bag: clear or cloudy?"
   4. "Check the exit site every day"
   5. "Cloudy bag: keep it and call your PD unit now"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 28. How to Fill In Your Blood Pressure Log

FILE NAME: images/handouts/howto-wgmr-home-bp-weight-log.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Fill In Your Blood Pressure Log". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Rest 5 minutes, seated"
   2. "Take 2 readings, 1 minute apart"
   3. "Morning before medicines and evening before bed"
   4. "Write every reading, even the high ones"
   5. "Bring the log and the monitor to your visit"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 29. How to Fill In Your Medication List

FILE NAME: images/handouts/howto-wgmr-medication-list-wallet-card.png
HANDOUT / PLACEMENT: `wgmr-medication-list-wallet-card` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Fill In Your Medication List". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Write the generic name and the brand"
   2. "Write the strength on the box"
   3. "Write how you really take it"
   4. "Cross out and date a stopped medicine"
   5. "Show the list at every visit"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 30. How to Use Your Travel Checklist

FILE NAME: images/handouts/howto-wgmr-travel-transient-dialysis-checklist.png
HANDOUT / PLACEMENT: `wgmr-travel-transient-dialysis-checklist` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Use Your Travel Checklist". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Start 6–8 weeks before travel"
   2. "Ask your nephrologist for clearance and the PSN endorsement form"
   3. "Confirm the receiving unit in writing"
   4. "Pack medicines and papers in your hand luggage"
   5. "Tick each item as you finish it"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 31. How to Use Your Pre-Transplant Checklist

FILE NAME: images/handouts/howto-wgmr-pre-transplant-workup-checklist.png
HANDOUT / PLACEMENT: `wgmr-pre-transplant-workup-checklist` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Use Your Pre-Transplant Checklist". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Follow your transplant center's list first"
   2. "Tick each test when it is done"
   3. "Write the date and the result"
   4. "Keep copies in one folder"
   5. "Ask which tests need repeating"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 32. How to Use Your 90-Day Planner

FILE NAME: images/handouts/howto-aki-akd-90-day-recovery-planner.png
HANDOUT / PLACEMENT: `aki-akd-90-day-recovery-planner` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Use Your 90-Day Planner". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Write your baseline with your clinician"
   2. "Record each blood and urine test"
   3. "Write the plan for every medicine"
   4. "Log home weight and blood pressure"
   5. "Bring it to the Day-90 visit"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 33. How to Use the Vaccination Tracker

FILE NAME: images/handouts/howto-wgmr-dialysis-vaccination-tracker.png
HANDOUT / PLACEMENT: `wgmr-dialysis-vaccination-tracker` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Use the Vaccination Tracker". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "One record per patient, filed in the chart"
   2. "One roster row per patient"
   3. "Update every quarter"
   4. "Count eligible patients only"
   5. "Report coverage at the QAPI meeting"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 34. How to Run the Patient Experience Survey

FILE NAME: images/handouts/howto-wgmr-ich-cahps-patient-experience-survey.png
HANDOUT / PLACEMENT: `wgmr-ich-cahps-patient-experience-survey` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Run the Patient Experience Survey". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Offer it to every patient"
   2. "Anonymous: no name needed"
   3. "About 5 minutes"
   4. "Collect in a closed box"
   5. "Review results at the QAPI meeting"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 35. How to Fill In the Monthly Data Pack

FILE NAME: images/handouts/howto-wgmr-qapi-data-pack-workbook.png
HANDOUT / PLACEMENT: `wgmr-qapi-data-pack-workbook` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Fill In the Monthly Data Pack". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "Close the month's charts"
   2. "Fill each domain at the chair-side"
   3. "Type once into the online Scorecard"
   4. "Keep the same denominators each month"
   5. "Bring the pack to the QAPI meeting"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 36. How to Use the Grievance Log

FILE NAME: images/handouts/howto-wgmr-qapi-grievance-complaint-log.png
HANDOUT / PLACEMENT: `wgmr-qapi-grievance-complaint-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: How-to figure (filling in the log, tracker, form or checklist)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Flat, clean step-by-step how-to infographic on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "How to Use the Grievance Log". Then 5 numbered steps, each a teal (#1a6b72) numbered circle, a simple line icon and this navy label:
   1. "One form per incident"
   2. "Intake: what happened and when"
   3. "Investigate and find the cause"
   4. "Record the corrective action"
   5. "Add the case to the monthly log"
Show a small sketch of the blank form with the matching area highlighted beside each step where it helps. Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 37. Taking Your Blood Pressure the Right Way

FILE NAME: images/handouts/bp-posture-home-measurement.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Patient-education figure (blood pressure)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Patient-education figure, on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "Taking Your Blood Pressure the Right Way". Clean, semi-photorealistic annotated illustration of a Filipino adult seated at a small table at home, back against the chair, both feet flat on the floor and legs uncrossed, left forearm resting on the table so the upper arm cuff is at heart level, an automatic upper-arm blood pressure monitor on the table. Thin teal leader lines with short navy labels: "Back supported", "Feet flat, legs uncrossed", "Arm supported at heart level", "Cuff on bare upper arm", "Right cuff size", "No talking", "Rest 5 minutes first". A small boxed note at the bottom: "No caffeine, exercise or smoking for 30 minutes before. Empty your bladder." A second small inset: "On hemodialysis: never on the fistula or graft arm." Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 38. Which Blood Pressure Monitor?

FILE NAME: images/handouts/bp-device-comparison.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Patient-education figure (blood pressure)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Patient-education figure, on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "Which Blood Pressure Monitor?". Clean four-column comparison panel, one rounded card per device with a simple line drawing: 1 "Upper-arm automatic" with a green check badge "Preferred: choose a validated model"; 2 "Wrist" with an amber badge "Only if the upper arm cannot be used; wrist must be at heart level"; 3 "Finger" with a red cross badge "Not recommended"; 4 "Manual cuff with stethoscope" with a teal badge "Needs training; aneroid gauges need calibration". Bottom strip: "Irregular heartbeat? Automatic monitors read the top number better than the bottom number. Tell your doctor." Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 39. Is My Home Monitor Accurate?

FILE NAME: images/handouts/bp-device-check-steps.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Patient-education figure (blood pressure)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Patient-education figure, on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "Is My Home Monitor Accurate?". Clean three-step horizontal flow with numbered teal circles: 1 "Bring your monitor and cuff to the clinic"; 2 "Staff compare it with a manual reading: same arm one after the other, or both arms at the same time"; 3 "Repeat the comparison 3 times; your clinic tells you if the device is accurate". Below, a light card with three small icons: "Check once a year", "Recheck after a drop or a worn cuff", "Replace the batteries". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---

## 40. Your Blood Pressure Category

FILE NAME: images/handouts/bp-categories.png
HANDOUT / PLACEMENT: `wgmr-home-bp-weight-log` (placed full column width, 174 mm: engine handouts as a figure block after the visual abstract (the flow engine repaginates); new handouts on their own figure page right after page 1, 174 mm wide)
IMAGE TYPE: Patient-education figure (blood pressure)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full column, 174 × 116 mm (about 448 dpi from the 2× file)

PROMPT:
Patient-education figure, on a white (#ffffff) background, 3:2 landscape, Inter font throughout. Top: navy (#0f1e2e) title "Your Blood Pressure Category". Clean horizontal four-band chart, each band a rounded card: green "Normal: below 120 and below 80"; yellow "Elevated: 120–129 and below 80"; orange "Stage 1 hypertension: 130–139 or 80–89"; red "Stage 2 hypertension: 140 or more, or 90 or more". Under it a small note: "Office readings. Your doctor sets your target." Source line, small: "2025 AHA/ACC guideline categories". Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: placed at full column, 174 × 116 mm (about 448 dpi from the 2× file); minimum label size 9 pt at that width (text at least 25 px tall at 1536 px wide (9 pt at 174 mm)); no microtext.

NEGATIVE INSTRUCTIONS: No dark backgrounds. Inter only. No words, numbers or doses other than the quoted labels. No AI gibberish text. No needles or blood. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK: every label spelled exactly as quoted; American English; readable at the placed size; attribution bottom-right.

---
