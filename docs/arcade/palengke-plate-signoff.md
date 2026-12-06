# Palengke Plate: draft data for clinical review

For Dr. Rivero. Branch `feature/palengke-plate`. Nothing here is live. **All food values are USDA FoodData Central (SR Legacy 2018-04 or FNDDS 2024-10-31); the PhilFCT cross-check is pending** because PhilFCT was unreachable (HTTP 500). Nothing was estimated: each value is the USDA per-100 g figure times the portion grams, rounded (minerals to 5 mg, protein to 0.5 g).

Food tile illustrations are deferred until the food list is confirmed; the game shows simple lettered tokens meanwhile (`PP_ART` is empty).

## 1. Foods (50): values per portion and where each came from

Fluid rule: soups, drinks, cola and coconut water use the portion volume (240 mL for a cup of soup or coconut water, 355 mL for a 12 fl oz can, 125 mL for 1/2 cup of evaporated milk); watermelon uses the water in the portion (USDA water g x portion); every other food is 0. Phosphorus is listed phosphorus; the game multiplies by 0.9 additive, 0.5 animal, 0.3 plant. `Sauce` is the food's usual dipping sauce, optional, removed by the noSauce action: toyo 1 tsp = 5.3 g (USDA sr 174277, 5,493 mg Na/100 g, 290 mg), toyo 1 tbsp = 16 g (880 mg), patis 1 tsp = 5 g (USDA fn 2706457 Fish sauce, 7,851 mg Na/100 g, 395 mg). The 5 g patis teaspoon is the FNDDS default portion for that record, a stated standard. Only foods customarily eaten with a dipping sauce carry one.

