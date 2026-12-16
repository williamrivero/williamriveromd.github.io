#!/usr/bin/env python3
"""Editorial-cartoon cover pages for patient handouts (Dr. Rivero asked, December 8, 2026).

Each cover = title block, the ink-and-watercolor cartoon (images/handouts/covers/cover-<slug>.jpg), the hook caption,
"The story behind the picture" (a composite Filipino case whose facts come from the handout), and an
"Inside this guide" list. Briefs and image prompts: /Handout Covers/cover-<slug>.md (Codex image generation).

    python3 docs/handouts/covers/cover_page.py --preview OUTDIR [slug ...]   # write preview PDFs, live files untouched
    python3 docs/handouts/covers/cover_page.py --apply [slug ...]             # add/refresh the cover in downloads/<slug>.html and re-render its PDF

The cover is injected right after <body ...>, so it works for every handout pipeline; --apply is idempotent
(re-running replaces the previous cover block). Rebuilding a handout from its generator drops the cover: run --apply again.
"""
import html as H
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DL = ROOT / 'downloads'
IMG = ROOT / 'images' / 'handouts' / 'covers'
START, END = '<!-- RCM-COVER:START -->', '<!-- RCM-COVER:END -->'

COVERS = {
 'rcm-kidney-donation-philippines': dict(
    strip='Kidney Donation in the Philippines', tag='Patient guide · Donation', accent='#1f7a4d',
    title='Giving a Kidney:<br><em>Living and After Death</em>',
    sub='Who may donate in the Philippines, what the work-up involves, the real risks, and how to pledge your organs. Donation is always your free choice: you may say no at any step.',
    alt="Editorial cartoon: a woman grafts a branch from her healthy mango tree onto her brother's bare tree while a nurse steadies her ladder and a broker is turned away at the gate.",
    caption='Can you give a kidney and keep your health?',
    story=['Ramon, 46, drives a tricycle in Batangas. When his kidneys failed, dialysis three times a week kept him alive but left him gray and tired, like the bare tree. His younger sister Joy, 38, a public school teacher, asked the question in the caption: <i>can I give him a kidney and stay healthy myself?</i>',
           'Over several months Joy had blood and urine tests, scans and talks with a <b>donor advocate</b>, the nurse at the ladder, who looked after only her and reminded her she could say no at any step. A man at the hospital gate offered to “find” a paid kidney instead; Joy turned him away and told the <b>ethics committee</b>.',
           'Today Ramon is off dialysis. Joy is back in her classroom, and her <b>remaining kidney does most of the work</b>, like the thicker branch on her tree. She sees her doctor every year for blood pressure, kidney function and urine tests.'],
    inside=[('Who may give?', '21 or older, related or emotionally related, giving freely.'),
            ('Who protects the donor?', 'Your donor advocate and the ethics committee.'),
            ('Will I stay healthy?', 'The real risks in numbers, and lifelong checkups.'),
            ('Giving after death:', 'pledge at 18 or older, and tell your family.')],
    warn=('Never for sale.', 'Buying or selling a kidney is a crime in the Philippines.')),
 'rcm-kidney-transplant-philippines': dict(
    strip='Kidney Transplant in the Philippines', tag='Patient guide · Transplant', accent='#1a6b72',
    title='Kidney Transplant<br><em>in the Philippines</em>',
    sub='The steps, the PhilHealth coverage, where to go, and how to care for a new kidney for life.',
    alt='Editorial cartoon: a kidney-shaped newcomer waves from a new house while a transplant recipient hands a stamped pass to two watchful barangay tanods, and a pomelo cart is turned back.',
    caption='The new neighbor stays as long as the pass is renewed.',
    story=['Dennis, 44, a jeepney dispatcher in Pampanga, spent two years on dialysis before his wife, Liza, gave him one of her kidneys. The new kidney is the newcomer down the street in the cartoon. The two tanods are his <b>immune system</b>, which never stops checking for strangers.',
           'His team told him a transplant is <b>a treatment, not a cure</b>. Every day at 8 in the morning and 8 at night his phone alarm rings and he takes his <b>anti-rejection medicines</b>: that is the pass. On test days his blood is drawn <b>before the morning dose</b> to check his tacrolimus level, and he gave up suha, because pomelo can push tacrolimus too high.',
           'Today Dennis is back at work. When he had a fever one evening, he <b>called his transplant team the same day</b>.'],
    inside=[('Why a transplant?', 'A longer life and more freedom than dialysis, and the six steps.'),
            ('What PhilHealth pays:', 'the transplant package and the care after it.'),
            ('Anti-rejection medicines:', 'same times every day, levels, pomelo.'),
            ('Warning signs:', 'when to call your team the same day.')],
    warn=('Never on your own.', 'Do not stop, skip or switch anti-rejection medicines without your team.')),
 'rcm-holiday-kidney-syndrome-guide': dict(
    strip='Holiday Kidney Syndrome · Surviving Fiestas &amp; Holidays with CKD', tag='Patient education · CKD &amp; dialysis', accent='#b91c1c',
    title='Holiday Kidney<br><em>Syndrome</em>',
    sub='Surviving Filipino fiestas, Christmas, New Year and Holy Week with CKD and dialysis: eating, planning, and staying out of the ER.',
    alt='Editorial cartoon: a family enjoys Noche Buena while two exhausted kidney-shaped dishwashers drown in plates in the dirty kitchen, and the dialysis center outside is shuttered.',
    caption='Noche Buena in the dining room. Overtime in the dirty kitchen.',
    story=['Mang Berto, 63, a retired mechanic in Bulacan, has hemodialysis three times a week. At Noche Buena his family filled the table with lechon, kare-kare with bagoong, ham and fruit salad, and his apo kept refilling his plate. In the cartoon, the two dishwashers are his kidneys, and the shuttered building across the street is <b>his dialysis center, closed for the holiday</b>.',
           'Feast food is loaded with <b>salt, potassium and phosphorus</b>, and the center stayed closed for days, so his gap between sessions stretched far past normal. By the 27th he was weak and breathless, and the ER found his potassium dangerously high.',
           'This year Berto planned ahead: he <b>set his dialysis dates with his center before the holidays</b>, kept to a small portion of lechon with no bagoong, skipped the beer and the fruit trap, and stayed within his fluid allowance.'],
    inside=[('What is Holiday Kidney Syndrome?', 'The four drivers.'),
            ('The 3 danger zones', 'of the Filipino year.'),
            ('The CKD fiesta plate:', 'safe and dangerous holiday foods.'),
            ('The long holiday dialysis gap', 'and the emergency signs after a feast.')],
    warn=('Plan before the party.', 'Ask your dialysis center now about its holiday schedule.')),
 'rcm-herbal-supplement-safety-card': dict(
    strip='Herbal and Supplement Safety Card', tag='Patient card · Supplements', accent='#1f7a4d',
    title='Herbal Remedies and <em>Supplements</em>:<br>A Kidney Safety Card',
    sub='“Natural” does not always mean safe, especially when the kidneys clear less. Show every product you take to your doctor, without fear of judgment.',
    alt='Editorial cartoon: a leaf-costume mascot hands a grandmother a free bottle while its open zipper reveals a metal robot inside, and her pharmacist granddaughter points it out.',
    caption='Natural on the outside. What’s on the inside?',
    story=['Lola Nena, 72, has chronic kidney disease and lives in Quezon City. At a mall health expo, a friendly mascot handed her free “detox” capsules and a slimming tea, and she filled a paper bag with more.',
           'Her granddaughter Camille, a pharmacist, looked the capsules up on the <b>Philippine FDA verification portal</b> and found no registration. Products like these have been found to hide <b>heavy metals</b> or herbs that scar the kidneys: the robot inside the costume.',
           'At her next checkup, Lola <b>brought the whole bag to her nephrologist</b>, who went through every bottle with her, kindly and without scolding. She keeps a list of everything she takes in her wallet now.'],
    inside=[('Products that worry kidney doctors:', 'from aristolochic acid to star fruit.'),
            ('My supplements list', 'and wallet card.'),
            ('Natural does not always mean safe:', 'how to check a product.'),
            ('Before you take anything new:', 'bring the actual bottle.')],
    warn=('Star fruit (balimbing)', 'is dangerous for people with kidney disease.')),
 'rcm-sick-day-medicine-card': dict(
    strip='Sick-Day Medicine Card', tag='Patient card · Medicine safety', accent='#b8860b',
    title='Sick-Day Rules<br>for <em>Your Medicines</em>',
    sub='When you are vomiting, have diarrhea or a fever, or cannot eat or drink, some medicines need a pause. Make the plan with your doctor before you get sick.',
    alt='Editorial cartoon: as the tide runs out, a man and his son haul pill-shaped boats up the beach while a sick woman rests in a hammock and one boat is stranded on a kidney-shaped sandbar.',
    caption='Safe at high tide. Stranded at low tide.',
    story=['Aling Rosa, 58, sells fish in Bohol. She has diabetes and kidney disease and takes metformin, losartan and furosemide. After a fiesta, diarrhea and fever kept her from eating or drinking for two days: her body’s tide was going out, like the water in the cartoon.',
           'Months earlier, her doctor had marked a <b>sick-day plan</b> on her card. Her husband and son followed it like hauling boats in before low tide: they <b>called the doctor the same day</b> and paused the medicines marked on the card. The one they missed was the stranded boat: a neighbor’s mefenamic acid for the fever, an <b>NSAID</b> that cuts blood flow to the kidneys.',
           'Her doctor stopped it, and Rosa <b>restarted her medicines after 24 to 48 hours of eating and drinking normally</b>, as her plan said.'],
    inside=[('What counts as a sick day?', 'Vomiting, diarrhea, fever, not eating.'),
            ('The SADMANS medicines', 'to ask your doctor about.'),
            ('What to do on a sick day,', 'and when to restart.'),
            ('My sick-day plan:', 'fill it in with your doctor.')],
    warn=('Go to the ER', 'if you cannot keep fluids down or pass very little urine.')),
 'rcm-av-fistula-graft-self-care': dict(
    strip='AV Fistula and Graft Self-Care', tag='Patient card · Dialysis access', accent='#0f766e',
    title='Caring for Your<br><em>AV Fistula or Graft</em>',
    sub='Your fistula or graft is your lifeline for hemodialysis. Look, listen and feel it every day, protect the arm, and act the same day on any change.',
    alt='Editorial cartoon: an old man on his porch holds his forearm to his ear like a transistor radio, sound waves coming from the arm, while his granddaughter at the gate turns away neighbors with a blood pressure cuff, wristwatches and a heavy bag.',
    caption='Same station every morning. If it goes quiet, call now.',
    story=['Mang Jun, 68, a retired jeepney mechanic in Tarlac, has hemodialysis three times a week through a fistula in his left arm. Every morning, before his kape and pandesal, he holds that arm to his ear and listens for the <b>whoosh</b>, then rests two fingers on it to feel the <b>buzz</b>. He calls it his favorite station.',
           'His granddaughter made the sign. When a tita offered to check his blood pressure on that arm, and a cousin tried to hang the bayong on it, she said what the handout says: <b>no cuffs, blood draws, IV lines, tight watches or heavy straps on the access arm</b>.',
           'One Tuesday the buzz felt weaker and the sound was higher-pitched. He <b>called his dialysis unit that same day</b> and was checked before his next session. Had it gone silent, he would have gone straight to the ER.'],
    inside=[('Every day:', 'look, listen and feel.'),
            ('What never touches the arm:', 'cuffs, needles, IV lines, tight straps.'),
            ('Warning signs', 'and what to do the same day.'),
            ('Arm-alert wallet card', 'to show in any clinic.')],
    warn=('The buzz is gone?', 'Go to your dialysis unit or the ER now.')),
 'rcm-typhoon-disaster-preparedness-dialysis': dict(
    strip='Typhoon & Disaster Preparedness for Dialysis', tag='Emergency preparedness · Dialysis', accent='#c2410c',
    title='Typhoon & Disaster<br>Preparedness <em>for Dialysis</em>',
    sub='Typhoon season runs June to November. Dialysis cannot wait out a storm, so your plan starts at the first signal, not when the water rises.',
    alt='Editorial cartoon: neighbors carry a smiling grandmother in a dialysis chair on bamboo poles up a hill in sunshine, her orange go-bag on her lap, while a typhoon gathers far out at sea and the signal board reads Signal No. 2.',
    caption='They moved at Signal No. 2. That was the whole plan.',
    story=['Lola Pilar, 66, lives in a fishing barangay in Eastern Samar and has hemodialysis three times a week. Two seasons ago a typhoon cut the road; her center closed, she missed two sessions and reached the hospital breathless.',
           'This year the family and neighbors made a plan, the way a barangay moves a house in <b>bayanihan</b>. Her <b>go-bag</b> was packed at Signal No. 1: three days of medicines, her latest labs, her dialysis schedule, a power bank, cash and low-potassium snacks. At <b>Signal No. 2</b> her son <b>called the center</b> to confirm it was open, and the neighbors carried her up to stay with a cousin near it, before any travel in flood.',
           'When the rain came, she was already on the hill and dialyzed on schedule. Had a session been missed, she knew the <b>emergency diet</b>: very little salt, potassium and fluid until she could be dialyzed.'],
    inside=[('Signal by signal:', 'what to do at each PAGASA signal.'),
            ('The go-bag:', 'what to pack before the season.'),
            ('Missed a session?', 'Call the same day; follow the emergency diet.'),
            ('PD and after the storm:', 'supplies, power cuts, recovery.')],
    warn=('Go to the ER now', 'for breathlessness, chest pain or weakness, typhoon or not.')),
 'rcm-hyperkalemia-filipino-food-swaps': dict(
    strip='High Potassium: Filipino Food Swaps', tag='Patient card · Food and potassium', accent='#2e6b3e',
    title='High Potassium:<br><em>Filipino Food Swaps</em>',
    sub='Simple swaps for the foods Filipino families eat every day. Your kidney team sets your own potassium limit; this guide helps you keep to it.',
    alt='Editorial cartoon: at a fiesta an old man dances tinikling while a tita loads one pole-clapper with bananas, coconut and sweet potatoes so his pole tilts off the beat, and the granddaughter holds up a tray of lower-potassium vegetables marked swap.',
    caption='Too much saging, and the whole dance loses its beat.',
    story=['Lolo Ben, 69, from Pampanga, has stage 4 kidney disease and still dances tinikling at every fiesta. Last year a lab test showed his potassium was high. He felt nothing, which is the danger: <b>extra potassium can disturb the heartbeat without warning</b>, the way the overloaded clapper loses the beat.',
           'His tita meant well with saging, buko juice and kamote. His granddaughter learned the <b>swaps</b>: sayote, upo, repolyo, pipino and apples, in the portions his team set. The cook at the stall shows the trick: <b>cut root crops small, boil in plenty of water and throw the water away</b>.',
           'She also checks for hidden potassium, like <b>“lite” salt</b>, which is potassium chloride. At his next test, Lolo Ben was back within the limit his team set.'],
    inside=[('Why potassium matters', 'and who needs to limit it.'),
            ('Swap this for that:', 'Filipino staples, higher and lower.'),
            ('Boil and drain:', 'the cooking trick that works.'),
            ('Heat maps', 'for everyday Filipino food and fast food.')],
    warn=('Get help now', 'for sudden weakness, a slow or irregular heartbeat or chest pain.')),
 'rcm-emergency-red-flag-card': dict(
    strip='Emergency Red-Flag Card', tag='Patient card · Emergencies', accent='#b91c1c',
    title='When to Get<br><em>Emergency Help</em>',
    sub='Seven signs that cannot wait for the next clinic visit, plus the signs that belong to CKD, hemodialysis, peritoneal dialysis and transplant.',
    alt='Editorial cartoon: a family sits waiting in front of a giant phone showing only typing dots while the grandfather clutches his chest, and the grandson runs out the door holding a red 911 card to a waiting tricycle.',
    caption='Some answers can’t wait for a reply.',
    story=['Mang Lito, 72, from Cavite, has kidney disease and a weak heart. One night he could not catch his breath and felt pressure in his chest. His wife and daughters did what many families do: they sent a message to a relative who is a nurse abroad, and to a Facebook group, and waited for the dots to turn into a reply.',
           'His grandson Paolo knew the card on the refrigerator: <b>chest pain and severe breathlessness are two of the seven signs that cannot wait</b>, and <b>no website or chat is watched in real time</b>. He called <b>911</b>, then flagged the neighbor’s tricycle.',
           'In the 30-second call he said <b>where they were, what was happening, when it started and that Lolo has kidney disease</b>, and brought his medicine list. The ER team was ready when they arrived.'],
    inside=[('The seven signs', 'that need help now.'),
            ('Signs for your treatment:', 'CKD, HD, PD, transplant.'),
            ('The 30-second call:', 'where, what, when, your kidney treatment.'),
            ('Wallet cards', 'in four languages.')],
    warn=('Call 911 or go to the ER now.', 'Never wait for an online reply.')),
 'rcm-contrast-nsaid-alert-card': dict(
    strip='Kidney Alert Card: Contrast and NSAIDs', tag='Patient card · Tests and medicines', accent='#b45309',
    title='Kidney Alert: <em>Contrast Dye</em><br>and <em>NSAID Pain Relievers</em>',
    sub='Show this card before any scan with dye, procedure, dental work or new prescription. A needed test should not be skipped: it should be planned with your kidneys in mind.',
    alt='Editorial cartoon: a kidney-shaped rice paddy dries at its far end as a friendly neighbor lowers canal gates shaped like a pain-reliever blister pack, a pill bottle and a pill, while the farmer holds out a red Kidney Alert card and an engineer opens the main gate.',
    caption='Three small gates can dry a whole field. Show the card first.',
    story=['Mang Ernesto, 64, farms rice in Nueva Ecija and has stage 3 kidney disease. He takes a blood pressure pill of the <b>ARB</b> type and a water pill. When his knee ached at harvest, a kind neighbor handed him a strip of mefenamic acid, “for the pain.”',
           'That is the first gate in the cartoon. <b>NSAID pain relievers cut blood flow to the kidneys</b>, and taken with an ACE inhibitor or ARB and a diuretic, the <b>“triple whammy,”</b> they raised the risk of acute kidney injury in a large study, most in the first 30 days.',
           'Ernesto showed his <b>Kidney Alert card</b> and asked his doctor, who chose a safer pain reliever. Later he needed a CT scan with dye; it was <b>planned with his latest eGFR in mind</b>, not refused.'],
    inside=[('Before a scan with dye:', 'tell them, bring your eGFR, ask how.'),
            ('NSAIDs to avoid,', 'including many “for flu” mixes.'),
            ('The triple whammy:', 'NSAID + ACE inhibitor or ARB + diuretic.'),
            ('Wallet cards', 'for your doctor, dentist, pharmacist.')],
    warn=('Do not skip a needed test.', 'Ask how it will be made safe for your kidneys.')),
 'rcm-know-your-ckd-stage': dict(
    strip='Know Your CKD Stage', tag='Patient guide · Kidney tests', accent='#1a6b72',
    title='Know Your<br><em>CKD Stage</em>',
    sub='Two numbers tell your kidney story: eGFR from a blood test and urine albumin from a urine test. Find your box on the chart and talk about it with your team.',
    alt='Editorial cartoon: a grandmother holding slips marked blood and urine stands on a patintero grid painted green to red on a barangay basketball court, while her nurse, doctor and dietitian guard the lines toward the red corner.',
    caption='Two numbers tell you where you stand. Your team guards the lines.',
    story=['Lola Remy, 67, from Iloilo, was told she had “stage 3” kidney disease and did not know what it meant. Her doctor gave her two results, one from a <b>blood test (eGFR)</b> and one from a <b>urine test (UACR)</b>, and showed her the chart.',
           'Like patintero, she <b>found her square</b>: down to her eGFR row, across to her urine albumin column. The color told her the <b>risk of her kidneys getting worse and of heart problems</b>, more than the stage number did. Her team checked again <b>three months later</b> to confirm it.',
           'Then her care team took their places on the lines: blood pressure and sugar control, medicines that lower albumin in the urine, and a meal plan. A year later her square had not moved.'],
    inside=[('The KDIGO chart:', 'find your box.'),
            ('eGFR and UACR,', 'the two numbers explained.'),
            ('One test is not enough:', 'two results, 3 months apart.'),
            ('My results,', 'written in and plotted.')],
    warn=('Albumin matters', 'even when your eGFR is normal.')),
 'rcm-medication-list-wallet-card': dict(
    strip='My Medication List', tag='Patient form · Medicines', accent='#9d174d',
    title='My Medication List<br><em>and Wallet Card</em>',
    sub='One up-to-date list of everything you take, for every doctor, pharmacist, dentist and emergency room. Update it at every visit.',
    alt='Editorial cartoon: a fiesta brass band of doctors, a dentist and a pharmacist plays off-key from different crumpled sheets until a grandmother hands them one clean score titled My Medicines.',
    caption='Five doctors, one patient. Make sure they read the same music.',
    story=['Lola Carmen, 74, from Laguna, sees a heart doctor, a diabetes doctor, a kidney doctor and a dentist, and buys her medicines from two botikas. Each knew only part of what she took. She ended up with two pain relievers and a doubled blood pressure pill, the off-key half of the band.',
           'Her nephrologist gave her one sheet. On it she wrote <b>every product</b>: prescriptions, over-the-counter medicines, vitamins, supplements and her herbal tea, with the <b>generic and brand name, the strength, and how she really takes it</b>. A stopped medicine is <b>crossed out and dated</b>, not erased.',
           'Now she hands the same list to everyone, before <b>any new prescription, procedure, scan with dye or hospital stay</b>, and keeps the folded wallet card behind her ID.'],
    inside=[('How to fill it in:', 'every product, generic and brand.'),
            ('Everything I take,', 'one line each, written well.'),
            ('Allergies and medicines to avoid,', 'in your doctor’s words.'),
            ('Wallet card', 'to keep behind your ID.')],
    warn=('Update it at every visit.', 'Show it before any new prescription or procedure.')),
 'rcm-epo-home-injection': dict(
    strip='How to Inject Your EPO at Home', tag='Patient guide · Medicines at home', accent='#b91c1c',
    title='How to Inject Your<br><em>Epoetin (EPO) at Home</em>',
    sub='Epoetin helps your body make red blood cells. Your doctor sets the dose and schedule; this guide shows how to give it safely, store it and keep a record.',
    alt='Editorial cartoon: before dawn a bakery owner checks her blood pressure, then rings a bell that wakes the sleeping bakers, who pull out a tray of red rolls while her son carries in a sack marked iron.',
    caption='The bakers only need the wake-up call, and enough flour.',
    story=['Aling Nora, 59, runs a panaderya in Batangas and has kidney disease. She was always tired and short of breath. Her kidneys no longer sent enough <b>erythropoietin (EPO)</b>, the signal that tells the bone marrow, the bakers in the cartoon, to make red blood cells.',
           'Her doctor started an <b>injected ESA</b>, the wake-up bell. It works only if there is <b>enough iron</b>, the flour, so her team checks her iron first and during treatment. Because ESAs can raise blood pressure, she <b>checks her blood pressure before every dose</b> and writes it in her log.',
           'She injects <b>under the skin</b> as her nurse taught her, rotates the site, keeps the pens <b>in the refrigerator, never frozen</b>, and drops used needles into a capped hard bottle.'],
    inside=[('What EPO is,', 'and why iron matters.'),
            ('Blood pressure first,', 'before every injection.'),
            ('Giving the injection,', 'step by step, and where.'),
            ('Storage and side effects,', 'and your injection log.')],
    warn=('Do not inject and call your team', 'if your blood pressure is above your limit, or with a severe headache or chest pain.')),
 'rcm-insulin-injection-guide': dict(
    strip='How to Inject Insulin', tag='Patient guide · Medicines at home', accent='#c55a11',
    title='How to Inject Insulin:<br><em>Pen and Syringe</em>',
    sub='Right insulin, right time, right site, every day. Your doctor sets the type, dose and time; this guide shows how. Never share pens or needles.',
    alt='Editorial cartoon: a grandmother unlocks each door just as the rice truck arrives and families carry sacks inside, while on a side street a neighbor has opened every door with no truck in sight and the people wait, weak and hungry.',
    caption='The key and the rice have to arrive together.',
    story=['Lola Fe, 68, from Cebu, has diabetes and kidney disease. Insulin is the key that lets sugar from food into the body’s cells. Each type has its own timing: some <b>right before a meal</b>, some once a day at the same hour. Like the rice truck, <b>the meal has to come with the key</b>.',
           'Her neighbor learned this the hard way: he injected, then skipped lunch. Shaking, sweating and confused, he had a <b>low blood sugar</b>. His daughter used the <b>15-15 rule</b>: 15 to 20 grams of fast sugar, recheck after 15 minutes.',
           'Lola Fe always <b>eats the meal she injected for</b>, rotates her sites, and tells her doctor about every low, because insulin <b>lasts longer as kidney function falls</b>.'],
    inside=[('Know your insulin:', 'when each type is injected.'),
            ('Using a pen or syringe,', 'step by step.'),
            ('Rotate your sites', 'with the map.'),
            ('Lows and sick days:', 'the 15-15 rule, and your log.')],
    warn=('Never share pens or needles,', 'even with family.')),
 'rcm-sodium-food-guide': dict(
    strip='Sodium & Salt Reduction Guide for CKD', tag='Patient guide · Food and kidneys', accent='#1a6b72',
    title='Sodium &amp; Salt Reduction<br><em>in Kidney Disease</em>',
    sub='Your most powerful daily choice for kidney protection: daily sodium targets, the hidden salt in Filipino food, and cooking swaps that still taste good.',
    alt='Editorial cartoon: a jeepney labeled KASYA PA sags under passengers shaped like bottles of patis, toyo, bagoong and broth cubes, each hugging a jug of water, while a light jeepney of garlic, calamansi, tanglad and pandan rolls easily beside it.',
    caption='Every grain of salt brings its own water.',
    story=['Mang Rudy, 61, drives a jeepney in Pampanga and has stage 3 kidney disease. His ankles swelled by afternoon and his blood pressure would not come down, even on two medicines. His wife cooked the way her mother did: <b>patis, toyo, bagoong and a broth cube</b> in almost every dish.',
           'His doctor explained the picture. Each extra gram of sodium holds about <b>300 mL of water</b> in the body, and one tablespoon of patis has <b>1,190 mg</b>. The daily target is <b>under 2,000 mg</b>, about one level teaspoon of salt in all.',
           'They switched one habit a week: garlic, calamansi and tanglad for the cube, rinsed sardines, bihon instead of instant pancit canton. His ankles went down, and so did his pressure.'],
    inside=[('Why salt harms', 'kidneys and blood pressure.'),
            ('Your daily target,', 'by CKD stage.'),
            ('Filipino foods,', 'ranked by sodium.'),
            ('Swaps and a 7-day plan', 'that still taste good.')],
    warn=('Never use a salt substitute', '(potassium chloride) unless your nephrologist approves it.')),
 'rcm-potassium-food-guide': dict(
    strip='Potassium & Hyperkalemia Guide for CKD', tag='Patient guide · Food and kidneys', accent='#c55a11',
    title='Potassium &amp; Hyperkalemia<br><em>in Kidney Disease</em>',
    sub='Why potassium rises in kidney disease, how to know the danger levels, and which Filipino foods are safer, for every CKD stage and on dialysis.',
    alt='Editorial cartoon: in a kitchen, a young woman holds a bamboo alkansya labeled POTASSIUM up to the window light, showing it nearly full of coins with a thin crack running down its side, while her surprised grandmother looks on beside bananas and a buko.',
    caption='You can’t hear it fill. Only the blood test can tell.',
    story=['Aling Cora, 66, from Iloilo, is on hemodialysis. She felt perfectly well the morning her routine blood test came back with a <b>potassium above 6</b>. Her team called her in that same day, and her granddaughter, a nursing student, came along to learn why.',
           'Like the alkansya, potassium fills up quietly. Healthy kidneys empty it every day; damaged kidneys cannot. A high level can upset the heart’s rhythm <b>with no warning at all</b>. The usual goal is <b>3.5 to 5.0 mEq/L</b>; above 5.5 is the danger zone.',
           'The coins had come from buko water, saba, kalabasa and talbos ng kamote. She now boils and drains her vegetables, keeps those foods small or out, never misses dialysis, and keeps every <b>blood test</b> on schedule.'],
    inside=[('Why high potassium', 'is dangerous for the heart.'),
            ('Your target', 'by CKD stage and on dialysis.'),
            ('Filipino foods,', 'ranked, and how to leach them.'),
            ('Warning signs', 'and when to go to the ER.')],
    warn=('Go to the emergency room now', 'for chest pain, a racing or irregular heartbeat, or sudden weakness.')),
 'rcm-phosphorus-food-guide': dict(
    strip='Phosphorus Control in CKD', tag='Patient guide · Food and kidneys', accent='#2e6b3e',
    title='Phosphorus Control<br><em>in Kidney Disease</em>',
    sub='How to protect your bones and blood vessels from the silent damage of high phosphorus: Filipino food choices, hidden additives, and phosphate binders.',
    alt='Editorial cartoon: at a family boodle fight, a grandfather casts a net labeled BINDER over the banana-leaf table; fish leap mostly from the hotdogs, longganisa and cola, while through the window a garden fountain slowly crusts into stone.',
    caption='The net only works if you cast it at mealtime.',
    story=['Lolo Ben, 70, from Laguna, has been on dialysis for three years. His skin itched all night and his phosphorus kept coming back high. He took his binder, but usually <b>after dinner, with his evening medicines</b>.',
           'A binder is a net: it catches phosphorus from food <b>in the gut, during the meal</b>, so it must be taken <b>with</b> the meal. Too much phosphorus pulls calcium from bone and lays it down in blood vessels, the fountain turning to stone.',
           'The biggest catch was in the processed food. Phosphate <b>additives</b> in hotdog, longganisa and cola are <b>80 to 100% absorbed</b>, against roughly 40 to 60% from natural food. He now takes his binder with each meal and saves the hotdogs for fiestas.'],
    inside=[('Why high phosphorus', 'hurts bones and vessels.'),
            ('Natural vs additive phosphorus,', 'and how to read a label.'),
            ('Filipino foods,', 'ranked by phosphorus.'),
            ('Binders and meal timing:', 'with the meal, every meal.')],
    warn=('Report itching, bone pain or painful skin sores', 'to your kidney team.')),
 'rcm-diabetic-diet-guide': dict(
    strip='Eating Smart with Diabetes', tag='Patient guide · Food and diabetes', accent='#2e6b3e',
    title='Eating Smart with Diabetes:<br><em>The Filipino Guide</em>',
    sub='Which carbs spike your blood sugar and which don’t, the Filipino Diabetes Plate, and how to keep rice on the table while protecting your kidneys and heart.',
    alt='Editorial cartoon: at a barangay fiesta a grandmother in a tanod vest blows her whistle at a gate under a GULAY MUNA banner, letting vegetables through first, then fish and egg, while a smiling mound of rice waits at the back; the BLOOD SUGAR gauge stays in the green, while in a messy line behind, rice and a soft drink push ahead and the gauge swings red.',
    caption='Same plate. Who goes in first decides the spike.',
    story=['Mang Tony, 56, from Bulacan, has type 2 diabetes and early kidney disease. He thought the only answer was to give up rice, and every time he tried, he gave up instead.',
           'His dietitian gave him a different rule: <b>order, not only amount</b>. Vegetables first, then fish, egg or tokwa, and rice <b>last</b>. Eating in that order alone can cut the after-meal sugar spike by about <b>30 to 40%</b>. Half the plate is gulay, a quarter protein, a quarter carbs, about <b>½ cup of rice</b>, brown or basmati when he can.',
           'His wife now serves the ampalaya and the tinola broth before the kanin. His sugars flattened, and his doctor set his HbA1c goal with him, <b>not one number for everyone</b>.'],
    inside=[('Which carbs spike,', 'and which don’t: the GI heat maps.'),
            ('The Filipino Diabetes Plate', 'and rice strategies.'),
            ('Eat in the right order:', 'vegetables, protein, then rice.'),
            ('Your numbers,', 'and lows and the 15-15 rule.')],
    warn=('Shaking, sweating or confused?', 'Check your sugar and follow the 15-15 rule inside.')),
 'rcm-cholesterol-diet-guide': dict(
    strip='Cholesterol & Heart-Healthy Diet Guide', tag='Patient guide · Food and heart', accent='#c55a11',
    title='Cholesterol:<br><em>The Silent Risk in Filipinos</em>',
    sub='Why it matters, what to eat, and how to protect your heart, brain and kidneys: LDL and HDL, the top threats in Filipino cooking, and kitchen swaps that work.',
    alt='Editorial cartoon: in a barangay estero, a greasy jam of chicharon, lechon skin and hotdogs labeled LDL piles against a footbridge while a cheerful bayanihan crew nets it into a pushcart labeled HDL, loaded with oats, monggo, okra and sardines; a grandmother jogs along the bank and the water runs clear downstream.',
    caption='The canal clogs quietly, long before the flood.',
    story=['Aling Weng, 60, from Malabon, felt fine. Her first sign of high cholesterol was a lab result: an <b>LDL far above 100</b> and triglycerides over 150, found at a check-up for her kidneys.',
           'Like an estero, an artery clogs slowly and silently. <b>LDL</b>, the "bad" cholesterol, piles up from saturated and trans fat: gata and coconut oil, lard, chicharon, processed meats. <b>HDL</b>, the "good" one, carries it away, and rises with exercise and omega-3 fish. Big rice portions, soft drinks and alcohol drive up <b>triglycerides</b>.',
           'She now walks every morning, has sardinas or galunggong <b>twice a week</b>, adds oats and monggo for soluble fiber, and steams instead of deep-frying. Her doctor rechecks her lipids and her statin.'],
    inside=[('LDL vs HDL:', 'the bad and the good, and your targets.'),
            ('The top threats', 'in Filipino cooking.'),
            ('How each fat', 'moves your lipid panel.'),
            ('Kitchen swaps', 'and the Filipino food heat maps.')],
    warn=('Diet helps, but many people with CKD also need a statin:', 'never stop yours without asking your doctor.')),
 'rcm-fiber-food-guide': dict(
    strip='Fiber-Rich Filipino Food Guide', tag='Patient guide · Food and kidneys', accent='#2e6b3e',
    title='Fiber-Rich<br><em>Filipino Food Guide</em>',
    sub='Why fiber is your most powerful food tool, and how to get enough from everyday Filipino meals, with notes for kidney disease, diabetes, constipation and gout.',
    alt='Editorial cartoon: in a provincial front yard, a grandmother sweeps with a thick walis tingting made of kangkong, sitaw, okra and malunggay, tied with a FIBER ribbon, pushing sugar cubes, grease and grime into her granddaughter’s dustpan, while her son, a pandesal in his mouth, stares at his bald broom of bread and rice grains amid a littered patch.',
    caption='Most of us sweep with half a broom.',
    story=['Mang Lito, 45, from Nueva Ecija, eats pandesal for breakfast and white rice at every meal. He was constipated, his sugar was creeping up, and his cholesterol was high. "But I eat vegetables," he said: a few leaves in the sinigang.',
           'Fiber is the body’s daily walis. Soluble fiber forms a gel that <b>slows sugar</b> and traps the bile acids that carry cholesterol out; insoluble fiber adds bulk and keeps things moving. Women need about <b>25 g</b> a day and men <b>38 g</b>; the average Filipino gets only <b>14 to 18 g</b>.',
           'His mother’s broom is fuller: monggo, okra, malunggay, kamote with the skin. He now adds fiber <b>slowly, about 5 g more each week</b>, with water within his fluid limit, choosing low-potassium sources as his kidney team advises.'],
    inside=[('Two kinds of fiber,', 'and what each one does.'),
            ('Fiber’s three jobs', 'and the proven benefits.'),
            ('Filipino foods ranked,', 'with potassium and phosphorus notes.'),
            ('Fiber for your condition,', 'and a sample day.')],
    warn=('On dialysis or told to limit potassium?', 'Ask your team which fiber foods and supplements fit your limits.')),
 'rcm-lpd-vlpd-diet-plan-ckd': dict(
    strip='LPD & VLPD Diet Plan', tag='Patient guide · Food and kidneys', accent='#2e6b3e',
    title='Low-Protein Diet Plan<br><em>with Ketoanalogues</em>',
    sub='Filipino meal plans for low-protein (LPD) and very-low-protein (VLPD) diets in kidney disease not on dialysis, by body weight. Use with your nephrologist’s protein target.',
    alt='Editorial cartoon: on a rice-field road at sunset, a farmer in a salakot and his wife lift heavy sacks labeled PROTEIN off a carabao’s cart and stack them by the road, while their grandson holds up a heaped basket of rice, kamote and cassava for the happy carabao.',
    caption='Lighten the load, not the feed.',
    story=['Mang Ramon, 63, a rice farmer from Isabela, has stage 4 kidney disease and is not on dialysis. His nephrologist put him on a <b>low-protein diet with ketoanalogue tablets</b> to ease the work on his tired kidneys, like taking sacks off an old carabao’s cart.',
           'At first he simply ate less, and lost 3 kg in a month. His dietitian explained the second half of the rule: protein goes down, <b>calories do not</b>. Too few calories and the body burns its own protein, and the tablets, for fuel. His target is about <b>0.6 g of protein per kg</b> but <b>30 to 35 kcal per kg</b>.',
           'Now his plate has one egg or a small piece of bangus, plenty of rice, kamote and gulay cooked in oil, and his <b>KA tablets with every meal</b>.'],
    inside=[('Your daily targets', 'by body weight.'),
            ('LPD vs VLPD', 'on a Filipino plate.'),
            ('Meal plans', 'for each diet.'),
            ('Sticking with it,', 'and warning signs.')],
    warn=('Losing weight without trying?', 'Tell your team: it can mean you are not eating enough calories.')),
 'rcm-meal-prep-fastfood-ckd': dict(
    strip='Meal Prep & Eating Out with CKD', tag='Patient guide · Food and kidneys', accent='#c55a11',
    title='Meal Prep &amp; Eating Out<br><em>with Kidney Disease</em>',
    sub='Filipino kitchen, fast food, carinderia and budget market shopping, all kidney-safe: batch cooking, what to order, and a weekly plan on ₱800 to ₱1,200.',
    alt='Editorial cartoon: a smiling tricycle driver rides past street-food stalls whose smoke curls into hands offering salt shakers and soft drinks, a lunch carrier wrapped in a cloth labeled BAON on his lap, while a thought bubble shows his wife and daughter packing seven containers of fish, greens and rice on Sunday.',
    caption='One Sunday hour in the kitchen guards the whole week.',
    story=['Mang Boy, 52, drives a tricycle in Quezon City and has stage 3 kidney disease. Lunch used to be whatever was nearest: barbecue, fried chicken, siopao, a cup of instant noodles. All of it is <b>salty, and much of it carries hidden phosphate additives</b>.',
           'Now his wife and daughter cook on Sunday: steamed fish, boiled gulay and rice packed into the week’s baunan, each one <b>half vegetables, a quarter protein, a quarter rice</b>, with <b>no salt at the table</b>. Their market list fits <b>₱800 to ₱1,200</b> a week.',
           'When he does eat out, he knows what to order at the carinderia and the fast-food counter, and he reads the label for "phosphate".'],
    inside=[('The CKD plate:', 'three zones of a Filipino plate.'),
            ('Sunday batch cooking', 'and safe cooking methods.'),
            ('Ordering', 'at fast-food chains and the carinderia.'),
            ('Budget shopping,', 'phosphate labels and the dialysis go-bag.')],
    warn=('On dialysis and short of breath or with chest pain?', 'Don’t wait for your next session: go to the ER.')),
 'rcm-gout-uric-acid-guide': dict(
    strip='Gout & Uric Acid Guide', tag='Patient guide · Gout and kidneys', accent='#1a6b72',
    title='Gout &amp; Uric Acid<br><em>in Kidney Disease</em>',
    sub='Acute flares, diet, medicines and the gout and kidney disease cycle: low-purine Filipino foods, allopurinol in CKD, flare care and long-term uric acid targets.',
    alt='Editorial cartoon: at a Pangasinan salt farm under a sign labeled URIC ACID, a farmer hops in pain holding his big toe beside a toe-shaped rock crusted with spiky crystals, near a post with a red stripe, while his daughter in scrubs turns a sluice wheel to lower the water; in the next pan, lechon, innards and beer bottles float under an inflow pipe.',
    caption='Above the line, it turns to crystal.',
    story=['Mang Celso, 58, a salt farmer from Pangasinan, woke at 2 a.m. with his big toe hot, red and too painful for even a blanket. It was his third gout attack this year, and his kidney function was falling too.',
           'Uric acid behaves like the brine in his salt pans. Below a certain level it stays dissolved; above about <b>6.8 mg/dL</b> it turns into needle-sharp crystals in the joints, and in the kidneys too. Beer, organ meats, sugary drinks and dehydration raise it.',
           'His daughter, a nurse, explained the plan: treat each flare <b>early</b>, then lower the level for good. His doctor started allopurinol <b>low</b>, raising it step by step until his uric acid is <b>below 6</b>.'],
    inside=[('What uric acid is,', 'and the gout and CKD cycle.'),
            ('Two ways', 'gout shows up.'),
            ('Filipino foods,', 'ranked by purines.'),
            ('Flares, medicines', 'and long-term targets.')],
    warn=('Fever above 38.5 °C with a swollen joint?', 'Go to the ER: it may be a joint infection, not gout.')),
 'rcm-kidney-stone-prevention': dict(
    strip='Preventing Kidney Stones', tag='Patient guide · Kidney stones', accent='#1a6b72',
    title='Preventing<br><em>Kidney Stones</em>',
    sub='Once you have had a stone, another is common. Fluids, a few food changes and the right tests lower the chance, with Filipino food heat maps.',
    alt='Editorial cartoon: in a rice-field irrigation canal, low murky water lets pebbles pile into a little dam while a farmer frowns at it; upstream his mother pours water from a clay banga and his son hauls a SALT sack out, and downstream the full current sweeps the pebbles away.',
    caption='Keep the water running, and the stones never settle.',
    story=['Mang Andres, 50, farms rice in Nueva Ecija. After a hot summer in the fields, drinking little and eating salty ulam with patis and bagoong, he passed his <b>second kidney stone</b>. Like the canal in the cartoon, his urine had run low and slow.',
           'His doctor asked him to strain his urine and bring the stone in for <b>stone analysis</b>, then ordered a <b>24-hour urine</b> test. The plan: drink enough to pass <b>at least 2.5 liters of urine a day</b>, keep his milk and other calcium foods, and go easy on salt and big servings of meat.',
           'Now his son leaves a jug of water by the paddies, and Mang Andres checks that his urine stays pale all day. His team reminded him that this fluid goal is not for people with heart failure, advanced CKD or dialysis.'],
    inside=[('How much should I drink?', 'Enough for at least 2.5 L of urine a day, unless your team limits fluids.'),
            ('Should I cut calcium?', 'No: keep food calcium normal; cut salt and animal protein.'),
            ('Why do I form stones?', 'Stone analysis and 24-hour urine guide the plan.'),
            ('What can I eat?', 'Filipino food and fast-food heat maps.')],
    warn=('Stone pain with fever or chills?', 'Go to the ER now: an infected, blocked kidney is an emergency.')),
 'rcm-physical-activity-guide': dict(
    strip='Move Right, Kidneys Right', tag='Patient guide · Physical activity', accent='#7c3aed',
    title='Move Right,<br><em>Kidneys Right</em>',
    sub='Safe, simple movement for Filipino kidney patients, before dialysis and on dialysis: how much, how hard, and when to stop.',
    alt='Editorial cartoon: in a barangay plaza, a grandfather sits in a white monobloc chair whose legs have grown roots into the ground while his wife and granddaughter pull him up by the hands, walking shoes waiting, and neighbors walk and chat under a 150 MINUTES banner.',
    caption='Sit long enough and the chair takes root.',
    story=['Lolo Berto, 68, a retired tricycle driver in Bulacan, has chronic kidney disease. Since he stopped driving he spent most afternoons in his monobloc chair. His legs grew weak and his blood pressure crept up, like the chair taking root.',
           'His doctor told him <b>movement is medicine</b>, working alongside his medicines and food. The goal: build up to <b>150 minutes a week</b> at a pace where he can talk but not sing (the <b>talk test</b>), plus simple <b>strength work twice a week</b>, such as standing up from his chair.',
           'Now he walks the plaza with his wife after merienda, starting with 10 minutes and adding about 5 minutes a week. He knows to stop right away for chest pain, dizziness or a racing heartbeat.'],
    inside=[('Why move?', 'Lower blood pressure, stronger muscle, better mood and sleep.'),
            ('How much?', '150 minutes a week, plus strength work twice a week.'),
            ('How hard?', 'The talk test: you can talk, but not sing.'),
            ('When to stop?', 'The red-flag card to print and keep.')],
    warn=('Chest pain, dizziness or a racing heartbeat?', 'Stop right away and get help.')),
 'rcm-pregnancy-and-ckd': dict(
    strip='Pregnancy and Kidney Disease', tag="Patient guide · Women's health", accent='#9d174d',
    title='Pregnancy and Kidney Disease:<br><em>Planning Ahead</em>',
    sub='Many women with kidney disease have healthy babies, and planning makes the biggest difference. Plan together with your nephrologist and obstetrician before you try.',
    alt='Editorial cartoon: at dawn on a Visayan beach, a couple readies an outrigger bangka named PLAN FIRST, an empty cloth duyan cradle tied in its hull; the husband re-lashes the outrigger, the wife ticks a checklist, and two guides in white wave a flag and point toward storm clouds far out on the horizon.',
    caption='Check the boat before you leave the shore.',
    story=['Ana, 29, has IgA nephropathy and takes losartan for her kidneys. She and her husband want a baby next year: the empty duyan in the cartoon.',
           'Instead of simply trying, Ana keeps using <b>contraception</b> and books a <b>planning visit</b> with her nephrologist and an obstetrician who cares for high-risk pregnancies, the two guides in white. They explain that kidney disease raises the chance of <b>preeclampsia</b>, the storm on the horizon, and they review each medicine: losartan will be stopped or changed before she tries.',
           'When she is pregnant, she will be offered <b>low-dose aspirin</b> and seen often by both teams. She will never stop a medicine on her own.'],
    inside=[('Can I have a healthy baby?', 'Many women with kidney disease do; planning matters most.'),
            ('Which medicines must change?', 'Mycophenolate, ACE inhibitors, ARBs and others, with your team.'),
            ('What happens in pregnancy?', 'Low-dose aspirin, a blood pressure target, frequent checks.'),
            ('When to get help:', 'the warning signs that need the ER.')],
    warn=('Severe headache, blurred vision or pain under the ribs?', 'Go to the emergency room now.')),
 'rcm-lab-to-action-guide': dict(
    strip='The Lab-to-Action Guide', tag='Patient guide · Kidney labs', accent='#1a6b72',
    title='The Lab-to-Action Guide:<br><em>Your Numbers Changed</em>',
    sub='Six common kidney lab changes, one system: what each number means, what to eat, what to ask, and when it is an emergency.',
    alt='Editorial cartoon: in a jeepney, six dashboard lights blink with up and down arrows; the worried driver reaches under the dash with a wrench while his daughter, the konduktora, holds up a red, amber and green card and points to a mechanic waving from a roadside talyer.',
    caption='Every light is blinking. Only one means stop.',
    story=['Mang Rudy, 55, drives a jeepney in Quezon City. His lab report came back covered in arrows: potassium up, bicarbonate down, creatinine higher than last time. Like the driver in the cartoon, he panicked and almost stopped his blood pressure pill on his own.',
           'His daughter opened this guide and sorted each number by color. <b>Red</b> means go to the ER now; <b>amber</b> means call the clinic today; <b>green</b> means note it for the next visit. His creatinine had risen a little after a new kidney-protective medicine, which can nudge the number while the medicine still does its job.',
           'So he followed <b>the one rule</b>: never stop, start or change a prescription because of a lab number. He brought the report to his doctor, the mechanic at the talyer.'],
    inside=[('Which color is my number?', 'Red (ER), amber (call today), green (routine).'),
            ('What does it mean?', 'Potassium, bicarbonate, ACR, hemoglobin, phosphorus, creatinine.'),
            ('What do I eat?', 'Food steps for each lab change.'),
            ('Can I change my medicine?', 'Never on your own: bring the number to your doctor.')],
    warn=('Chest pain, fainting, a slow or irregular heartbeat, or no urine for 12 hours?', 'Go to the ER now.')),
 'aki-akd-90-day-recovery-planner': dict(
    strip='AKI/AKD 90-Day Recovery Planner', tag='Patient + clinician tool · AKI recovery', accent='#b91c1c',
    title='AKI/AKD<br><em>90-Day Recovery Planner</em>',
    sub='Fill this in with your clinician: your baseline, your recovery road map, and a plan for every medicine, through Day 90.',
    alt='Editorial cartoon: the morning after a flood in a Manila riverside barangay, a smiling father with a hospital wristband lifts a muddy sofa back inside as his wife steadies him, while a karpintero taps and listens at the corner post below a high mud line and a calendar marked DAY 90.',
    caption='The water is gone. The house still needs checking.',
    story=['Mang Jun, 48, works at a hardware store in Marikina. After wading through floodwater he caught <b>leptospirosis</b>, and his kidneys suddenly failed: an acute kidney injury. He spent a week in the hospital and went home with his creatinine coming down.',
           'He felt better and wanted to go straight back to work, like the father lifting the sofa. But his doctor explained that recovery takes up to 90 days, and feeling better is not the same as finishing follow-up. Together they filled in this planner: his discharge numbers, which medicines to <b>stop, restart or review</b>, each with a named doctor, and checkups on days 7, 30, 60 and 90.',
           'On <b>Day 90</b> his doctor checked both his kidney function and his urine protein, the karpintero checking the posts.'],
    inside=[('Where am I now?', 'My kidney event, discharge numbers and baseline.'),
            ('What happens next?', 'The 0-to-90-day road map of checkups.'),
            ('What about my medicines?', 'Stop, restart or review, each with a named prescriber.'),
            ('What is checked on Day 90?', 'Kidney function AND kidney damage.')],
    warn=('Much less urine, breathlessness, confusion or chest pain?', 'Seek urgent care now.')),
 'rcm-viral-infections-vaccinations-ckd': dict(
    strip='Viral Infections &amp; Vaccinations in CKD', tag='Patient guide · Infections and vaccines', accent='#0e7490',
    title='Viral Infections &amp;<br><em>Vaccinations in CKD</em>',
    sub='Why kidney disease weakens your defenses, the Philippine vaccine schedule for CKD, dialysis and transplant, and how to protect your household.',
    alt='Editorial cartoon: in a rural backyard, two masked palm civets peer through a gap in an old gray bamboo fence around the chicken yard while a grandmother checks the line with a string; her son, a barangay health worker, hammers in new doubled posts tagged HEP B and FLU, and her granddaughter carries the next post.',
    caption='A weaker fence needs more posts, and sooner.',
    story=['Lola Pacing, 70, has stage 4 kidney disease and lives with her son and granddaughter in Iloilo. Kidney disease had quietly thinned her defenses, like the old fence: people with CKD catch infections more often and respond less to vaccines.',
           'Her nephrologist explained that this is why she needs <b>higher or extra doses</b> of the <b>hepatitis B</b> vaccine, with a blood test to check her antibodies, a <b>flu shot every year</b>, and her other vaccines now, <b>before dialysis or a transplant</b>, when her body still answers best.',
           'Her son, a barangay health worker, got his own flu shot too, so the whole household protects her: the new posts in the fence.'],
    inside=[('Why am I at higher risk?', 'Kidney disease weakens your immune defenses.'),
            ('Which vaccines, and when?', 'The Philippine schedule for CKD, dialysis and transplant.'),
            ('Why vaccinate early?', 'Before dialysis or transplant, vaccines work best.'),
            ('How can my family help?', 'Household protection and when to seek help.')],
    warn=('Fever above 38.5 °C with shaking chills?', 'Go to the ER now: it may be a serious infection.')),
 'rcm-philhealth-dialysis-transplant-benefits': dict(
    strip='PhilHealth Dialysis and Transplant Benefits', tag='Patient guide · Philippine coverage', accent='#c2410c',
    title='PhilHealth Benefits for<br><em>Dialysis and Transplant</em>',
    sub='What PhilHealth has announced for hemodialysis, peritoneal dialysis and kidney transplant, as of December 1, 2026. Rules and amounts change: always confirm with PhilHealth.',
    alt='Editorial cartoon: neighbors carry a nipa hut on bamboo poles in bayanihan while a smiling barangay secretary gives a thumbs up and a dialysis patient proudly holds up a MEMBER card beside his wife; behind them a second hut waits with no carriers as its owner scratches his head.',
    caption='Many shoulders carry the house, if your name is on the list.',
    story=['Mang Tonyo, 58, a former jeepney mechanic in Tarlac, started hemodialysis three times a week. The cost frightened his family until they learned what PhilHealth now covers: <b>₱6,350 per session</b>, up to <b>156 sessions a year</b>, with his anemia medicines, laboratory tests and supplies included.',
           'That help works like bayanihan: many members share the load for one family. But it only reaches him if his <b>membership is active</b> and he is <b>registered in the PhilHealth Dialysis Database</b>. His daughter checked his contributions and his Member Data Record, and the dialysis unit registered him.',
           'His neighbor waited too long to check, like the man by the second house. Mang Tonyo now keeps this checklist in his folder and confirms any change with PhilHealth.'],
    inside=[('What does hemodialysis cover?', '₱6,350 a session, up to 156 sessions a year.'),
            ('And peritoneal dialysis?', 'The PD Z benefit for adults and children.'),
            ('And a transplant?', 'The kidney transplant Z benefit and care after it.'),
            ('Am I covered?', 'My PhilHealth checklist: membership and registration.')],
    warn=('Rules and amounts change.', 'Always confirm your coverage with PhilHealth or your unit.')),
 'rcm-travel-transient-dialysis-checklist': dict(
    strip='Travel and Transient Dialysis Checklist', tag='Patient checklist · Travel', accent='#1f3864',
    title='Travel and Transient<br><em>Dialysis Checklist</em>',
    sub='Book dialysis first, everything else second. Use this list from the first idea of a trip to your first session back home. Your nephrologist must clear you to travel.',
    alt='Editorial cartoon: at a provincial bus terminal at dawn, a conductor straps a teal dialysis recliner tagged BOOKED onto the bus roof first, while the patient points up approvingly and his daughter, grandsons, suitcase and pasalubong wait below.',
    caption='Book the chair before the pasalubong.',
    story=['Mang Celso, 60, has been on hemodialysis for three years in Manila. He wanted to go home to Iloilo for the town fiesta. Two months before, he asked his nephrologist if the trip was safe.',
           'His daughter then found a <b>receiving dialysis unit</b> near the town and got his slots <b>confirmed in writing</b>, before buying a single ticket. His nephrologist signed the <b>PSN endorsement form</b>, and he brought his abstract, prescription, last treatment sheets and recent hepatitis tests.',
           'On the trip, his medicines stayed in his hand luggage, his EPO in a cool pouch, and he kept to his usual fluid allowance at the fiesta. Back home, he gave the treatment sheets from Iloilo to his own unit.'],
    inside=[('When do I start?', '6 to 8 weeks before: clearance and a receiving unit.'),
            ('What papers do I need?', 'The PSN endorsement form, abstract and tests.'),
            ('What do I pack?', 'Medicines in hand luggage, a cool pouch, extras.'),
            ('What about coming home?', 'Bring the treatment sheets to your home unit.')],
    warn=('No confirmed slot in writing?', 'Do not book the trip yet.')),
 'rcm-pre-transplant-workup-checklist': dict(
    strip='Pre-Transplant Work-Up Checklist', tag='Patient checklist · Transplant', accent='#1f7a4d',
    title='Getting Ready for a<br><em>Kidney Transplant</em>',
    sub='The tests and visits most transplant centers ask for before listing or surgery. Your transplant center may add or skip tests: follow its list first.',
    alt='Editorial cartoon: a cutaway house during a general cleaning: a woman checks under the floorboards with a flashlight, her husband taps the roof beams, her son scrubs a dusty corner, a grandmother lays a banig, and a girl ticks a checklist on the door, while a cute bean-shaped kidney with flowers and a suitcase waits at a WELCOME gate.',
    caption='Before the guest arrives, every corner gets checked.',
    story=['Aling Marites, 45, a sari-sari store owner in Batangas, has been on dialysis for two years. Her younger brother offered her a kidney, and her transplant center handed her a long list of tests.',
           'It felt like a general cleaning before an important guest. Her team checked that surgery is safe (<b>heart and blood vessels</b>), that her brother is a good <b>match</b> (blood type, tissue typing, crossmatch), and that no hidden <b>infection</b> or <b>cancer</b> could flare once anti-rejection medicines lower her defenses. She also finished her <b>vaccines</b>, because live vaccines cannot be given after a transplant.',
           'Her daughter ticked each item and kept every result in one folder, ready for the new kidney.'],
    inside=[('Is my donor a match?', 'Blood type, tissue typing and crossmatch.'),
            ('Why so many infection tests?', 'Anti-rejection medicines can wake hidden infections.'),
            ('Is surgery safe for me?', 'Heart, blood vessel and general health checks.'),
            ('What else must be done?', 'Cancer screening, vaccines and support.')],
    warn=('Follow your transplant center first.', 'It may add or skip tests on this list.')),
 'three-day-emergency-kidney-diet': dict(
    strip='Three-Day Emergency Kidney Diet', tag='For adults on hemodialysis · Disaster plan', accent='#b91c1c',
    title='Three-Day<br><em>Emergency Kidney Diet</em>',
    sub='For adults on hemodialysis whose dialysis is delayed or missed because of a typhoon, flood, earthquake, ashfall, power or water failure, or blocked roads. A temporary bridge to dialysis, not a replacement for it.',
    alt='Editorial cartoon: after a typhoon, an older couple step onto a temporary bamboo footbridge over a swollen brown creek, its three spans marked DAY 1, DAY 2 and DAY 3; she carries crackers, pandesal and a measuring cup, and on the sunlit far bank neighbors wave from a truck waiting to take him to dialysis.',
    caption='A bamboo bridge holds for three days, not forever.',
    story=['Mang Ben, 62, has hemodialysis every Monday, Wednesday and Friday in Tacloban. When a typhoon was announced on a Tuesday, his wife started this diet that same day, before he missed a session.',
           'They followed <b>the three rules</b>. Less meat, but enough food: crackers, pandesal, sugar and oil for energy. <b>Measure everything</b> with a half-cup and a tablespoon, counting every drink and every bowl of sabaw. And <b>no added salt</b>, and never "lite salt", which is full of potassium.',
           'He felt fine, but they knew high potassium can give no warning. On the third day, neighbors drove him across the river to a unit that could dialyze him.'],
    inside=[('When do I start?', 'As soon as the emergency is announced.'),
            ('What are the three rules?', 'Enough food, measure everything, no added salt.'),
            ('How much can I drink?', 'The fluid allowance your team writes in.'),
            ('When do I go to the hospital?', 'The red-flag list, even if you feel well.')],
    warn=('Get dialysis within 3 days of your last session.', 'This diet buys time; it does not replace dialysis.')),
 'rcm-holiday-season-ckd-dialysis-diet': dict(
    strip='Holiday Season Eating: CKD and Dialysis', tag='Patient guide · Holiday food', accent='#2e6b3e',
    title='Holiday Season Eating<br><em>for Kidney Patients</em>',
    sub='From Simbang Gabi to Noche Buena, Media Noche and the January handaan. Two tracks: CKD not on dialysis, and on dialysis (hemodialysis or peritoneal dialysis).',
    alt='Editorial cartoon: on Christmas Eve, a grandfather by the tree reads the tags on gifts shaped like holiday food: SALT on a ham, POTASSIUM on a fruit-salad tub and PHOSPHORUS on a queso de bola, while his granddaughter offers him a ribboned plate of rice, chicken and vegetables and the family laughs at the Noche Buena table.',
    caption='Not every gift under the tree is a present.',
    story=['Lolo Ramon, 70, is on hemodialysis in Pampanga. Last year he came home from Noche Buena with swollen legs and a heavy chest: hamon, queso de bola, fruit salad and three glasses of soft drinks had piled up between sessions.',
           'This year his granddaughter read him the <b>holiday kidney traps</b>: <b>salt</b> in hamon, pancit and sarsa; <b>potassium</b> in fruit salad, buko and mango; <b>phosphorus</b> in queso de bola, embutido and soft drinks; and <b>fluid</b> in every sabaw and juice. He takes his phosphate binder with the meal, as prescribed.',
           'He built a small plate, said no politely to seconds, and confirmed his holiday <b>dialysis schedule</b> early. He did not skip a single session all season.'],
    inside=[('Which track am I on?', 'CKD not on dialysis, or on dialysis.'),
            ('Which dishes are the traps?', 'Heat maps of 37 holiday foods.'),
            ('How do I build my plate?', 'Noche Buena and Media Noche, two ways.'),
            ('How do I say no politely?', 'Words to use, and before-and-after checks.')],
    warn=('On dialysis?', 'Never skip or shorten a session: confirm the holiday schedule now.')),
 'rcm-vitamin-b-kidney-disease': dict(
    strip='B Vitamins and Your Kidneys', tag='Patient guide · Vitamins', accent='#9d174d',
    title='B Vitamins and <em>Your Kidneys</em>:<br>When You Need Them, When You Don’t',
    sub='Dialysis washes some B vitamins out, and some tests are worth asking for. But more is not better: take what treats a real need.',
    alt='Editorial cartoon: in a Filipino backyard, a nursing student pours one dipper of golden water into her grandfather’s leaking clay jar, while her grandmother stops a grinning vendor from flooding it with a hose from a tank marked MEGA DOSE; a cracked, overflowing jar stands behind him.',
    caption='Top up what leaks out. Don’t flood the jar.',
    story=['Lolo Ben, 67, a retired jeepney driver from Cavite, has diabetes and has been on hemodialysis for a year. Every session washes some of his <b>B vitamins and vitamin C</b> out, like the dripping spout on the jar.',
           'His granddaughter Joy, a nursing student, brought every vitamin box to his nephrologist. The “senior” multivitamin had <b>vitamin A</b>, and a neighbor’s “nerve vitamin” had <b>200 mg of B6</b>: the vendor’s hose. Both were stopped, and a <b>B12 test</b> was ordered because of his years on metformin.',
           'Now he takes <b>one renal B-complex with vitamin C</b> after each session, plus B12 because his level was low. He spends less on vitamins, and his feet burn less at night.'],
    inside=[('Needed or not?', 'Who needs B vitamins, and who does not.'),
            ('Why a renal vitamin on dialysis?', 'What dialysis washes out, and how to take it.'),
            ('Which labels to avoid?', 'Vitamin A, high-dose B6 and vitamin C, minerals.'),
            ('Why not more?', 'Three large trials of high-dose B vitamins.')],
    warn=('On dialysis?', 'Show every vitamin to your nephrologist before you buy it: ordinary multivitamins carry vitamin A.')),
 'rcm-vitamin-d-kidney-disease': dict(
    strip='Vitamin D and Kidney Disease', tag='Patient guide · Bone and minerals', accent='#1a6b72',
    title='Vitamin D<br><em>and Your Kidneys</em>',
    sub='Why a sunny country still has low results, the difference between vitamin D3 and active vitamin D, and how to keep vitamin D safe with kidney disease and dialysis.',
    alt='Editorial cartoon: on a Nueva Ecija road where golden palay dries under a big sun, a farmer in a salakot scratches his head beside a carabao cart piled with sacks labeled PALAY, while an old rice mill under a sign reading KIDNEY RICE MILL sputters out only a trickle of rice; his daughter, a doctor in a white coat, holds out a small wooden rice measure filled level with milled rice beside a sack labeled ACTIVE D.',
    caption='Plenty of palay. The mill is the problem.',
    story=['Mang Rodel, 64, farms rice in Nueva Ecija and works under the sun every day. So he laughed when his doctor said his <b>vitamin D</b> was low. He has <b>CKD stage G4</b>, and his parathyroid hormone (PTH) kept climbing.',
           'Vitamin D works like his harvest. Sunlight makes the raw material, like palay drying on the road. But it is the <b>kidney</b> that mills it into <b>calcitriol</b>, the active hormone, and his kidneys had slowed down. More sun or more vitamin D3 could not finish the job.',
           'His daughter, a doctor, explained the plan: correct his low <b>25(OH)D</b> first, and if PTH keeps rising, his nephrologist may add active vitamin D in small, measured doses while <b>calcium</b> and phosphate are checked.'],
    inside=[('Why low in a sunny country?', 'Five reasons, from indoor life to the kidneys.'),
            ('D3 or calcitriol?', 'Two different medicines, with Philippine brands.'),
            ('Which test, and what does it mean?', '25(OH)D, read with calcium, phosphate and PTH.'),
            ('Is it safe for me?', 'Stage by stage (KDIGO), dialysis, and the signs of too much.')],
    warn=('Taking calcitriol or high-dose vitamin D?', 'Never start, stop or repeat a dose on your own.')),
 'rcm-ckd-bone-loss-height-loss': dict(
    strip='Bone Loss and Height Loss in Kidney Disease', tag='Patient guide · Bone and minerals', accent='#1a6b72',
    title='Stand Tall <em>on Dialysis</em>:<br>Bone Loss, Height Loss and How to Push Back',
    sub='Getting shorter is not “just age”. It is often a quiet spine fracture, and most of it can be slowed.',
    alt='Editorial cartoon: in a Filipino living room, a grandmother stands tall against a doorframe holding two water bottles as weights; above her, her old pencil height marks step downward over the years, while her granddaughter, a nursing student, presses a book on her head and tapes a blue line reading HOLD THE LINE; on the other post a grandson’s marks climb upward, and the grandfather leans in with a plate of fish and eggs.',
    caption='For sixty years the marks went up. Now, hold the line.',
    story=['Aling Nena, 66, a retired market vendor from Bulacan, has been on hemodialysis for four years. Her daughter noticed her blouses getting longer. At clinic she measured <b>3 cm shorter</b> than a year before.',
           'A side X-ray found two old <b>spine compression fractures</b> she had called “lumbago”: the marks going down. Her PTH had been high because she often skipped her binder. Her team brought her <b>CKD-MBD labs</b> back on target before talking about any bone medicine.',
           'Now her granddaughter Bea measures her at every visit and tapes the line. Nena does <b>wall stands, sit-to-stands and a resistance band</b> three times a week, eats an egg and a piece of fish a day, and has a night light and a grab bar in the CR. A year later, her height has held.'],
    inside=[('Why am I getting shorter?', 'Silent spine fractures, stooping and muscle loss.'),
            ('What pushes back?', 'Six things you and your team can do.'),
            ('Which tests should I ask for?', 'Height every visit, calcium, phosphate, PTH, a spine X-ray.'),
            ('Can I just take a bone medicine?', 'Not before the CKD-MBD picture is known.')],
    warn=('Sudden back pain or a new hunch?', 'See your doctor the same day: hip pain after a fall, or tingling after denosumab, means the emergency room.')),
 'rcm-ckd-what-now': dict(
    strip='I Have CKD: What Do I Do Now?', tag='Patient guide · Newly diagnosed', accent='#1a6b72',
    title='I Have CKD:<br><em>What Do I Do Now?</em>',
    sub='Your first-visit roadmap. Most people with chronic kidney disease never need dialysis.',
    alt='Editorial cartoon: at a rural crossroads beside rice fields, a woman doctor on a bamboo ladder paints over an old faded arrow reading DIALYSIS that points down a short dead-end lane, and paints a fresh arrow reading LONG LIFE toward a long road winding past the fields to the hills; a jeepney driver and his wife look up from a folded map, surprised and hopeful.',
    caption='The sign said dialysis. The map says otherwise.',
    story=['Mang Ben, 58, drives a jeepney in Pampanga and has had diabetes for 12 years. A company check-up showed a high creatinine. He felt fine, and he was sure it meant <b>dialysis</b>: the old signpost in the cartoon.',
           'At his first visit his doctor gave him <b>two numbers</b>: an eGFR of 48 and a urine albumin of 420. His <b>KFRE risk</b> of needing dialysis was 3% in 2 years. The cause was diabetes and high blood pressure. His bag of medicines held daily <b>mefenamic acid</b> and a herbal “kidney tea”; both were stopped.',
           'He now checks his blood pressure at home and takes the protective medicines his doctor prescribed. Six months later his eGFR was 51 and the leak had fallen to 160. The road ahead is long, and he keeps driving.'],
    inside=[('What does CKD mean?', 'Your two numbers: eGFR and urine albumin.'),
            ('Why do I feel fine?', 'The kidneys have a large reserve; symptoms come late.'),
            ('Will I need dialysis?', 'Most people never do. Ask for your KFRE risk.'),
            ('What do I do now?', 'Three actions, and a follow-up plan to fill in.')],
    warn=('Taking painkillers for aches?', 'Mefenamic acid, ibuprofen and other NSAIDs can harm the kidneys. Ask your doctor before any new medicine.')),
 'rcm-dialysis-catheter-care': dict(
    strip='Caring for My Dialysis Catheter', tag='Patient card · Dialysis access', accent='#9b2c2c',
    title='Caring for My<br><em>Dialysis Catheter</em>',
    sub='A door straight to your heart: keep it closed, keep it dry, and act fast on a fever.',
    alt='Editorial cartoon: a nipa hut has a small red front door that opens on a hallway leading straight to a glowing heart; tiny cartoon germs crowd the doorstep while a grandmother in a house dress guards the door with a broom under a sign reading STAFF ONLY, and her son brings a basin and towel for a sponge bath.',
    caption='A door straight to your heart. Keep it closed.',
    story=['Aling Cora, 62, sells kakanin in Iloilo. She started hemodialysis through a <b>tunneled catheter</b> in her upper chest while her fistula grows: the little red door in the cartoon, opening straight to her heart.',
           'At first she let a relative flush the line at home and showered with the dressing uncovered. One night after dialysis she had <b>shaking chills</b>. At the emergency room she said, “I have a dialysis catheter”; blood cultures were taken before antibiotics, and she recovered.',
           'Now only her dialysis nurses touch the caps and clamps: the STAFF ONLY sign. Her son helps with a <b>sponge bath</b> so the dressing stays dry, and she asks at every visit when the catheter can come out.'],
    inside=[('What kind of catheter do I have?', 'Tunneled or temporary, and why it matters.'),
            ('Can I take a bath?', 'Sponge baths, and showers only if your unit allows.'),
            ('What if the dressing gets wet?', 'What to do for each problem, step by step.'),
            ('When can it come out?', 'Plan your way to a fistula.')],
    warn=('Fever or chills?', 'Go to your dialysis unit or the emergency room today, and say “I have a dialysis catheter.”')),
'rcm-first-month-hemodialysis': dict(
    strip='My First Month on Hemodialysis', tag='Patient guide · Hemodialysis', accent='#0f6b72',
    title='My First Month<br><em>on Hemodialysis</em>',
    sub='The first weeks are the hardest and the most important. Here is what to expect, week by week.',
    alt='Editorial cartoon: a grandfather of about 67 in an oversized school uniform and backpack is led through a school gate by his granddaughter; the teacher at the door is a dialysis nurse with a weighing scale, and the class schedule board reads MON, WED, FRI.',
    caption='First day of school, at sixty-seven.',
    story=['Lolo Ramon, 67, a retired teacher from Batangas, spent forty years at the front of a classroom. Now, with failing kidneys, he is the new student: three mornings a week, <b>Monday, Wednesday and Friday</b>, at the dialysis unit.',
           'His first sessions were short and gave him a headache, which the nurse expected. After his first weekend he gained <b>3.5 kg</b> from sabaw and iced tea and had cramps on Monday. His blood sugar dropped once because he took his full insulin and skipped breakfast.',
           'By week four he weighed himself every morning, his weekend gain was down to <b>2 kg</b>, his insulin was adjusted for dialysis days, and his granddaughter knew whom to call.'],
    inside=[('What happens in week one?', 'A week-by-week guide to the first month.'),
            ('What is my dry weight?', 'Your target weight in plain words.'),
            ('Which pills do I take on dialysis days?', 'Questions to ask about each medicine.'),
            ('Can I skip just one session?', 'Why every full session matters.')],
    warn=('Chest pain, severe breathlessness or fainting?', 'Call 911 or go to the emergency room now, and say “I am on dialysis.”')),
'rcm-kidney-heart-protective-medicines': dict(
    strip='Medicines That Protect My Kidneys and Heart', tag='Patient guide · Medicines', accent='#2e6b3e',
    title='Medicines That Protect<br><em>My Kidneys and Heart</em>',
    sub='Why take medicines when you feel well? Because they work quietly, for years.',
    alt='Editorial cartoon: in a sunny town plaza a man walks under an open five-colored umbrella while neighbors laugh at him; far behind them, over the mountains, a storm cloud shaped like a heart and a kidney is gathering.',
    caption='Why carry an umbrella when the sky is clear?',
    story=['Mang Lito, 55, drives a tricycle in Iloilo. He has diabetes and high blood pressure, and his urine test showed <b>albumin leaking</b> from his kidneys. He felt perfectly well.',
           'His barkada laughed when his pill box grew: losartan at full dose, then a generic <b>dapagliflozin</b>. Two weeks later his eGFR dipped a little, as expected, and his doctor kept both going.',
           'At three months the albumin leak had fallen by more than half. When he had diarrhea after a fiesta, he used his <b>Sick-Day Card</b> and paused the right pills for two days. A year later his kidneys were holding steady: the storm was still out there, and he was under the umbrella.'],
    inside=[('Why take medicines when I feel fine?', 'What each medicine family protects.'),
            ('Do they really work?', 'The benefit in real numbers.'),
            ('My creatinine went up. Should I stop?', 'The expected early dip.'),
            ('What if I get sick or cannot afford them?', 'Sick-day rules and money-saving tips.')],
    warn=('Vomiting, diarrhea or fever and cannot eat or drink?', 'Pause the medicines on your Sick-Day Card and call your doctor if you are not better in 48 hours.')),
 'rcm-choosing-kidney-treatment': dict(
    strip='Choosing My Kidney Treatment', tag='Patient guide · Treatment choices', accent='#1f3864',
    title='Choosing My<br><em>Kidney Treatment</em>',
    sub='Four ways forward when the kidneys fail. The right one fits your body, your home and what matters most to you.',
    alt='Editorial cartoon: a woman of about 58 stands on a wooden pier holding a woven bayong bag labeled WORK, APO, CHURCH and GARDEN; four ways across the water wait for her: a big scheduled ferry, a small banca she can paddle herself, a bridge being built plank by plank by her brother, and a lantern-lit shore path where her family walks beside her.',
    caption='Four ways across. Only you know what you are carrying.',
    story=['Aling Cora, 58, sells vegetables at the public market in Pampanga. Her eGFR fell to 12, and her nephrologist asked her to choose her treatment <b>before</b> she felt sick.',
           'She wanted to keep her stall, help with her apo, and not depend on her children for rides three times a week. Her brother offered a kidney, but his tests would take months. Her daughter could learn the home steps with her.',
           'She chose <b>peritoneal dialysis</b> at home first, with her brother’s donor tests started the same week. Her PD tube was placed a month early, so she never needed an emergency neck catheter.'],
    inside=[('What are my four options?', 'Hemodialysis, PD, transplant and conservative care.'),
            ('How do they compare?', 'Time, home needs, diet, work, travel and PhilHealth, side by side.'),
            ('Is choosing no dialysis giving up?', 'Conservative care is active care with a plan.'),
            ('What matters most to me?', 'A values worksheet to share with your family.')],
    warn=('Very short of breath, confused, or cannot keep food down?', 'Go to the emergency room now. Kidney failure symptoms can become urgent.')),
'rcm-living-well-kidney-symptoms': dict(
    strip='Living Well With Kidney Symptoms', tag='Patient guide · Symptoms', accent='#4b3280',
    title='Living Well With<br><em>Kidney Symptoms</em>',
    sub='Itch, tiredness, poor sleep and other symptoms are common, and many can be eased.',
    alt='Editorial cartoon: a grandmother of about 71 stands as conductor before a fiesta brass band whose players are her symptoms: a violinist scratching his arm, a tuba player dozing off, a drummer who cannot keep his legs still; she raises a baton labeled MY SYMPTOM SCORE.',
    caption='Nine players out of tune. You hold the baton.',
    story=['Lola Remy, 71, a retired seamstress from Bulacan, had been on dialysis for two years. Itch kept her up at night, her legs would not stay still, and she was too tired to sew. She thought it was <b>just part of dialysis</b> and never said a word.',
           'Her granddaughter made her fill in a symptom score sheet: itch 8, sleep 7, restless legs 6. Her team found high phosphorus (she took her binders at bedtime), <b>low iron</b>, and milk of magnesia in her bag.',
           'Binders moved to meals, IV iron at the unit, a moisturizer after bathing and a safe laxative. Six weeks later her scores were 3, 3 and 2, and she sews again in the afternoons.'],
    inside=[('Which symptoms are common?', 'Nine symptoms, each with what helps.'),
            ('How do I tell my team?', 'A 0 to 10 score sheet for every visit.'),
            ('Which pain reliever is safe?', 'Kidney-safe choices and what to avoid.'),
            ('When should I call?', 'This week, or the emergency room now.')],
    warn=('Thoughts of ending your life?', 'Call the NCMH Crisis Hotline 1553 (free, 24/7) or go to the nearest emergency room.')),
'rcm-low-albumin-dialysis': dict(
    strip='Low Albumin on Dialysis', tag='Patient guide · Dialysis and food', accent='#2e6b3e',
    title='Low Albumin<br><em>on Dialysis</em>',
    sub='What the number really means, why eating more is only part of the answer, and what helps.',
    alt='Editorial cartoon: a bamboo rice granary on stilts in a Filipino barrio has a painted level gauge reading ALBUMIN with the grain line low; a family hauls sacks of rice up a ladder while grain trickles out of a crack at the bottom and smoke curls from a smoldering fire hidden under the stilts; a nurse in scrubs kneels with a bucket of water to put out the fire.',
    caption='Fill the granary, but first find the fire.',
    story=['<i>A composite story, not a real person.</i> Mang Andoy has been on hemodialysis for a few years. He had grown thin and was eating only a few spoonfuls of lugaw. One morning his blood pressure was <b>too low to start dialysis</b>.',
           'His <b>albumin was under 3</b>, and his urea and creatinine were low: not “good dialysis”, but a sign of eating too little and losing muscle. With a low albumin, his blood could not refill while the machine removed water: the crack and the low grain line in the cartoon.',
           'His team checked for infection (the hidden fire), raised his dry weight, moved his morning blood pressure pill, and started a dialysis formula and egg-white lugaw. His sessions grew calmer.'],
    inside=[('What does a low albumin mean?', 'A warning light, not a verdict.'),
            ('I eat. Why is it still low?', 'Inflammation, losses and extra water.'),
            ('How much protein do I need?', '1.0 to 1.2 g per kg a day, without the phosphate trap.'),
            ('Why is dialysis harder now?', 'Low albumin, low blood pressure, and what helps.')],
    warn=('Fever or chills on dialysis?', 'Tell your unit the same day: a hidden infection is the most common reason albumin falls.')),
'rcm-dialysis-not-a-free-pass': dict(
    strip='Dialysis Is Not a Free Pass', tag='Patient guide · Dialysis and food', accent='#2e6b3e',
    title='Dialysis Is Not a Free Pass<br><em>How to Eat After You Start</em>',
    sub='Your appetite is back. Here is what the machine cannot clean up, why the weekend matters most, and why you need more protein, not less.',
    alt='Editorial cartoon: on a barangay street, a garbage truck painted MON WED FRI drives away while a pile of trash bags by a gate already reaches a red line on the wall; a sheepish tricycle driver holds up one more fat bag, and his granddaughter, a nursing student, hands him a small neat bag instead and points to the weekend on a calendar.',
    caption='The truck comes three times a week. The trash comes every day.',
    story=['Mang Rodel, 54, drives a tricycle in Laguna. Three months after starting <b>hemodialysis</b> he felt better than he had in years. "The machine cleans it all now," he told his family, and the lechon and buko juice came back.',
           'But dialysis works like the barangay garbage truck: it comes only three times a week, about 12 of the week\'s 168 hours. In between, <b>water, salt, potassium and phosphorus</b> pile up, and they pile highest over the long weekend gap. One Monday he had gained 4.6 kg and his potassium was 6.4.',
           'His granddaughter, a nursing student, helped him plan smaller bags: <b>more protein</b> at every meal, planned treats after an early-week session, and the strictest days from Friday to Monday. Six weeks later his Monday numbers were back in range.'],
    inside=[('What builds up between sessions?', 'Water, salt, potassium and phosphorus, and where each comes from.'),
            ('Why is the weekend riskiest?', 'About 68 hours with no dialysis, from Friday to Monday.'),
            ('Should I eat less protein now?', 'No: most people need more, 1.0 to 1.2 g per kg (KDOQI 2020).'),
            ('Can I still enjoy a fiesta?', 'Filipino swaps and a weekly rhythm for planned treats.')],
    warn=('Never eat balimbing (star fruit).', 'Breathless lying flat, chest pain, weakness or a skipped session: get help now.')),
 'rcm-intermittent-fasting-kidney': dict(
    strip='Intermittent Fasting and Kidney Disease', tag='Patient guide · Nutrition', accent='#2e6b3e',
    title='Intermittent Fasting:<br><em>Weight, Longevity and Your Kidneys</em>',
    sub='Fasting can help you eat less. It is not magic, and with kidney disease it needs a plan.',
    alt='Editorial cartoon: in a Filipino family kitchen at night, a smiling barangay tanod has hung a KITCHEN CURFEW sign with a small padlock across the refrigerator while little green bean-shaped helpers sweep the kitchen with walis tingting; a grandmother in a floral house dress raises a card reading PASS, and her granddaughter, a nursing student, holds a plate with a pandesal, a boiled egg and a glass of water as the tanod tips his cap and lets her through.',
    caption='A kitchen curfew can help. Some of us need a pass.',
    story=['Lola Ising, 72, a retired teacher from Lanao del Norte, is on hemodialysis and takes insulin. Her son started <b>16:8 fasting</b> and lost weight, and the whole house began closing the kitchen at 8 pm.',
           'The curfew is the eating window; the little sweepers are the body burning stored fat while <b>insulin falls</b>. But for Lola, long gaps mean <b>low blood sugar</b> and <b>high potassium</b>, so her nephrologist wrote her a pass: a planned bedtime snack and her insulin adjusted for the day.',
           'Her granddaughter Joy, a nursing student, keeps the plan on the ref door. Her son keeps his window, eats fish or egg at every meal and drinks water during the fast. Lola keeps her pass, and no more night-time lows.'],
    inside=[('Does fasting really work?', 'About as well as eating less every day.'),
            ('Will it help me live longer?', 'Proven in animals; in people, better risk factors only.'),
            ('Who should not fast?', 'Dialysis, insulin or sulfonylureas, and others without a plan.'),
            ('How do I try it safely?', 'Start with 12 hours overnight, water and protein.')],
    warn=('Never skip or change a dose on your own.', 'On insulin, sulfonylureas or SGLT2 inhibitors, plan any fast with your doctor first.')),
 'rcm-ckd-top5-mistakes-checklist': dict(
    strip='Top 5 CKD Mistakes Checklist', tag='Patient checklist · Living with CKD', accent='#1a6b72',
    title='Top 5 Mistakes<br><em>CKD Patients Make</em>',
    sub='And how to avoid them. These are not failures of character: they are gaps in information. Every one is common, understandable and preventable.',
    alt='Editorial cartoon: on a sunny dry-season afternoon a grandfather on a bamboo ladder patches one of five small gaps in his nipa roof, his wife hands up fresh nipa and his granddaughter, a nursing student, steadies the ladder holding a checklist of five tick boxes, while rain clouds gather far away.',
    caption='Five small gaps. You won’t notice them until the rain comes.',
    story=['Mang Dado, 62, a retired tricycle driver from Pampanga, has kidney disease. His <b>losartan</b> made him feel nothing at all, so when he felt fine he stopped it. When his knees ached he took mefenamic acid, and he skipped his checkup because he “felt okay.”',
           'Those are the gaps in the roof. On a dry day they let nothing in: <b>CKD is silent</b>. His granddaughter Liza, a nursing student, sat down with him and the checklist. Feeling well, she told him, means the medicine is <b>working, not that it can be stopped</b>.',
           'Today Dado takes every medicine every day, uses <b>paracetamol</b> for pain, has <b>confirmed his protein target</b> with his nephrologist, and his next appointment is booked. The checklist hangs on the fridge door.'],
    inside=[('Feeling fine?', 'why that is no reason to stop a medicine.'),
            ('How much protein?', 'lower before dialysis, higher on it.'),
            ('Pain or fever?', 'paracetamol first; no NSAIDs or herbal cleanses.'),
            ('My plan:', 'medicines, protein target, unit phone, next visit.')],
    warn=('Never stop a medicine on your own.', 'Ask your doctor first.')),
 'rcm-ckd-top5-mistakes-checklist-tl': dict(
    img='rcm-ckd-top5-mistakes-checklist',
    ui=dict(story='Ang kuwento sa likod ng larawan', inside='Nasa loob ng guide na ito',
            note='Pinagsamang kuwento mula sa mga karaniwang kaso; imbento ang mga pangalan.',
            ftr='Para sa edukasyon lamang. Hindi nito pinapalitan ang payo ng sarili mong doktor o care team.'),
    strip='Top 5 CKD Mistakes Checklist (Taglish)', tag='Patient checklist · Buhay na may CKD', accent='#1a6b72',
    title='Top 5 na Pagkakamali<br><em>ng mga CKD Patient</em>',
    sub='At paano ito maiiwasan. Hindi ito tungkol sa ugali o pagiging pabaya: kulang lang sa impormasyon. Karaniwan ang bawat isa, naiintindihan, at puwedeng maiwasan.',
    alt='Editorial cartoon: on a sunny dry-season afternoon a grandfather on a bamboo ladder patches one of five small gaps in his nipa roof, his wife hands up fresh nipa and his granddaughter, a nursing student, steadies the ladder holding a checklist of five tick boxes, while rain clouds gather far away.',
    caption='Limang maliit na butas. Hindi mo mapapansin hangga’t hindi umuulan.',
    story=['Si Mang Dado, 62, retiradong tricycle driver taga-Pampanga, ay may sakit sa kidney. Wala siyang naramdaman sa <b>losartan</b> niya, kaya nang gumaan ang pakiramdam niya, itinigil niya. Nang sumakit ang tuhod niya, uminom siya ng mefenamic acid, at hindi siya nagpa-checkup kasi “okay naman ako.”',
           'Iyan ang mga butas sa bubong. Kapag tag-init, walang pumapasok: <b>tahimik ang CKD</b>. Umupo kasama niya ang apo niyang si Liza, nursing student, hawak ang checklist. Kapag maayos ang pakiramdam, sabi niya, ibig sabihin <b>gumagana ang gamot, hindi puwede nang itigil</b>.',
           'Ngayon, iniinom na ni Dado ang lahat ng gamot araw-araw, <b>paracetamol</b> ang gamit niya sa sakit, <b>nakumpirma na niya ang protein target</b> niya sa nephrologist, at naka-book na ang susunod niyang appointment. Nakadikit ang checklist sa ref.'],
    inside=[('Maayos ang pakiramdam?', 'bakit hindi iyon dahilan para itigil ang gamot.'),
            ('Gaano karaming protein?', 'mas mababa bago mag-dialysis, mas mataas kapag naka-dialysis.'),
            ('May sakit o lagnat?', 'paracetamol muna; walang NSAIDs o herbal na cleanse.'),
            ('Ang plano ko:', 'gamot, protein target, phone ng unit, susunod na visit.')],
    warn=('Huwag itigil ang kahit anong gamot nang mag-isa.', 'Magtanong muna sa doktor mo.')),
}



