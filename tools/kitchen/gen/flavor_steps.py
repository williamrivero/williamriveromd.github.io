"""Flavor-building cooking steps (William, Dec 23 2026: the procedures must be intentional, to bring out and enhance the flavor).
Rules for every rewrite:
 - Only the ingredients and amounts already on the recipe (splitting one amount between two steps is fine), so the nutrition label stays true.
 - Every step has a flavor job: dry and season first, brown gently to golden, cook aromatics in order, wake spices in oil, lift the
   browned bits, cook the vinegar, reduce, add acid and herbs at the end, rest.
 - Gentle heat only: golden, never charred. Potassium steps (boil and drain) and safe temperatures stay in.
 - The measured salty ingredient goes where it is tasted most; nothing is added at the table.
Each step: an int keeps that step of the old recipe; a dict is a new step (t, d, cue, flavor, chef, kidney).
Runs once per recipe: 'steps_v' marks a recipe that has been done."""
import json, os, sys
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'recipes')
def S(t, d, cue=None, flavor=None, chef=None, kidney=None):
    return {k: v for k, v in dict(t=t, d=d, cue=cue, flavor=flavor, chef=chef, kidney=kidney).items() if v}

R = {}
R['chicken-adobo-classic-low-sodium'] = dict(time=dict(prep=30, cook=45),
 mise=['Pat the chicken very dry. Toss it with the soy sauce and half the crushed peppercorns and leave it in the refrigerator for 20 minutes.',
       'Slice 2 cloves of the garlic thinly for the top. Crush the rest.'],
 steps=[
  S('Toast the garlic for the top', 'Warm the oil over low heat. Stir the sliced garlic for 2 minutes, then lift it out and keep the oil in the pan.', 'Pale gold. It darkens a little more off the heat.', 'The oil now tastes of garlic, and everything after this cooks in it.'),
  S('Brown the chicken gently', 'Lift the chicken out of the soy sauce and save what is left in the bowl. Lay the pieces in the garlic oil over medium heat, with space between them. Leave them alone for 3 minutes, then turn and cook 3 minutes more. Set aside.', 'Golden on two sides, and the pieces let go of the pan by themselves.', 'Soy sauce browns with the chicken and tastes deeper than soy sauce poured into the pot.', 'If the pan starts to darken, lower the heat and add a spoon of the water.'),
  S('Wake up the garlic, bay and pepper', 'In the same pan, stir the crushed garlic for 1 minute. Add the bay leaves and the rest of the peppercorns for 30 seconds. Add 2 tablespoons of the water and scrape up the brown bits.', 'The kitchen smells of garlic and laurel. The pan bottom is clean.', 'The brown bits are concentrated chicken and soy flavor. Scraped up, they season the whole sauce.'),
  S('Cook the vinegar', 'Pour in the vinegar. Boil it uncovered for 3 minutes. Do not stir and do not cover.', 'The sharp smell that stings your nose turns soft and a little sweet.', 'Boiling drives off the harsh edge and leaves a round sourness.'),
  S('Braise slowly', 'Add the rest of the water, the sugar, the saved soy sauce and the chicken. Bring it to a boil, then cover and simmer on low for 20 to 25 minutes, turning the chicken once.', 'Small lazy bubbles. A fork slides in easily, and the thickest piece reads at least 74 °C.', 'Thigh turns silky with slow heat. A hard boil squeezes it dry.'),
  S('Reduce to a glaze', 'Lift the chicken out. Boil the sauce uncovered for 6 to 8 minutes, until about ⅓ cup is left. Return the chicken and turn it in the sauce for 1 minute.', 'A spoon drawn across the pan leaves a trail that closes slowly.', 'Less water means every spoonful tastes stronger, with the same measured soy sauce.', None, 'Boiling down does not remove sodium. Keep to the spoon of sauce on your plate.'),
  S('Steam the greens', 'Steam the pechay for 2 minutes and press out the water. For dialysis plates, spoon the sauce out first, then scramble the egg whites in the same pan.', 'Bright green leaves. Egg whites tinted with sauce and fully set.', 'Watery greens thin the sauce. Egg whites cooked in the adobo pan pick up its flavor.'),
  S('Plate by kidney need', 'Each plate gets 1 cup rice, pechay and a spoon of sauce, with the toasted garlic on top. Pre-dialysis plates 25 g chicken (1 small piece); dialysis plates 65 g and 2 egg whites.', None, None, None, 'Spoon the sauce over the meat, not the rice; most of the sodium is in the sauce.')],
 chef_note='Brown, boil the vinegar, braise, then reduce. Skip none of the four, and one tablespoon of soy sauce is enough.',
 flavor=dict(name='Adobo the classic way', layers=['Chicken browned in garlic oil.', 'Vinegar boiled until mellow.', 'Sauce reduced to a glaze, with toasted garlic on top.']))