| Stall | Food (id) | Closest USDA item | Portion (g) | K mg | Phos mg | Class | Na mg | Sauce, Na mg | Fluid mL | Protein g | Preps | Flags | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gulayan | Talong, nilaga (`talong`) | Eggplant, cooked, boiled, drained, without salt | 1 cup cubes (99 g) | 120 | 15 | plant | 0 | - | 0 | 1.0 | - | - | USDA sr 169229 |
| gulayan | Ampalaya, nilaga (`ampalaya`) | Balsam-pear (bitter gourd), pods, cooked, boiled, drained, without salt | 1 cup pieces (124 g) | 395 | 45 | plant | 5 | - | 0 | 1.0 | - | - | USDA sr 168394 |
| gulayan | Petsay, nilaga (`petsay`) | Cabbage, chinese (pe-tsai), cooked, boiled, drained, without salt | 1 cup shredded (119 g) | 270 | 45 | plant | 10 | - | 0 | 2.0 | - | - | USDA sr 169980 |
| gulayan | Repolyo, nilaga (`repolyo`) | Cabbage, cooked, boiled, drained, without salt | 1 cup shredded (150 g) | 295 | 50 | plant | 10 | - | 0 | 2.0 | - | - | USDA sr 169976 |
| gulayan | Sitaw, nilaga (`sitaw`) | Yardlong bean, cooked, boiled, drained, without salt | 1 cup slices (104 g) | 300 | 60 | plant | 5 | - | 0 | 2.5 | - | - | USDA sr 169223 |
| gulayan | Kalabasa, nilaga (`kalabasa`) | Pumpkin, cooked, boiled, drained, without salt | 1 cup mashed (245 g) | 565 | 75 | plant | 0 | - | 0 | 2.0 | - | - | USDA sr 168449 |
| gulayan | Kamote, nilaga (`kamote`) | Sweet potato, cooked, boiled, without skin | 1 medium (151 g) | 345 | 50 | plant | 40 | - | 0 | 2.0 | leach | - | USDA sr 168484 |
| gulayan | Gabi, nilaga (`gabi`) | Taro, cooked, without salt | 1 cup slices (132 g) | 640 | 100 | plant | 20 | - | 0 | 0.5 | leach | - | USDA sr 168486 |
| gulayan | Malunggay, nilaga (`malunggay`) | Drumstick leaves, cooked, boiled, drained, without salt | 1 cup chopped (42 g) | 145 | 30 | plant | 5 | - | 0 | 2.0 | - | - | USDA sr 168417 |
| gulayan | Kamatis, hilaw (`kamatis`) | Tomatoes, red, ripe, raw, year round average | 1 cup chopped (180 g) | 425 | 45 | plant | 10 | - | 0 | 1.5 | - | - | USDA sr 170457 |
| prutasan | Saging na saba, nilaga (`saba`) | Plantain, cooked, no added fat | 1 piece (standard 100 g) (100 g) | 485 | 30 | plant | 120 | - | 0 | 1.5 | leach | - | USDA fn 2709558 |
| prutasan | Saging na lakatan (`lakatan`) | Bananas, raw | 1 medium (118 g) | 420 | 25 | plant | 0 | - | 0 | 1.5 | - | - | USDA sr 173944 |
| prutasan | Papaya, hinog (`papaya`) | Papayas, raw | 1 cup pieces (145 g) | 265 | 15 | plant | 10 | - | 0 | 0.5 | - | - | USDA sr 169926 |
| prutasan | Pinya (`pinya`) | Pineapple, raw, all varieties | 1 cup chunks (165 g) | 180 | 15 | plant | 0 | - | 0 | 1.0 | - | - | USDA sr 169124 |
| prutasan | Pakwan (`pakwan`) | Watermelon, raw | 1 cup diced (152 g) | 170 | 15 | plant | 0 | - | 140 | 1.0 | - | - | USDA sr 167765 |
| prutasan | Mangga, hinog (`mangga`) | Mangos, raw | 1 cup pieces (165 g) | 275 | 25 | plant | 0 | - | 0 | 1.5 | - | - | USDA sr 169910 |
| prutasan | Suha (`suha`) | Pummelo, raw | 1 cup sections (190 g) | 410 | 30 | plant | 0 | - | 0 | 1.5 | - | tacrolimus | USDA sr 167754 |
| prutasan | Grapefruit (`grapefruit`) | Grapefruit, raw, pink and red and white, all areas | 1/2 medium (128 g) | 180 | 10 | plant | 0 | - | 0 | 1.0 | - | tacrolimus | USDA sr 173033 |
| prutasan | Abukado (`abukado`) | Avocados, raw, all commercial varieties | 1/2 fruit (100 g) (100 g) | 485 | 50 | plant | 5 | - | 0 | 2.0 | - | - | USDA sr 171705 |
| prutasan | Buko juice (tubig ng buko) (`buko`) | Coconut water, unsweetened | 1 cup (240 mL) (240 g) | 395 | 10 | plant | 60 | - | 240 | 0.5 | - | - | USDA fn 2707572 |
| isdaan | Bangus, inihaw (`bangus`) | Fish, milkfish, cooked, dry heat | 85 g (3 oz) cooked (85 g) | 320 | 175 | animal | 80 | toyo 290 | 0 | 22.5 | noSauce | - | USDA sr 171995 |
| isdaan | Bangus, hilaw (`bangus_hilaw`) | Fish, milkfish, raw | 85 g (3 oz) raw (85 g) | 250 | 140 | animal | 60 | - | 0 | 17.5 | - | raw | USDA sr 173675 |
| isdaan | Tilapia, inihaw (`tilapia`) | Fish, tilapia, cooked, dry heat | 1 fillet (87 g) | 330 | 175 | animal | 50 | patis 395 | 0 | 23.0 | noSauce | - | USDA sr 175177 |
| isdaan | Hipon, nilaga (`hipon`) | Crustaceans, shrimp, cooked | 85 g (3 oz) cooked (85 g) | 220 | 200 | animal | 95 | - | 0 | 20.5 | - | - | USDA sr 175180 |
| isdaan | Pusit, prito (`pusit`) | Mollusks, squid, mixed species, cooked, fried | 85 g (3 oz) (85 g) | 235 | 215 | animal | 260 | patis 395 | 0 | 15.0 | noSauce | - | USDA sr 171982 |
| isdaan | Itlog, nilaga (`itlog`) | Egg, whole, cooked, hard-boiled | 1 large (50 g) | 65 | 85 | animal | 60 | - | 0 | 6.5 | - | - | USDA sr 173424 |
| isdaan | Manok, inihaw (dibdib) (`manok`) | Chicken, broilers or fryers, breast, meat only, cooked, roasted | 1/2 breast (86 g) (86 g) | 220 | 195 | animal | 65 | patis 395 | 0 | 26.5 | noSauce | - | USDA sr 171477 |
| isdaan | Baboy, inihaw (lomo) (`baboy`) | Pork, fresh, loin, whole, separable lean and fat, cooked, roasted | 85 g (3 oz) (85 g) | 345 | 205 | animal | 50 | toyo 290 | 0 | 23.0 | noSauce | - | USDA sr 167821 |
| isdaan | Baka, nilaga (kasim) (`baka`) | Beef, chuck for stew, separable lean and fat, choice, cooked, braised | 85 g (3 oz) (85 g) | 270 | 190 | animal | 55 | - | 0 | 27.5 | - | - | USDA sr 171205 |
| isdaan | Tokwa (`tokwa`) | Tofu, raw, regular, prepared with calcium sulfate | 1/2 cup cubes (124 g) | 150 | 120 | plant | 10 | toyo 880 | 0 | 10.0 | noSauce | - | USDA sr 172476 |
| sarisari | Hotdog (`hotdog`) | Frankfurter, meat and poultry, low fat | 1 piece (standard 50 g) (50 g) | 130 | 80 | additive | 490 | - | 0 | 8.0 | - | - | USDA sr 169866 |
| sarisari | Luncheon meat (`luncheon`) | Luncheon meat, pork with ham, minced, canned, includes Spam (Hormel) | 2 oz (56 g) (56 g) | 230 | 85 | additive | 790 | - | 0 | 7.5 | rinse | - | USDA sr 172951 |
| sarisari | Corned beef (`cornedbeef`) | Beef, cured, corned beef, canned | 2 oz (56 g) (56 g) | 75 | 60 | additive | 500 | - | 0 | 15.0 | rinse | - | USDA sr 170602 |
| sarisari | Sardinas sa kamatis (`sardinas`) | Fish, sardine, Pacific, canned in tomato sauce, drained solids with bone | 1 cup drained (89 g) (89 g) | 305 | 325 | animal | 370 | - | 0 | 18.5 | rinse | - | USDA sr 175140 |
| sarisari | Instant noodles (pancit canton/mami), tuyo (`noodles`) | Soup, ramen noodle, any flavor, dry | 1 pack dry (81 g) (81 g) | 145 | 95 | additive | 1505 | - | 0 | 8.0 | - | - | USDA sr 171177 |
| sarisari | Longganisa (smoked pork sausage) (`longganisa`) | Sausage, smoked link sausage, pork | 1 link (68 g) (68 g) | 330 | 105 | additive | 560 | - | 0 | 8.0 | - | - | USDA sr 174584 |
| sarisari | Keso (processed cheese) (`keso`) | Cheese, pasteurized process, American, without added vitamin D | 1 oz slice (28 g) (28 g) | 35 | 180 | additive | 470 | - | 0 | 5.0 | - | - | USDA sr 171290 |
| sarisari | Biskwit (salted crackers) (`crackers`) | Crackers, saltines (includes oyster, soda, soup) | 5 crackers (15 g) (15 g) | 25 | 15 | plant | 140 | - | 0 | 1.5 | - | - | USDA sr 172746 |
| sarisari | Sabaw cube (chicken) (`cube`) | Soup, chicken broth cubes, dry | 1 cube (4.8 g) (4.8 g) | 20 | 10 | additive | 1150 | - | 0 | 0.5 | - | - | USDA sr 171563 |
| sarisari | Softdrink (cola) (`cola`) | Beverages, carbonated, cola, regular | 1 can (12 fl oz, 370 g) (370 g) | 20 | 35 | additive | 10 | - | 355 | 0.0 | - | - | USDA sr 174852 |
| sarisari | Gatas evaporada (`evap`) | Milk, canned, evaporated, with added vitamin D and without added vitamin A | 1/2 cup (126 g) (126 g) | 380 | 255 | animal | 135 | - | 125 | 8.5 | - | - | USDA sr 171276 |
| karinderya | Kanin (`kanin`) | Rice, white, long-grain, regular, enriched, cooked | 1 cup cooked (158 g) | 55 | 70 | plant | 0 | - | 0 | 4.5 | - | - | USDA sr 168878 |
| karinderya | Nilagang manok (dibdib) (`nilagang_manok`) | Chicken, broilers or fryers, breast, meat only, cooked, stewed | 1/2 breast (95 g) (95 g) | 180 | 155 | animal | 60 | - | 0 | 27.5 | - | - | USDA sr 171478 |
| karinderya | Nilagang baka (`nilagang_baka`) | Beef, chuck for stew, separable lean and fat, choice, cooked, braised | 85 g (3 oz) (85 g) | 270 | 190 | animal | 55 | - | 0 | 27.5 | - | - | USDA sr 171205 |
| karinderya | Nilagang baboy (lomo) (`nilagang_baboy`) | Pork, fresh, loin, whole, separable lean and fat, cooked, braised | 85 g (3 oz) (85 g) | 320 | 155 | animal | 40 | - | 0 | 23.0 | - | - | USDA sr 167819 |
| karinderya | Monggo, nilaga (`monggo`) | Mungo beans, mature seeds, cooked, boiled, without salt | 1 cup cooked (180 g) | 415 | 280 | plant | 15 | - | 0 | 13.5 | - | - | USDA sr 172427 |
| karinderya | Sabaw ng manok at gulay (`sabaw_manok`) | Soup, chicken and vegetable, canned, ready-to-serve | 1 cup (240 mL) (255 g) | 340 | 90 | animal | 585 | - | 240 | 5.0 | halfSabaw | - | USDA sr 171546 |
| karinderya | Nilaga-style sabaw (baka at gulay) (`sabaw_nilaga`) | Soup, beef and vegetables, canned, ready-to-serve | 1 cup (240 mL) (250 g) | 435 | 120 | animal | 815 | - | 240 | 8.0 | halfSabaw | - | USDA sr 171190 |
| karinderya | Sabaw na may noodles (mami-style) (`sabaw_noodle`) | Soup, chunky chicken noodle, canned, ready-to-serve | 1 cup (240 mL) (243 g) | 285 | 85 | animal | 745 | - | 240 | 7.5 | halfSabaw | - | USDA sr 171148 |
| karinderya | Lugaw (payak) (`lugaw`) | Rice, white, long-grain, regular, enriched, cooked | 1 bowl (240 mL): 79 g cooked rice + 160 mL water (79 g) | 30 | 35 | plant | 0 | - | 240 | 2.0 | halfSabaw | - | USDA sr 168878 |