def cover_html(slug, src):
    c = COVERS[slug]
    a = c['accent']
    u = dict(story='The story behind the picture', inside='Inside this guide',
             note='A composite story based on common cases; names are invented.',
             ftr='For educational use only. This handout does not replace advice from your own doctor or care team.')
    u.update(c.get('ui', {}))
    story = ''.join('<p>%s</p>' % s for s in c['story'])
    inside = ''.join('<div class="cv-it"><span style="background:%s">%d</span><b>%s</b> %s</div>' % (a, i, q, t)
                     for i, (q, t) in enumerate(c['inside'], 1))
    return (START + '\n<div class="page cv" id="cover">'
            '<div class="top-strip"><table><tr><td>%s</td><td>renalcarematters.com · 2026</td></tr></table></div>'
            '<div class="cv-head"><div class="cv-tag" style="background:%s">%s</div>'
            '<div class="cv-title">%s</div><div class="cv-sub">%s</div></div>'
            '<div class="cv-imgwrap"><img class="cv-img" src="%s" alt="%s"><div class="cv-credit">© renalcarematters.com</div></div>'
            '<div class="cv-cap">“%s”</div><div class="cv-rule"></div>'
            '<table class="cv-two"><tr><td class="cv-story"><div class="cv-inl">%s</div>%s'
            '<div class="cv-note">%s</div></td>'
            '<td class="cv-inside"><div class="cv-inl">%s</div>%s'
            '<div class="cv-sale"><b>%s</b> %s</div></td></tr></table>'
            '<div class="cv-ftr">%s <span>renalcarematters.com</span></div>'
            '</div>\n' % (c['strip'], a, c['tag'], c['title'].replace('<em>', '<em style="color:%s">' % a), c['sub'],
                          src, H.escape(c['alt']), c['caption'], u['story'], story, u['note'], u['inside'], inside,
                          c['warn'][0], c['warn'][1], u['ftr'])
            + END + '\n')


