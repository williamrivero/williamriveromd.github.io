/* ---------- Nutrition Tools explainer scenes (Dec 8 2026, Dr. Rivero: "an animated explainer video for these adjusted/rebuilt
   tools"). Female guide in teal scrubs, Lessac voice. Real screens of the Nutrition Prescription Calculator, Recipe Analyzer and
   Food Label Scanner for one made-up CKD G3b patient with diabetes (capture.py); the recipe is the tool's own sinigang example
   and the label its own made-up instant noodles sample. ---------- */
var scenes = [
  S('hero', []),
  S('form', [['wt', 'Enter weight'], ['stage', 'the CKD stage'], ['labs', 'serum potassium']]),
  S('form', [['pstrat', 'the protein strategy']], { then: ['mods', 'Tick the clinical'] }),
  S('dietrx', [], { pan: true }),
  S('minerals', [['k', 'serum potassium of', 'notap'], ['p', 'the high phosphorus', 'notap']]),
  S('mealplan', [], { then: ['rxpdf', 'and a PDF'] }),
  S('rprof', [['who', 'the same patient', 'notap']]),
  S('ring', [['ing', 'list the ingredients'], ['ex', 'try an example'], ['leach', 'leached'], ['go', 'Analyze recipe']]),
  S('rout', [['verdict', 'a verdict', 'notap'], ['na', 'sodium is above', 'notap'], ['nc', 'at least', 'notap']]),
  S('rhelp', []),
  S('lstart', [['drop', 'photograph the'], ['cam', 'choose a photo']]),
  S('lfields', [['k', 'A box the label', 'notap'], ['ingl', 'unknown, never', 'notap']]),
  S('lout', [['verdict', 'not a good fit', 'notap'], ['ing', 'ingredient list check', 'notap']]),
  menuScene('ASSESS', [['Drug Index', 'Philippine drug monographs'], ['Rx Check', 'Renal dose & safety before you prescribe', 'BETA'], ['Calculators', 'Clinical calculators'], ['Lab Interpreter', 'Read a lab report: typed values, PDF or photo'], ['Nutrition Tools', 'Diet prescription, recipes and food labels']], 'Nutrition Tools', 'under Assess', 'Find the Nutrition Tools')
];