Counts: gulayan 10, isdaan 10, karinderya 9, prutasan 10, sarisari 11.

## 2. Six patients (all fictional): DRAFT targets

**The guideline anchors were written from memory and must be checked by Dr. Rivero against the source documents.** Phosphorus is absorbed phosphorus (meter units). The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription. Where no guideline gives a number the table says so.

| Patient | Reference weight | K mg | Phos mg (absorbed) | Na mg | Fluid mL | Protein g | Basis (DRAFT) |
|---|---|---|---|---|---|---|---|
| Aling Remedios, CKD 3a, DM, HTN | 70 kg | no cap | 600 | 2,000 | 900 | 56 | K: none (normal K; teaching value). Phos, fluid: teaching values. Na: KDIGO 2024 <2 g/day (KDOQI 2020 <2.3 g). Protein: KDIGO 2024 0.8 g/kg x 70. |
| Mang Teodoro, CKD 4, K 5.6 | 60 kg | 2,000 | 500 | 2,000 | 800 | 48 | K, phos, fluid: teaching values. Na: KDIGO 2024. Protein: KDIGO 2024 0.8 g/kg x 60. |
| Aling Perla, CKD 5 not on dialysis, high phos | 58 kg | 2,500 | 450 | 2,000 | 800 | 35 | K, phos, fluid: teaching values. Na: KDIGO 2024. Protein: KDOQI 2020 0.55-0.60 g/kg x 58 = 32-35. |
| Mang Ernesto, hemodialysis | 62 kg | 2,500 | 500 | 2,000 | 700 | 75 | K, phos, fluid: teaching values. Na: KDOQI 2020 <2.3 g, KDIGO 2024 <2 g. Protein: KDOQI 2020 1.0-1.2 g/kg x 62 = 62-74, set at top. |
| Aling Cora, peritoneal dialysis | 70 kg | 3,000 | 550 | 2,000 | 800 | 85 | K, phos, fluid: teaching values. Na as above. Protein: KDOQI 2020 1.0-1.2 g/kg x 70 = 70-84, set at top. |
| Ginoo Ramon, transplant 6 months | 75 kg | 3,500 | 600 | 2,000 | 900 | 60 | K, phos, fluid, Na: teaching values. Protein: 0.8 g/kg x 75. Rules: no raw animal foods; no pummelo or grapefruit (tacrolimus). |

