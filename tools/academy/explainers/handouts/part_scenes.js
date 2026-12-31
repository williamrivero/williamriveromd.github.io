/* ---------- Handouts explainer scenes (re-cut Dec 31 2026 after the simpler tiles; William: "Ok yes" to updating the video and
   transcript). Female guide in teal scrubs, Lessac voice. Real screens of /downloads/, a handout's own page, the packet
   builder and Prepare & print (capture.py); the QR box is cropped from the printed PDF. ---------- */
var scenes = [
  S('hero', [['cat', 'food guides', 'notap'], ['cover', 'medicine cards', 'notap']]),
  S('hero', [['next', 'arrows'], ['browse', 'Browse this category'], ['cover', 'its handouts', 'notap']]),
  S('list', [['c1', 'its cover', 'notap'], ['title', 'its title', 'notap'], ['dl', 'one button', 'notap'], ['badge', 'Also in Taglish', 'notap'], ['tl', 'tap Taglish']]),
  S('search', [['q', 'Search for'], ['cat', 'Category'], ['for', 'For to'], ['who', 'who it is for', 'notap'], ['fill', 'Fillable only', 'notap'], ['lang', 'by language', 'notap']]),
  S('tile', [['dl', 'Tap Download'], ['thumb', 'the cover'], ['title', 'the title']]),
  S('page', [['pages', 'number of pages', 'notap'], ['fill', 'fill it in', 'notap'], ['rev', 'last reviewed', 'notap'], ['share', 'share it', 'notap'], ['book', 'print it as a booklet', 'notap'], ['guide', 'full guide', 'notap']]),
  noteScene('Print at 100%', [['Choose A4 paper', 'A4 paper'], ['“Actual size” or 100%, not “Fit to page”', 'actual size'], ['The tables, tick boxes and QR code keep their size', 'so the tables']]),
  S('page', [['fill', 'marked Fillable', 'notap'], ['dl', 'Open the PDF']]),
  S('pick', [['sel', 'Select several'], ['add', 'tap Add'], ['add2', 'handout you want']], { then: [['select', 'handout you want', [['open', 'Open packet']], {}, 1.2], ['packet', 'twelve handouts', [], { pan: true }, 0]] }),
  S('qr', [['qr', 'QR code', 'notap'], ['guide', 'full guide', 'notap']], {}),
  noteScene('Your own numbers, from your care team', [['Targets are left blank on purpose: blood pressure, weight, fluid allowance', 'left blank'], ['Ask your care team for your own numbers, and write them in', 'Ask your care team'], ['If a handout and your doctor disagree, follow your doctor', 'disagree']]),
  S('page', [['prep', 'Prepare and print']], { from: [430, 500], then: [['prep', 'It opens', [['title', 'ready to mark up', 'notap']], {}, 0]] }),
  S('mark', [['fill', 'Fill and select', 'notap'], ['note', 'Note,', 'notap'], ['text', 'Text,', 'notap'], ['hi', 'Highlight,', 'notap'], ['pen', 'Pen,', 'notap'], ['er', 'Eraser', 'notap'], ['stamp', 'and Stamp', 'notap'], ['hi', 'highlight the lines'], ['stamp', 'add a stamp'], ['sel', 'For you']]),
  S('notes', [['on', 'Add a Clinician notes page'], ['name', "patient's name", 'notap'], ['date', 'the date', 'notap'], ['targets', 'their targets', 'notap'], ['meds', 'medicines to note', 'notap'], ['next', 'next visit', 'notap']], { then: [['out', 'Untick', [['tick', 'any page'], ['print', 'Then Print', 'notap'], ['save', 'Save PDF', 'notap'], ['share', 'or Share', 'notap']], {}, -.3]] }),
  S('prep', [['p', 'in your browser', 'notap']]),
  menuScene('EXPLORE', [['Kidney Care Finder', 'Find facilities, services and assistance near you'], ['My Kidney Journey', 'What to learn, prepare and ask, wherever you are'], ['Kidney Kitchen', 'Kidney-friendly recipes with a label for your plate'], ['Renal Arcade', 'Three one-hand games with kidney learning'], ['App Hub', 'Four free web apps for kidney care'], ['Handouts & Booklets', 'Printable, fillable handouts and booklets (PDF)'], ['Kidney Health Observatory', 'Philippine health statistics for kidney care']], 'Handouts & Booklets', 'under Explore', 'at Renal Care')
];
