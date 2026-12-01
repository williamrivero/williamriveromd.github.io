# dm-drug-diet-interaction-matrix — v2 (kidney-safe) image prompt

Replaces `images/dm-drug-diet-interaction-matrix.png` (v1) in `guides/filipino-diabetic-diet.html`
(clinician section `#md-drug-diet`). Save the new art with the SAME file name, 1024 × 1536 PNG, then run
`python3 patch_responsive_images.py --guide filipino-diabetic-diet.html` (webp + 800 px copy). Once placed,
remove the "Kidney safety note" alert under the figure and update the `fig-desc` (fluid and potassium wording).

Why v2: v1 tells SGLT2 users "Adequate fluid intake (6–8 glasses/day)" and "Include potassium-rich foods
(munggo, saging saba, leafy greens)". Both are unsafe for readers with CKD or on dialysis, where fluid and
potassium are individual and set by the kidney team.

---

## Prompt (copy-paste)

Create a clean, professional medical infographic, portrait 1024 × 1536 px (2:3), white background, flat
vector illustration style with soft shading, navy (#1f3864) and teal (#1a6b72) headings, green check icons,
amber caution triangles, red risk arrows. All text in American English, sharp and legible, no misspellings.
No brand names, no logos, no photographs of real products, no people's faces.

**Header (top band):** left, a circular navy badge with a medicine bottle marked "Rx" and a plate of Filipino
food (fish, rice, vegetables). Title in two lines: "DIABETES MEDICATION & DIET" (navy) / "INTERACTION MATRIX"
(dark green). Subtitle: "Smart combinations for better blood sugar control and safety." Right, a small
rounded box with a people icon: "FOR PATIENTS & CLINICIANS — Use this guide to align diabetes medications
with Filipino diet patterns. If you have kidney disease, your kidney team sets your fluid and potassium."

**Table:** navy header row with six columns: MEDICATION CLASS · HOW IT WORKS · BEST DIET SYNERGIES (What helps
it work better) · FOOD / NUTRIENT CAUTIONS (Use with care) · POTENTIAL RISKS IF NOT ALIGNED · CLINICAL & DIET
CONSIDERATIONS. Six rows, each with a round colored drug-class icon in the first column and small food
illustrations in the synergy column.

1. **Metformin (Biguanide)** — blue tablet icon.
   - How it works: Decreases liver glucose production and improves insulin sensitivity.
   - Synergies: High-fiber foods (whole grains, legumes, vegetables); Low-GI carbohydrates; Vitamin B12 foods
     (isda, eggs). Illustration: brown rice, vegetables, grilled fish.
   - Cautions: Excess alcohol; Very low-calorie diets.
   - Risks: GI upset (nausea, diarrhea); Vitamin B12 deficiency (long-term); Lactic acidosis (rare; higher
     with alcohol, dehydration, low kidney function).
   - Considerations: Take with meals; Check B12 yearly; "Dose depends on kidney function (eGFR): reduce at
     eGFR 30–45, stop below 30."
2. **Sulfonylureas (e.g., Gliclazide, Glimepiride)** — purple tablet icon.
   - How it works: Increases insulin release from the pancreas.
   - Synergies: Consistent carbohydrate at regular meals; High-fiber vegetables; Pair carbs with protein.
   - Cautions: Skipping meals; Very low-carb diets; Excess alcohol.
   - Risks: Hypoglycemia (low blood sugar); Weight gain.
   - Considerations: Do not skip meals; Monitor blood sugar; Higher low-sugar risk in kidney disease — ask
     your doctor about the dose.
3. **SGLT2 Inhibitors (e.g., Empagliflozin, Dapagliflozin)** — teal kidney icon.
   - How it works: Removes extra glucose through the urine.
   - Synergies: "Fluids: drink to thirst; if you have kidney disease, follow the amount your doctor or kidney
     team advises"; Moderate carbohydrate intake (do not cut rice completely); "Low-potassium Filipino
     vegetables: sayote, upo, pipino, repolyo, sitaw." Illustration: a glass of water beside sayote, upo
     and cucumber slices. NO bananas, NO munggo, NO leafy greens in this row.
   - Cautions: Very low-carb or keto diets (risk of euglycemic DKA); Fasting or skipped meals.
   - Risks: Genital yeast infections; Urinary tract infections; Dehydration, dizziness; Euglycemic DKA (rare).
   - Considerations: "Sick-day rule: pause when you cannot eat or drink (vomiting, diarrhea, fever) and
     call your doctor"; Hold before surgery as advised; Good genital hygiene; Monitor kidney function.
4. **DPP-4 Inhibitors (e.g., Sitagliptin, Linagliptin)** — blue molecule icon.
   - How it works: Increases incretin levels, reduces glucagon.
   - Synergies: Balanced meals with fiber and protein; Low-GI carbohydrates; Healthy fats in small amounts
     (olive oil, nuts).
   - Cautions: No major food interactions; Moderate alcohol.
   - Risks: Low risk of hypoglycemia; Possible mild GI discomfort.
   - Considerations: With or without meals; Some need a lower dose in kidney disease (linagliptin does not).
5. **GLP-1 Receptor Agonists (e.g., Liraglutide, Semaglutide)** — green injection-pen icon.
   - How it works: Slows stomach emptying, increases fullness, lowers glucagon.
   - Synergies: Smaller, balanced meals; High-fiber foods; Lean protein (isda, manok walang balat, tokwa).
   - Cautions: High-fat, very heavy meals (lechon, crispy pata); Excess alcohol.
   - Risks: Nausea, vomiting, fullness; Pancreatitis (rare); Gallbladder issues (rare).
   - Considerations: Eat smaller portions; Avoid very high-fat foods; "Vomiting or diarrhea can dehydrate
     you and strain the kidneys — call your doctor."
6. **Insulin** — orange vial icon.
   - How it works: Replaces or supplements the body's insulin.
   - Synergies: Consistent carbohydrate intake; Protein and fiber at each meal; Regular meal timing.
   - Cautions: Skipping meals; Alcohol on an empty stomach.
   - Risks: Hypoglycemia (low blood sugar); Weight gain.
   - Considerations: Match insulin to meals and activity; Monitor blood sugar; Know the signs of
     hypoglycemia; Needs often fall as kidney function declines.

**Bottom panel, three boxes side by side:**
- Left, teal outline: "FILIPINO DIET PATTERNS THAT WORK WELL WITH DIABETES MEDICATIONS" with five small
  icons: "½ plate non-starchy vegetables" · "Choose whole grains (brown rice, oats)" · "Lean protein (isda,
  manok walang balat, tokwa)" · "Healthy fats in small amounts" · "Water instead of sugary drinks
  (amount as advised if you have kidney disease)".
- Middle, cream: "GENERAL KEY" — green check = Enhances effectiveness or safety; amber triangle = Use with
  caution; red exclamation = May increase side effects.
- Right, light red: "IMPORTANT REMINDERS" — "Never change or stop medicines without medical advice." ·
  "Kidney disease or dialysis? Your kidney team sets your fluid, potassium and doses." · "Monitor regularly
  with your healthcare team."

**Footer band:** left, green: "Good food + the right medication + a healthy lifestyle = better blood sugar
control and long-term health." Right, dark green: "Work with your doctor and a Registered
Nutritionist-Dietitian (RND) for personalized care." Bottom-right corner, small navy text:
"© renalcarematters.com".

**Do not include:** brand names, peso prices, bananas/munggo/leafy greens or any "potassium-rich" advice,
any fixed number of glasses of water, herbal-remedy claims, meal-timing or fasting columns beyond those
listed, British spellings.