R['sinigang-na-hipon-sampalok'] = dict(time=dict(prep=20, cook=35),
 mise=['Rinse the shrimp and pat them dry. Keep them cold until the last step.', 'Crush the garlic. Quarter the onion and tomato. Trim the okra without cutting into the pod, so it does not turn the broth slimy.'],
 steps=[
  S('Make the sour base', 'Boil the sampalok in 1 cup of the water for 10 minutes. Mash it in its water, then press it through a strainer.', 'Thick, brown and very sour.', 'Pressing the pulp gives the broth body as well as sourness.'),
  S('Turn the eggplant golden', 'Warm half the oil over medium heat. Cook the eggplant slices for 2 minutes a side. Set aside.', 'Lightly golden and still firm.', 'Browned eggplant tastes nutty and stays whole in the soup.'),
  S('Melt the tomato', 'Add the rest of the oil. Cook the onion for 3 minutes, then the garlic for 1 minute. Add the tomato and cook for 5 minutes, pressing it flat.', 'The tomato has lost its shape and the oil looks orange.', 'Cooked-down tomato is sweet and savory. It does the work a broth cube would do.'),
  S('Fry half the patis', 'Add half the patis to the tomato and stir for 30 seconds.', 'The fishy smell turns toasty.', 'Patis fried in the base spreads through the whole pot.', None, 'The 1⅛ teaspoons is all the salt for the whole pot. Measure it before you start.'),
  S('Simmer the vegetables in order', 'Pour in the rest of the water and half of the sour base. Add the radish and simmer for 6 minutes. Add the sitaw, okra and green chili for 4 minutes, then the eggplant for 2 minutes.', 'Tender but not falling apart.', 'The radish goes first because its sharp taste turns sweet as it simmers.'),
  S('Finish sour, then add the shrimp', 'Stir in the rest of the sour base and the rest of the patis. Lower to a gentle simmer, add the shrimp for 2 to 3 minutes, then the kangkong for 30 seconds. Turn off the heat and rest for 2 minutes.', 'The shrimp turn pink and curl into a loose C.', 'Sourness fades as it boils. The second half goes in late, so the first sip is bright.'),
  -1],
 chef_note='Sour in two parts, patis in two parts, shrimp last. Taste before you reach for anything salty.',
 flavor=dict(name='Sampalok and siling haba', layers=['Real sampalok, half early and half at the end.', 'Tomato and onion cooked down until sweet.', 'Green chili for aroma, not heat.']))

