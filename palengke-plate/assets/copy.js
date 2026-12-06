/* Palengke Plate game copy that is not patient data: adjust templates, dialog text and notices.
   DRAFT clinical copy for Dr. Rivero's review; every line is listed in docs/arcade/palengke-plate-signoff.md ("Game copy to confirm").
   Placeholders in braces are filled from the plate at run time. */
const PP_COPY = {
  adjust: {
    k: 'Boiling root crops and saba in plenty of water, then discarding the water, lowers potassium. Smaller or fewer portions of high-potassium foods help too.',
    phos: 'Look at the label for "phos" additives; they are absorbed almost fully. Fish, meat, egg and dairy are absorbed about half, plant foods least.',
    na: 'Most of the sodium on this plate came from {top}. Skipping the sauce, rinsing canned food or measuring the sabaw lowers sodium on the foods that offer those steps.',
    naNoTop: 'Skipping the sauce, rinsing canned food or measuring the sabaw lowers sodium on the foods that offer those steps.',
    fluid: 'Soup, ice and juicy fruit count as fluid. Measuring the sabaw lowers it.',
    proteinLow: 'Protein is a target to reach. A serving from {stalls} would raise it.',
    proteinHigh: 'Protein went past its target. Fewer or smaller protein servings would bring it back.'
  },
  phosWeights: 'Teaching weights for absorbed phosphorus: additives about 90%, animal foods about 50%, plant foods about 30%.',
  oneLine: ['This plate did not fit this patient today.', 'Nothing went over, and there is room to improve.', 'Close to ideal. Protein is on target and nothing went over.', 'A well-balanced day for this patient.'],
  noLimit: 'No limit for this patient.',
  detailNotice: 'Fictional patient. This is a teaching target for {name}, not advice for you.',
  resultNotice: 'Fictional patient. This is a teaching result, not a diet for you; your own targets come from your kidney care team.',
  briefNotice: 'Fictional patient. Do not apply these targets to yourself; your own targets come from your kidney care team.',
  targetsNote: 'Day totals, about. Teaching targets for this fictional person.',
  homeNotice: 'Each patient below is fictional. Their targets are teaching ranges for the game, not advice for you.',
  help: '<p class="eyebrow">How to play</p><h2>Build a day for a fictional patient.</h2><ol><li>Meet the patient and read what today’s plate must respect.</li><li>Choose a meal slot, then tap foods at the five stalls. Each tap adds one serving.</li><li>Use the kusina buttons on a food in your plate: boil and discard the water, rinse, skip the sauce, measure the sabaw. On sari-sari items, flip the label.</li><li>Watch the five meters, and tap one to see why it matters for this patient.</li><li>Fill breakfast, lunch and dinner, then serve the plate.</li></ol><p>There is no timer. Sound effects are off until you turn them on with the speaker button at the top; they are short and soft, and your choice stays on this device with your stars.</p>',
  about: '<p class="eyebrow">Learning notes &amp; sources</p><h2>How the numbers work</h2><ul><li>Every patient is fictional. Their targets are teaching ranges for this game, not advice for you.</li><li>Food values are approximate, rounded, and come from USDA FoodData Central. Some foods use a close stand-in, and the card says so. Real portions, brands and recipes vary.</li><li>The phosphorus meter counts absorbed phosphorus using teaching weights: additives about 90%, animal foods about 50%, plant foods about 30%.</li><li>Kusina steps are described as lowering a number, never by an exact amount.</li><li>Ingredient labels are illustrative, not from a real product.</li></ul><p>This game is for learning only. A person’s own targets for potassium, phosphorus, sodium, fluid and protein come from their kidney care team.</p>'
};
if (typeof module !== 'undefined') module.exports = PP_COPY;
