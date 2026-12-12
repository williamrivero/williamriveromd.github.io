/* RCM ingredient-list checker (window.RCMIngredients). Used by the CKD Label Scanner (guides/ckd-label-scanner.html).
   A curated, cited library of label ingredients worth knowing about, in two separate groups:
     kidney  = cautions that come from kidney physiology (phosphate, potassium, sodium, aluminum, nephrotoxic herbs, oxalate)
     general = general-health and cancer-classification flags (IARC group, regulator status), for everyone
   Severity is per kidney context (early CKD, CKD G3-G5 not on dialysis, hemodialysis, peritoneal dialysis, transplant).
   Every entry carries sources (REFS keys). Herb entries between the HERBS markers are GENERATED from
   drugs/rx-check-data.json by tools/nutrition/build_ingredients.py: edit herbs there (Rx Check), not here.
   Education, not individual advice. Matching is by words and INS/E codes on the list as read. Dec 2026. */
(function (root) {
  'use strict';

  var REFS = {
    KDOQI20: { c: 'Ikizler TA, Burrowes JD, Byham-Gray LD, et al. KDOQI clinical practice guideline for nutrition in CKD: 2020 update. Am J Kidney Dis. 2020;76(3 Suppl 1):S1-S107 (NKF with the Academy of Nutrition and Dietetics).', u: 'https://doi.org/10.1053/j.ajkd.2020.05.006' },
    KDIGO24: { c: 'KDIGO CKD Work Group. KDIGO 2024 clinical practice guideline for the evaluation and management of chronic kidney disease. Kidney Int. 2024;105(4S):S117-S314 (sodium below 2 g/day).', u: 'https://doi.org/10.1016/j.kint.2023.10.018' },
    KDIGO17: { c: 'KDIGO CKD-MBD Update Work Group. KDIGO 2017 clinical practice guideline update for CKD-mineral and bone disorder. Kidney Int Suppl. 2017;7(1):1-59 (avoid long-term aluminum exposure).', u: 'https://kdigo.org/wp-content/uploads/2017/02/2017-KDIGO-CKD-MBD-GL-Update.pdf' },
    SUL09: { c: 'Sullivan C, Sayre SS, Leon JB, et al. Effect of food additives on hyperphosphatemia among patients with end-stage renal disease: a randomized controlled trial. JAMA. 2009;301(6):629-635.', u: 'https://doi.org/10.1001/jama.2009.96' },
    KZ10: { c: 'Kalantar-Zadeh K, Gutekunst L, Mehrotra R, et al. Understanding sources of dietary phosphorus in the treatment of patients with chronic kidney disease. Clin J Am Soc Nephrol. 2010;5(3):519-530.', u: 'https://doi.org/10.2215/CJN.06080809' },
    PAR18: { c: "Parpia AS, L'Abbé M, Goldstein M, et al. The impact of additives on the phosphorus, potassium, and sodium content of commonly consumed meat, poultry, and fish products among patients with chronic kidney disease. J Ren Nutr. 2018;28(2):83-90.", u: 'https://doi.org/10.1053/j.jrn.2017.08.013' },
    FDAMSG: { c: 'US Food and Drug Administration. Questions and answers on monosodium glutamate (MSG) (MSG has about one third the sodium of table salt).', u: 'https://www.fda.gov/food/food-additives-petitions/questions-and-answers-monosodium-glutamate-msg' },
    BAK13: { c: "Bakul G, Unni VN, Seethaleksmy NV, et al. Acute oxalate nephropathy due to 'Averrhoa bilimbi' fruit juice ingestion. Indian J Nephrol. 2013;23(4):297-300.", u: 'https://doi.org/10.4103/0971-4065.114481' },
    IARC: { c: 'International Agency for Research on Cancer. IARC Monographs: list of classifications by agent (Group 1 carcinogenic, 2A probably, 2B possibly carcinogenic to humans; a hazard rating, not a measure of risk at usual intakes).', u: 'https://monographs.iarc.who.int/list-of-classifications' },
    BOU15: { c: 'Bouvard V, Loomis D, Guyton KZ, et al. Carcinogenicity of consumption of red and processed meat. Lancet Oncol. 2015;16(16):1599-1600 (processed meat Group 1; about 18% more colorectal cancer per 50 g eaten daily).', u: 'https://doi.org/10.1016/S1470-2045(15)00444-1' },
    GRO06: { c: 'Grosse Y, Baan R, Straif K, et al. Carcinogenicity of nitrate, nitrite, and cyanobacterial peptide toxins. Lancet Oncol. 2006;7(8):628-629 (ingested nitrate or nitrite under conditions that form N-nitroso compounds: Group 2A).', u: 'https://doi.org/10.1016/S1470-2045(06)70789-6' },
    RIB23: { c: 'Riboli E, Beland FA, Lachenmeier DW, et al. Carcinogenicity of aspartame, methyleugenol, and isoeugenol. Lancet Oncol. 2023;24(8):848-850 (aspartame Group 2B; JECFA kept the acceptable daily intake at 40 mg/kg).', u: 'https://doi.org/10.1016/S1470-2045(23)00341-8' },
    MCC07: { c: 'McCann D, Barrett A, Cooper A, et al. Food additives and hyperactive behaviour in 3-year-old and 8/9-year-old children in the community: a randomised, double-blinded, placebo-controlled trial. Lancet. 2007;370(9598):1560-1567.', u: 'https://doi.org/10.1016/S0140-6736(07)61306-3' },
    WIT23: { c: 'Witkowski M, Nemet I, Alamri H, et al. The artificial sweetener erythritol and cardiovascular event risk. Nat Med. 2023;29(3):710-718 (observational association plus platelet studies; not proof of harm).', u: 'https://doi.org/10.1038/s41591-023-02223-9' },
    EFSA21: { c: 'European Food Safety Authority. Titanium dioxide: E171 no longer considered safe when used as a food additive (May 6, 2021). The EU then removed E171 from its permitted list in 2022.', u: 'https://www.efsa.europa.eu/en/news/titanium-dioxide-e171-no-longer-considered-safe-when-used-food-additive' },
    FDARED3: { c: 'US Food and Drug Administration. FDA to revoke authorization for the use of Red No. 3 in food and ingested drugs (January 15, 2025; based on thyroid tumors in male rats under the Delaney Clause).', u: 'https://www.fda.gov/food/hfp-constituent-updates/fda-revoke-authorization-use-red-no-3-food-and-ingested-drugs' },
    FDABVO: { c: 'US Food and Drug Administration. FDA revokes regulation allowing the use of brominated vegetable oil (BVO) in food (July 2, 2024).', u: 'https://www.fda.gov/food/hfp-constituent-updates/fda-revokes-regulation-allowing-use-brominated-vegetable-oil-bvo-food' },
    PHBRO: { c: 'Philippines Bureau of Food and Drugs. BFD Circular No. 4, s. 1998: Ban on potassium bromate (phase-out as a flour treatment agent under A.O. 25, s. 1996).', u: 'https://dev.lawyerly.ph/laws/45268' },
    PHTFA: { c: 'Philippines Department of Health. Administrative Order No. 2021-0039: National policy on the elimination of industrially produced trans-fatty acids (bans production, import and sale of partially hydrogenated oils).', u: 'https://leap.unep.org/en/countries/ph/national-legislation/administrative-order-no-2021-0039-national-policy-elimination' },
    FDAPHO: { c: 'US Food and Drug Administration. Final determination regarding partially hydrogenated oils (removing trans fat), 2015.', u: 'https://www.fda.gov/food/food-additives-petitions/final-determination-regarding-partially-hydrogenated-oils-removing-trans-fat' },
    FDACAF: { c: 'US Food and Drug Administration. Spilling the beans: how much caffeine is too much? (up to 400 mg/day is not generally linked to harm in healthy adults).', u: 'https://www.fda.gov/consumers/consumer-updates/spilling-beans-how-much-caffeine-too-much' },
    FDABZ: { c: 'US Food and Drug Administration. Questions and answers on the occurrence of benzene in soft drinks and other beverages (benzoate with ascorbic acid can form benzene).', u: 'https://www.fda.gov/food/process-contaminants-food/questions-and-answers-occurrence-benzene-soft-drinks-and-other-beverages' }
  };

  // lv = level by kidney context: early (CKD G1-G2), nd (G3-G5 not on dialysis), hd, pd, tx. 'avoid' | 'limit' | 'note' | null
  // pw = position-weighted: one step higher (to 'limit' at most) when among the first three ingredients (listed by weight)
  // kf = potassium entry: one step higher when the profile has hyperkalemia
  // glv = level when shown as a general-health flag; iarc = IARC group; reg = regulator status
  var E = [
    // ───────── Kidney: phosphorus ─────────
    { id: 'phosphate-additive', cat: 'kidney', grp: 'Phosphorus', name: 'Phosphate additives',
      re: "phosphoric acid|(?:mono|di|tri|tetra)?(?:sodium|potassium|calcium|ammonium|magnesium|aluminum|aluminium)\\s+(?:acid\\s+)?(?:pyro|tripoly|poly|hexameta|meta|ortho)?phosphates?|(?:pyro|tripoly|poly|hexameta)phosphates?|phosphates?|stpp|sapp|shmp|bone phosphate",
      ins: ['338', '339', '340', '341', '343', '450', '451', '452', '542'],
      names: 'phosphoric acid (338), sodium/potassium/calcium phosphates (339-341), magnesium phosphates (343), diphosphates/pyrophosphates (450), triphosphates/STPP (451), polyphosphates/SHMP (452), bone phosphate (542)',
      lv: { early: 'note', nd: 'limit', hd: 'avoid', pd: 'avoid', tx: 'note' },
      why: 'Phosphate added in processing is inorganic and almost fully absorbed, while the phosphorus that occurs naturally in food is only partly absorbed (about 40 to 60%, less from plant seeds). Failing kidneys cannot clear the extra load, so serum phosphorus, FGF23 and PTH rise, which drives bone disease and vascular calcification. Most labels do not list phosphorus, so the ingredient list is the only clue.',
      ctx: { early: 'Kidneys still clear phosphorus well at this stage. Choosing fewer additive-rich foods is a good habit, not a strict rule.',
        nd: 'If serum phosphorus is high, phosphate additives are the first thing to cut (KDOQI 2020 advises weighing the bioavailability of the phosphorus source).',
        hd: 'Three dialysis sessions a week remove only part of the phosphorus eaten. In a randomized trial, teaching dialysis patients to avoid phosphate additives lowered serum phosphorus by 0.6 mg/dL in 3 months.',
        pd: 'Peritoneal dialysis removes phosphorus slowly and steadily but often not enough. Additive phosphorus adds up quickly.',
        tx: 'After a transplant, phosphorus is often low in the first months. Later, the usual healthy-diet advice applies.' },
      src: ['KDOQI20', 'KZ10', 'SUL09', 'PAR18'] },
    { id: 'high-p-food', cat: 'kidney', grp: 'Phosphorus', name: 'Naturally phosphorus-rich ingredients', pw: true,
      re: "milk powder|powdered milk|milk solids|non-?fat (?:dry )?milk|skim(?:med)? milk powder|whole milk powder|cheese(?: powder)?|whey(?: powder| protein)?|casein(?:ate)?|milk protein|cocoa(?: powder)?|cacao|tablea|chocolate|egg yolk|organ meat|liver|peanuts?|mani|cashews?|almonds?|sesame",
      names: 'milk powder, milk solids, cheese, whey, casein, cocoa/tablea, chocolate, egg yolk, liver, nuts and seeds',
      lv: { early: null, nd: 'note', hd: 'note', pd: 'note', tx: null },
      why: 'These foods carry phosphorus bound to protein (organic phosphorus), which is absorbed less than additive phosphate. They matter most when they are a main ingredient (listed first) and serum phosphorus is high.',
      ctx: { hd: 'Dialysis patients need protein, so do not cut good protein foods blindly. Compare the phosphorus-to-protein ratio and take binders with meals as prescribed.',
        pd: 'Peritoneal dialysis loses protein into the fluid, so protein foods stay important. Focus first on additive phosphate.' },
      src: ['KDOQI20', 'KZ10'] },

    // ───────── Kidney: potassium ─────────
    { id: 'kcl', cat: 'kidney', grp: 'Potassium', name: 'Potassium chloride (salt substitute)', kf: true,
      re: "potassium chloride|kcl|lite salt|light salt|low[- ]sodium salt|reduced[- ]sodium salt|salt substitute|potassium salt",
      ins: ['508'],
      names: 'potassium chloride, KCl, INS 508, "lite" or low-sodium salt, salt substitute',
      lv: { early: 'note', nd: 'limit', hd: 'avoid', pd: 'note', tx: 'limit' },
      why: 'Salt substitutes and "reduced-sodium" foods swap sodium chloride for potassium chloride. Healthy kidneys excrete the extra potassium; failing kidneys may not, and potassium-raising medicines (ACE inhibitors, ARBs, spironolactone, finerenone, tacrolimus) add to the risk. High potassium can cause dangerous heart rhythms with few warning symptoms.',
      ctx: { nd: 'Avoid salt substitutes if potassium has ever been high or you take an ACE inhibitor, ARB, spironolactone or finerenone. Ask before using one.',
        hd: 'Between sessions, potassium builds up, and it is highest before the first session after the long weekend gap. A salt substitute can tip that over.',
        pd: 'Low potassium is common on peritoneal dialysis, so this matters less, but check your latest potassium first.',
        tx: 'Tacrolimus and cyclosporine raise potassium. Check with your transplant team before using a salt substitute.' },
      src: ['KDOQI20', 'PAR18'] },
    { id: 'k-additive', cat: 'kidney', grp: 'Potassium', name: 'Potassium additives', kf: true,
      re: "potassium (?:lactate|citrate|carbonate|bicarbonate|hydroxide|acetate|diacetate|glutamate|alginate|phosphates?|tartrate|polyphosphate)|lye water|kansui|potash",
      ins: ['261', '326', '332', '336', '402', '501', '515', '525', '622'],
      names: 'potassium lactate (326), citrate (332), carbonate/bicarbonate (501), hydroxide (525), acetate (261), glutamate (622), alginate (402), lye water / kansui (in noodles and kakanin)',
      lv: { early: null, nd: 'limit', hd: 'limit', pd: 'note', tx: 'limit' },
      why: 'Potassium additives are fully absorbed and rarely appear on the Nutrition Facts panel. In a chemical analysis of packaged meat, poultry and fish, products that listed a potassium additive had about 900 mg potassium per 100 g, two to three times more than the same foods without one.',
      ctx: { hd: 'Count these as hidden potassium, especially in processed meats and "low-sodium" products.', pd: 'Usually less of a concern on peritoneal dialysis unless your potassium runs high.' },
      src: ['PAR18', 'KDOQI20'] },
    { id: 'k-preservative', cat: 'kidney', grp: 'Potassium', name: 'Potassium preservatives (sorbate, benzoate, metabisulfite)',
      re: "potassium (?:sorbate|benzoate|metabisulfite|metabisulphite|nitrate|nitrite)",
      ins: ['202', '212', '224', '249', '252'],
      names: 'potassium sorbate (202), potassium benzoate (212), potassium metabisulfite (224), potassium nitrite/nitrate (249, 252)',
      lv: { early: null, nd: 'note', hd: 'note', pd: null, tx: 'note' },
      why: 'Preservatives are used in small amounts, so one product adds little potassium. They matter when many processed foods are eaten in a day and potassium is already high.',
      src: ['PAR18'] },
    { id: 'high-k-food', cat: 'kidney', grp: 'Potassium', name: 'Potassium-rich ingredients', pw: true, kf: true,
      re: "tomato(?:es)?(?: paste| puree| purée| powder| concentrate| sauce)?|kamatis|banana(?: chips| flour)?|saging|coconut water|buko(?: juice| water)?|molasses|potato (?:flakes|powder|granules)|dehydrated potato|dried potato|raisins?|prunes?|dates|dried (?:mango|apricots?|fruit)|avocado|orange juice(?: concentrate)?|malunggay|moringa|monggo|mung beans?|mongo|soy(?:bean)? (?:flour|protein|milk powder)|spinach powder|kangkong|seaweed|beet(?:root)? powder",
      names: 'tomato paste/powder (kamatis), banana (saging), coconut water (buko), molasses, potato flakes, dried fruit, avocado, orange juice, malunggay/moringa, monggo, soy flour',
      lv: { early: null, nd: 'note', hd: 'note', pd: null, tx: null },
      why: 'Ingredient lists run from most to least by weight. A potassium-rich food near the top of the list means the product itself is probably potassium-rich, even when the label shows no potassium value.',
      ctx: { nd: 'Matters if serum potassium runs high (KDOQI 2020: adjust potassium intake to blood levels, not to a fixed number).', hd: 'Matters most when it is a main ingredient. Watch portions on the days before the long gap.' },
      src: ['KDOQI20'] },

    // ───────── Kidney: sodium ─────────
    { id: 'salt', cat: 'kidney', grp: 'Sodium', name: 'Salt and salty condiments', pw: true,
      re: "salt|asin|sea salt|rock salt|iodi[sz]ed salt|himalayan salt|soy sauce|toyo|fish sauce|patis|shrimp paste|bagoong|alamang|oyster sauce|seasoning (?:mix|granules|powder|cubes?)|bouillon|broth (?:cube|powder)|stock (?:cube|powder)|miso|salted egg|itlog na maalat|tuyo|daing|tinapa|dried salted fish",
      names: 'salt (asin), soy sauce (toyo), fish sauce (patis), shrimp paste (bagoong, alamang), oyster sauce, seasoning granules and cubes, bouillon, salted egg, tuyo/daing',
      lv: { early: 'note', nd: 'note', hd: 'limit', pd: 'note', tx: 'note' },
      why: 'Sodium holds water. In CKD it raises blood pressure and proteinuria and blunts the effect of ACE inhibitors, ARBs and SGLT2 inhibitors. KDIGO 2024 advises less than 2 g of sodium a day (about 5 g of salt). One tablespoon of patis or toyo can hold about 1,000 to 1,400 mg of sodium.',
      ctx: { hd: 'Sodium drives thirst, and thirst drives weight gain between sessions, cramps and low blood pressure on dialysis. Salt is often the hidden reason fluid limits are hard to keep.',
        pd: 'Sodium raises thirst and fluid load, which pushes you toward stronger (higher-glucose) bags.',
        tx: 'Steroids and calcineurin inhibitors raise blood pressure; a low-sodium diet helps protect the new kidney.' },
      src: ['KDIGO24', 'KDOQI20'] },
    { id: 'na-additive', cat: 'kidney', grp: 'Sodium', name: 'Sodium additives (MSG/vetsin and others)',
      re: "monosodium glutamate|msg|vetsin|ajinomoto|disodium (?:inosinate|guanylate|5[’']?-?ribonucleotides?)|sodium (?:benzoate|bicarbonate|nitrite|nitrate|erythorbate|ascorbate|carbonate|citrate|alginate|caseinate|propionate|acetate|diacetate|lactate|metabisulfite|metabisulphite|bisulfite|sulfite|saccharin|cyclamate|carboxymethyl ?cellulose)|baking soda|bicarbonate of soda|saccharin sodium|cmc",
      ins: ['211', '221', '222', '223', '250', '251', '262', '281', '301', '316', '325', '331', '401', '466', '500', '621', '627', '631', '635'],
      names: 'MSG / vetsin (621), disodium inosinate and guanylate (627, 631, 635), sodium benzoate (211), sodium nitrite/nitrate (250, 251), baking soda (500), sodium citrate (331), sodium erythorbate/ascorbate (316, 301), sodium metabisulfite (223)',
      lv: { early: 'note', nd: 'note', hd: 'note', pd: 'note', tx: 'note' },
      why: 'These add sodium beyond the salt itself. MSG has about one third the sodium of table salt, so it is not a reason to panic, but in instant noodles and snack seasonings it adds to an already salty product.',
      ctx: { nd: 'Baking soda (sodium bicarbonate) is sometimes prescribed for acidosis; in food it only adds sodium.' },
      src: ['FDAMSG', 'KDIGO24'] },

    // ───────── Kidney: other ─────────
    { id: 'aluminum', cat: 'kidney', grp: 'Aluminum', name: 'Aluminum-containing additives',
      re: "sodium aluminum (?:phosphate|sulfate)|sodium aluminium (?:phosphate|sulphate)|aluminum (?:sulfate|silicate|lake)|aluminium (?:sulphate|silicate|lake)|potassium aluminum sulfate|ammonium aluminum sulfate|alum|tawas|lake",
      ins: ['173', '520', '521', '522', '523', '541', '554', '555', '556', '559'],
      names: 'sodium aluminum phosphate (541, in some baking powders), alum / tawas (521-523), aluminum silicates (554-559), color "lakes" (aluminum-based dyes), aluminum (173)',
      lv: { early: null, nd: 'note', hd: 'limit', pd: 'limit', tx: null },
      why: 'Absorbed aluminum leaves the body through the kidneys. In kidney failure it can build up in bone and brain (aluminum bone disease, anemia, encephalopathy), which is why KDIGO advises against long-term aluminum binders. Food additives carry far less aluminum than old binders, but they add to the total.',
      src: ['KDIGO17'] },
    { id: 'kamias', cat: 'kidney', grp: 'Oxalate', name: 'Kamias (bilimbi, Averrhoa bilimbi)',
      re: "kamias|bilimbi|averrhoa bilimbi",
      names: 'kamias, bilimbi',
      lv: { early: 'limit', nd: 'avoid', hd: 'avoid', pd: 'avoid', tx: 'avoid' },
      why: 'Kamias is a close relative of balimbing (star fruit) and is very high in oxalic acid. Concentrated kamias juice, often taken as a home remedy, has caused acute oxalate nephropathy: in one case series 10 people developed kidney failure and 7 needed hemodialysis. A sour note in sinigang is very different from drinking the juice.',
      src: ['BAK13'] },
    { id: 'sugar-alcohol', cat: 'kidney', grp: 'Sweeteners', name: 'Sugar alcohols (polyols)',
      re: "sorbitol|mannitol|xylitol|maltitol|isomalt|lactitol|erythritol|polyols?",
      ins: ['420', '421', '953', '965', '966', '967', '968'],
      names: 'sorbitol (420), mannitol (421), isomalt (953), maltitol (965), lactitol (966), xylitol (967), erythritol (968)',
      lv: { early: null, nd: 'note', hd: 'note', pd: 'note', tx: 'note' },
      why: 'Polyols are poorly absorbed and can cause bloating and diarrhea in large amounts; diarrhea can dehydrate a person with CKD and upset potassium. Erythritol is absorbed and then removed almost entirely by the kidneys, so blood levels likely stay higher for longer when kidney function is low. In diabetes, "sugar-free" products made with polyols still count toward carbohydrate.',
      src: ['WIT23'] },
    { id: 'caffeine', cat: 'kidney', grp: 'Stimulants', name: 'Caffeine and energy-drink stimulants',
      re: "caffeine|guarana|kola nut|cola nut|yerba mate|green tea extract|green coffee extract|taurine|synephrine|bitter orange|citrus aurantium|energy blend",
      names: 'caffeine, guarana, kola nut, yerba mate, green tea or green coffee extract, taurine, synephrine (bitter orange)',
      lv: { early: 'note', nd: 'note', hd: 'note', pd: 'note', tx: 'note' },
      why: 'Caffeine raises blood pressure for a few hours, and stimulant blends (guarana, synephrine) add more caffeine than the label total suggests. Energy drinks also bring sugar, sodium and fluid volume. The FDA cites up to 400 mg of caffeine a day as not usually harmful for healthy adults; people with CKD, heart rhythm problems or uncontrolled blood pressure should aim lower.',
      ctx: { hd: 'A can or bottle counts toward the fluid limit.', pd: 'A can or bottle counts toward the fluid limit.' },
      src: ['FDACAF'] },

    // ───────── General health and cancer classification ─────────
    { id: 'nitrite', cat: 'general', grp: 'Cancer classification', name: 'Nitrite and nitrate curing salts',
      re: "sodium nitrite|potassium nitrite|sodium nitrate|potassium nitrate|curing salt|prague powder|salitre|saltpet(?:er|re)|celery (?:powder|juice powder|extract)|cultured celery",
      ins: ['249', '250', '251', '252'],
      names: 'sodium nitrite (250), potassium nitrite (249), sodium/potassium nitrate (251, 252), curing salt, salitre, celery powder (a "natural" nitrite source)',
      glv: 'limit', iarc: '2A',
      why: 'Nitrite keeps cured meat pink and prevents botulism. In the stomach and during high-heat cooking it can form N-nitroso compounds. IARC classes ingested nitrate or nitrite under conditions that form these compounds as probably carcinogenic (Group 2A). "No nitrite added" products cured with celery powder still contain nitrite.',
      reg: 'Permitted at set limits (Codex, US FDA/USDA, Philippine FDA).',
      src: ['GRO06', 'IARC'] },
    { id: 'processed-meat', cat: 'general', grp: 'Cancer classification', name: 'Processed (cured) meat', rule: true,
      glv: 'limit', iarc: '1',
      why: 'Meat that is cured with nitrite, salted or smoked (ham, bacon, hotdog, longganisa, tocino, corned beef, luncheon meat, embutido) is classified by IARC as carcinogenic to humans (Group 1), based on colorectal cancer. The risk is dose-related: each 50 g eaten daily raised colorectal cancer risk by about 18%. Group 1 means the evidence is strong, not that the risk is as large as tobacco.',
      ctx: { all: 'For the kidney, these products are also high in sodium and often carry phosphate and potassium additives.' },
      reg: 'Sold legally everywhere; the advice is to eat less, not none.',
      src: ['BOU15', 'IARC'] },
    { id: 'bromate', cat: 'general', grp: 'Cancer classification', name: 'Potassium bromate',
      re: "potassium bromate|bromated flour|bromate",
      ins: ['924'],
      names: 'potassium bromate (INS 924), bromated flour',
      glv: 'avoid', iarc: '2B',
      why: 'A flour improver for bread. IARC classes it as possibly carcinogenic (Group 2B); in rats it caused kidney (renal tubular) and thyroid tumors. Proper baking breaks most of it down, but residues remain when too much is used or baking is short.',
      reg: 'Banned in the Philippines (phased out under A.O. 25 s. 1996; BFD Circular 4 s. 1998), and not permitted in the EU, UK or Canada. Still allowed in the US.',
      ctx: { all: 'If it appears on a pack sold in the Philippines, the product is not compliant. You can report it to the FDA Philippines.' },
      src: ['IARC', 'PHBRO'] },
    { id: 'tio2', cat: 'general', grp: 'Regulator concern', name: 'Titanium dioxide (whitener)',
      re: "titanium dioxide|tio2|ci 77891",
      ins: ['171'],
      names: 'titanium dioxide, INS/E 171, CI 77891',
      glv: 'note', iarc: '2B',
      why: 'A white coloring in candies, icing, gum and coffee creamers. IARC classes it as 2B based on inhaled dust in rats, not food. In 2021 EFSA concluded it could no longer be considered safe as a food additive because concerns about damage to DNA could not be ruled out after eating nanoparticles.',
      reg: 'Removed from the EU permitted list in 2022. Still permitted by Codex and the US FDA.',
      src: ['EFSA21', 'IARC'] },
    { id: 'bha', cat: 'general', grp: 'Cancer classification', name: 'BHA (butylated hydroxyanisole)',
      re: "butylated hydroxyanisole|bha",
      ins: ['320'],
      names: 'BHA, INS 320',
      glv: 'note', iarc: '2B',
      why: 'An antioxidant that keeps fats from going rancid (chips, instant noodles, cereals). IARC classes it as possibly carcinogenic (Group 2B), based on forestomach tumors in rodents, an organ humans do not have. Regulators permit it at low limits.',
      reg: 'Permitted at set limits (Codex, US FDA, EU).',
      src: ['IARC'] },
    { id: 'caramel-color', cat: 'general', grp: 'Cancer classification', name: 'Caramel color (ammonia or sulfite-ammonia process)',
      re: "caramel colou?r(?:ing)?(?: (?:iii|iv|class iii|class iv))?|ammonia caramel|sulfite ammonia caramel|sulphite ammonia caramel",
      ins: ['150c', '150d'],
      names: 'caramel color, INS 150c (ammonia caramel), 150d (sulfite-ammonia caramel)',
      glv: 'note', iarc: '2B',
      why: 'Classes III and IV caramel color (used in colas, soy sauce, gravies) can contain 4-methylimidazole (4-MEI), which IARC classes as possibly carcinogenic (Group 2B) from mouse studies. Levels in food are regulated and usually low; a label that says only "caramel color" does not tell you which class was used.',
      reg: 'Permitted with 4-MEI limits (Codex/JECFA, EU, US).',
      src: ['IARC'] },
    { id: 'aspartame', cat: 'general', grp: 'Cancer classification', name: 'Aspartame',
      re: "aspartame",
      ins: ['951'],
      names: 'aspartame, INS 951',
      glv: 'note', iarc: '2B',
      why: 'IARC classed aspartame as possibly carcinogenic (Group 2B) in 2023 on limited evidence for liver cancer. At the same time, JECFA kept the acceptable daily intake at 40 mg/kg, which is many cans of diet soda a day. It also contains phenylalanine (a warning for people with PKU).',
      reg: 'Permitted (Codex, US FDA, EU, Philippine FDA).',
      src: ['RIB23', 'IARC'] },
    { id: 'red3', cat: 'general', grp: 'Regulator concern', name: 'Erythrosine (Red No. 3)',
      re: "erythrosine?|red (?:no\\.? ?)?3|fd&c red (?:no\\.? ?)?3",
      ins: ['127'],
      names: 'erythrosine, FD&C Red No. 3, INS/E 127',
      glv: 'note',
      why: 'A cherry-pink dye. The US FDA revoked its use in food in January 2025 because high doses caused thyroid tumors in male rats (a mechanism FDA says does not apply to humans; the law requires the ban).',
      reg: 'Revoked in US foods (compliance by January 2027); EU limits it to cocktail and candied cherries.',
      src: ['FDARED3'] },
    { id: 'azo-dyes', cat: 'general', grp: 'Children', name: 'Synthetic azo dyes (Southampton colors)',
      re: "tartrazine|sunset yellow|allura red|carmoisine|azorubine|ponceau 4r|quinoline yellow|yellow (?:no\\.? ?)?5|yellow (?:no\\.? ?)?6|red (?:no\\.? ?)?40|fd&c (?:yellow|red) (?:no\\.? ?)?(?:5|6|40)",
      ins: ['102', '104', '110', '122', '124', '129'],
      names: 'tartrazine/Yellow 5 (102), quinoline yellow (104), sunset yellow/Yellow 6 (110), carmoisine (122), ponceau 4R (124), allura red/Red 40 (129)',
      glv: 'note',
      why: 'Not carcinogens. A randomized trial found that mixes of these colors with sodium benzoate increased hyperactive behavior in children, and the EU now requires a warning on foods that contain them.',
      reg: 'Permitted; EU labels must say "may have an adverse effect on activity and attention in children."',
      src: ['MCC07'] },
    { id: 'bvo', cat: 'general', grp: 'Regulator concern', name: 'Brominated vegetable oil (BVO)',
      re: "brominated vegetable oil|bvo",
      ins: ['443'],
      names: 'brominated vegetable oil, BVO, INS 443',
      glv: 'limit',
      why: 'Used to keep citrus flavor suspended in sodas. Bromine builds up in body fat, and animal studies showed thyroid effects; the US FDA revoked its use in 2024.',
      reg: 'Revoked in the US (2024); not permitted in the EU.',
      src: ['FDABVO'] },
    { id: 'pho', cat: 'general', grp: 'Heart', name: 'Partially hydrogenated oil (trans fat)',
      re: "partially[- ]hydrogenated",
      names: 'partially hydrogenated vegetable/palm/soybean oil',
      glv: 'avoid',
      why: 'Industrial trans fat raises LDL cholesterol and lowers HDL. Heart and blood-vessel disease is the leading cause of death in CKD and on dialysis, so this is a fat to avoid completely.',
      reg: 'Banned in the Philippines (DOH A.O. 2021-0039) and no longer GRAS in the US (2015). Fully hydrogenated oil and interesterified fats are not the same thing.',
      ctx: { all: 'If it appears on a pack sold in the Philippines, the product is not compliant.' },
      src: ['PHTFA', 'FDAPHO'] },
    { id: 'alcohol', cat: 'general', grp: 'Cancer classification', name: 'Alcohol (ethanol)',
      re: "ethanol|ethyl alcohol|alcohol|rum|brandy|whiske?y|vodka|wine|beer|lambanog|tapuy|liqueur|sake|mirin",
      glv: 'note', iarc: '1',
      why: 'Alcoholic beverages are carcinogenic to humans (IARC Group 1). Small amounts used as a flavoring in food mostly cook off. Alcohol also interacts with many medicines.',
      reg: 'Permitted.',
      src: ['IARC'] },
    { id: 'benzene-pair', cat: 'general', grp: 'Regulator concern', name: 'Benzoate together with vitamin C', rule: true,
      glv: 'note',
      why: 'In drinks, benzoate preservatives and ascorbic acid (vitamin C) can react, especially with heat and light, to form small amounts of benzene, a known carcinogen. Manufacturers were asked to reformulate, and most products tested well below drinking-water limits.',
      reg: 'Both ingredients are permitted; benzene is monitored as a contaminant.',
      src: ['FDABZ'] },
    { id: 'erythritol-gen', cat: 'general', grp: 'Heart', name: 'Erythritol', rule: true,
      glv: 'note',
      why: 'In a 2023 study, people with higher blood erythritol had more heart attacks and strokes, and erythritol made platelets stickier in laboratory tests. This is an association, not proof, but it is worth knowing for people with heart disease or kidney failure.',
      reg: 'Permitted (Codex, EU, US).',
      src: ['WIT23'] },
    { id: 'sulfites', cat: 'general', grp: 'Allergy', name: 'Sulfites',
      re: "sodium metabisulfite|sodium metabisulphite|potassium metabisulfite|sodium bisulfite|sodium sulfite|sulfur dioxide|sulphur dioxide|sulfites?|sulphites?",
      ins: ['220', '221', '222', '223', '224', '225', '226', '227', '228'],
      names: 'sulfur dioxide (220), sodium sulfite/bisulfite/metabisulfite (221-223), potassium metabisulfite (224)',
      glv: 'note',
      why: 'Sulfites preserve dried fruit, wine and some shrimp. They can trigger asthma attacks and allergic-type reactions in sensitive people, which is why they must be declared.',
      reg: 'Permitted; must be declared above set amounts.',
      src: ['IARC'] }
  ];

  // ─── HERBS (generated by tools/nutrition/build_ingredients.py from drugs/rx-check-data.json; do not edit by hand) ───
  var HERBS = [{"id":"aristolochia","n":"Aristolochia herbs (aristolochic acid)","aka":["aristolochia","aristolochic acid","mu tong","fang ji","guang fang ji","ma dou ling","birthwort","snakeroot","guaco"],"l":"avoid","sh":"Avoid: irreversible nephropathy and urothelial cancer","t":"Aristolochic acid causes irreversible interstitial nephritis and urothelial (bladder, ureter) cancer, and the nephropathy can progress to kidney failure even after the herb is stopped. Found in some Chinese herbal weight-loss pills and preparations (Mu Tong, Fang Ji, Ma Dou Ling). The Belgian slimming-pill epidemic of the 1990s caused hundreds of cases of kidney failure. No safe dose.","src":["GUIDE","VAN93","DEB08","JAD17"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"VAN93":{"c":"Vanherweghem, J. L., Depierreux, M., Tielemans, C., Abramowicz, D., Dratwa, M., Jadoul, M., Richard, C., Vandervelde, D., Verbeelen, D., & Vanhaelen-Fastre, R. (1993). Rapidly progressive interstitial renal fibrosis in young women: Association with slimming regimen including Chinese herbs. Lancet, 341(8842), 387–391.","u":"https://doi.org/10.1016/0140-6736(93)92984-2"},"DEB08":{"c":"Debelle, F. D., Vanherweghem, J. L., & Nortier, J. L. (2008). Aristolochic acid nephropathy: A worldwide problem. Kidney International, 74(2), 158–169.","u":"https://doi.org/10.1038/ki.2008.129"},"JAD17":{"c":"Jadot, I., Declèves, A. E., Nortier, J., & Caron, N. (2017). An integrated view of aristolochic acid nephropathy: Update of the literature. International Journal of Molecular Sciences, 18(2), 297.","u":"https://doi.org/10.3390/ijms18020297"}}},{"id":"star-fruit","n":"Star fruit (balimbing)","aka":["star fruit","starfruit","balimbing","carambola","averrhoa carambola"],"l":"avoid","sh":"Avoid in CKD and dialysis: oxalate AKI, neurotoxicity","t":"Star fruit contains oxalate and a neurotoxin (caramboxin). Acute oxalate nephropathy needing hemodialysis has followed large amounts of sour star fruit juice, especially on an empty stomach or when dehydrated (Chen 2001). In 32 patients with kidney failure, star fruit caused intractable hiccups, vomiting, confusion and seizures; those promptly treated with hemodialysis recovered, while severe cases left untreated or treated with peritoneal dialysis did not survive (Neto 2003). The guide advises against star fruit in CKD.","src":["GUIDE","CHEN01","NETO03"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"CHEN01":{"c":"Chen, C. L., Fang, H. C., Chou, K. J., Wang, J. S., & Chung, H. M. (2001). Acute oxalate nephropathy after ingestion of star fruit. American Journal of Kidney Diseases, 37(2), 418–422.","u":"https://doi.org/10.1053/ajkd.2001.21333"},"NETO03":{"c":"Neto, M. M., da Costa, J. A. C., Garcia-Cairasco, N., Netto, J. C., Nakagawa, B., & Dantas, M. (2003). Intoxication by star fruit (Averrhoa carambola) in 32 uraemic patients: Treatment and outcome. Nephrology Dialysis Transplantation, 18(1), 120–125.","u":"https://doi.org/10.1093/ndt/18.1.120"}}},{"id":"heavy-metal","n":"Chinese patent medicines with heavy metals","aka":["chinese patent medicine","cinnabar","realgar","zhu sha"],"l":"avoid","sh":"Avoid: heavy-metal nephropathy","t":"Some traditional Chinese patent pills contain unlabeled arsenic, mercury or lead, sometimes as deliberate ingredients (cinnabar = mercury sulfide; realgar = arsenic sulfide). Chronic ingestion causes heavy-metal nephropathy: tubular dysfunction, proteinuria, Fanconi syndrome.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"tawa-tawa","n":"Tawa-tawa (Euphorbia hirta)","aka":["tawa tawa","tawatawa","euphorbia hirta","gatas gatas"],"l":"adjust","sh":"Caution; not for CKD or prolonged use","t":"Widely used in the Philippines during dengue outbreaks. Contains tannins and compounds with renal tubular toxicity in animal models. Use in CKD or for prolonged periods is not recommended; dengue itself can cause AKI.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"roselle","n":"Roselle / hibiscus (sorrel) tea","aka":["roselle","hibiscus tea","hibiscus sabdariffa","hibiscus extract","sorrel","bissap"],"l":"adjust","sh":"Oxalate: avoid regular use in CKD","t":"High oxalate content. In CKD, impaired oxalate excretion leads to calcium oxalate deposition; large amounts (several glasses a day) have caused AKI in CKD. Regular use as a health drink in CKD is inadvisable.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"st-johns-wort","n":"St John's wort (Hypericum)","aka":["st john's wort","st johns wort","st. john's wort","hypericum"],"l":"avoid","sh":"Lowers tacrolimus and cyclosporine levels","t":"Induces CYP3A4 and lowers levels of cyclosporine, tacrolimus and many other drugs. In 10 kidney transplant recipients, 2 weeks of St John's wort extract cut the dose-corrected tacrolimus AUC from 180 to 75.9 ng/mL·h, and the median tacrolimus dose needed rose from 4.5 to 8.0 mg/day; mycophenolic acid was unaffected (Mai 2003). Risk of rejection.","src":["GUIDE","MAI03"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"MAI03":{"c":"Mai, I., Störmer, E., Bauer, S., Krüger, H., Budde, K., & Roots, I. (2003). Impact of St John's wort treatment on the pharmacokinetics of tacrolimus and mycophenolic acid in renal transplant patients. Nephrology Dialysis Transplantation, 18(4), 819–822.","u":"https://doi.org/10.1093/ndt/gfg002"}}},{"id":"ginkgo","n":"Ginkgo biloba","aka":["ginkgo","gingko","ginkgo biloba"],"l":"adjust","sh":"Bleeding risk with anticoagulants","t":"Ginkgo increases bleeding risk with anticoagulants. Disclose all supplement use.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"ginseng","n":"Ginseng","aka":["ginseng","panax"],"l":"nodata","sh":"Drug interactions; disclose","t":"Listed among supplements with significant drug interactions in CKD. Disclose to the nephrologist; no reviewed kidney dosing.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"licorice","n":"Licorice root","aka":["licorice","liquorice","glycyrrhiza","licorice root","gan cao"],"l":"adjust","sh":"Hypertension and hypokalemia","t":"Licorice root causes hypertension and hypokalemia, directly worsening CKD management.","src":["GUIDE","GAB07"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"GAB07":{"c":"Gabardi, S., Munz, K., & Ulbricht, C. (2007). A review of dietary supplement-induced renal dysfunction. Clinical Journal of the American Society of Nephrology, 2(4), 757–765.","u":"https://doi.org/10.2215/CJN.00500107"}}},{"id":"noni","n":"Noni juice (Morinda citrifolia)","aka":["noni","noni juice","morinda citrifolia","apatot","bangkoro"],"l":"adjust","sh":"Hidden potassium source","t":"A man with chronic kidney disease developed hyperkalemia while taking noni juice despite a low-potassium diet; noni juice samples contained 56.3 mEq/L of potassium, similar to orange and tomato juice (Mueller 2000).","src":["MUE00"],"refs":{"MUE00":{"c":"Mueller, B. A., Scott, M. K., Sowinski, K. M., & Prag, K. A. (2000). Noni juice (Morinda citrifolia): Hidden potential for hyperkalemia? American Journal of Kidney Diseases, 35(2), 310–312.","u":"https://doi.org/10.1016/s0272-6386(00)70342-8"}}},{"id":"chromium","n":"Chromium picolinate","aka":["chromium","chromium picolinate"],"l":"avoid","sh":"Accumulates in CKD; tubular injury","t":"Sold for blood sugar control and weight loss. Chromium is excreted by the kidneys and accumulates in CKD; toxicity causes tubular dysfunction and proteinuria.","src":["GUIDE","GAB07"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"GAB07":{"c":"Gabardi, S., Munz, K., & Ulbricht, C. (2007). A review of dietary supplement-induced renal dysfunction. Clinical Journal of the American Society of Nephrology, 2(4), 757–765.","u":"https://doi.org/10.2215/CJN.00500107"}}},{"id":"protein","n":"Protein powders, creatine and amino acids","aka":["creatine","creatine monohydrate"],"l":"adjust","sh":"Only with renal dietitian guidance","t":"Whey protein, branched-chain amino acids and creatine raise urea generation and protein load. The guide advises against them in CKD stage 3 and beyond without specific guidance from a renal dietitian. Creatine also raises serum creatinine, which can be mistaken for falling kidney function.","src":["GUIDE","GAB07"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"},"GAB07":{"c":"Gabardi, S., Munz, K., & Ulbricht, C. (2007). A review of dietary supplement-induced renal dysfunction. Clinical Journal of the American Society of Nephrology, 2(4), 757–765.","u":"https://doi.org/10.2215/CJN.00500107"}}},{"id":"sambong","n":"Sambong (Blumea balsamifera)","aka":["sambong","blumea balsamifera","blumea"],"l":"adjust","sh":"Use with caution; diuretic effect","t":"DOH-approved herbal for kidney stones and as a diuretic. Generally considered safe, but its diuretic effect may affect fluid and electrolyte balance in CKD. Use with caution and inform the nephrologist.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"lagundi","n":"Lagundi (Vitex negundo)","aka":["lagundi","vitex negundo"],"l":"adjust","sh":"Short courses only; limited CKD data","t":"Limited data in CKD. Short-course use for acute symptoms appears low risk in non-advanced CKD; avoid chronic use.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"bayabas","n":"Bayabas (guava leaf)","aka":["guava leaf","guava leaves","bayabas leaf","dahon ng bayabas"],"l":"adjust","sh":"Topical fine; avoid large oral amounts","t":"High tannin content; chronic ingestion may affect kidney function. Topical use is safe; avoid ingesting large quantities.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"niyog-niyogan","n":"Niyog-niyogan (Quisqualis)","aka":["niyog niyogan","niyog-niyogan","quisqualis"],"l":"avoid","sh":"Avoid in CKD","t":"Seeds contain quisqualic acid; high doses are associated with neurotoxicity, and renal excretion is impaired in CKD. Use physician-prescribed antihelminthics instead.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"ulasimang-bato","n":"Ulasimang bato / pansit-pansitan","aka":["ulasimang bato","pansit pansitan","pansit-pansitan","peperomia"],"l":"adjust","sh":"Not a substitute for urate-lowering drugs","t":"Some evidence of a uricosuric effect. Interactions with allopurinol or febuxostat are not established. Do not substitute it for prescribed urate-lowering therapy; inform the nephrologist.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"tsaang-gubat","n":"Tsaang gubat","aka":["tsaang gubat","carmona","ehretia"],"l":"avoid","sh":"Avoid in CKD without physician guidance","t":"Limited kidney toxicity data; contains tannins and chronic use is uncharacterized. Avoid in CKD without physician guidance.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}},{"id":"akapulko","n":"Akapulko (Cassia alata)","aka":["akapulko","cassia alata","senna alata"],"l":"adjust","sh":"Topical only; do not ingest","t":"For skin fungal infections. Topical use only, with limited systemic absorption; ingestion is not recommended.","src":["GUIDE"],"refs":{"GUIDE":{"c":"renalcarematters.com. (2026). Herbal nephropathy: When traditional remedies damage kidneys [Guide].","u":"https://renalcarematters.com/guides/herbal-nephropathy"}}}];
  var HERB_REFS = {};
  // ─── /HERBS ───

  // IARC classes of herbs (not in the Rx Check data)
  var HERB_IARC = { aristolochia: '1' };
  // Rx Check level → label level by context
  function herbLevels(l) {
    if (l === 'avoid') return { early: 'avoid', nd: 'avoid', hd: 'avoid', pd: 'avoid', tx: 'avoid' };
    if (l === 'adjust') return { early: 'note', nd: 'limit', hd: 'limit', pd: 'limit', tx: 'limit' };
    return { early: 'note', nd: 'note', hd: 'note', pd: 'note', tx: 'note' };
  }
  HERBS.forEach(function (h) {
    Object.keys(h.refs || {}).forEach(function (k) { REFS['H:' + k] = h.refs[k]; });
    E.push({ id: 'herb-' + h.id, cat: 'kidney', grp: 'Herbs and remedies', name: h.n, herb: h.id,
      re: h.aka.map(function (a) { return a.replace(/[.*+?^${}()|[\]\\]/g, '\\$&').replace(/[\s-]+/g, '[\\s-]+'); }).join('|'),
      names: h.aka.join(', '), lv: herbLevels(h.l), iarc: HERB_IARC[h.id] || null,
      why: h.t, short: h.sh, src: (h.src || []).map(function (k) { return 'H:' + k; }) });
  });

  var RANK = { note: 1, limit: 2, avoid: 3 };
  var LEVEL_NAME = { avoid: 'Avoid', limit: 'Limit', note: 'Good to know' };
  function up(l, cap) { var order = ['note', 'limit', 'avoid'], i = order.indexOf(l || 'note'), c = order.indexOf(cap || 'avoid'); return order[Math.min(i + 1, Math.max(c, i))]; }

  function ctxOf(stage) {
    if (stage === 'hd' || stage === 'pd' || stage === 'tx') return stage;
    if (stage === 'g1') return 'early';
    if (/^g(3a|3b|4|5)$/.test(stage || '')) return 'nd';
    return 'none';
  }
  var CTX_LABEL = { early: 'CKD G1–G2', nd: 'CKD G3–G5, not on dialysis', hd: 'Hemodialysis', pd: 'Peritoneal dialysis', tx: 'Kidney transplant', none: 'No kidney disease entered' };

  // Compile matchers once
  E.forEach(function (e) { if (e.re) e._re = new RegExp('(?:^|[^a-z0-9])(' + e.re + ')(?![a-z0-9])', 'gi'); });
  var BY_INS = {};
  E.forEach(function (e) { (e.ins || []).forEach(function (c) { (BY_INS[c] = BY_INS[c] || []).push(e); }); });

  var MEAT = /(?:^|[^a-z])(pork|beef|chicken|turkey|meat|ham|bacon|hotdogs?|hot dogs?|sausages?|longganisa|longanisa|tocino|corned|luncheon|salami|pepperoni|chorizo|embutido|frankfurters?|vienna|jerky|tapa)(?![a-z])/i;

  function normalize(text) {
    return String(text || '').replace(/[\u2010-\u2015]/g, '-').replace(/-\s*\n\s*/g, '').replace(/\s+/g, ' ').trim();
  }
  // The ingredient list part of a label text (after "Ingredients:" / "Sangkap:"), else the whole text.
  function listPart(t) {
    var m = /(?:^|[^a-z])(?:ingredients?|mga sangkap|sangkap)\s*[:;.]\s*/i.exec(t) || /(?:^|\n)[ \t]*(?:ingredients?|mga sangkap|sangkap)[ \t]*\n\s*/i.exec(t);
    var s = m ? t.slice(m.index + m[0].length) : t;
    var stop = /(?:^|\s)(?:allergens?(?: information)?\s*:|nutrition (?:facts|information)|manufactured (?:by|for)|distributed by|best before|expiry|store in)/i.exec(s);
    return { text: stop ? s.slice(0, stop.index) : s, found: !!m };
  }
  // Top-level ingredient boundaries (commas/semicolons outside brackets) → start offsets
  function segments(s) {
    var out = [0], d = 0;
    for (var i = 0; i < s.length; i++) {
      var ch = s[i];
      if (ch === '(' || ch === '[') d++; else if ((ch === ')' || ch === ']') && d > 0) d--;
      else if ((ch === ',' || ch === ';') && d === 0) out.push(i + 1);
    }
    return out;
  }
  function posAt(segs, i) { var p = 0; for (var k = 0; k < segs.length; k++) if (segs[k] <= i) p = k; return p; }

  // INS/E codes: "INS 451", "E451", or bare codes inside brackets "(451, 452)", "500(ii)"
  function codesIn(s) {
    var out = [], re = /(?:\b(ins|e)\s?-?\s?)?(\d{3,4})([a-d])?(?:\s?\((?:i{1,3}|iv|v)\))?/gi, m;
    while ((m = re.exec(s))) {
      if (m.index > 0 && /[a-z0-9.]/i.test(s[m.index - 1])) continue;          // part of a longer word or number
      var before = s.slice(Math.max(0, m.index - 5), m.index), after = s.slice(re.lastIndex, re.lastIndex + 5);
      var ok = !!m[1] || (/(?:[(,\/&]|\band)\s*$/i.test(before) && /^\s*(?:[),;\/&.]|and\b|$)/i.test(after));
      if (!ok) continue;
      var code = m[2] + (m[3] ? m[3].toLowerCase() : '');
      out.push({ code: BY_INS[code] ? code : m[2], text: m[0].trim(), index: m.index });
    }
    return out;
  }

  /* scan(text, { stage, hyperkalemia }) → { items, kidney, general, ctx, listFound, count }
     item = { e, level, matches:[text], pos (0-based top-level position or null), why, ctxNote } */
  function scan(text, opt) {
    opt = opt || {};
    var t = normalize(text), part = listPart(t), s = part.text, low = s.toLowerCase(), segs = segments(s);
    var ctx = ctxOf(opt.stage), hit = {};
    function add(e, mtext, idx) {
      var h = hit[e.id] || (hit[e.id] = { e: e, matches: [], pos: null });
      var k = mtext.toLowerCase();
      if (h.matches.map(function (x) { return x.toLowerCase(); }).indexOf(k) < 0) h.matches.push(mtext);
      var p = posAt(segs, idx); if (h.pos === null || p < h.pos) h.pos = p;
    }
    if (!s) return { items: [], kidney: [], general: [], ctx: ctx, ctxLabel: CTX_LABEL[ctx], listFound: false, count: 0 };
    E.forEach(function (e) {
      if (!e._re) return;
      var re = new RegExp(e._re.source, 'gi'), m;
      while ((m = re.exec(low))) {
        var idx = m.index + m[0].indexOf(m[1]);
        var word = s.substr(idx, m[1].length);
        // generic words that only count in context
        if (e.id === 'phosphate-additive' && /^phosphates?$/i.test(word) && /potassium|sodium|calcium/.test(low.slice(Math.max(0, idx - 12), idx))) continue;
        if (e.id === 'aluminum' && /^lake$/i.test(word) && !/(?:colou?r|red|yellow|blue|green)\b[^,;]{0,15}$/i.test(low.slice(Math.max(0, idx - 25), idx))) continue;
        if (e.id === 'salt' && /salt\s+substitute|potassium\s+salt|lite\s+salt|low[- ]sodium\s+salt/i.test(low.slice(Math.max(0, idx - 16), idx + 20))) continue;
        if (e.id === 'alcohol' && /sugar alcohol|alcohols?\s*\(|benzyl|cetyl|stearyl|polyvinyl|wine vinegar|rum (?:flavou?r|essence)|alcohol[- ]free|non[- ]alcoholic/i.test(low.slice(Math.max(0, idx - 10), idx + 16))) continue;
        if (e.id === 'high-k-food' && /^dates$/i.test(word) && /best|expiry|production/i.test(low.slice(Math.max(0, idx - 12), idx))) continue;
        if (e.id === 'caffeine' && /decaf|caffeine[- ]free/i.test(low.slice(Math.max(0, idx - 8), idx + 14))) continue;
        add(e, word, idx);
      }
    });
    codesIn(s).forEach(function (c) { (BY_INS[c.code] || []).forEach(function (e) { add(e, /^\d/.test(c.text) ? 'INS ' + c.text : c.text.toUpperCase().replace(/^E\s?-?\s?/, 'E').replace(/^INS\s?-?\s?/, 'INS '), c.index); }); });

    // combined rules
    var nit = hit.nitrite;
    if (nit && MEAT.test(s)) { var pm = E.filter(function (e) { return e.id === 'processed-meat'; })[0]; hit['processed-meat'] = { e: pm, matches: [MEAT.exec(s)[1], nit.matches[0]], pos: null }; }
    var bz = /benzoate|\b(?:ins|e)\s?-?\s?21[12]\b|[(,]\s?21[12]\s?[),]/i.test(s), vc = /ascorbic acid|vitamin c|\b(?:ins|e)\s?-?\s?300\b|[(,]\s?300\s?[),]/i.test(s);
    if (bz && vc) hit['benzene-pair'] = { e: E.filter(function (e) { return e.id === 'benzene-pair'; })[0], matches: ['benzoate', 'ascorbic acid'], pos: null };
    if (hit['sugar-alcohol'] && hit['sugar-alcohol'].matches.some(function (x) { return /erythritol|968/i.test(x); }))
      hit['erythritol-gen'] = { e: E.filter(function (e) { return e.id === 'erythritol-gen'; })[0], matches: ['erythritol'], pos: null };
    // potassium phosphate is both a phosphate and a potassium additive (regex already covers both)

    var items = Object.keys(hit).map(function (k) {
      var h = hit[k], e = h.e, level;
      if (e.cat === 'general') level = e.glv || 'note';
      else {
        level = ctx === 'none' ? (e.lv && (e.lv.early || e.lv.nd) ? 'note' : null) : (e.lv ? e.lv[ctx] : null);
        if (level && e.pw && ctx !== 'none' && h.pos !== null && h.pos < 3) level = up(level, 'limit');
        if (!level && e.pw && h.pos !== null && h.pos < 3 && e.lv && (e.lv.nd || e.lv.hd) && ctx !== 'none') level = 'note';
        if (level && e.kf && opt.hyperkalemia && ctx !== 'none') level = up(level, e.id === 'kcl' ? 'avoid' : 'limit');
      }
      if (!level) return null;
      var c = e.ctx || {};
      return { e: e, id: e.id, cat: e.cat, level: level, levelName: LEVEL_NAME[level], matches: h.matches, pos: h.pos,
        ctxNote: c[ctx] || c.all || '', iarc: e.iarc || null };
    }).filter(Boolean);
    items.sort(function (a, b) { return RANK[b.level] - RANK[a.level] || (a.pos === null ? 99 : a.pos) - (b.pos === null ? 99 : b.pos); });
    return { items: items, kidney: items.filter(function (i) { return i.cat === 'kidney'; }), general: items.filter(function (i) { return i.cat === 'general'; }),
      ctx: ctx, ctxLabel: CTX_LABEL[ctx], listFound: part.found, count: items.length, text: s };
  }

  var API = { scan: scan, ctxOf: ctxOf, ENTRIES: E, REFS: REFS, LEVEL_NAME: LEVEL_NAME, CTX_LABEL: CTX_LABEL, codesIn: codesIn, listPart: listPart };
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
  root.RCMIngredients = API;
})(typeof window !== 'undefined' ? window : globalThis);
