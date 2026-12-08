/* ---------- Handouts explainer scenes (re-cut Dec 8 2026 after the illustrated covers; William: "Update the animated explainer
   video after the last one"). Female guide in teal scrubs, Lessac voice. Real screens of /downloads/ and Prepare & print
   with the Potassium guide (capture.py); the QR box is cropped from the printed PDF. ---------- */
var scenes = [
  S('hero', [['cat', 'food guides', 'notap'], ['cover', 'medicine cards', 'notap']]),
  S('hero', [['next', 'arrows'], ['browse', 'Browse this category'], ['cover', 'its handouts', 'notap']]),
  S('covers', [['c1', 'illustrated cover', 'notap'], ['c2', 'ink and watercolor', 'notap'], ['c3', 'at a glance', 'notap']]),
  S('card', [['thumb', 'that cover', 'notap'], ['desc', 'short description', 'notap'], ['pages', 'number of pages', 'notap'], ['fill', 'Fillable', 'notap'], ['lang', 'languages', 'notap'], ['rev', 'last reviewed', 'notap']]),
  S('search', [['q', 'Search for'], ['cat', 'a category'], ['for', 'who it is for'], ['fill', 'Fillable only'], ['lang', 'or a language']]),
  S('card', [['dl', 'Download PDF'], ['thumb', 'A4 paper', 'notap']]),
  S('card', [['fill', 'marked Fillable', 'notap'], ['dl', 'Open the PDF']]),
  S('qr', [['qr', 'QR code', 'notap'], ['guide', 'full guide', 'notap']], {}),
  noteScene('Your own numbers, from your care team', [['Targets are left blank on purpose: blood pressure, weight, fluid allowance', 'left blank'], ['Ask your care team for your own numbers, and write them in', 'Ask your care team'], ['If a handout and your doctor disagree, follow your doctor', 'disagree']]),
  S('prep', [['title', 'Prepare and print', 'notap'], ['fill', 'Fill and select', 'notap'], ['note', 'Note,', 'notap'], ['text', 'Text,', 'notap'], ['hi', 'Highlight,', 'notap'], ['pen', 'Pen,', 'notap'], ['er', 'Eraser', 'notap'], ['stamp', 'and Stamp']]),
  S('mark', [['hi', 'highlight the lines'], ['note', 'sticky note'], ['stamp', 'add a stamp'], ['stampsel', 'For you']]),
  S('notes', [['on', 'Add a Clinician notes page'], ['name', "patient's name", 'notap'], ['date', 'the date', 'notap'], ['meds', 'medicines to note', 'notap'], ['next', 'next visit', 'notap']], { then: ['out', 'Untick'] }),
  S('private', [['p', 'in your browser', 'notap']]),
  menuScene('EXPLORE', [['Kidney Care Finder', 'Find facilities, services and assistance near you'], ['Renal Arcade', 'Three one-hand games with kidney learning'], ['App Hub', 'Four free web apps for kidney care'], ['Handouts', 'Printable, fillable patient handouts (PDF)'], ['Videos', 'Short how-to explainers for every tool']], 'Handouts', 'under Explore', 'then Handouts')
];
