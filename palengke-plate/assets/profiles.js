/* Palengke Plate patients. All six are FICTIONAL. Every target is a DRAFT teaching range for Dr. Rivero's review.
   Units are day totals: k, na, phos in mg (phos is ABSORBED phosphorus: listed x 0.9 additive / 0.5 animal / 0.3 plant),
   fluid in mL from liquid in the foods on the plate only, protein in g. The guideline anchors below were written from memory
   and must be checked against the source documents; fluidNote on each patient: The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.; "teaching value" means no guideline number exists. */
const PROFILES = [
  {
    id: 'ckd3a', name: 'Aling Remedios', age: 58,
    summary: 'CKD stage 3a with type 2 diabetes and hypertension. Potassium is normal on her labs.',
    labs: [['eGFR', '54 mL/min/1.73 m2'], ['Potassium', '4.3 mmol/L'], ['BP', '148/90 mmHg']],
    // Reference body weight 70 kg (fictional).
    targets: {
      k: null,       // DRAFT: no cap. Potassium normal; KDOQI 2020 and KDIGO 2024 give no number, teaching value, not a guideline number.
      phos: 600,     // DRAFT: teaching value for absorbed phosphorus, not a guideline number (KDIGO 2017 CKD-MBD: individualize to the serum level).
      na: 2000,      // DRAFT: KDIGO 2024 CKD, sodium < 2 g/day (< 5 g salt); KDOQI 2020 gives < 2.3 g/day.
      fluid: 900,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 56    // DRAFT: KDIGO 2024 0.8 g/kg/day x 70 kg = 56 g (KDOQI 2020 diabetes range 0.6-0.8 g/kg/day).
    },
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'Sodium comes first. With a normal potassium, fruit and vegetables are not the enemy.',
    contrast: 'For a person with a high potassium, the same plate would need smaller portions of the high-potassium foods.'
  },
  {
    id: 'ckd4k', name: 'Mang Teodoro', age: 64,
    summary: 'CKD stage 4 on a RAAS inhibitor. Potassium is 5.6 mmol/L today.',
    labs: [['eGFR', '24 mL/min/1.73 m2'], ['Potassium', '5.6 mmol/L'], ['Phosphorus', '4.8 mg/dL']],
    // Reference body weight 60 kg (fictional).
    targets: {
      k: 2000,       // DRAFT: teaching value, not a guideline number (KDOQI 2020: adjust potassium to the serum level).
      phos: 500,     // DRAFT: teaching value, not a guideline number (KDIGO 2017 CKD-MBD).
      na: 2000,      // DRAFT: KDIGO 2024 CKD, sodium < 2 g/day.
      fluid: 800,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 48    // DRAFT: KDIGO 2024 0.8 g/kg/day x 60 kg = 48 g.
    },
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'Potassium matters now. Portion size and boiling in plenty of water keep favorite foods on the plate.',
    contrast: 'If his potassium came down, the same foods could return in larger portions.'
  },
  {
    id: 'ckd5p', name: 'Aling Perla', age: 61,
    summary: 'CKD stage 5, not on dialysis. Phosphorus is high.',
    labs: [['eGFR', '9 mL/min/1.73 m2'], ['Phosphorus', '6.2 mg/dL'], ['Potassium', '5.0 mmol/L']],
    // Reference body weight 58 kg (fictional).
    targets: {
      k: 2500,       // DRAFT: teaching value, not a guideline number.
      phos: 450,     // DRAFT: teaching value, not a guideline number (KDIGO 2017 CKD-MBD: lower toward the normal range).
      na: 2000,      // DRAFT: KDIGO 2024 CKD, sodium < 2 g/day.
      fluid: 800,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 35    // DRAFT: KDOQI 2020 0.55-0.60 g/kg/day x 58 kg = 32-35 g (top of range), under supervision.
    },
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'Where phosphorus comes from matters: additives, animal foods and plants are absorbed very differently.',
    contrast: 'On dialysis, her protein target would rise and phosphorus would be managed with the dialysis prescription and binders.'
  },
  {
    id: 'hd', name: 'Mang Ernesto', age: 52,
    summary: 'In-center hemodialysis three times a week, with the long weekend gap ahead.',
    labs: [['Interdialytic gain', '3.1 kg'], ['Potassium', '5.3 mmol/L'], ['Phosphorus', '5.8 mg/dL']],
    // Reference body weight 62 kg (fictional).
    targets: {
      k: 2500,       // DRAFT: teaching value, not a guideline number (KDOQI 2020: adjust to serum potassium).
      phos: 500,     // DRAFT: teaching value, not a guideline number.
      na: 2000,      // DRAFT: KDOQI 2020 sodium < 2.3 g/day; KDIGO 2024 < 2 g/day.
      fluid: 700,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 75    // DRAFT: KDOQI 2020 1.0-1.2 g/kg/day x 62 kg = 62-74 g, set at the top (1.2 g/kg = 74 g, rounded to 75).
    },
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'Sodium drives thirst and fluid drives weight gain between sessions. Protein needs go up.',
    contrast: 'On a short interval, the same plate could carry a little more fluid.'
  },
  {
    id: 'pd', name: 'Aling Cora', age: 47,
    summary: 'Peritoneal dialysis every day. Protein is lost into the dialysate.',
    labs: [['Albumin', '3.3 g/dL'], ['Potassium', '4.2 mmol/L'], ['Phosphorus', '5.4 mg/dL']],
    // Reference body weight 70 kg (fictional).
    targets: {
      k: 3000,       // DRAFT: teaching value, not a guideline number (potassium is often more liberal on PD).
      phos: 550,     // DRAFT: teaching value, not a guideline number.
      na: 2000,      // DRAFT: KDOQI 2020 sodium < 2.3 g/day; KDIGO 2024 < 2 g/day.
      fluid: 800,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 85    // DRAFT: KDOQI 2020 1.0-1.2 g/kg/day x 70 kg = 70-84 g, set at the top (84 g, rounded to 85).
    },
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'Protein is the highest of the six. Potassium is often more liberal; phosphorus still counts.',
    contrast: 'On hemodialysis, her potassium target would be tighter.'
  },
  {
    id: 'ktx', name: 'Ginoo Ramon', age: 44,
    summary: 'Six months after a kidney transplant, taking tacrolimus.',
    labs: [['Creatinine', '1.3 mg/dL'], ['Potassium', '4.6 mmol/L'], ['Tacrolimus trough', '6.5 ng/mL']],
    // Reference body weight 75 kg (fictional).
    targets: {
      k: 3500,       // DRAFT: teaching value, not a guideline number.
      phos: 600,     // DRAFT: teaching value, not a guideline number.
      na: 2000,      // DRAFT: teaching value, KDIGO 2024 CKD sodium < 2 g/day applied to the graft.
      fluid: 900,    // DRAFT: game-balance teaching value, not a fluid prescription; no guideline number; the meter counts liquid in foods only.
      protein: 60    // DRAFT: 0.8 g/kg/day x 75 kg = 60 g, KDIGO 2024 stable CKD value applied to the graft.
    },
    rules: ['noRaw', 'noTacrolimusFruit'], // DRAFT: no raw animal foods (infection risk on immunosuppression); no pummelo or grapefruit (raises tacrolimus level).
    fluidNote: 'The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.',
    lesson: 'New rules after transplant: food safety, no pummelo or grapefruit with tacrolimus, sodium and sugar.',
    contrast: 'Before the transplant, the same raw fish and fruit would not have been a medication problem.'
  }
];
if (typeof module !== 'undefined') module.exports = PROFILES;
