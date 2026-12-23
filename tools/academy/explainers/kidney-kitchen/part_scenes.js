/* ---------- Scenes, one per script line (Dec 21 2026; updated Dec 22 2026). Made-up sample profile: woman, 58, CKD stage 4, 54 kg, 152 cm,
   potassium 5.2 mmol/L, diabetes, shellfish allergy (capture.py). Reel titles = KICK. ---------- */
var CUR = 0;
// boxes the capture could not measure, read off the screenshots
META.price.hl.range = [14, 14, 380, 108];
META.label.hl.label = [14, 14, 380, 640];
META.drawer2.hl.labs = [20, 0, 439, 144];
META.hero.hl.tab = [0, 360, 40, 140];
var EST = 'My Kidney-fit Score is our own estimate: not a clinical test, not the official Nutri-Score';
var SAMPLE = 'Sample profile, made up: woman, 58 · CKD stage 4 · 54 kg · diabetes';
var EDU = 'Education, not a prescription: check your plan with your doctor and care team';
function swapScene(picks, then) { return function (lt) { swapList(lt, picks); (then || []).forEach(function (th) { var t = tw(th[1]) - .2;
  if (lt >= t) fade(lt, t, function () { paper(); frameShot(th[0], lt, { cues: th[2] || [], t0: t }); }, .45); }); }; }