CSS_START, CSS_END = '<!-- RCM-COVER-CSS:START -->', '<!-- RCM-COVER-CSS:END -->'


def standalone_css():
    """Cover CSS for handouts that do not link _companion-style.css (own inline style block)."""
    css = (ROOT / 'downloads' / '_companion-style.css').read_text(encoding='utf-8')
    m = re.search(r'/\* RCM-COVER CSS START.*?\*/(.*?)/\* RCM-COVER CSS END \*/', css, flags=re.S)
    strip = ('.cv .top-strip{background:#fff;color:#1a6b72;border-bottom:1px solid #d7e6e4;font-size:7.5pt;font-weight:700;'
             'letter-spacing:.08em;text-transform:uppercase;padding:4px 14mm;font-family:Inter,Arial,sans-serif;}'
             '.cv .top-strip table{width:100%;border-collapse:collapse;}'
             '.cv .top-strip td{border:0;padding:0;font-size:7.5pt;}'
             '.cv .top-strip table td:first-child{background:url(\'../brand/care-loop-v2/master/rcm-symbol-color.svg\') no-repeat left center;background-size:auto 9pt;padding-left:14pt;}'
             '.cv .top-strip table td:last-child{text-align:right;color:#4b5563;font-weight:600;letter-spacing:.02em;text-transform:none;}'
             '.cv .cv-two td,.cv .cv-two th{border:0;padding:0;font-size:inherit;}'
             '.cv .cv-two td.cv-inside{padding:0 3.5mm 2.5mm;}'
             '.cv .cv-two td.cv-story{padding-right:5mm;}'
             '.cv p{text-align:left;}'
             '@page rcmcover{size:A4;margin:0;@bottom-left{content:none;}@bottom-right{content:none;}}'
             '.cv{page:rcmcover;}')
    return CSS_START + '\n<style id="rcm-cover-css">' + m.group(1).strip() + strip + '</style>\n' + CSS_END + '\n'