## 3. Model factors (from the design spec, unchanged)

| Factor | Value | Where used |
|---|---|---|
| Absorbed phosphorus weight, additive / animal / plant | 0.9 / 0.5 / 0.3 | phosphorus meter |
| Leach (peel, cut, boil in plenty of water, discard) | K x 0.7 | kamote, gabi, saba |
| Rinse canned food | Na x 0.7 | luncheon meat, corned beef, sardinas |
| Half sabaw | fluid x 0.5, Na x 0.5 | soups and lugaw |
| Swap sauce (noSauce) | removes Sauce Na | foods with a dipping sauce |
| Zones, caps | green to 100%, amber to 115%, red beyond | K, phos, Na, fluid |
| Protein zone | green 90-120% of target | protein |

## 4. Proxies to confirm

A food is a stand-in (`proxy: true` in foods.js) only when the USDA item is a different food from the one named. The game shows these as "Stand-in: ..." on the card. Portion and unit definitions are listed separately and shown as "Portion note: ...".

- **Petsay, nilaga** (`petsay`): USDA pe-tsai (napa) cabbage used for pechay; it is not pak-choi.
- **Kalabasa, nilaga** (`kalabasa`): USDA pumpkin used for kalabasa squash.
- **Saging na saba, nilaga** (`saba`): USDA FNDDS cooked plantain used for saba.
- **Saging na lakatan** (`lakatan`): USDA banana used for lakatan.
- **Bangus, hilaw** (`bangus_hilaw`): Plain raw milkfish data standing in for kinilaw; the dish is not modeled.
- **Hipon, nilaga** (`hipon`): USDA cooked shrimp, mixed species.
- **Pusit, prito** (`pusit`): USDA fried (battered) squid used for pusit prito.
- **Hotdog** (`hotdog`): USDA low-fat frankfurter used for hotdog.
- **Instant noodles (pancit canton/mami), tuyo** (`noodles`): USDA dry ramen (any flavor), package without the flavor packet, used for pancit canton and mami.
- **Longganisa (smoked pork sausage)** (`longganisa`): USDA smoked pork link sausage used for longganisa; it is not a sweet-garlic Filipino recipe.
- **Nilagang manok (dibdib)** (`nilagang_manok`): Plain USDA stewed chicken breast stands in for nilagang manok; the dish is not modeled.
- **Nilagang baka** (`nilagang_baka`): Plain USDA braised beef chuck stands in for nilagang baka; the dish is not modeled.
- **Nilagang baboy (lomo)** (`nilagang_baboy`): Plain USDA braised pork loin stands in for nilagang baboy; the dish is not modeled.
- **Sabaw ng manok at gulay** (`sabaw_manok`): USDA canned chicken and vegetable soup stands in for home sabaw; canned soup is saltier than home sabaw.
- **Nilaga-style sabaw (baka at gulay)** (`sabaw_nilaga`): USDA canned beef and vegetable soup stands in for nilagang baka sabaw.
- **Sabaw na may noodles (mami-style)** (`sabaw_noodle`): USDA canned chunky chicken noodle soup stands in for mami-style sabaw.
- **Lugaw (payak)** (`lugaw`): Computed, not a USDA dish: minerals and protein of 79 g cooked white rice. Real lugaw with broth, patis, chicken or toppings has more sodium and protein.