R['tinolang-manok-sayote'] = dict(time=dict(prep=15, cook=50),
 steps=[
  S('Wake up the ginger', 'Heat the oil in the pot over medium heat. Lay the ginger coins flat and cook for 3 minutes, turning them once.', 'Edges light gold, not brown.', 'Ginger gives its aroma to oil better than to water, so it goes in before the broth.', 'Burnt ginger turns bitter. Lower the heat if it darkens fast.'),
  S('Sweeten the onion and garlic', 'Add the onion and cook for 4 minutes. Add the garlic for the last minute.', 'Onion soft and see-through; garlic pale gold.', 'Onion cooked slowly is the only sweetness in the broth.'),
  S('Turn the chicken golden', 'Push the ginger and onion to the side. Lay the chicken in the pot, skin side down if it has skin, and leave it for 4 minutes. Turn and cook 2 minutes more.', 'Light gold on one side.', 'A little gold on the chicken makes a deeper broth, so one teaspoon of patis is enough.'),
  S('Season once', 'Add the measured patis and the pepper. Stir for 30 seconds so the patis cooks into the chicken. Splash in ¼ cup of the water and scrape the bottom of the pot.', 'The patis smells toasty, not fishy.', 'Heat rounds out the patis, and the scraped bits color the broth.', None, 'This teaspoon is all the salt the whole pot gets. Do not add salt, seasoning cubes or granules.'),
  S('Simmer slowly', 'Pour in the rest of the water and bring it just to a boil. Skim off the gray foam. Lower the heat, leave the lid slightly open and cook for 25 minutes.', 'Small, lazy bubbles; broth golden and clear.', 'Slow heat draws flavor from the bones and keeps the taste clean.', 'A hard boil makes the broth cloudy and the meat stringy.'),
  S('Add the sayote', 'Add the sayote wedges and simmer 8 to 10 minutes more.', 'A fork slides into the sayote with a little resistance; the chicken reads 74 °C at the bone.', 'Sayote soaks up the broth in its last minutes. Added early, it falls apart and waters it down.'),
  S('Finish with malunggay', 'Turn off the heat. Stir in most of the malunggay leaves and keep a small pinch. Cover for 2 minutes.', 'Leaves wilted and bright green.', 'Leaves added off the heat taste fresh, not grassy.'),
  S('Signature finish: Ginger broth with malunggay-calamansi oil', 'Chop the pinch of malunggay. Warm the oil for the finish with the sliced garlic over low heat until pale gold, then pour it over the leaves and squeeze in the calamansi. Drizzle ½ teaspoon over each bowl.', None, 'Aroma rises from the hot bowl first. The calamansi makes the broth taste saltier than it is.'),
  -1],
 chef_note='Tinola lives or dies on the ginger. Turn it gold first, season once early, then let a slow simmer do the rest.')

R['ginisang-monggo-hipon-malunggay'] = dict(time=dict(prep=15, cook=65),
 steps=[
  S('Boil and drain', 'Boil the soaked beans in plenty of fresh water for 10 minutes, then drain and throw the water away.', 'The skins start to loosen.', None, None, 'This water carries some of the potassium away. Do not use it for the soup.'),
  S('Simmer until creamy', 'Add the 3½ cups fresh water and simmer, covered, for 30 to 35 minutes, stirring now and then. Mash about a third of the beans against the side of the pot.', 'Beans split; the soup coats a spoon.', 'Mashed beans thicken the pot, so the seasoning clings and does not sink into thin broth.'),
  S('Brown the garlic well', 'While the beans simmer, warm the oil in a pan over medium-low heat. Stir the garlic for 2 to 3 minutes. Lift out a third of it for the top.', 'Even golden brown, never dark.', 'Golden garlic gives the toasty taste that chicharon usually brings.'),
  S('Cook down the onion and tomato', 'Add the onion to the garlic oil for 4 minutes. Add the tomato and cook for 6 to 8 minutes, pressing it, until it is almost dry.', 'Thick, dark red and jammy, with oil at the edges.', 'Rushed tomato tastes raw and watery. Cooked down, it turns sweet and savory.'),
  S('Fry the shrimp and patis', 'Add the shrimp and patis to the pan and stir for 1 minute. Lift out the shrimp. Pour in a ladle of the bean soup and scrape the pan clean.', 'The shrimp are just turning pink.', 'Shrimp leaves its sweetness in the pan, and the soup lifts it into the pot.', None, 'The teaspoon of patis is all the salt in the pot.'),
  S('Bring it together', 'Stir the sauté into the beans and simmer for 5 minutes. Add the shrimp and pepper for 2 minutes, then the malunggay for 1 minute. Rest, covered, for 5 minutes and top with the golden garlic.', 'Shrimp opaque and curled in a loose C; leaves still green.', 'The rest lets the beans drink in the sauté.'),
  -1],
 chef_note='Brown the garlic well and cook the tomato until jammy. Those two carry the whole pot.')