def inject(html, slug, src):
    html = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', html, flags=re.S)
    html = re.sub(re.escape(CSS_START) + r'.*?' + re.escape(CSS_END) + r'\n?', '', html, flags=re.S)
    if '_companion-style.css' not in html:
        i = html.index('</head>')
        html = html[:i] + standalone_css() + html[i:]
    m = re.search(r'<body[^>]*>\n?', html)
    return html[:m.end()] + cover_html(slug, src) + html[m.end():]


def render(src_html, pdf):
    from weasyprint import HTML
    HTML(str(src_html)).write_pdf(str(pdf))


def main(argv):
    if '--preview' in argv:
        out = Path(argv[argv.index('--preview') + 1])
        slugs = [a for a in argv if not a.startswith('-') and a in COVERS] or list(COVERS)
        for s in slugs:
            img = IMG / ('cover-%s.jpg' % COVERS[s].get('img', s))
            tmp = DL / ('_preview-cover-%s.html' % s)
            tmp.write_text(inject((DL / (s + '.html')).read_text(encoding='utf-8'), s, '../images/handouts/covers/' + img.name), encoding='utf-8')
            render(tmp, out / ('preview-%s-with-cover.pdf' % s))
            tmp.unlink()
            print('preview', s)
    elif '--apply' in argv:
        slugs = [a for a in argv if not a.startswith('-') and a in COVERS] or list(COVERS)
        for s in slugs:
            p = DL / (s + '.html')
            p.write_text(inject(p.read_text(encoding='utf-8'), s, '../images/handouts/covers/cover-%s.jpg' % COVERS[s].get('img', s)), encoding='utf-8')
            subprocess.run([sys.executable, str(ROOT / 'build_companion_pdfs.py'), s], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
            print('applied', s)
    else:
        print(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
