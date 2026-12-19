"""Signature finishes: flavor layers + a counted finishing component for every Kidney Kitchen recipe (William: elevate flavor, creativity, novelty)."""
import json, glob, os, sys
sys.path.insert(0,'/home/user/kkgen')
from common import I, OUT
def X(food,g,h,label,buy,price=None,section='Pantry'): return I(food,g,h,label,buy,price,section)
GAR=lambda g=6,h='2 cloves',l='garlic, thinly sliced, for the finish': X('garlic',g,h,l,'Garlic','garlic_imported','Gulay')
GIN=lambda g=10,h='½ thumb',l='ginger, cut into fine threads, for the finish': X('ginger',g,h,l,'Ginger','ginger','Gulay')
GO=lambda g=10,h='2 stalks',l='green onion, finely sliced, for the finish': X('green_onion',g,h,l,'Green onion',None,'Gulay')
CAL=lambda g=10,h='2 pieces',l='calamansi, for the finish': X('calamansi',g,h,l,'Calamansi','calamansi','Prutas')
LEM=lambda g=10,h='zest of ½ lemon + a squeeze',l='lemon zest and juice, for the finish': X('lemon',g,h,l,'Lemon',None,'Prutas')
HRB=lambda g=8,h='a small handful',l='fresh herbs, for the finish': X('herbs_fresh',g,h,l,'Fresh herbs',None,'Gulay')
CHI=lambda g=3,h='1 small chili',l='chili, minced, for the finish': X('chili',g,h,l,'Chili',None,'Gulay')
OIL=lambda g=6.8,h='½ tbsp',l='oil, for the finish': X('oil',g,h,l,'Cooking oil','palm_oil_per_L')
COCO=lambda g=12,h='2 tbsp',l='grated coconut, toasted, for the finish': X('coconut_meat',g,h,l,'Grated coconut',None,'Gulay')
SUG=lambda g=2,h='½ tsp',l='sugar, for the finish': X('sugar',g,h,l,'Sugar','sugar_refined')
VIN=lambda g=15,h='1 tbsp',l='vinegar, for the finish': X('vinegar',g,h,l,'Vinegar')
PEP=lambda g=0.5,h='a few turns',l='black pepper, freshly cracked, for the finish': X('black_pepper',g,h,l,'Black pepper')
PAP=lambda g=1,h='¼ tsp',l='smoked paprika, for the finish': X('paprika',g,h,l,'Paprika')
TOM=lambda g=60,h='½ large',l='tomato, for the finish': X('tomato',g,h,l,'Tomato','tomato','Gulay')
ONI=lambda g=30,h='¼ medium',l='red onion, for the finish': X('onion',g,h,l,'Red onion','onion_red_local','Gulay')
CUC=lambda g=60,h='½ small',l='cucumber, for the finish': X('cucumber',g,h,l,'Cucumber',None,'Gulay')
APP=lambda g=60,h='½ apple',l='green apple, matchsticks, for the finish': X('apple',g,h,l,'Apple',None,'Prutas')
LMG=lambda g=5,h='½ stalk',l='tanglad, very finely minced, for the finish': X('lemongrass',g,h,l,'Tanglad (lemongrass)',None,'Gulay')