R['chicken-kare-kare'] = dict(time=dict(prep=25, cook=60),
 mise=['Toast the rice in a dry pan over medium-low heat, stirring all the time, for 6 to 8 minutes, until deep golden and nutty. Cool it, then grind fine.',
       'Warm the oil over low heat with the atsuete for 3 minutes, until it turns deep orange. Strain. Do not let the seeds darken, or the oil turns bitter.',
       'Pat the chicken dry.'],
 steps=[
  S('Brown the chicken gently', 'Warm half the atsuete oil over medium heat. Cook the chicken for 3 to 4 minutes a side, with space between the pieces.', 'Golden orange on two sides.', 'Kare-kare is mild. Browning gives the sauce the meaty depth that oxtail would give.'),
  S('Make the broth', 'Add half the onion for 2 minutes. Pour in the water, scrape the bottom of the pot, and simmer gently for 25 minutes, skimming the foam. Lift out the chicken and keep 2 cups of broth.', 'Chicken tender, 74 °C at the bone. Broth light gold.', 'This broth is the base of the sauce, so keep it at a slow bubble.'),
  S('Turn the talong golden', 'Warm 1 teaspoon of the atsuete oil in the pot. Cook the talong for 2 minutes a side. Set aside.', 'Lightly golden cut sides.', 'Browned talong stays silky and holds the sauce.'),
  S('Toast the peanut butter', 'Add the rest of the atsuete oil. Cook the rest of the onion for 4 minutes and the garlic for 1 minute. Lower the heat and stir in the peanut butter for 1 minute.', 'It loosens and smells like roasted peanuts.', 'A minute in warm oil brings back the roasted taste, so 2½ tablespoons is enough for the pot.', 'Stir all the time. Peanut butter sticks and scorches fast.'),
  S('Build the sauce', 'Whisk in the broth a ladle at a time. Add the ground rice and salt and simmer for 8 to 10 minutes, stirring often.', 'Thick orange sauce that coats a spoon, with no gritty rice.', 'Toasted rice thickens the sauce and adds a second nutty layer.'),
  S('Cook the vegetables in order', 'Add the chicken, talong and sitaw for 6 minutes, then the pechay for 2 minutes. Rest for 5 minutes off the heat.', 'Sitaw tender with a little snap; pechay stems still crisp.', 'The vegetables finish in the sauce, so they carry its flavor.'),
  -2, -1],
 chef_note='Toast twice: the rice in a dry pan, the peanut butter in the oil. That is where the flavor comes from.',
 flavor=dict(name='Toasted-rice and chili finish', layers=['Rice toasted deep golden, then ground.', 'Peanut butter warmed in garlic and atsuete oil.', 'A pinch of toasted chili flakes on top.']))

R['paksiw-na-bangus'] = dict(time=dict(prep=15, cook=30),
 mise=['Rinse the bangus and pat dry. Rub it with half the salt and leave it for 10 minutes while you prepare the rest.', 'Cut the eggplant. Seed and slice the ampalaya.', 'Crush the peppercorns lightly with the bottom of a cup.'],
 steps=[
  S('Start with the vinegar, not the fish', 'Spread the ginger, garlic and onion in the pan. Pour in the vinegar and water, and add the peppercorns and the rest of the salt. Boil uncovered for 4 minutes. Do not stir.', 'The sharp smell softens, and you can smell the ginger.', 'The vinegar mellows and draws out the ginger before the fish goes in, so the fish does not overcook while you wait.'),
  S('Give the eggplant a head start', 'Add the eggplant, cover and simmer for 4 minutes.', 'The eggplant starts to darken and soften.', 'Eggplant is a sponge. It fills with the seasoned vinegar first.'),
  S('Poach the bangus gently', 'Lay the fish on top, skin side down, with the ampalaya and the whole chili around it. Spoon some liquid over the fish. Cover and simmer on low for 8 to 10 minutes, and spoon again halfway.', 'The flesh is opaque, flakes, and reads 63 °C.', 'Spooning seasons the top of the fish without turning it and breaking it.', 'Set the ampalaya to one side so its bitterness stays in its own corner.'),
  S('Reduce the sauce', 'Lift the fish and vegetables onto a plate. Boil the sauce uncovered for 3 to 4 minutes.', 'About half the liquid is left, and it looks slightly glossy.', 'A thin sauce tastes only sour. Boiled down, the ginger, garlic and bangus come forward.'),
  S('Round it off with oil', 'Turn off the heat. Stir in the oil, return the fish and vegetables, spoon the sauce over and rest for 5 minutes.', 'Tiny beads of oil shine on the sauce.', 'A little oil softens the sourness and carries the ginger aroma.'),
  -2, -1],
 chef_note='Cook the vinegar first, the fish last, then let it rest. Paksiw tastes even better the next day.')

