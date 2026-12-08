/* ---------- Lab Interpreter explainer scenes (Dec 8 2026, Dr. Rivero: "an animated explainer video for these adjusted/rebuilt
   tools"). Female guide in teal scrubs, Lessac voice. Real screens of /guides/lab-interpreter-guide reading two typewritten
   sample reports for a made-up patient (make_sample_reports.py, capture.py); the report card and flow sheet are the tool's
   own PDFs. ---------- */
var scenes = [
  S('hero', []),
  S('upload', [['drop', 'one or several', 'notap'], ['browse', 'nothing is uploaded'], ['photo', 'Take photo']]),
  S('read', [['title', 'fill in by themselves', 'notap'], ['verify', 'Always check', 'notap']]),
  S('context', [['diag', 'the diagnosis'], ['stage', 'the CKD stage'], ['esa', 'an ESA']]),
  S('badges', [['b', 'counts the values', 'notap']]),
  S('kidney', [['tabs', 'its own tab', 'notap'], ['flag', 'color badge', 'notap'], ['note', 'short interpretation', 'notap']]),
  S('diabetes', [['tab', 'HbA1c, for'], ['a1c', 'KDIGO 2022', 'notap']]),
  S('derived', [['tab', 'The Derived tab']], { pan: true }),
  S('pdfbtn', [['btn', 'Download PDF Report']], { then: ['reportpdf', 'for a report card'] }),
  S('twofiles', [['cmp', 'Compare over time']]),
  S('compare', [['trend', 'a trend', 'notap'], ['flow', 'Download the Lab Flow Sheet']], { then: ['flowpdf', 'to keep the series'] }),
  noteScene('Decision support, not a diagnosis', [
    ['Each status compares a value with published guideline targets for the clinical context you set.', 'not a diagnosis'],
    ['Interpret it with the full clinical picture and the laboratory\u2019s own reference ranges.', 'full clinical picture'],
    ['Never start, stop or change a medicine based on this tool alone.', 'reference ranges'],
    ['Values you type or upload are processed on this device; nothing is uploaded or stored.', 'reference ranges']]),
  menuScene('ASSESS', [['Drug Index', 'Philippine drug monographs'], ['Rx Check', 'Renal dose & safety before you prescribe', 'BETA'], ['Calculators', 'Clinical calculators'], ['Lab Interpreter', 'Read a lab report: typed values, PDF or photo'], ['Nutrition Tools', 'Diet prescription, recipes and food labels']], 'Lab Interpreter', 'under Assess', 'the Lab Interpreter in')
];
