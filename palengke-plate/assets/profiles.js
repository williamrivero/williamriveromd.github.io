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
    contrast: 'For a person with a high potassium, the same plate would need smaller portions of the high-potassium foods.',
    why: {
      k: "Her potassium is in the normal range, so this plate has no potassium limit for her; her care team sets that for each person.",
      phos: "Her kidneys clear less phosphorus than before, so keeping the absorbed amount in range helps protect her bones and blood vessels over time.",
      na: "Sodium holds water and raises blood pressure, which matters for her kidneys and her high blood pressure.",
      fluid: "At this stage her kidneys still remove most fluid, so the fluid meter is a gentle check that soups, ice and juicy fruit add up.",
      protein: "A moderate protein target gives her body what it needs without adding extra waste for her kidneys to clear."
    }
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
    contrast: 'If his potassium came down, the same foods could return in larger portions.',
    why: {
      k: "His blood potassium is high on today's labs, so extra potassium from the plate adds to a level that is already above the usual range.",
      phos: "His phosphorus is on the high side on today's labs, so the absorbed amount on the plate matters more than the listed amount.",
      na: "Sodium holds water and raises blood pressure, which adds strain to kidneys with reduced function.",
      fluid: "As kidney function falls, extra fluid is harder to clear, so soup, ice and juicy fruit are counted.",
      protein: "His protein target is moderate: enough for his body, without adding more waste than his kidneys can clear."
    }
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
    contrast: 'On dialysis, her protein target would rise and phosphorus would be managed with the dialysis prescription and binders.',
    why: {
      k: "With very low kidney function, potassium clears slowly, so the whole day's total matters.",
      phos: "Her phosphorus is high on today's labs, so absorbed phosphorus is the number to watch; additives are absorbed almost fully.",
      na: "Her kidneys remove little sodium, so what she eats tends to stay, along with extra water.",
      fluid: "Her kidneys remove little fluid, so soup, ice and juicy fruit add up.",
      protein: "Her protein target is lower, to limit waste buildup while still feeding her body."
    }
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
    contrast: 'A patient with more urine output or a different dialysis schedule would have a different fluid target.',
    why: {
      k: "Between sessions potassium builds up with little kidney function to clear it, and dialysis removes it only during treatment.",
      phos: "Dialysis removes only part of the phosphorus he eats, so absorbed phosphorus still counts, and additives are absorbed the most.",
      na: "Sodium drives thirst, and thirst drives fluid gain between sessions.",
      fluid: "Fluid taken in between sessions has to be removed during dialysis, so a smaller gain makes treatment easier on his body.",
      protein: "Dialysis removes some protein along with waste, so his protein target is higher than before dialysis."
    }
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
    contrast: 'On hemodialysis, her potassium target would often be tighter.',
    why: {
      k: "People on peritoneal dialysis often have more room for potassium because dialysis runs every day; the amount is set from each person's blood tests.",
      phos: "Peritoneal dialysis removes some phosphorus every day, but not all of it, so absorbed phosphorus still counts.",
      na: "Sodium drives thirst and fluid gain, which the daily exchanges then have to remove.",
      fluid: "Fluid taken in has to be removed by the daily exchanges, so soup, ice and juicy fruit are counted.",
      protein: "Peritoneal dialysis loses some protein into the drained fluid, so her protein target is the highest of the six."
    }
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
    lesson: 'New rules after transplant: food safety with raw foods, sodium and sugar. Pummelo and grapefruit can raise tacrolimus levels, which is why this plate leaves them out.',
    contrast: 'The tacrolimus and immune-suppression reasons behind these rules are specific to transplant.',
    why: {
      k: "A working transplant clears potassium well, but some transplant medicines can raise it, so the total still counts.",
      phos: "The absorbed amount is what the body takes up, so additives count the most even with a working transplant.",
      na: "Sodium raises blood pressure, which matters for the health of the transplanted kidney.",
      fluid: "A working transplant removes fluid well, so the fluid meter is a general check for him.",
      protein: "His protein target is moderate: enough for his body without adding extra waste."
    },
    ruleWhy: {
      noRaw: "This plate has raw animal food ({foods}). After a transplant, medicines that quiet the immune system make raw fish and shellfish a food-safety risk, so this plate scored no stars.",
      noTacrolimusFruit: "This plate has {foods}. Pummelo and grapefruit can raise tacrolimus levels, so a plate with them scores no stars here."
    },
    briefNote: "After a transplant, raw animal foods and pummelo or grapefruit change what a plate does for this patient. You can still add them, and the result will show why."
  }
];
if (typeof module !== 'undefined') module.exports = PROFILES;