R['pancit-bihon-manok'] = dict(time=dict(prep=30, cook=20),
 mise=['Bring the 2 cups of water to a bare simmer with a few slices of the onion. Poach the chicken for 12 minutes, until it reads 74 °C. Shred it and strain the water. Keep all the water.',
       'Toss the shredded chicken with 1 teaspoon of the soy sauce and half the pepper.',
       'Soak the bihon in tap water for 10 minutes until pliable; drain.', 'Cut all the vegetables into thin strips so they cook as fast as the noodles. Pat them dry.'],
 steps=[
  S('Turn the garlic golden', 'Warm the oil in the wok over medium-low heat. Stir the minced garlic for 1 to 2 minutes, then add the rest of the onion for 3 minutes.', 'Garlic light gold; onion soft and sweet-smelling.', 'Garlic started in warm oil, not hot oil, flavors all of the oil before it browns.'),
  S('Stir-fry the vegetables fast', 'Raise the heat to medium-high. Add the carrot and Baguio beans for 2 minutes, then the cabbage for 1 minute. Lift everything out.', 'Bright color, still crisp.', 'Vegetables that leave the wok early stay sweet and crunchy. Left in, they steam the noodles.'),
  S('Sizzle the soy sauce', 'Add the chicken and toss for 1 minute. Pour the remaining 2 teaspoons of soy sauce down the hot side of the wok.', 'It bubbles at once and smells toasted.', 'Soy sauce that touches hot metal tastes deeper, so you need less of it.', None, 'This tablespoon is all the soy sauce for four plates. Serve calamansi instead of more soy.'),
  S('Let the noodles drink the broth', 'Pour in the poaching water and scrape the wok. When it boils, add the drained bihon and the rest of the pepper. Lift and toss with tongs for 3 to 4 minutes.', 'No liquid left in the bottom; noodles soft but separate.', 'The bihon has no taste of its own. It takes on whatever it soaks up, so give it broth, not plain water.', 'Toss, do not stir. Lifting the noodles keeps them from turning to paste.'),
  S('Bring it together', 'Return the vegetables and toss for 1 minute. Turn off the heat, cover and rest for 2 minutes.', 'Vegetables spread evenly, noodles glossy.', 'The short rest evens out the seasoning from top to bottom.'),
  -2, -1],
 chef_note='Broth in the noodles, soy sauce on hot metal, calamansi at the end. That is how one tablespoon seasons four plates.')