### Portion notes to confirm

- **Repolyo, nilaga** (`repolyo`): 1 cup = 2 x USDA 0.5 cup (75 g).
- **Saging na saba, nilaga** (`saba`): Portion of 100 g is a stated standard; sodium of 120 mg per 100 g is as in the FNDDS record.
- **Abukado** (`abukado`): 1/2 of the USDA fruit (201 g), about 100 g.
- **Buko juice (tubig ng buko)** (`buko`): 1 cup = 240 g, the FNDDS standard.
- **Hotdog** (`hotdog`): Piece weight of 50 g is a stated standard.
- **Corned beef** (`cornedbeef`): 56 g = 2 x USDA 1 oz.
- **Sardinas sa kamatis** (`sardinas`): 1 cup drained = 89 g, as in the USDA portion table.
- **Instant noodles (pancit canton/mami), tuyo** (`noodles`): 81 g dry; cooking water is not counted in fluid.
- **Softdrink (cola)** (`cola`): Fluid of 355 mL is the can volume.
- **Gatas evaporada** (`evap`): Fluid of 125 mL is the volume of 1/2 cup.
- **Lugaw (payak)** (`lugaw`): The ratio of 1/2 cup rice to 160 mL water is a game assumption; the added water contributes no minerals.

- All `sarisari` ingredient labels, including the cola label, are **illustrative labels**, not real products or brands. Mineral values come from the USDA item named.
- Foods that are not stand-ins still use the closest USDA item; none is a Filipino-recipe value.

