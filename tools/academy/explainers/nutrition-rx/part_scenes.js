/* ---------- Scenes, one per script line (Dec 13 2026). Fictional sample patient: woman, 58, hemodialysis Mon/Wed/Fri,
   dry weight 54 kg, diabetes, K 5.6, P 6.1 mg/dL, Cebuano/Visayan cuisine (capture.py). Reel titles = KICK. ---------- */
var KICK = ['CKD Nutrition Calculator & Meal Planner', 'Step 1 · The patient profile', 'Step 1 · Activity, urine and labs', 'Protein strategy',
  'Clinical modifiers and allergies', 'Step 2 · 19 cuisines', 'Step 2 · Meal plan setup', 'Daily targets', 'Minerals and electrolytes',
  'Diet Prescription Summary', 'The 7-day meal plan', 'Swap, New week, cautions', 'Step 3 · Sign and print', 'Where to find it'];
var scenes = [
  S('hero', [], { pan: true }),
  S('form', [['wt', 'Enter the weight'], ['ht', 'then height'], ['age', 'age,'], ['sex', 'sex,'], ['stage', 'kidney status']]),
  S('form', [['act', 'activity level'], ['uo', 'urine output'], ['labs', 'serum potassium']], { from: [0, 300] }),
  S('pstrat', [['kdigo', 'the standard', 'notap'], ['low', 'a low or very', 'notap'], ['dm', 'the diabetes range', 'notap']], { rw: true }),
  S('mods', [['dm', 'like diabetes'], ['hk', 'high potassium'], ['allergy', 'food allergies', 'notap'], ['veg', 'vegetarian']]),
  S('cuisine', [['ph', 'Filipino is', 'notap'], ['regional', 'eight regional', 'notap'], ['ilocano', 'from Ilocano', 'notap'], ['moro', 'Mindanao Muslim', 'notap'], ['intl', 'international', 'notap'], ['thai', 'Thai, Vietnamese', 'notap']], { fit: true }),
  S('setup', [['hd', 'dialysis days'], ['session', 'session time'], ['budget', 'food budget'], ['texture', 'food texture'], ['calc', 'Calculate My']]),
  S('macro', [['prot', 'Her protein', 'notap'], ['fluid', 'fluid allowance', 'notap']], { rw: true }),
  S('minerals', [['k', 'potassium of', 'notap'], ['p', 'phosphorus of', 'notap']], { rw: true }),
  S('dietrx', [['grid', 'energy, protein', 'notap'], ['notes', 'key dietary', 'notap']], { rw: true }),
  S('mpday', [['dialysis', 'dialysis days get', 'notap'], ['totals', 'its own totals', 'notap']], { rw: true }),
  S('mphow', [['swap', 'Tap Swap', 'notap'], ['new', 'New week'], ['caut', 'kidney cautions', 'notap']], { rw: true }),
  S('sign', [['who', 'validating clinician', 'notap'], ['rem', 'any orders', 'notap'], ['pdf', 'download the PDF']], { rw: true, then: [['rxpdf', 'with the prescription', [], true, false, 'Daily Nutrition Prescription (PDF)'], ['rxpdf2', 'and the meal plan', [], true, false, 'Daily Nutrition Prescription (PDF)']] }),
  menuScene('ASSESS', [['Drug Index', 'Philippine drug monographs'], ['Renal Rx Check', 'Renal dose & safety before you prescribe'], ['Calculators', 'Clinical calculators'], ['Lab Interpreter', 'Read a lab report: typed values, PDF or photo'], ['Nutrition Tools', 'Diet prescription, recipes and food labels']],
    'Nutrition Tools', 'under Assess', 'then Nutrition Tools', ['Nutrition Calculator & Meal Planner', 'Recipe Analyzer', 'Food Label Scanner'])
];