R['tortang-talong'] = dict(time=dict(prep=20, cook=30),
 mise=['Prick each eggplant a few times with a fork.', 'Chop the onion very fine and mince the garlic.', 'Beat the eggs with the pepper and half the salt. Beat the extra whites for dialysis plates in a second bowl.'],
 steps=[
  S('Steam the eggplant', 'Steam the whole eggplants, covered, for 10 to 12 minutes. Rest them in a covered bowl for 5 minutes, then peel and keep the stem on.', 'Collapses when pressed; the skin slips off.', 'The rest loosens the skin and finishes the center, so there is no raw, spongy bite.'),
  S('Cook the onion and garlic first', 'Warm 1 teaspoon of the oil over medium-low heat. Cook the onion for 4 minutes and the garlic for 1 minute. Cool, then stir into the eggs.', 'Soft and light gold.', 'Raw onion in a torta stays sharp. Cooked first, it turns sweet and seasons every bite.'),
  S('Dry and toast the eggplant', 'Fan each eggplant flat with a fork and pat it dry. Sprinkle with the rest of the salt. Lay it in the lightly oiled pan over medium heat for 2 minutes a side.', 'Light gold ridges, and no water left in the pan.', 'Steam gives silkiness; the pan gives the toasty taste that a flame usually gives. Drying it keeps the egg from turning watery.', None, 'This pinch of salt is for all four plates.'),
  S('Dip and coat', 'Lay each eggplant in the egg and press gently so the egg fills the ridges. For dialysis plates, stir the extra beaten whites into the bowl first.', 'Egg clings to both sides.'),
  S('Cook the omelet', 'Heat about 1 teaspoon of the oil for each torta over medium heat. Slide one in, spoon more egg over the top, and leave it for 3 minutes. Turn and cook 2 to 3 minutes more.', 'Golden, lacy edges; egg fully set in the middle.', 'Leaving it alone builds a golden crust. Egg moved too soon stays pale and bland.'),
  -2, -1],
 chef_note='Silky inside, golden outside. Dry the eggplant before it meets the egg.',
 why=['Egg whites add protein with very little phosphorus: 15 mg per 100 g, against 198 mg in whole egg (USDA).', 'Toasting the eggplant and cooking the onion first build the flavor, so a pinch of salt is enough. Skip the ketchup or use 1 teaspoon.', 'A tomato salad on the side instead of ketchup or bagoong.'],
 flavor=dict(name='Tomato-onion-calamansi salsa', layers=['Eggplant steamed silky, then toasted in the pan.', 'Sweet cooked onion and garlic in the egg.', 'A bright salsa replaces ketchup.']))

R['filipino-chicken-curry-light'] = dict(time=dict(prep=25, cook=40),
 mise=['Cut everything into even bite-size chunks.', 'Pat the chicken dry. Toss it with half the patis and ½ teaspoon of the curry powder and leave it in the refrigerator for 15 minutes.'],
 steps=[
  S('Turn the chicken golden', 'Heat half the oil over medium heat. Cook the chicken for 2 minutes a side, then lift it out. It finishes in the sauce.', 'Light gold outside, still raw inside.', 'The spices toast onto the chicken. Taking it out early keeps breast meat juicy.', None, 'The teaspoon of patis is all the salt in the pot.'),
  S('Sweeten the onion', 'Add the rest of the oil. Cook the onion for 5 minutes, scraping up the golden bits. Add the garlic and ginger for 1 minute.', 'Soft, golden and sweet-smelling.', 'Slow onion is the body of the curry. Rushed, the sauce tastes thin.'),
  S('Wake up the spices', 'Lower the heat. Stir in the rest of the curry powder and the turmeric for 30 seconds. Add 2 tablespoons of the coconut milk and stir for 1 minute.', 'A thick, fragrant paste, with orange oil at the edges.', 'The flavor in curry powder dissolves in fat, not in water. This is the step that makes it taste like curry.', 'If it smells sharp or looks dark, add a spoon of water at once.'),
  S('Simmer the vegetables', 'Pour in the water and scrape the pot. Add the sayote and carrot and simmer, partly covered, for 12 to 15 minutes.', 'A fork goes in with a little resistance. The sauce is reduced by about a third.', 'The vegetables cook in seasoned liquid, so they taste of curry all the way through.'),
  S('Finish gently', 'Add the chicken with its juices, the bell pepper and the rest of the coconut milk and patis. Simmer on low for 6 to 8 minutes. Rest for 5 minutes.', 'Chicken reads 74 °C. The sauce is smooth, not split.', 'Coconut milk added late stays sweet and creamy. Hard boiling splits it.'),
  S('Plate by kidney need', 'Each plate gets 1 cup rice and a ladle of vegetables. Pre-dialysis plates 25 g chicken; dialysis plates 65 g, 2 egg whites and less sauce.', None, None, None, 'On dialysis, take the vegetables and chicken with a slotted spoon and only 4 tablespoons of sauce.')],
 chef_note='Toast the curry powder in oil and a little coconut milk before any water goes in.',
 flavor=dict(name='Pinoy yellow curry', layers=['Curry powder toasted in oil and coconut milk.', 'Onion cooked until golden, then ginger and garlic.', 'The rest of the coconut milk at the end.']))