## 5. Could not source or unsure

- Checked against the supplied extract and absent: kangkong, galunggong, tuyo and dilis (only `Fish, mackerel, salted` exists), bagoong, white bread/pandesal, raw apple, raw orange, fluid whole or low-fat milk. The extract was keyword-filtered, so "not in the extract" does not mean "not in USDA"; these may be added from the full USDA database.
- Real kinilaw, adobo, sinigang, tinola and pinakbet: no USDA equivalent; not modeled. The only raw item is plain raw milkfish (`bangus_hilaw`).
- Hotdog piece weight (50 g), saba portion (100 g), half-avocado (100 g of a 201 g fruit), and the 5 g patis teaspoon are stated standard portions, not USDA household weights for that food.
- Saba (FNDDS cooked plantain) carries 120 mg sodium per 100 g in the source record; left as is.
- Teaching factors (0.7, 0.5, 0.9/0.5/0.3) are conservative simplifications, not measured effects.
- The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription. Phosphorus and potassium targets are teaching values with no guideline number; guideline anchors were written from memory.

## 6. Differences from the calculators

The site calculators (calc-potassium-load, calc-phosphorus-load, calc-sodium-intake) were not used as a source. Where they overlap, differences come from different USDA items and portions (for example bangus phosphorus 175 mg here for an 85 g portion vs 200 mg per 100 g in the calculator). Not reconciled; flagged for review.

## At go-live

Append docs/arcade/palengke-plate-whats-new-entry.json (set its date to the go-live day) to the top of `entries` in data/site-updates.json, then run `python3 tools/updates/build_updates.py`.

## Game copy to confirm

Every clinical sentence the game can show, verbatim, so each line can be approved or edited. Sources of truth: `profiles.js` (per patient) and `copy.js` (generic). Fictional-patient labels and the footer line are not clinical and are not listed.

### Aling Remedios (`ckd3a`)

- **Summary:** CKD stage 3a with type 2 diabetes and hypertension. Potassium is normal on her labs.
- **Why it matters, k:** Her potassium is in the normal range, so this plate has no potassium limit for her; her care team sets that for each person.
- **Why it matters, phos:** Her kidneys clear less phosphorus than before, so keeping the absorbed amount in range helps protect her bones and blood vessels over time.
- **Why it matters, na:** Sodium holds water and raises blood pressure, which matters for her kidneys and her high blood pressure.
- **Why it matters, fluid:** At this stage her kidneys still remove most fluid, so the fluid meter is a gentle check that soups, ice and juicy fruit add up.
- **Why it matters, protein:** A moderate protein target gives her body what it needs without adding extra waste for her kidneys to clear.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** Sodium comes first. With a normal potassium, fruit and vegetables are not the enemy.
- **Contrast:** For a person with a high potassium, the same plate would need smaller portions of the high-potassium foods.

### Mang Teodoro (`ckd4k`)