var SETS = {
  main: {
    kick: [],
    scenes: [
      S('hero', [['title', 'the Kidney Kitchen', 'notap'], ['ctas', 'three hundred sixty-five', 'notap'], ['lang', 'Filipino favorites', 'notap']]),
      S('rtop', [['title', 'Every dish', 'notap'], ['chips', 'no deep frying', 'notap']], { then: [['label', 'Each one shows', [['label', 'Nutrition Facts label', 'notap']]], ['sections', 'kidney swaps', [['swaps', 'kidney swaps', 'notap']]], ['price', 'what it costs', [['range', 'what it costs', 'notap']]]] }),
      S('menu', [['explore', 'choose Explore'], ['kitchen', 'then Kidney Kitchen']], { then: [['jump', 'The bar under', [['recipes', 'to Recipes'], ['week', 'Plan my week', 'notap'], ['grocery', 'your Grocery list', 'notap'], ['rice', 'Rice swaps', 'notap'], ['learn', 'Learn to cook', 'notap'], ['how', 'How the numbers', 'notap']]]] }),
      S('hero', [['tab', 'Tap the My kidney']], { then: [['drawer1', 'and enter your', [['stage', 'kidney status'], ['wt', 'weight,'], ['ht', 'height,'], ['age', 'age,'], ['sex', 'and sex']], { z: 1.2 }]] }),
      S('drawer2', [['labs', 'potassium and phosphorus'], ['pstrat', 'protein plan'], ['dm', 'conditions like diabetes'], ['allergy', 'food allergies']], { z: 1.2, then: [['drawer3', 'your eating style', [['diet', 'your eating style'], ['dislike', 'foods you do not eat'], ['save', 'stay on this device', 'notap']], { z: 1.2 }]] }),
      S('targets', [['cards', 'daily targets', 'notap'], ['energy', 'for energy', 'notap'], ['protein', 'protein, sodium', 'notap'], ['na', 'sodium, potassium', 'notap'], ['k', 'potassium, and phosphorus', 'notap']], { z: 1.2, notes: [['Our sample', SAMPLE]] }),
      S('cards', [['grade', 'every recipe card', 'notap'], ['grade2', 'from A to E', 'notap']], { z: 1.0, notes: [['our own estimate', EST, 'If you ticked'], ['If you ticked', 'Diabetes ticked: high added sugar or carbs are flagged and sorted lower']] }),
      S('filters', [['search', 'Search by dish']], { z: .78, then: [['search42', 'recipe number', [['search', 'recipe number', 'notap'], ['hit', 'Then narrow', 'notap']], { z: .78 }], ['filters', 'by plate', [['plate', 'by plate'], ['cuisine', 'cuisine, meal'], ['meal', 'meal, style'], ['style', 'style, budget'], ['tier', 'budget, and'], ['method', 'cooking method']], { z: .78 }], ['more', 'with limits', [['k', 'limits for potassium', 'notap'], ['p', 'phosphorus, sodium', 'notap'], ['na', 'sodium, and time', 'notap'], ['t', 'and time', 'notap']], { zoom: 1.25 }]] }),
      S('fit', [['fit', 'Tick Only recipes'], ['count', 'are hidden', 'notap'], ['list', 'your saved recipes']], { z: .8 }),
      S('controls', [['nd', 'pre-dialysis'], ['hd', ' dialysis, family'], ['fam', 'family, or'], ['mine', 'My targets'], ['serv', 'how many plates']], { z: 1.2 }),
      S('label', [['label', 'Nutrition Facts label', 'notap'], ['fmt', 'Philippine or international'], ['grade', 'For your kidneys', 'notap'], ['bars', 'how much of one meal', 'notap']], { then: [['gradehow', 'Tap How this', [['how', 'Tap How this', 'notap']], { pan: true }]] }),
      swapScene([[0, 'Keep one cup'], [1, 'brown or red'], [2, 'red rice'], [4, 'adlai'], [7, 'corn grits'], [9, 'cauliflower']],
        [['swapnote', 'Each swap explains', [['note', 'Each swap explains', 'notap']]], ['labelswap', 'the label updates', [['energy', 'the label updates', 'notap']]]]),
      S('why', [['why', 'why the dish works', 'notap'], ['flavor', 'where the flavor', 'notap']], { then: [['sections', 'softer textures', [['soft', 'softer textures', 'notap'], ['allergy', 'allergy notes', 'notap'], ['swaps', 'kidney swaps', 'notap'], ['left', 'and leftovers', 'notap']]], ['price', 'Prices are ranges', [['range', 'Prices are ranges', 'notap'], ['region', 'for your region']]]] }),
      S('controls', [['cook', 'Tap Cook mode']], { z: 1.2, then: [['cook1', 'one big step', [['step', 'one big step', 'notap'], ['look', 'what to look for', 'notap'], ['note', "a chef's note", 'notap'], ['next', 'screen stays awake', 'notap'], ['step', 'simple drawing', 'notap']], { z: .73 }], ['saved', 'Save your favorites', [['save', 'Save your favorites'], ['stars', 'rate them']], { z: 1.4 }]] }),
      S('price', [['add', 'Tap Add to my week']], { from: [204, 700], then: [['cards', 'on any card', [['add', 'on any card']], { z: 1.0, from: [300, 500] }], ['week', 'Plan my week holds', [['mon', 'three dishes a day', 'notap'], ['tot', 'totals each day', 'notap'], ['amber', 'Amber and red', 'notap']], { z: .8 }]] }),
      S('tray', [['sheet', 'floating My week', 'notap'], ['ics', "phone's calendar"]], { z: .8, then: [['ics', 'timed to when', [['box', 'timed to when', 'notap'], ['date', 'start cooking', 'notap']], { z: .8 }], ['week', 'ready-made sample', [['sample', 'ready-made sample', 'notap']], { z: .8 }]] }),
      S('grocery', [['dishes', 'adds everything up', 'notap'], ['sum', 'prices for your region', 'notap'], ['packs', 'whole supermarket', 'notap']], { z: .8, then: [['gsec', 'Tick what', [['sec', 'Tick what', 'notap'], ['tick', 'already have']], { z: .8 }], ['gbtn', 'then print it', [['print', 'then print it'], ['share', 'on Viber'], ['notes', 'Reminders or Notes']], { z: 1.2 }]] }),
      S('learn', [['tracks', 'kitchen basics', 'notap'], ['air', 'the air fryer', 'notap'], ['por', 'portions and protein', 'notap'], ['care', 'for caregivers', 'notap'], ['salt', 'without the salt', 'notap'], ['prep', 'meal prep', 'notap'], ['pres', 'preserving food', 'notap'], ['res', 'Plus guides', 'notap']], { z: .8, then: [['dairy', 'to dairy', []], ['fruits', 'fruits, tea', []], ['drinks', 'tea and coffee', []], ['learnpage', 'what to ask', []]] }),
      S('en', [['pill', 'Tap Tagalog']], { then: [['tl', 'All three hundred', [['title', 'All three hundred', 'notap']]]] }),
      S('hero', [], { notes: [['The Kitchen is education', EDU, 'Find it under']], then: [['menu', 'Find it under', [['explore', 'under Explore'], ['kitchen', 'Kidney Kitchen, at']]]], pill: 'Renal Care Matters dot com' })
    ]
  },
  reel: {
    kick: ['Kidney Kitchen', 'Your kidney profile', 'Your plate, your label', 'Cook mode', 'Plan my week', 'Free, in English and Tagalog'],
    scenes: [
      S('hero', [['title', 'Meet the Kidney Kitchen', 'notap'], ['ctas', 'two hundred', 'notap']], { zoom: 1.0 }),
      S('drawer1', [['stage', 'Fill in your kidney profile']], { z: 1.3, then: [['cards', 'Every recipe card', [['grade', 'Every recipe card', 'notap'], ['grade2', 'from A to E', 'notap']], { z: 1.3 }]], notes: [['our own estimate', EST]] }),
      S('controls', [['nd', 'pre-dialysis'], ['hd', ' dialysis, or'], ['fam', 'family plate']], { zoom: 1.3, then: [['label', 'The Nutrition Facts', [['label', 'The Nutrition Facts', 'notap']]], ['swapnote', 'the rice swap', [['swap', 'the rice swap', 'notap']]], ['price', 'and the price', [['range', 'and the price', 'notap']]]] }),
      S('cook1', [['step', 'one step at a time', 'notap'], ['look', 'Cook mode walks', 'notap'], ['next', 'one step at a time', 'notap']], { zoom: 1.0 }),
      S('week', [['grid', 'Plan your week', 'notap'], ['tot', 'check potassium', 'notap']], { zoom: 1.0, then: [['grocery', 'one grocery list', [['sum', 'market prices', 'notap']], { zoom: 1.0 }]] }),
      S('en', [['pill', 'English and Tagalog']], { zoom: 1.0, then: [['menu', 'under Explore', [['explore', 'under Explore'], ['kitchen', 'Kidney Kitchen.']], { zoom: 1.0 }]], pill: 'Renal Care Matters dot com' })
    ]
  },
  reel2: {
    kick: ['Kidney Kitchen', 'Filipino and international', 'Step 1 · Your kidney profile', 'My Kidney-fit Score', 'Choose your plate', 'Nutrition Facts label',
      'Rice swaps', 'Cook mode', 'Plan my week', 'Grocery list', 'English and Tagalog', 'Find it free'],
    scenes: [
      S('hero', [['title', 'Two hundred', 'notap'], ['ctas', 'kidney-friendly', 'notap']], { zoom: 1.0 }),
      S('rtop', [['title', 'Filipino favorites', 'notap'], ['chips', 'cooked gently', 'notap']], { zoom: 1.0 }),
      S('drawer1', [['stage', 'kidney profile', 'notap']], { z: 1.4 }),
      S('cards', [['grade', 'Every card', 'notap'], ['grade2', 'A to E', 'notap']], { z: 1.3, notes: [['My Kidney-fit', EST]] }),
      S('controls', [['nd', 'pre-dialysis'], ['hd', ' dialysis, or'], ['fam', 'family plate']], { zoom: 1.3 }),
      S('label', [['label', 'Nutrition Facts', 'notap'], ['grade', 'follows your plate', 'notap']], { z: 1.6 }),
      swapScene([[4, 'adlai'], [7, 'corn grits'], [9, 'cauliflower']]),
      S('cook1', [['step', 'one big step', 'notap'], ['look', 'Cook mode', 'notap']], { zoom: 1.0 }),
      S('week', [['tot', 'checks potassium', 'notap'], ['amber', 'every day', 'notap']], { zoom: 1.0 }),
      S('grocery', [['sum', 'One grocery list', 'notap'], ['packs', 'market prices', 'notap']], { zoom: 1.0 }),
      S('en', [['pill', 'In English']], { zoom: 1.0, then: [['tl', 'in Tagalog', [['title', 'in Tagalog', 'notap']], { zoom: 1.0 }]] }),
      S('menu', [['explore', 'Free at'], ['kitchen', 'slash Kidney']], { zoom: 1.0, pill: 'Renal Care Matters dot com' })
    ]
  }
};
var KICK = SETS[VARIANT].kick, scenes = SETS[VARIANT].scenes;