F = {
'tinolang-manok-sayote':('Charred-ginger broth with malunggay-calamansi oil',['Ginger and garlic are sautéed until fragrant before the chicken goes in.','A spoon of bright green malunggay-garlic oil goes on at the table.','Calamansi lifts the broth instead of extra patis.'],[GAR(),OIL(),CAL()],'Warm the oil with the sliced garlic until pale gold, pour over a few chopped malunggay leaves and add a squeeze of calamansi. Drizzle ½ teaspoon over each bowl.'),
'thai-basil-chicken-green-beans':('Crispy garlic and lime finish',['Garlic and chili are fried until fragrant before anything else.','Basil goes in off the heat so it stays sweet.','Crispy garlic and lime on top give crunch and lift.'],[GAR(),CAL()],'Fry the sliced garlic in the leftover pan oil until golden and crisp; scatter over each plate with a squeeze of lime or calamansi.'),
'misua-patola-manok':('Toasted-garlic and ginger-thread finish',['Garlic is cooked pale gold, not brown, for a sweet base.','Fine ginger threads and toasted garlic go on top.','A few drops of calamansi brighten the soup.'],[GAR(),GIN(),CAL(5,'1 piece')],'Toast the sliced garlic in a dry pan until golden. Top each bowl with toasted garlic, raw ginger threads and a few drops of calamansi.'),
'sinigang-na-isda-sampalok':('Charred tomato and onion',['Extra tomato and onion are charred and added for a sweeter, smoky sourness.','Long green chili is added whole for aroma, not heat.','Fresh sampalok gives a rounder sourness than a packet.'],[TOM(),ONI()],'Char the extra tomato and onion in a dry pan until blackened in spots, then add them to the broth with the first tomatoes.'),
'arroz-caldo-manok':('Ginger-scallion oil and toasted garlic',['Rice is toasted in the garlic-ginger oil before the water goes in.','Crisp garlic on top adds crunch.','A spoon of ginger-scallion oil finishes each bowl.'],[GIN(),GO(),OIL()],'Mix the ginger threads and green onion in a cup, pour the hot oil over (it will sizzle), and spoon a little on each bowl.'),
'adobong-manok-sa-dilaw':('Toasted coconut and crisp garlic',['Chicken is browned hard before the vinegar for a deep base.','Turmeric is bloomed in oil for a rounder color and taste.','Toasted coconut and crisp garlic go on top for a Batangas-meets-Mindanao finish.'],[COCO(),GAR()],'Toast the coconut in a dry pan until golden; fry the sliced garlic until crisp. Scatter both over the adobo just before serving.'),
'chicken-giniling-sayote':('Calamansi and charred-scallion finish',['Tomato is cooked down until jammy before the meat goes in.','Charred green onion adds a grilled note.','Calamansi at the end cuts the richness.'],[GO(15,'3 stalks','green onion, charred in a dry pan, for the finish'),CAL()],'Char the green onion whole in a dry pan, chop it and fold through the giniling with a squeeze of calamansi.'),
'pancit-bihon-manok':('Crisp garlic and calamansi-chili oil',['Vegetables are cut thin so they stay crisp.','Noodles soak up a garlicky chicken broth, not soy alone.','A calamansi-chili oil goes on at the table.'],[GAR(),CHI(),OIL()],'Fry the garlic in the oil until golden, add the chili off the heat. Drizzle a little over each plate with calamansi.'),
'paksiw-na-bangus':('Ginger-flower finish',['Vinegar boils before stirring for a rounder sourness.','Lots of ginger perfumes the fish.','Raw ginger threads and green onion go on at the end for freshness.'],[GIN(),GO()],'Scatter fresh ginger threads and green onion over the fish just before serving.'),
'ginisang-pechay-tofu':('Crispy garlic and chili crunch',['Tofu is browned until crusted on three sides.','Pechay stems cook before the leaves.','A crispy garlic-chili crunch tops the dish.'],[GAR(),CHI(),OIL()],'Fry garlic and chili in the oil until crisp; spoon over the pechay and tofu.'),
'tortang-talong':('Tomato-onion-calamansi salsa',['Eggplant is charred on an open flame for smokiness.','Garlic and onion go into the egg.','A bright salsa replaces ketchup.'],[ONI(20,'2 tbsp chopped'),CAL(),HRB(5,'a few sprigs','cilantro, for the finish')],'Mix the chopped onion, calamansi and cilantro with the side tomatoes into a quick salsa; spoon over the torta.'),
'steamed-fish-ginger-scallion':('Sizzling ginger-scallion oil',['Fish is steamed just to the flake.','Ginger and scallion are sizzled with very hot oil.','Cilantro adds a fresh top note.'],[GIN(5,'¼ thumb')],'Add the extra ginger threads to the topping before the hot oil goes on.'),
'egg-fried-rice-cabbage':('Charred cabbage and garlic oil',['Cabbage is left in the hot wok until it chars at the edges.','Rice is pressed against the wok so it toasts.','Garlic-scallion oil finishes it.'],[GAR(),GO()],'Fry the sliced garlic until golden at the start, then add the green onion at the very end so it stays bright.'),
'chicken-pastil':('Toasted-chili flakes',['Chicken flakes are dry-toasted slowly until golden.','Onion and garlic are cooked until sweet.','A pinch of toasted chili and calamansi on the rice.'],[CHI(2,'½ dried chili','dried chili, toasted and crushed, for the finish'),CAL(5,'1 piece')],'Toast the chili in a dry pan, crush it over the flakes, and squeeze calamansi on the rice.'),
'chicken-piaparan':('Palapa-style relish',['Coconut is toasted for nuttiness.','Turmeric, ginger and green onion are pounded into a paste.','A fresh palapa-style relish of green onion, ginger and chili goes on top.'],[GO(),GIN(),CHI()],'Pound or chop the green onion, ginger and chili with a pinch of the toasted coconut; spoon over each plate.'),
'chicken-tiyula-itum':('Charred lemongrass and fresh chili',['Coconut is burnt evenly to black for a smoky depth.','Spices are pounded with the coconut into a paste.','Fresh chili and lemongrass go in at the end.'],[LMG(),CHI()],'Add the minced lemongrass and chili to each bowl just before serving.'),
'crispy-tilapia-sawsawan':('Garlic-chili vinegar with green apple',['Fish is pan-fried until a crust forms.','The sawsawan sits to let the garlic infuse.','Green apple matchsticks add crunch and tartness to the salad.'],[APP()],'Toss the apple matchsticks with the cucumber-tomato salad just before serving.'),
'pinakbet-lower-potassium':('Toasted garlic and charred tomato',['Vegetables steam in layers, not stirred.','Ginger and tomato build the base instead of bagoong.','Charred tomato adds a smoky depth.'],[TOM(40,'⅓ tomato'),GAR()],'Char the extra tomato in a dry pan, add it with the base, and top the dish with toasted garlic.'),
'chicken-sisig-calamansi':('Raw red onion, chili and calamansi',['Chicken skin is charred for crunch.','Half the onion is cooked, half added raw.','Calamansi and chili at the end.'],[ONI(),CHI(),CAL()],'Finish each plate with raw red onion, chili and calamansi.'),
'chicken-inasal':('Atsuete glaze with lemongrass',['Marinade with vinegar, calamansi, lemongrass and ginger.','Atsuete oil basted while grilling.','A spiced vinegar dip on the side.'],[LMG(),VIN(),CHI()],'Mix the vinegar, minced lemongrass and chili into a dip for each plate.'),
'tokwa-bicol-express':('Toasted coconut and charred chili',['Tofu is browned before it meets the gata.','Chilies are charred in the pan first.','Toasted coconut on top adds crunch.'],[COCO()],'Toast the coconut in a dry pan until golden and scatter over each plate.'),
'lumpiang-sariwa':('Garlic-calamansi sauce',['Filling vegetables are cut thin and cooked crisp-tender.','The sauce is glossy with garlic.','Calamansi lifts the sauce.'],[CAL()],'Squeeze calamansi into the warm sauce just before serving.'),
'chicken-kare-kare':('Toasted-rice and chili finish',['Rice is toasted and ground to thicken the sauce.','Garlic and atsuete oil give color and depth.','A pinch of toasted chili flakes on top.'],[CHI(2,'½ dried chili','dried chili, toasted and crushed, for the finish'),GO()],'Top each plate with the toasted chili flakes and green onion.'),
'seared-tuna-kinilaw':('Toasted coconut and green apple',['Tuna is seared hard on the outside.','Vinegar, calamansi and ginger are mixed fresh.','Toasted coconut and green apple add crunch.'],[COCO(8,'1 tbsp'),APP(40,'⅓ apple')],'Fold the apple matchsticks into the kinilaw and scatter toasted coconut on top.'),
'chicken-batchoy-style':('Toasted garlic and charred scallion',['Broth simmers with ginger and onion from scratch.','Toasted garlic goes on top.','Charred green onion adds a smoky note.'],[GO(15,'3 stalks','green onion, charred, for the finish')],'Char the green onion in a dry pan, chop it and scatter over each bowl.'),
'chicken-tocino-homemade':('Spiced vinegar dip',['Chicken is simmered, then glazed.','Calamansi and garlic flavor the marinade.','A spiced vinegar dip cuts the sweetness.'],[VIN(),GAR(3,'1 clove','garlic, minced, for the finish'),CHI(2,'½ chili')],'Mix the vinegar, garlic and chili into a dip for each plate.'),
'fish-escabeche':('Fresh ginger and cilantro',['Fish is fried crisp.','Vinegar boils before stirring for a rounder taste.','Fresh ginger and cilantro go on top.'],[GIN(5,'¼ thumb'),HRB(5,'a few sprigs','cilantro, for the finish')],'Scatter the fresh ginger threads and cilantro over the fish.'),
'chicken-sopas':('Toasted garlic and black pepper',['Aromatics are sautéed before the broth.','Milk is added off the boil.','Toasted garlic and cracked pepper finish each bowl.'],[GAR(),PEP()],'Toast the sliced garlic until golden and top each bowl with it and cracked pepper.'),
'egg-white-scramble-sayote':('Scallion and chili crunch',['Sayote is cooked until tender.','Eggs are folded gently.','A scallion-chili crunch tops it.'],[GO(),CHI()],'Scatter green onion and chili on top.'),
'apple-cinnamon-turon':('Calamansi-sugar glaze',['Apple is tossed with cinnamon and brown sugar.','Turon is caramelized in the pan.','A bright calamansi-sugar glaze finishes it.'],[CAL(10,'2 pieces','calamansi juice, for the glaze'),SUG(4,'1 tsp')],'Stir the calamansi juice and sugar together and brush over the hot turon.'),
'maja-blanca-light':('Calamansi zest and toasted coconut',['Coconut is toasted for the topping.','Corn is measured.','Calamansi zest lifts the sweetness.'],[CAL(5,'1 piece','calamansi zest, for the finish')],'Grate a little calamansi zest over each square just before serving.'),
'chicken-humba':('Pickled cucumber side',['Chicken is browned before braising.','Vinegar boils before stirring.','A quick pickled cucumber balances the sweetness.'],[CUC(),VIN(),SUG()],'Slice the cucumber thin and toss with the vinegar and sugar 10 minutes before serving.'),
'ginisang-upo-manok':('Crispy garlic and cracked pepper',['Garlic, onion and tomato build the base.','Upo cooks just until translucent.','Crispy garlic and black pepper top it.'],[GAR(),PEP()],'Fry the sliced garlic until crisp and scatter over with cracked pepper.'),
'chicken-teriyaki':('Ginger-scallion topping',['Chicken skin is crisped before glazing.','Glaze is reduced until sticky.','Fresh ginger and scallion go on top.'],[GIN(5,'¼ thumb'),GO()],'Top the sliced chicken with fresh ginger threads and green onion.'),
'oyakodon':('Scallion and togarashi-style chili',['Onion is simmered until sweet.','Egg is set soft.','Green onion and chili flakes finish the bowl.'],[GO(),CHI(1,'a pinch','dried chili flakes, for the finish')],'Top each bowl with green onion and a pinch of chili flakes.'),
'white-cut-chicken-ginger':('Ginger-scallion oil with calamansi',['Chicken is poached gently.','Skin is chilled for a glossy finish.','Ginger-scallion oil with a squeeze of calamansi.'],[CAL()],'Squeeze calamansi into the ginger-scallion oil just before serving.'),
'bibimbap-chicken':('Toasted garlic chili sauce',['Each vegetable is blanched separately.','Chicken is cooked with garlic.','A toasted garlic chili sauce finishes the bowl.'],[GAR(),OIL(3.4,'¾ tsp')],'Fry the garlic in oil until golden and stir into the chili sauce.'),
'gyeran-mari':('Scallion-chili oil',['Eggs are layered on low heat.','Carrot and green onion are folded in.','A drizzle of scallion-chili oil.'],[GO(),CHI(1,'a pinch'),OIL(3.4,'¾ tsp')],'Warm the oil with chili and green onion and drizzle over the slices.'),
'thai-green-curry-light':('Lime and herb finish',['Paste is fried until fragrant.','Coconut milk is simmered gently.','Fresh lime and herbs finish the bowl.'],[CAL(),HRB()],'Finish each bowl with lime juice and torn basil and cilantro.'),
'pho-style-chicken-soup':('Charred onion and fresh herbs',['Onion and ginger are charred for the broth.','Whole spices are toasted.','Fresh herbs and lime go in at the table.'],[HRB(),CAL()],'Add the herbs and lime at the table.'),
'lemon-rice-with-egg':('Curry-leaf and lemon finish',['Spices are tempered in hot oil.','Lemon juice and zest are added off the heat.','Extra lemon zest on top.'],[LEM()],'Grate lemon zest over each plate.'),
'chicken-tikka-raita':('Charred onion and lemon',['Chicken is marinated in spiced yogurt.','Grilled hot for char.','Charred onion and lemon on the side.'],[ONI(),LEM()],'Char the onion rings briefly and serve with lemon wedges.'),
'herb-lemon-chicken-couscous':('Herb-lemon gremolata',['Chicken is marinated with lemon and garlic.','Zucchini is charred.','A gremolata of herbs, garlic and lemon zest goes on top.'],[HRB(),LEM(),GAR(3,'1 clove','garlic, grated, for the gremolata')],'Chop herbs, garlic and lemon zest together and scatter over each plate.'),
'shakshuka-lighter':('Herb and smoked-paprika oil',['Peppers are cooked long for sweetness.','Spices are bloomed in oil.','A smoked-paprika oil drizzle and herbs finish it.'],[PAP(),OIL(3.4,'¾ tsp'),HRB()],'Warm the oil with the paprika for 10 seconds and drizzle over; scatter herbs.'),
'chicken-shawarma-bowl':('Pickled onion and herb finish',['Spices are rubbed into the chicken.','Edges are crisped in a hot pan.','Pickled onion and herbs finish each bowl.'],[HRB()],'Scatter fresh herbs over each bowl.'),
'herb-roast-chicken':('Roasted lemon and herb finish',['Herbs and garlic go under the skin.','Vegetables roast in the chicken juices.','Roasted lemon is squeezed over at the end.'],[HRB()],'Scatter fresh herbs over the platter.'),
'chicken-burger-homemade':('Charred onion relish',['Grated onion keeps the patties juicy.','Slaw is dressed with vinegar.','A charred onion relish replaces ketchup.'],[ONI(60,'¾ medium','onion, sliced and charred, for the relish'),VIN(10,'2 tsp'),SUG(2,'½ tsp')],'Char the onion slices in a dry pan, chop and mix with vinegar and sugar. Spoon onto each burger.'),
'aglio-olio-shrimp':('Lemon zest and parsley',['Garlic starts in cold oil.','Pasta water makes the sauce glossy.','Lemon zest and parsley finish it.'],[LEM()],'Grate lemon zest over each plate.'),
'chicken-fajitas':('Charred lime and cilantro',['Spices are rubbed into the chicken.','Peppers are charred in a very hot pan.','Charred lime and cilantro finish.'],[CAL(),HRB()],'Char the lime halves in the pan and squeeze over; add cilantro.'),
'arroz-con-pollo':('Herb and lime finish',['Sofrito is cooked until jammy.','Rice is toasted in the pan.','Fresh herbs and lime finish the pot.'],[HRB(),CAL()],'Scatter herbs and squeeze lime over the pot before serving.'),
}

def main():
    files=sorted(glob.glob(OUT+'*.json'))
    missing=[os.path.basename(f)[:-5] for f in files if os.path.basename(f)[:-5] not in F]
    assert not missing, missing
    for f in files:
        r=json.load(open(f)); slug=r['slug']
        if r.get('flavor'): continue
        name,layers,add,step=F[slug]
        r['flavor']=dict(name=name,layers=layers)
        r['ingredients'].extend(add)
        idx=len(r['steps'])-1 if r['steps'] and r['steps'][-1]['t'].lower().startswith(('plate','serve')) else len(r['steps'])
        r['steps'].insert(idx, dict(t='Signature finish: '+name, d=step))
        json.dump(r,open(f,'w'),ensure_ascii=False,indent=1)
    print('applied',len(files))
main()