- **Summary:** CKD stage 4 on a RAAS inhibitor. Potassium is 5.6 mmol/L today.
- **Why it matters, k:** His blood potassium is high on today's labs, so extra potassium from the plate adds to a level that is already above the usual range.
- **Why it matters, phos:** His phosphorus is on the high side on today's labs, so the absorbed amount on the plate matters more than the listed amount.
- **Why it matters, na:** Sodium holds water and raises blood pressure, which adds strain to kidneys with reduced function.
- **Why it matters, fluid:** As kidney function falls, extra fluid is harder to clear, so soup, ice and juicy fruit are counted.
- **Why it matters, protein:** His protein target is moderate: enough for his body, without adding more waste than his kidneys can clear.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** Potassium matters now. Portion size and boiling in plenty of water keep favorite foods on the plate.
- **Contrast:** If his potassium came down, the same foods could return in larger portions.

### Aling Perla (`ckd5p`)

- **Summary:** CKD stage 5, not on dialysis. Phosphorus is high.
- **Why it matters, k:** With very low kidney function, potassium clears slowly, so the whole day's total matters.
- **Why it matters, phos:** Her phosphorus is high on today's labs, so absorbed phosphorus is the number to watch; additives are absorbed almost fully.
- **Why it matters, na:** Her kidneys remove little sodium, so what she eats tends to stay, along with extra water.
- **Why it matters, fluid:** Her kidneys remove little fluid, so soup, ice and juicy fruit add up.
- **Why it matters, protein:** Her protein target is lower, to limit waste buildup while still feeding her body.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** Where phosphorus comes from matters: additives, animal foods and plants are absorbed very differently.
- **Contrast:** On dialysis, her protein target would rise and phosphorus would be managed with the dialysis prescription and binders.

### Mang Ernesto (`hd`)

- **Summary:** In-center hemodialysis three times a week, with the long weekend gap ahead.
- **Why it matters, k:** Between sessions potassium builds up with little kidney function to clear it, and dialysis removes it only during treatment.
- **Why it matters, phos:** Dialysis removes only part of the phosphorus he eats, so absorbed phosphorus still counts, and additives are absorbed the most.
- **Why it matters, na:** Sodium drives thirst, and thirst drives fluid gain between sessions.
- **Why it matters, fluid:** Fluid taken in between sessions has to be removed during dialysis, so a smaller gain makes treatment easier on his body.
- **Why it matters, protein:** Dialysis removes some protein along with waste, so his protein target is higher than before dialysis.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** Sodium drives thirst and fluid drives weight gain between sessions. Protein needs go up.
- **Contrast:** A patient with more urine output or a different dialysis schedule would have a different fluid target.

### Aling Cora (`pd`)

- **Summary:** Peritoneal dialysis every day. Protein is lost into the dialysate.
- **Why it matters, k:** People on peritoneal dialysis often have more room for potassium because dialysis runs every day; the amount is set from each person's blood tests.
- **Why it matters, phos:** Peritoneal dialysis removes some phosphorus every day, but not all of it, so absorbed phosphorus still counts.
- **Why it matters, na:** Sodium drives thirst and fluid gain, which the daily exchanges then have to remove.
- **Why it matters, fluid:** Fluid taken in has to be removed by the daily exchanges, so soup, ice and juicy fruit are counted.
- **Why it matters, protein:** Peritoneal dialysis loses some protein into the drained fluid, so her protein target is the highest of the six.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** Protein is the highest of the six. Potassium is often more liberal; phosphorus still counts.
- **Contrast:** On hemodialysis, her potassium target would often be tighter.

### Ginoo Ramon (`ktx`)