R['baked-lapu-lapu-calamansi'] = dict(time=dict(prep=20, cook=25),
 mise=['Heat the oven to 200 °C.', 'Pat the fillets very dry and let them stand for 10 minutes while you make the glaze.', 'Grate a little calamansi peel before you squeeze. Keep the juice in two halves.'],
 steps=[
  S('Cook the garlic in the butter', 'Melt the butter over low heat. Stir the garlic for 3 to 4 minutes.', 'Pale gold garlic; the butter foams and smells nutty.', 'Raw garlic tastes sharp and burns in the oven. Cooked slowly first, it turns sweet.'),
  S('Make the glaze', 'Add the sugar, soy sauce and half the calamansi juice. Bubble for 1 to 2 minutes.', 'Syrupy, and it coats the back of a spoon.', 'A thick glaze stays on top of the fish. A thin one runs off and steams it.', None, 'The two teaspoons of soy sauce are all the salt here.'),
  S('Glaze and bake', 'Lay the fillets in the dish with space between them. Spoon over two-thirds of the glaze. Bake for 8 minutes.', 'Edges turning opaque.'),
  S('Glaze again', 'Spoon over the rest of the glaze and the juices in the dish. Bake 4 to 6 minutes more.', 'Shiny and lightly golden; flakes easily and reads 63 °C.', 'Two thin coats give a deeper, stickier top than one thick coat.'),
  S('Steam the cabbage', 'While the fish bakes, steam the cabbage wedges for 4 minutes and drain them well. Turn the cut sides in the juices left in the baking dish.', 'Tender, with some bite.', 'The dish juices season the cabbage, so it needs no salt.'),
  S('Finish fresh', 'Rest the fish for 2 minutes. Squeeze over the rest of the calamansi and scatter the peel, green onion and chili.', None, 'Heat dulls calamansi. The half you saved makes the plate taste bright.'),
  S('Plate by kidney need', 'Each plate gets 1 cup rice and cabbage. Pre-dialysis plates 30 g fish; dialysis plates 75 g and 2 egg whites.', None, None, None, 'Lapu-lapu is a little higher in potassium than tilapia, so the pre-dialysis piece is small.')],
 chef_note='Pull it the moment it flakes. Lapu-lapu dries out fast, and it keeps cooking as it rests.',
 flavor=dict(name='Garlic-calamansi', layers=['Garlic softened in butter.', 'Glaze brushed on in two coats.', 'Fresh calamansi juice and peel at the end.']))

R['shrimp-provencale'] = dict(time=dict(prep=20, cook=25),
 mise=['Rinse the shrimp, pat them very dry and keep them cold.', 'Slice the garlic evenly so it all colors at the same time. Keep the parsley stems apart from the leaves and chop both.'],
 steps=[
  S('Toast the crumbs', 'Warm 1 tablespoon of the oil over medium-low heat. Stir the bread crumbs for 2 to 3 minutes with a pinch of the dried herbs. Set aside.', 'Golden and sandy.', 'Toasted crumbs give the crunch and nutty taste that butter usually gives.'),
  S('Boil the beans', 'Boil the beans in plenty of water for 5 minutes. Drain and pat dry.', 'Bright green, with some bite.', None, None, 'Boiling in plenty of water and draining takes out some of the potassium.'),
  S('Turn the shrimp pink', 'Warm 1 tablespoon of the oil over medium heat. Lay the shrimp in one layer for 1 minute a side. Lift them out while the center is still gray.', 'Pink outside, not cooked through.', 'Dry shrimp in one layer turn golden and sweet, and leave their flavor in the pan.'),
  S('Soften the garlic', 'Add the rest of the oil on medium-low. Cook the onion and bell pepper for 5 minutes, scraping the pan. Add the garlic, parsley stems and the rest of the herbs for 2 minutes.', 'Pale garlic, sweet smell.', 'Dried herbs wake up in warm oil. Sprinkled on at the end, they taste dusty.'),
  S('Cook the tomato down', 'Add the vinegar and let it bubble away for 30 seconds. Add the tomato and pepper and cook for 6 to 8 minutes, pressing.', 'Thick and jammy, with oil at the edges.', 'The vinegar does the work of white wine. Reducing the tomato concentrates its natural savoriness, so no salt is added.'),
  S('Finish the shrimp', 'Return the shrimp and their juices for 1 to 2 minutes. Off the heat, stir in the lemon and parsley leaves. Scatter the crumbs on top at the last moment.', 'Opaque all the way through and curled into a loose C.', 'Lemon and raw parsley off the heat stay sharp and green against the sweet sauce.', 'A loose C is cooked. A tight O is overcooked.'),
  -1],
 chef_note='Shrimp out early, sauce cooked down, shrimp back in at the end.')

