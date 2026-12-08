/* ---------- Renal Rx Check explainer scenes (Dec 8 2026, Dr. Rivero: "an animated explainer video for these adjusted/rebuilt tools").
   Female guide in teal scrubs, Lessac voice. Real screens of /drugs/rx-check with its own CKD stage 3b sample (capture.py). ---------- */
var scenes = [
  S('hero', [['eyebrow', 'health professionals', 'notap'], ['start', 'before you prescribe']]),
  S('note', [['only', 'kidney suitability only', 'notap']]),
  S('start', [['text', 'Paste it'], ['drop', 'drop a PDF'], ['sample', 'CKD stage 3b'], ['read', 'Read the prescription']]),
  S('kidney', [['scr', 'creatinine, age'], ['wt', 'weight'], ['kf', 'CKD-EPI 2021', 'notap'], ['direct', 'type eGFR']]),
  S('setting', [['liver', 'liver function'], ['set', 'sets the setting', 'notap'], ['hd', 'hemodialysis'], ['tx', 'kidney transplant'], ['aki', 'acute kidney injury']]),
  S('meds', [['q', 'generic names'], ['sambong', 'herbs like'], ['star', 'star fruit'], ['newcur', 'New or Current']]),
  S('summary', [['bottom', 'the bottom line', 'notap'], ['avoid', 'Avoid,', 'notap'], ['adjust', 'Adjust,', 'notap']]),
  S('card', [['ix', 'interactions', 'notap'], ['why', 'Open Why']], { then: ['why', 'for the dose'] }),
  S('decision', [['dec', 'Adjust the dose'], ['keep', 'keep both']]),
  S('arx', []),
  S('combo', [['herb', 'herbs to avoid', 'notap'], ['k', 'raise potassium', 'notap'], ['tw', 'triple whammy', 'notap'], ['aki', 'kidney injury warning', 'notap']]),
  S('buttons', [['pdf', 'save the summary'], ['copy', 'copy the text'], ['send', 'send the list']]),
  menuScene('ASSESS', [['Drug Index', 'Philippine drug monographs'], ['Renal Rx Check', 'Renal dose & safety before you prescribe'], ['Calculators', 'Clinical calculators'], ['Lab Interpreter', 'Read a lab report: typed values, PDF or photo'], ['Nutrition Tools', 'Diet prescription, recipes and food labels']], 'Renal Rx Check', 'under Assess', 'next to the Drug Index')
];