- **Summary:** Six months after a kidney transplant, taking tacrolimus.
- **Why it matters, k:** A working transplant clears potassium well, but some transplant medicines can raise it, so the total still counts.
- **Why it matters, phos:** The absorbed amount is what the body takes up, so additives count the most even with a working transplant.
- **Why it matters, na:** Sodium raises blood pressure, which matters for the health of the transplanted kidney.
- **Why it matters, fluid:** A working transplant removes fluid well, so the fluid meter is a general check for him.
- **Why it matters, protein:** His protein target is moderate: enough for his body without adding extra waste.
- **Fluid note:** The fluid meter counts only liquid in the foods on the plate (soups, drinks, ice, watermelon); drinking water is outside the game, and 700 to 900 mL is a game-balance teaching value, not a fluid prescription.
- **Lesson:** New rules after transplant: food safety with raw foods, sodium and sugar. Pummelo and grapefruit can raise tacrolimus levels, which is why this plate leaves them out.
- **Contrast:** The tacrolimus and immune-suppression reasons behind these rules are specific to transplant.
- **Brief note:** After a transplant, raw animal foods and pummelo or grapefruit change what a plate does for this patient. You can still add them, and the result will show why.
- **Rule explanation, noRaw:** This plate has raw animal food ({foods}). After a transplant, medicines that quiet the immune system make raw fish and shellfish a food-safety risk, so this plate scored no stars.
- **Rule explanation, noTacrolimusFruit:** This plate has {foods}. Pummelo and grapefruit can raise tacrolimus levels, so a plate with them scores no stars here.

### Result and adjust templates (all patients)

- **Adjust, k:** Boiling root crops and saba in plenty of water, then discarding the water, lowers potassium. Smaller or fewer portions of high-potassium foods help too.
- **Adjust, phos:** Look at the label for "phos" additives; they are absorbed almost fully. Fish, meat, egg and dairy are absorbed about half, plant foods least.
- **Adjust, na:** Most of the sodium on this plate came from {top}. Skipping the sauce, rinsing canned food or measuring the sabaw lowers sodium on the foods that offer those steps.
- **Adjust, naNoTop:** Skipping the sauce, rinsing canned food or measuring the sabaw lowers sodium on the foods that offer those steps.
- **Adjust, fluid:** Soup, ice and juicy fruit count as fluid. Measuring the sabaw lowers it.
- **Adjust, proteinLow:** Protein is a target to reach. A serving from {stalls} would raise it.
- **Adjust, proteinHigh:** Protein went past its target. Fewer or smaller protein servings would bring it back.
- **Phosphorus weights line:** Teaching weights for absorbed phosphorus: additives about 90%, animal foods about 50%, plant foods about 30%.
- **Result line, 0 stars:** This plate did not fit this patient today.
- **Result line, 1 star:** Nothing went over, and there is room to improve.
- **Result line, 2 stars:** Close to ideal. Protein is on target and nothing went over.
- **Result line, 3 stars:** A well-balanced day for this patient.
- **No-limit line:** No limit for this patient.
- **Detail notice:** Fictional patient. This is a teaching target for {name}, not advice for you.
- **Result notice:** Fictional patient. This is a teaching result, not a diet for you; your own targets come from your kidney care team.
- **Brief notice:** Fictional patient. Do not apply these targets to yourself; your own targets come from your kidney care team.
- **Targets note:** Day totals, about. Teaching targets for this fictional person.
- **Home notice:** Each patient below is fictional. Their targets are teaching ranges for the game, not advice for you.

### Dialogs

- **How to play:** How to play Build a day for a fictional patient. Meet the patient and read what today’s plate must respect. Choose a meal slot, then tap foods at the five stalls. Each tap adds one serving. Use the kusina buttons on a food in your plate: boil and discard the water, rinse, skip the sauce, measure the sabaw. On sari-sari items, flip the label. Watch the five meters, and tap one to see why it matters for this patient. Fill breakfast, lunch and dinner, then serve the plate. There is no timer. Sound effects are off until you turn them on with the speaker button at the top; they are short and soft, and your choice stays on this device with your stars.
- **Learning notes & sources:** Learning notes & sources How the numbers work Every patient is fictional. Their targets are teaching ranges for this game, not advice for you. Food values are approximate, rounded, and come from USDA FoodData Central. Some foods use a close stand-in, and the card says so. Real portions, brands and recipes vary. The phosphorus meter counts absorbed phosphorus using teaching weights: additives about 90%, animal foods about 50%, plant foods about 30%. Kusina steps are described as lowering a number, never by an exact amount. Ingredient labels are illustrative, not from a real product. This game is for learning only. A person’s own targets for potassium, phosphorus, sodium, fluid and protein come from their kidney care team.
