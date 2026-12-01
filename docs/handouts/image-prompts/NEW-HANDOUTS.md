# New handouts, December 1, 2026: image prompts (Codex handoff)

**Codex: generate each image, save PNG with the exact FILE NAME into `~/Downloads/New Handout Images Dec 1/images/`; spell-check every word against the prompt and regenerate on any typo.**

Placement (for the person placing the files): copy each PNG to `images/handouts/<FILE NAME>` and run
`python3 docs/handouts/new/build_new_handouts.py <handout slug>`. The builder sees the file and adds a full-page
figure page (house `.page-fig` layout, landscape image placed full width, 174 × 116 mm; 1536 × 1024 art delivered as a 2× upscale, about 448 dpi) just before the
last page, renumbers the footers and contents, rebuilds the PDF, checks that the PDF page count equals the number of
`.page` divs, and refreshes the thumbnail. Until the file exists, a commented placeholder marks the spot in the HTML.
Never upscale smaller art.

House rules for all three images (williamriveromd-infographic-skill): light background only (white #ffffff or
off-white #fafafa; cards #f3f4f6 or #eef6f7), Inter font for every word, American English, navy #0f1e2e text, teal
#1a6b72 headings, green #1f7a4d safe, amber #b8860b caution, red #b91c1c warning, rounded cards, no paragraph text,
attribution `© renalcarematters.com` in small semi-transparent navy (70% opacity) at the bottom-right. Never
`williamriveromd.com`. Print-scale rules: see REPLACE-OLD.md (aspect ratio by placement, labels ≥ 9 pt at the placed width, ≥ 250 dpi). Every word below comes from the reviewed handout text; do not add numbers, doses or targets.

---

## 1. AV fistula: look, listen, feel

FILE NAME: handout-av-access-look-listen-feel.png
HANDOUT / PLACEMENT: `wgmr-av-fistula-graft-self-care` (full-page figure before the last page)
IMAGE TYPE: Multi-panel patient-education infographic (three-step daily check + warning strip)
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full width, 174 × 116 mm (about 448 dpi)
AUDIENCE: Filipino adults on hemodialysis and their families
VISUAL GOAL: Show the 30-second daily check of an arteriovenous fistula and the signs that need care.

PROMPT:
Clean, semi-photorealistic patient-education infographic on a white (#ffffff) background, landscape 3:2, Inter font
throughout. Title at top in bold navy (#0f1e2e): "Look, Listen, Feel: Your Daily Fistula Check". Three large rounded
cards in a row, each with a teal (#1a6b72) numbered circle, a realistic close-up of a Filipino adult's forearm with a
healed radiocephalic arteriovenous fistula (a gently raised, slightly bulging vein along the forearm near the wrist, no
needles, no blood), and a short navy label:
1 "LOOK" with a magnifying-glass icon over the skin; caption "Redness, swelling, sores or a new bulge?"
2 "LISTEN" with the person holding the forearm near the ear (or a stethoscope on the fistula); caption "A steady whoosh"
3 "FEEL" with two fingertips resting lightly on the fistula and small vibration lines; caption "A continuous buzz"
Below the cards, a full-width rounded strip in very light red (#fdecec) with a red (#b91c1c) alert icon and navy text:
"Buzz gone, heavy bleeding, fever or chills: go to the ER now". Under it, a light teal (#eef6f7) strip with navy text:
"No blood pressure cuff, blood draws, IV lines or injections on the access arm". Attribution
"© renalcarematters.com" small, navy, 70% opacity, bottom-right corner.
Print scale: designed to be printed at 174 mm wide (full width, 174 × 116 mm); minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 60 words of text in total, large labels, no microtext.

NEGATIVE INSTRUCTIONS:
Avoid cartoon style, avoid gore or visible needles, avoid tiny unreadable labels, avoid AI gibberish text, avoid
overprocessed HDR, avoid excessive saturation. Never use dark, navy, charcoal or black backgrounds. Inter font only;
no serif, decorative or handwritten type. No numbers. Do not draw a wristwatch, bracelet or blood pressure cuff on the
fistula arm. Never omit the renalcarematters.com attribution; never write williamriveromd.com.

QUALITY CHECK:
All labels spelled exactly as above; the fistula is on the forearm; white background; readable when printed 174 mm wide;
attribution bottom-right.

---

## 2. High potassium: Filipino food swaps

FILE NAME: handout-potassium-filipino-swaps.png
HANDOUT / PLACEMENT: `wgmr-hyperkalemia-filipino-food-swaps` (full-page figure before the last page)
IMAGE TYPE: Food matrix (higher vs lower potassium) with a cooking strip
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full width, 174 × 116 mm (about 448 dpi)
AUDIENCE: Filipino families cooking for a person told to limit potassium
VISUAL GOAL: Make the swap table on page 1 visible at a glance, without any milligram numbers.

PROMPT:
Clean photorealistic food-matrix infographic on an off-white (#fafafa) background, landscape 3:2, Inter font. Title in
bold navy: "Filipino Food Swaps for High Potassium". Two columns of rounded cards (they stay side by side in the portrait frame). Left column header in red (#b91c1c):
"Higher potassium: limit or avoid". Right column header in green (#1f7a4d): "Lower potassium: usually better choices".
Four rows, each with a small navy row label on the far left and realistic food photos in each card:
Row "Fruits": left saba and lakatan bananas, a glass of buko juice, half an avocado; right a red apple, a pear, a small
bunch of grapes.
Row "Vegetables": left kamote, talbos ng kamote, kalabasa, malunggay, kangkong; right sayote, upo, repolyo, pipino,
labanos.
Row "Protein": left tuyo (dried fish) and a bowl of munggo; right a boiled egg, a piece of chicken, a fresh fish.
Row "Drinks and seasonings": left a jar labeled "Lite salt" and a glass of tomato juice; right a glass of water and a
cup of plain tea.
A slim bottom strip in light teal (#eef6f7) with three small step icons joined by teal arrows: "Cut small" → "Boil in
plenty of water" → "Throw the water away". Small navy line under it: "Your kidney team sets your own limit." Attribution
"© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: designed to be printed at 174 mm wide (full width, 174 × 116 mm); minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 60 words of text in total, large labels, no microtext.

NEGATIVE INSTRUCTIONS:
No numbers, milligrams or percentages anywhere. Avoid clutter, avoid cartoon style, avoid AI gibberish text, avoid
excessive saturation, avoid generic stock-photo look. Never use dark backgrounds. Inter font only. Do not show bananas,
buko juice or avocado in the green column. Never omit the attribution; never write williamriveromd.com.

QUALITY CHECK:
Every food in the correct column; all labels spelled exactly; light background; readable at 174 mm; attribution present.

---

## 3. Kidney stone prevention at a glance

FILE NAME: handout-kidney-stone-prevention-plate.png
HANDOUT / PLACEMENT: `wgmr-kidney-stone-prevention` (full-page figure before the last page)
IMAGE TYPE: Multi-panel patient-education infographic
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full width, 174 × 116 mm (about 448 dpi)
AUDIENCE: Filipino adults who have had a kidney stone
VISUAL GOAL: Summarize the five prevention steps from page 1.

PROMPT:
Clean, semi-photorealistic infographic on a white background, landscape 3:2, Inter font. Title in bold navy: "Kidney
Stone Prevention at a Glance". Left third: a tall rounded card titled "Fluids first" in teal, showing a clear glass of
water and a three-swatch urine color scale from pale straw (labeled "Good") to dark amber (labeled "Drink more"), with a
small amber (#b8860b) note: "Heart failure, advanced CKD or dialysis? Your team sets your fluids." Right two-thirds: a
2 × 2 grid of rounded cards, each with a realistic photo and a short navy label:
"Less salt" (patis, toyo, instant noodles and chips with a small red minus sign);
"Keep calcium normal" (a glass of milk, cheese, tofu with a green check);
"Less oxalate and animal protein" (kangkong, nuts, a chocolate drink and a large steak with an amber caution icon);
"More fruits and vegetables" (calamansi, dalandan, mixed vegetables with a green plus sign).
Bottom red (#b91c1c) alert strip, navy text: "Stone pain with fever or chills: go to the ER now". Attribution
"© renalcarematters.com" small, navy, 70% opacity, bottom-right.
Print scale: designed to be printed at 174 mm wide (full width, 174 × 116 mm); minimum label size equivalent to 9 pt at that width (text at least 28 px tall at 1536 px wide); about 60 words of text in total, large labels, no microtext.

NEGATIVE INSTRUCTIONS:
No liters, milligrams or other numbers. Avoid cartoon style, avoid tiny labels, avoid AI gibberish text, avoid dark
backgrounds, avoid excessive saturation. Inter font only. Never omit the attribution; never write williamriveromd.com.

QUALITY CHECK:
Labels spelled exactly; urine scale runs pale to dark; light background; readable at 174 mm; attribution present.

---

## 4. Holiday season eating: the holiday plate, two ways

FILE NAME: handout-holiday-plate-two-tracks.png
HANDOUT / PLACEMENT: `wgmr-holiday-season-ckd-dialysis-diet` (full-page figure before the last page; the builder adds it when the file exists)
IMAGE TYPE: Food plate comparison infographic
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full width, 174 × 116 mm (about 448 dpi)
AUDIENCE: Filipino adults with CKD or on dialysis, and the family who cooks
VISUAL GOAL: Show one Noche Buena table and two smart plates built from it.

PROMPT:
Clean photorealistic food infographic on a warm off-white (#f8f5f0) background, landscape 3:2, Inter font. Title at top in
bold navy (#0f1e2e): "The Holiday Plate, Two Ways". Left half: a bright, natural-light overhead photo of a Filipino Noche
Buena table (lechon, a sliced Christmas ham, queso de bola, pancit, Filipino spaghetti, a bowl of fruit salad, leche flan,
puto bumbong, a plate of round fruits), no brand packaging, no people's faces. Right half: two large white plates side by side,
each under a colored label: left teal (#0f766e) "CKD, not on dialysis", right blue (#1e3a8a) "On dialysis". Left plate:
1 cup plain rice, 1 slice of lechon meat without skin, boiled sayote and cabbage, a small slice of leche flan, a glass of
water. Right plate: 1 cup plain rice, 2 slices of lechon meat without skin, boiled sayote, a thin slice of leche flan, a
small cup of water, a small pill beside the plate labeled "binder with the meal". Under the plates, four short teal tags:
"Sarsa on the side" · "Skip the skin" · "Small plate, one round" · "Water, small cup". Bottom line in navy: "Your kidney
team sets your own limits." Attribution "© renalcarematters.com" small, navy, 70% opacity, bottom-right.

Print scale: designed to be printed at 174 mm wide (full width, 174 × 116 mm); minimum label size equivalent to 9 pt at that
width (text at least 28 px tall at 1536 px wide); about 60 words of text in total, large labels, no microtext.

NEGATIVE INSTRUCTIONS:
No milligram numbers, no fluid amounts in mL, no brand logos or packaging text, no dark backgrounds, no serif fonts, no
cartoon style, no AI gibberish text. Never omit the attribution; never write williamriveromd.com.

QUALITY CHECK:
Both plates built only from foods on the table; lechon shown without skin on both plates; labels spelled exactly; light
background; readable at 174 mm; attribution present.

---

## 5. Holiday season eating: saying no politely (optional, half column)

FILE NAME: handout-holiday-saying-no-to-tita.png
HANDOUT / PLACEMENT: `wgmr-holiday-season-ckd-dialysis-diet`, section 11 "Saying no politely to Tita", beside the script table (full width, 174 × 116 mm; not placed automatically, add by hand when the file exists)
IMAGE TYPE: Photorealistic editorial with one speech label
ASPECT RATIO: 3:2 landscape
PIXEL DIMENSIONS: 1536 × 1024; deliver a 2× upscale, 3072 × 2048
PLACED SIZE: full width, 174 × 116 mm (about 448 dpi)
AUDIENCE: Filipino families at a holiday gathering
VISUAL GOAL: Make declining extra food look warm and normal.

PROMPT:
Bright, warm, natural-light landscape photo of a Filipino family Christmas gathering at home (parol and Christmas lights softly in the
background, light-toned room). A smiling woman in her sixties (Tita) offers a serving spoon of fruit salad; a man in his
fifties smiles back, one hand raised politely, holding a small cup of water. One rounded speech label in Inter, navy on white:
"Salamat po, Tita! Busog na po ako." Small attribution "© renalcarematters.com", navy, 70% opacity, bottom-right.

Print scale: designed to be printed at 174 mm wide (174 × 116 mm); minimum label size equivalent to 9 pt at that width (text at
least 28 px tall at 1536 px wide); about 8 words of text in total.

NEGATIVE INSTRUCTIONS:
No brand logos, no alcohol bottles in focus, no dark or moody lighting, no serif fonts, no extra text, no gibberish.

QUALITY CHECK:
The speech label is spelled exactly; faces natural and friendly; light, airy scene; attribution present.