R['garlic-green-beans-tofu'] = dict(time=dict(prep=25, cook=25),
 mise=['Press the tofu under a plate for 15 minutes, cut it into cubes and pat dry.', 'Chop the garlic by hand to one even size.', 'Mix the soy sauce, sugar and half the pepper in a cup. Keep the vinegar apart.'],
 steps=[
  S('Boil the beans', 'Boil the beans in plenty of water for 4 minutes. Drain and pat them very dry.', 'Bright green, with some bite.', None, 'Dry beans take on color. Wet beans spit and steam.', 'Boiling and draining takes out some of the potassium.'),
  S('Turn the tofu golden', 'Toss the tofu with the cornstarch and the rest of the pepper. Cook it in half the oil over medium heat for 8 to 10 minutes. Wait until each side lets go before you turn it. Lift out.', 'Golden and crisp on most sides.', 'The thin coat turns crisp, then holds the sauce. Bare tofu lets it slide off.'),
  S('Soften the garlic slowly', 'Lower the heat. Cook the garlic, chili and half the green onion in the rest of the oil for 4 to 5 minutes, stirring. Lift out half of the garlic.', 'Soft and pale gold, not brown.', 'Slow garlic turns sweet and perfumes the oil. Fast garlic turns bitter.'),
  S('Color the beans', 'Raise the heat to medium-high. Add the beans, spread them out and leave them for 1 minute. Toss and repeat once.', 'A few light golden spots, slightly wrinkled skins.', 'A dry, hot minute makes the beans sweeter and nuttier.'),
  S('Glaze and toss', 'Pour the soy mix down the side of the pan. Add the tofu and toss for 1 minute.', 'Glossy, with no liquid in the pan.', 'Soy sauce that sizzles on hot metal tastes deeper. The sugar helps it cling.'),
  S('Finish', 'Turn off the heat. Stir in the vinegar, the saved garlic and the rest of the green onion.', 'The garlic clings to the beans.', 'Vinegar added off the heat stays bright and stands in for more salt.'),
  -1],
 chef_note='Low heat for the garlic, higher heat for the beans. Never cook both at the same heat.',
 flavor=dict(name='Soft golden garlic', layers=['A lot of garlic, cooked slowly, half saved for the end.', 'White pepper and a drop of vinegar.', 'Tofu crisped in a thin cornstarch coat.']))

def apply(slugs=None):
    for slug, x in R.items():
        if slugs and slug not in slugs: continue
        p = os.path.join(OUT, slug + '.json'); r = json.load(open(p))
        if r.get('steps_v'): continue
        old = r['steps']; r['steps'] = [old[s] if isinstance(s, int) else s for s in x['steps']]
        for k, v in x.items():
            if k != 'steps': r[k] = v
        r['steps_v'] = 1
        json.dump(r, open(p, 'w'), ensure_ascii=False, indent=1); print(slug, len(old), '->', len(r['steps']))
if __name__ == '__main__': apply(sys.argv[1:])
