# Normal Kidney Physiology course — image plan (single source for page captions AND the Codex prompt pack).
#
# Pages show a picture only once its file exists in images/, so nothing breaks before Codex delivers.
#   heroes : images/<page>-vignette-hero.{png,webp}   2048 x 2048, wordless circular vignette (Modules 1-12)
#   figures: images/<page>-<key>.{png,webp}          1792 x 1024 teaching figures, placed at the end of a section
#   og art : og-art/<page>-og-art.png (Downloads)    1200 x 630 wordless art; build_images.py adds the title -> images/og/<page>-og.jpg
#   tiles  : cut from each hero by build_images.py   -> images/<page>-tile.webp (640 x 360)
#
# Clinical rule for every figure: draw only what the module text states; no doses, no targets, no invented numbers.

COURSE = 'normal-kidney-physiology'

def page(n, slug):
    return f'{COURSE}-{n:02d}-{slug}' if n else 'kidney-physiology'

# --------------------------------------------------------------------------------------------
# Shared style blocks (prepended to every prompt in the pack)
# --------------------------------------------------------------------------------------------
SERIES = ('Series look for the whole course ("Normal Kidney Physiology"): luminous, museum-quality scientific illustration on a '
          'LIGHT background (white #ffffff to soft porcelain #f6f7fb). Anatomy is rendered as soft-lit translucent glass-like 3D with '
          'fine internal detail; flow (blood, filtrate, ions, signals) is drawn as thin threads of warm gold light (#d9a441). '
          'Accent palette: deep indigo #312e81, periwinkle #6366f1, clinical teal #1a6b72, warm gold #d9a441, soft rose for blood #c2415d. '
          'Calm, precise, quietly astonishing: the feeling of seeing something that has always been inside you. '
          'Never dark or moody backgrounds, never neon, never cartoon, never clip-art.')

HERO_RULES = ('FORMAT: square 2048 x 2048 PNG. A single circular vignette occupies 85-90% of the canvas diameter, fully visible, with a '
              'clean white margin around the whole circle (not full-bleed). Inside the circle keep a 20-25% title-safe zone of quiet '
              'negative space (soft gradient or blurred background) in the UPPER-LEFT of the circle: no faces, anatomy, objects or '
              'light threads there. ONE dominant subject (60-70% of the circle), two to four supporting elements, nothing else. '
              'ABSOLUTELY NO TEXT: no letters, numbers, labels, logos, watermark or signature anywhere in the image. '
              'People, when present, are Filipino, rendered as premium editorial photography (natural skin texture, real fabric, '
              'bright daylight), each one a visibly different individual from every other hero in this series.')

FIG_RULES = ('FORMAT: landscape 1792 x 1024 PNG, white or off-white background (#fafafa), generous margins, nothing touching the edges. '
             'Publication-grade teaching figure: clean flat-vector structure with soft 3D shading on the anatomy, thin gold flow arrows, '
             'restrained palette (indigo #312e81 headings and outlines, teal #1a6b72, gold #d9a441, rose #c2415d for blood, '
             'soft blue #60a5fa for water/filtrate). TYPOGRAPHY: Inter only (no serif, no other font), dark navy #0f1e2e, '
             'large enough to read on a phone. Use EXACTLY the labels listed below, spelled exactly as written (American English), '
             'and no other words. Footer: small semi-transparent "© renalcarematters.com" at the bottom-right corner, 70% opacity. '
             'No title banner, no paragraph text, no invented numbers, no logos.')

OG_RULES = ('FORMAT: 1200 x 630 PNG (exact). Wordless art for a link-preview card: the LEFT 46% of the frame is calm off-white '
            'negative space (#f6f7fb, a faint fine grid is fine) where the title will be typeset later; the subject sits in the '
            'right 54%, cropped generously, readable even as a small thumbnail. ABSOLUTELY NO TEXT, numbers, logos or watermark '
            '(the title and attribution are added afterwards). Light background only.')

# --------------------------------------------------------------------------------------------
# Heroes (Modules 1-12): archetype letter from the hero-vignette skill, rotated so no two neighbors match
# --------------------------------------------------------------------------------------------
HEROES = {
 1: dict(arch='I · Object hero', alt='A glass kidney balanced on a brass scale against a glass of water, a pinch of salt and a saba banana',
   prompt='A tall antique brass apothecary balance stands on a pale linen surface in soft morning window light. On the left pan: '
          'a clear glass of water, a small heap of sea-salt crystals and one ripe saba banana. On the right pan: an anatomically '
          'accurate human kidney sculpted from clear glass, its interior showing a delicate tree of renal arteries and a few nephron '
          'loops traced in thin gold light. The beam is perfectly level: intake and output in balance. Shallow depth of field, '
          'warm-neutral palette with indigo shadows. No people.'),
 2: dict(arch='F · Anatomy', alt='A translucent glomerulus inside its capsule, with blood flowing in and clear filtrate flowing into the tubule',
   prompt='Macro 3D cutaway of a single renal corpuscle floating against porcelain white: a translucent glass-like Bowman capsule '
          'cradles a ball-of-yarn glomerular capillary tuft. Blood enters through a rose-tinted afferent arteriole and leaves through '
          'a narrower efferent arteriole; a clear, faintly blue stream of filtrate gathers in the capsule and flows away into the '
          'beginning of the proximal tubule, lit from within by gold light threads. In the soft background, out of focus, a second '
          'capillary bed wraps the tubule (the second circulation). Elegant, scientifically faithful, museum-specimen calm.'),
 3: dict(arch='B · Journey', alt='One glowing tubule winding across the frame, with light leaving and returning along its length',
   prompt='A single luminous renal tubule winds through the circle like a river seen from above, from a small glowing glomerulus at '
          'lower right to a final clear droplet of urine at lower left. Along its course, fine gold threads arc OUT of the tubule into '
          'a surrounding rose-tinted capillary (reabsorption) and a few teal threads arc INTO it from the capillary (secretion). '
          'Three gentle milestones of light mark the journey. Soft depth of field, light porcelain background, no people.'),
 4: dict(arch='C · Radial', alt='The macula densa at the center of the juxtaglomerular apparatus, sending signals to the arteriole',
   prompt='Close-up 3D rendering of the juxtaglomerular apparatus: a small plaque of tall, closely packed macula densa cells in the '
          'wall of the distal tubule sits at the center, glowing softly like a cluster of neurons, with fine branching processes '
          'reaching toward the neighboring afferent arteriole and its renin-granule cells. Around this center, four quiet supporting '
          'elements: the glomerular tuft, the afferent arteriole with smooth muscle rings, the efferent arteriole, and a faint stream '
          'of tubular fluid. Gold signal threads radiate from the center. Light background, deep indigo and gold accents.'),
 5: dict(arch='A · Editorial portrait', alt='A jeepney driver drinks from his tumbler after a salty lunch, a hint of salt crystals in the light',
   prompt='Editorial photograph: a Filipino jeepney driver, about 58, broad build, short salt-and-pepper hair, clean-shaven, '
          'mustard-yellow work polo, small towel over one shoulder, stands beside his parked jeepney at midday and drinks from a '
          'stainless steel tumbler, eyes half-closed in relief. Three-quarter profile from slightly below, bright natural daylight, '
          'shallow depth of field. In the soft-focus background a roadside carinderia counter with a plate of dried fish. A faint, '
          'tasteful scatter of glowing salt crystals floats in the sunlit air near the tumbler. Warm, dignified, unposed.'),
 6: dict(arch='D · Panorama', alt='A mangrove estuary where river meets sea, with a hairpin loop of light drawn across the channels',
   prompt='Golden-hour aerial panorama of a Philippine mangrove estuary where a fresh river winds into the salty sea through braided '
          'channels; the water shifts from clear blue-green upstream to deeper turquoise toward the sea, suggesting a gradient. '
          'Drawn delicately across the channels in thin gold light is one hairpin loop (a loop of Henle) with a parallel second '
          'hairpin of rose light beside it (the vasa recta). Vast calm sky in the upper left as the title-safe zone. No people.'),
 7: dict(arch='I · Object hero', alt='Saba bananas and leafy vegetables on a woven tray, with fine gold particles drifting into a translucent hand',
   prompt='Overhead still life on a woven bamboo bilao: a hand of ripe saba bananas, a bundle of malunggay, a few slices of camote and '
          'a halved papaya, crisp and real in bright daylight on a pale wood table. From the food, a gentle stream of tiny gold '
          'particles drifts toward the edge of the circle where a softly translucent human hand and forearm reveal muscle fibers '
          'glowing as they take the particles in (potassium moving into cells). Clean, appetizing, scientific.'),
 8: dict(arch='F · Anatomy', alt='Translucent tubule cells turning one amino acid into two streams, one back to the blood and one into the urine',
   prompt='3D cross-section of a few proximal tubule cells rendered in frosted glass, brush border facing a central lumen. Inside one '
          'cell, a small glowing amber molecule-like form splits into two streams of light: a cool blue stream crosses the back of the '
          'cell into a rose-tinted capillary (new bicarbonate returning to the blood) and a warm amber stream crosses the brush border '
          'into the lumen (ammonium leaving in the urine). Calm, precise, quietly astonishing, light background, no people.'),
 9: dict(arch='C · Radial', alt='A glass kidney at the center, linked by threads of light to bone, parathyroid glands, gut and bone marrow',
   prompt='A small clear-glass kidney floats at the center. Around it, evenly spaced, four supporting forms rendered as delicate '
          'translucent specimens: a cross-section of a long bone with trabeculae, the four tiny parathyroid glands on the back of a '
          'faint thyroid, a ribbon of intestinal villi, and a cluster of bone-marrow cells releasing red blood cells. Fine gold threads '
          'connect each form to the kidney in both directions, like a quiet conversation. Porcelain background, indigo shadows.'),
 10: dict(arch='J · Environmental storytelling', alt='Inside a tubule: a forest of microvilli gathering bright glucose crystals back toward the blood',
   prompt='An immersive view from inside the lumen of a proximal tubule, like standing in a sunlit glass forest: the brush border '
          'microvilli rise as slender translucent columns; small bright crystalline glucose forms float in the clear fluid and are '
          'drawn by gentle gold threads down between the microvilli and out through the cells toward a rose-tinted capillary beyond. '
          'A few dark grains (wastes) drift on, untouched, toward the far end of the tunnel. Serene, wondrous, scientifically plausible.'),
 11: dict(arch='H · Clinical', alt='A young nephrologist explains a lab result to an older woman and her grandson in a bright clinic',
   prompt='Editorial photograph in a bright, uncluttered Philippine outpatient clinic: a young male nephrologist, early 30s, slim, '
          'undercut black hair, rimless glasses, white coat over a navy shirt, sits at a small round table and points with a pen to a '
          'printed lab sheet (text not legible). Across from him a slight Filipina woman of about 78, silver hair in a low bun, '
          'pale-green floral blouse, listens with a thoughtful half-smile; her teenage grandson, 16, curly hair, gray hoodie, leans in '
          'beside her. A blood tube and a urine cup sit on a tray at the table edge. Camera at eye level, soft window light.'),
 12: dict(arch='E · Lifestyle', alt='A medical student draws the kidney for her father on a bamboo porch, teaching what she learned',
   prompt='Late-afternoon editorial photograph on the bamboo porch of a rural Filipino house: a young woman medical student, about 23, '
          'long hair in a single braid, maroon scrubs, sketches a simple kidney and nephron on a sheet of paper (drawing visible, no '
          'words) and explains it with her hands; her father, mid-50s, lean farmer with sun-browned arms, buri hat set aside, white '
          'sando, listens closely and points at the sketch with a question. Rice fields glow softly behind them. Warm, proud, real.'),
}

# --------------------------------------------------------------------------------------------
# Teaching figures: (module, key) -> placement, alt, caption, abbreviations, labels, prompt
# skill: mechanism = williamriveromd-biomedical-mechanism-figure; simple = williamriveromd-simple-figure;
#        infographic = williamriveromd-infographic-skill; sigil = organ-crosstalk-sigil-graphic
# --------------------------------------------------------------------------------------------
FIGS = [
 dict(n=1, key='balance-sheet', section='p-balance', skill='simple',
  alt='A balance sheet: intake from food, drink and metabolism on one side, output through urine, stool, sweat and breath on the other, with the kidney adjusting urine',
  desc='Over a day or more, what you take in equals what you lose. The kidneys are the part of output your body can turn up or down, so they keep the balance.',
  abbr={},
  labels=['Intake', 'Food', 'Drink', 'Made by the body', 'Output', 'Urine', 'Stool', 'Sweat', 'Breath', 'The kidneys adjust this one'],
  prompt='A clean two-column balance sheet drawn as two trays on a level beam. Left tray "Intake" with three small icons: a bowl of rice and fish ("Food"), a glass of water ("Drink"), a tiny glowing cell ("Made by the body"). '
         'Right tray "Output" with four icons: a droplet ("Urine"), a soft brown shape ("Stool"), sweat beads on skin ("Sweat"), a breath cloud ("Breath"). The "Urine" icon is larger, highlighted in gold, '
         'with a small dial beside it and the note "The kidneys adjust this one". The beam is exactly level.'),
 dict(n=1, key='sensors', section='md-sensors', skill='infographic',
  alt='Six controlled variables, each with its sensor, its signal and the kidney response',
  desc='Each body variable the kidney defends has its own sensor and signal: concentration through vasopressin, volume through the renin system and natriuretic peptides, potassium through aldosterone, calcium through parathyroid hormone, acidity through the tubule itself, and oxygen through erythropoietin-producing cells.',
  abbr={'ADH': 'Antidiuretic hormone (vasopressin)', 'RAAS': 'Renin–angiotensin–aldosterone system', 'ANP': 'Atrial natriuretic peptide', 'PTH': 'Parathyroid hormone', 'EPO': 'Erythropoietin'},
  labels=['Variable', 'Sensor', 'Signal', 'Kidney response', 'Water concentration', 'Osmoreceptors', 'Vasopressin (ADH)', 'Keeps or releases water',
          'Volume', 'Stretch and pressure sensors', 'RAAS and ANP', 'Keeps or releases salt', 'Potassium', 'Adrenal gland', 'Aldosterone', 'Secretes potassium',
          'Calcium', 'Parathyroid glands', 'PTH', 'Keeps calcium', 'Acidity', 'Tubule cells', 'Cell acidity', 'Makes ammonium and new bicarbonate',
          'Oxygen', 'Perivascular kidney cells', 'EPO', 'Calls for red blood cells'],
  prompt='A six-row, four-column matrix of rounded cards, each row with a small icon at left (water drop, blood vessel, banana, bone, flask, red cell). '
         'Columns headed "Variable", "Sensor", "Signal", "Kidney response", linked left to right by thin gold arrows. Fill the cells with the labels in order, one row per variable. '
         'Calm indigo headers, teal arrows, plenty of white space.'),
 dict(n=2, key='barrier', section='md-barrier', skill='mechanism',
  alt='Cross-section of the filtration barrier: fenestrated endothelium with glycocalyx, glomerular basement membrane and podocyte foot processes with slit diaphragms',
  desc='The filter is three layers that work as one: a fenestrated endothelium coated with glycocalyx, the glomerular basement membrane, and podocyte foot processes joined by slit diaphragms. Water and small molecules pass; albumin and blood cells mostly do not.',
  abbr={'GBM': 'Glomerular basement membrane'},
  labels=['Capillary lumen', 'Glycocalyx', 'Fenestrated endothelium', 'GBM', 'Podocyte foot processes', 'Slit diaphragm', 'Bowman space', 'Water and small solutes pass', 'Albumin mostly held back'],
  prompt='Review-article mechanism figure. Left: a small glomerulus inside Bowman capsule with a dashed magnifier box on one capillary loop. Right (large inset in the dashed box): a horizontal cross-section of the three-layer barrier '
         'from top (capillary lumen with two red cells and a few albumin spheres) to bottom (Bowman space): a fuzzy glycocalyx coat, endothelial cells with round fenestrae, a dense gray-indigo GBM band, and interdigitating podocyte foot '
         'processes bridged by thin slit diaphragms. Small blue water droplets and tiny solute dots pass downward with gold arrows; albumin spheres bounce back (curved arrow). Label each structure with leader lines.'),
 dict(n=2, key='nephron-map', section='p-filtrate', skill='simple',
  alt='Map of one nephron through the cortex and medulla, colored by segment, with its surrounding capillaries',
  desc='One nephron, from the filter to the collecting duct. Each segment has its own cell type and its own job, and a second capillary bed wraps the tubule so what is reabsorbed returns to the blood.',
  abbr={},
  labels=['Cortex', 'Medulla', 'Glomerulus', 'Proximal tubule', 'Loop of Henle', 'Thick ascending limb', 'Distal convoluted tubule', 'Collecting duct', 'Peritubular capillaries', 'To the bladder'],
  prompt='A single elegant nephron drawn as a smooth tube on a light background, divided into a cortex band (top, pale indigo tint) and medulla band (bottom, deeper tint) by a dashed line. Segments colored distinctly: glomerulus (rose), proximal tubule (teal), '
         'thin loop of Henle (light blue), thick ascending limb (indigo), distal convoluted tubule (gold), collecting duct (slate) running down to an arrow "To the bladder". A faint rose capillary mesh hugs the tubule. Leader-line labels.'),
 dict(n=3, key='four-processes', section='p-filtered', skill='infographic',
  alt='The four processes along one tubule: filtration in, reabsorption back to blood, secretion from blood, excretion out',
  desc='Four processes decide what leaves in the urine: filtration into the tubule, reabsorption back to the blood, secretion from the blood into the tubule, and excretion of what remains.',
  abbr={},
  labels=['Filtration', 'Reabsorption', 'Secretion', 'Excretion', 'Blood', 'Tubule', 'Urine', 'Excreted = filtered − reabsorbed + secreted'],
  prompt='A horizontal tubule runs across the figure above a parallel rose blood capillary. Four numbered stations along it: 1 "Filtration" (blood droplets entering the tubule start from a glomerulus at left), 2 "Reabsorption" (gold arrows from tubule down to blood), '
         '3 "Secretion" (teal arrows from blood up into tubule), 4 "Excretion" (a droplet leaving at right into "Urine"). Row labels "Blood" and "Tubule". Bottom center, in a soft rounded box, the single equation text exactly as given.'),
 dict(n=4, key='starling', section='md-answer', skill='mechanism',
  alt='Forces across the glomerular capillary: capillary pressure pushing out, capsule pressure and plasma oncotic pressure pushing back, giving net filtration pressure',
  desc='Filtration depends on the balance of forces across the glomerular capillary wall. Capillary pressure pushes fluid out; pressure in Bowman space and the oncotic pull of plasma proteins push back. Their sum is the net filtration pressure.',
  abbr={'GFR': 'Glomerular filtration rate', 'Kf': 'Filtration coefficient', 'PGC': 'Glomerular capillary hydrostatic pressure', 'PBS': 'Bowman space hydrostatic pressure', 'πGC': 'Glomerular capillary oncotic pressure'},
  labels=['Afferent arteriole', 'Efferent arteriole', 'PGC pushes out', 'PBS pushes back', 'πGC pulls back', 'Net filtration pressure', 'GFR = Kf × net filtration pressure'],
  prompt='Schematic of one glomerular capillary loop running left (afferent arteriole) to right (efferent arteriole) inside Bowman space. Three arrows across the wall: a large rose arrow outward "PGC pushes out", a smaller blue arrow inward "PBS pushes back", '
         'and an indigo arrow inward "πGC pulls back" drawn with small protein dots. A gold resultant arrow outward "Net filtration pressure". Below, a clean rounded box with the equation exactly as given. No numbers.'),
 dict(n=4, key='autoregulation', section='md-auto', skill='mechanism',
  alt='Two mechanisms of autoregulation: the myogenic response of the afferent arteriole and tubuloglomerular feedback from the macula densa',
  desc='Two local mechanisms hold filtration steady when blood pressure changes: the afferent arteriole tightens when stretched (myogenic response), and the macula densa senses salt delivery and signals the same arteriole (tubuloglomerular feedback).',
  abbr={'TGF': 'Tubuloglomerular feedback'},
  labels=['Myogenic response', 'Tubuloglomerular feedback (TGF)', 'Afferent arteriole', 'Macula densa', 'Distal tubule', 'Glomerulus', 'Stretch', 'Salt delivery sensed', 'Arteriole narrows'],
  prompt='Two side-by-side panels sharing one drawing of a glomerulus with its afferent arteriole and the returning distal tubule touching the vascular pole. Left panel header "Myogenic response": the arteriole wall stretches (outward arrows "Stretch") '
         'then its smooth-muscle ring tightens ("Arteriole narrows"). Right panel header "Tubuloglomerular feedback (TGF)": macula densa cells in the distal tubule glow, a gold signal arrow "Salt delivery sensed" runs to the arteriole, which narrows.'),
 dict(n=5, key='doorways', section='md-segments', skill='mechanism',
  alt='One nephron with the four apical sodium entry doorways: NHE3 in the proximal tubule, NKCC2 in the thick ascending limb, NCC in the distal convoluted tubule and ENaC in the collecting duct',
  desc='Sodium crosses into tubule cells through a different doorway in each segment, but every cell pumps it out the back with the same sodium–potassium pump. Each doorway is the target of a different class of medicine.',
  abbr={'NHE3': 'Sodium–hydrogen exchanger 3', 'NKCC2': 'Sodium–potassium–2-chloride cotransporter', 'NCC': 'Sodium chloride cotransporter', 'ENaC': 'Epithelial sodium channel'},
  labels=['Proximal tubule', 'Thick ascending limb', 'Distal convoluted tubule', 'Collecting duct', 'NHE3', 'NKCC2', 'NCC', 'ENaC', 'Na⁺/K⁺-ATPase', 'Lumen', 'Blood'],
  prompt='Left: a small nephron outline with four colored dots marking the four segments. Right: four stacked magnified cell cartoons (one per segment, matching colors) each showing the luminal side on the left and the blood side on the right; '
         'on each apical membrane a distinct transporter shape labeled NHE3, NKCC2, NCC or ENaC with a sodium ion entering; on every basolateral membrane the same pump labeled "Na⁺/K⁺-ATPase". Column headers "Lumen" and "Blood".'),
 dict(n=5, key='salt-day', section='p-salty', skill='simple',
  alt='After a salty meal: thirst and water kept with the salt, the fluid outside cells grows a little, and the kidneys excrete the extra salt over the next day or more',
  desc='After a salty meal, thirst and the kidneys keep water with the salt, so blood sodium changes little. The fluid outside your cells grows a little, and the kidneys let the extra salt go over the next day or longer.',
  abbr={},
  labels=['Salty meal', 'Thirst: drink water', 'Water kept with salt', 'Fluid outside cells grows a little', 'Kidneys release extra salt', 'Over a day or more'],
  prompt='A horizontal five-step strip with rounded panels and gold connector arrows: a plate of dried fish and rice ("Salty meal"); a person drinking from a glass ("Thirst: drink water"); a droplet hugging a salt crystal ("Water kept with salt"); '
         'a body silhouette with a slightly fuller blue outline ("Fluid outside cells grows a little"); a kidney releasing small salt crystals into a droplet ("Kidneys release extra salt"). A thin timeline under the strip labeled "Over a day or more".'),
 dict(n=6, key='countercurrent', section='md-gradient', skill='mechanism',
  alt='The loop of Henle, vasa recta and collecting duct building and using the medullary concentration gradient, with vasopressin opening water channels',
  desc='The loop of Henle builds a salt and urea gradient deep in the medulla, the vasa recta keep it from washing away, and vasopressin opens water channels in the collecting duct so water can leave toward that gradient.',
  abbr={'AQP2': 'Aquaporin-2'},
  labels=['Cortex', 'Outer medulla', 'Inner medulla', 'Loop of Henle', 'Vasa recta', 'Collecting duct', 'Salt pumped out', 'Water follows', 'Urea recycling', 'Vasopressin opens AQP2', 'Concentration rises with depth'],
  prompt='Vertical schematic on a background shaded from pale (top, cortex) to deeper indigo-blue (bottom, inner medulla) with a slim scale arrow at the side "Concentration rises with depth" (no numbers). A hairpin loop of Henle: descending limb with blue "Water follows" arrows out, '
         'thick ascending limb with gold "Salt pumped out" arrows; beside it a rose hairpin "Vasa recta"; to the right a straight "Collecting duct" with small channel icons "Vasopressin opens AQP2" letting water exit; a curved teal arrow "Urea recycling" near the bottom.'),
 dict(n=6, key='aqp2', section='md-answer', skill='mechanism',
  alt='A collecting-duct principal cell: vasopressin binds the V2 receptor, cyclic AMP rises and aquaporin-2 channels move into the apical membrane',
  desc='Vasopressin binds its receptor on the blood side of a collecting-duct cell. Cyclic AMP rises, and vesicles carrying aquaporin-2 water channels fuse with the urine-facing membrane, so water can cross the cell.',
  abbr={'V2': 'Vasopressin type 2 receptor', 'cAMP': 'Cyclic adenosine monophosphate', 'AQP2': 'Aquaporin-2', 'AQP3/4': 'Aquaporins 3 and 4'},
  labels=['Lumen (urine side)', 'Blood side', 'Vasopressin', 'V2 receptor', 'cAMP', 'AQP2 vesicles', 'AQP2 in membrane', 'AQP3/4', 'Water'],
  prompt='One large principal cell in cross-section, lumen on the left, blood on the right. On the right membrane a vasopressin molecule docks on a receptor "V2 receptor"; a gold arrow to a "cAMP" burst in the cytoplasm; small vesicles studded with channels "AQP2 vesicles" '
         'move left and fuse into the apical membrane ("AQP2 in membrane"). Blue water droplets pass left to right through the cell, exiting through basolateral channels "AQP3/4".'),
 dict(n=7, key='two-steps', section='p-steps', skill='infographic',
  alt='Two steps of potassium handling: within minutes, insulin moves potassium into muscle and liver cells; over hours, the kidneys excrete the extra',
  desc='After a potassium-rich meal, insulin moves most of the potassium into muscle and liver cells within minutes. Over the next hours, the kidneys excrete the extra in the urine.',
  abbr={},
  labels=['Potassium-rich meal', 'Minutes: into the cells', 'Insulin', 'Muscle', 'Liver', 'Hours: out through the kidneys', 'Urine'],
  prompt='Two-stage horizontal flow. Left: a woven tray with saba bananas and leafy greens ("Potassium-rich meal"). Middle panel "Minutes: into the cells": a small insulin key icon ("Insulin") unlocking gold particles into a muscle fiber ("Muscle") and a liver lobule ("Liver"). '
         'Right panel "Hours: out through the kidneys": a kidney sending gold particles into a droplet ("Urine"). A soft clock icon above each stage.'),
 dict(n=7, key='switch', section='md-switch', skill='mechanism',
  alt='The potassium switch in the distal convoluted tubule: low potassium hyperpolarizes the cell, lowers chloride, activates WNK and SPAK and turns on NCC',
  desc='In mouse and cell studies, low blood potassium changes the voltage of distal convoluted tubule cells, lowers their chloride, and switches on the WNK–SPAK pathway and the sodium chloride cotransporter, so sodium is kept and less reaches the potassium-secreting segments.',
  abbr={'K⁺': 'Potassium', 'Cl⁻': 'Chloride', 'WNK': 'With-no-lysine kinase', 'SPAK': 'STE20/SPS1-related proline/alanine-rich kinase', 'NCC': 'Sodium chloride cotransporter'},
  labels=['Low blood K⁺', 'Cell voltage more negative', 'Cl⁻ inside falls', 'WNK', 'SPAK', 'NCC switched on', 'More sodium kept', 'Less sodium reaches potassium-secreting cells', 'Mouse and cell studies'],
  prompt='A single distal convoluted tubule cell, lumen on the left, blood on the right. Right edge: a downward gold arrow "Low blood K⁺" and a basolateral potassium channel. Inside, a vertical cascade of rounded nodes linked by arrows: "Cell voltage more negative" → "Cl⁻ inside falls" → "WNK" → "SPAK" → '
         'apical transporter glowing "NCC switched on". Below the cell two outcome tags: "More sodium kept" and "Less sodium reaches potassium-secreting cells". Small gray caption box bottom-left: "Mouse and cell studies".'),
 dict(n=8, key='ammoniagenesis', section='md-answer', skill='mechanism',
  alt='Proximal tubule cell turning glutamine into ammonium and new bicarbonate: ammonium goes into the urine and bicarbonate returns to the blood',
  desc='Tubule cells break down glutamine into ammonium and bicarbonate. The ammonium is carried into the urine; the bicarbonate returns to the blood. Each ammonium excreted means one new bicarbonate gained.',
  abbr={'NH₄⁺': 'Ammonium', 'HCO₃⁻': 'Bicarbonate', 'NAE': 'Net acid excretion', 'TA': 'Titratable acid'},
  labels=['Glutamine', 'NH₄⁺ to urine', 'New HCO₃⁻ to blood', 'Proximal tubule cell', 'Lumen', 'Blood', 'NAE = NH₄⁺ + TA − HCO₃⁻'],
  prompt='A proximal tubule cell in cross-section (lumen with brush border on the left, rose capillary on the right). A "Glutamine" molecule enters from the blood side, splits inside the cell into two streams: amber "NH₄⁺ to urine" crossing into the lumen and blue "New HCO₃⁻ to blood" '
         'crossing into the capillary. Below, a rounded equation box with the exact text given (no numbers).'),
 dict(n=8, key='liver-kidney', section='md-liver', skill='sigil',
  alt='Liver and kidney sharing nitrogen: the liver can make urea or send glutamine to the kidney, which makes ammonium and new bicarbonate',
  desc='Nitrogen from protein can leave as urea, made in the liver, or as ammonium, made in the kidney with a gain of bicarbonate. In acidosis the liver sends more glutamine to the kidney.',
  abbr={},
  labels=['Liver', 'Kidney', 'Urea', 'Glutamine', 'Ammonium', 'New bicarbonate', 'Glucagon'],
  prompt='Minimal monoline organ-sigil diagram: a liver line icon at left and a kidney line icon at right, connected by a dotted gold arrow "Glutamine". From the liver a downward arrow to a small "Urea" droplet; from the kidney a downward arrow to "Ammonium" and an upward arrow "New bicarbonate". '
         'A small hormone node "Glucagon" above, with thin dotted lines to both organs. Generous white space.'),
 dict(n=9, key='bone-kidney', section='md-axis', skill='sigil',
  alt='The bone–kidney–parathyroid–gut axis: PTH, FGF23 with Klotho, and calcitriol linking the organs that keep calcium and phosphate in balance',
  desc='Calcium and phosphate are kept in balance by a conversation between organs: parathyroid hormone from the parathyroid glands, FGF23 from bone acting with Klotho in the kidney, and active vitamin D (calcitriol) made by the kidney acting on the gut and bone.',
  abbr={'PTH': 'Parathyroid hormone', 'FGF23': 'Fibroblast growth factor 23'},
  labels=['Kidney', 'Bone', 'Parathyroid glands', 'Gut', 'PTH', 'FGF23 + Klotho', 'Calcitriol', 'Phosphate out', 'Calcium kept'],
  prompt='Minimal organ-sigil crosstalk diagram: a kidney line icon at the center; around it bone (top-left), parathyroid glands (top-right), gut (bottom). Dotted arrows: parathyroid → kidney "PTH"; bone → kidney "FGF23 + Klotho"; kidney → gut and kidney → bone "Calcitriol". '
         'Two small outcome tags by the kidney: "Phosphate out" and "Calcium kept". Thin monoline icons in indigo and teal.'),
 dict(n=9, key='oxygen-epo', section='p-epo', skill='mechanism',
  alt='Kidney oxygen sensing: perivascular interstitial cells sense lower oxygen, HIF rises, erythropoietin is released and the bone marrow makes more red blood cells',
  desc='Special cells around the small blood vessels of the kidney sense oxygen. When oxygen delivery falls, a signal called HIF rises, the cells make erythropoietin, and the bone marrow makes more red blood cells.',
  abbr={'HIF': 'Hypoxia-inducible factor', 'EPO': 'Erythropoietin'},
  labels=['Kidney', 'Peritubular capillary', 'Perivascular cell', 'Low oxygen', 'HIF rises', 'EPO', 'Bone marrow', 'More red blood cells'],
  prompt='Left: kidney outline with a dashed magnifier box in the cortex-medulla junction. Center (inset): a peritubular capillary with fewer red cells ("Low oxygen"), a branching fibroblast-like "Perivascular cell" wrapped around it, its nucleus glowing "HIF rises", releasing small gold particles "EPO". '
         'A long gold arrow to the right leads to a bone cross-section "Bone marrow" releasing red cells ("More red blood cells").'),
 dict(n=10, key='glucose', section='md-answer', skill='mechanism',
  alt='Glucose recovery along the proximal tubule: SGLT2 early, SGLT1 later, GLUT2 on the blood side, with a saturation curve inset',
  desc='Early in the proximal tubule, SGLT2 takes back most filtered glucose; SGLT1 takes back the rest further along; GLUT2 carries it out to the blood. The system has a maximum rate, so very high blood sugar spills into the urine.',
  abbr={'SGLT2': 'Sodium–glucose cotransporter 2', 'SGLT1': 'Sodium–glucose cotransporter 1', 'GLUT2': 'Glucose transporter 2'},
  labels=['Early proximal tubule', 'Late proximal tubule', 'SGLT2', 'SGLT1', 'GLUT2', 'Glucose', 'Blood', 'Filtered glucose', 'Reabsorbed', 'Spills into urine', 'Transport maximum'],
  prompt='Main panel: a proximal tubule drawn left to right with two cell zones "Early proximal tubule" (transporter shapes "SGLT2", many glucose hexagons moving out) and "Late proximal tubule" (fewer, "SGLT1"); all cells carry basolateral "GLUT2" toward "Blood". '
         'Small inset at top-right: a simple graph, x-axis "Filtered glucose", rising line "Reabsorbed" that flattens at a dashed level "Transport maximum", with a second line "Spills into urine" rising after it. No numbers on axes.'),
 dict(n=10, key='secretion', section='md-secretion', skill='mechanism',
  alt='Secretion of a protein-bound solute: albumin-bound molecules in the blood are taken up by OAT1/3 or OCT2 and pushed into the urine',
  desc='Some wastes and medicines travel stuck to albumin and are hardly filtered. Transporters on the blood side of the proximal tubule cell (OAT1, OAT3, OCT2) pull them in, and other transporters push them into the urine.',
  abbr={'OAT1/3': 'Organic anion transporters 1 and 3', 'OCT2': 'Organic cation transporter 2'},
  labels=['Peritubular capillary', 'Albumin-bound solute', 'Free fraction', 'OAT1/3', 'OCT2', 'Apical efflux', 'Lumen', 'Into the urine'],
  prompt='A proximal tubule cell between a rose capillary (right) and lumen (left). In the capillary, large albumin spheres carry small dark solute dots ("Albumin-bound solute"); a few free dots ("Free fraction") are picked up by basolateral transporters "OAT1/3" and "OCT2", '
         'cross the cell, and are pushed by an apical transporter ("Apical efflux") into the lumen ("Into the urine").'),
 dict(n=11, key='four-measures', section='md-answer', skill='simple',
  alt='Four kidney-function measures compared: measured GFR, estimated GFR, creatinine clearance, and indexed versus absolute GFR',
  desc='Four numbers that are often confused: measured GFR uses an injected marker, eGFR is estimated from blood markers, creatinine clearance includes secreted creatinine, and indexed GFR is scaled to a standard body size.',
  abbr={'GFR': 'Glomerular filtration rate', 'eGFR': 'Estimated glomerular filtration rate'},
  labels=['Measured GFR', 'Injected marker', 'eGFR', 'Equation from blood markers', 'Creatinine clearance', 'Includes secreted creatinine', 'Indexed GFR', 'Scaled to 1.73 m²', 'Absolute GFR', 'Your own body size'],
  prompt='Four equal rounded cards in a row, each with a simple icon and two lines of text: syringe + clock ("Measured GFR" / "Injected marker"); blood tube + small formula glyph ("eGFR" / "Equation from blood markers"); urine jug + tube ("Creatinine clearance" / "Includes secreted creatinine"); '
         'two body silhouettes of different sizes ("Indexed GFR" / "Scaled to 1.73 m²" on one, "Absolute GFR" / "Your own body size" on the other, sharing the fourth card).'),
 dict(n=11, key='same-creatinine', section='p-start', skill='infographic',
  alt='Same creatinine, different people: a slight older woman and a muscular young man with the same result but different filtration',
  desc='Creatinine comes from muscle. The same creatinine result can mean different kidney function in a slight 78-year-old woman and a muscular 26-year-old man, which is why age, sex and sometimes cystatin C are added.',
  abbr={},
  labels=['Same creatinine', 'Less muscle', 'More muscle', 'Lower filtration', 'Higher filtration', 'Cystatin C can help'],
  prompt='Two side-by-side editorial portraits in soft rounded frames on a light background: left, a slight Filipina woman of about 78 in a floral blouse ("Less muscle"); right, a muscular Filipino man of about 26 in a gym shirt ("More muscle"). '
         'Between them a single blood-tube icon with an equals sign and the tag "Same creatinine". Under the left portrait the tag "Lower filtration"; under the right "Higher filtration". A small teal note at the bottom "Cystatin C can help".'),
 dict(n=12, key='six-cases', section='md-answer', skill='infographic',
  alt='Six everyday cases of the course in one grid: water, salt, potassium, fasting, creatinine and acid',
  desc='The six integrative cases of Module 12: a glass of water, a salty lunch, a potassium-rich meal, an overnight fast, the same creatinine in two people, and acidic urine after a protein-rich meal.',
  abbr={},
  labels=['Water', 'Salt', 'Potassium', 'Fasting', 'Creatinine', 'Acid', 'Predict', 'Check'],
  prompt='A 3 × 2 grid of rounded tiles, each with one clean line icon and a one-word label: glass of water ("Water"), dried fish plate ("Salt"), saba bananas ("Potassium"), moon over an empty plate ("Fasting"), two figures of different build ("Creatinine"), urine cup with a pH strip ("Acid"). '
         'Across the top, two pill-shaped steps linked by an arrow: "Predict" → "Check". Indigo and gold accents.'),
]

# --------------------------------------------------------------------------------------------
# OG art (1200 x 630 wordless) for the course home, Modules 1-12 and the Explorer
# --------------------------------------------------------------------------------------------
OG = {
 COURSE: 'A clear-glass human kidney floats at right, softly lit; thirteen small points of gold light orbit it on a thin elliptical path, '
         'one brighter than the rest (the starting point). Faint gold threads trace a nephron inside the glass. Calm, wondrous, editorial.',
 'calc-kidney-balance-explorer': 'At right, a precise brass-and-glass instrument: three slim slider tracks and a round gauge, beside a translucent glass nephron whose '
         'tubule glows gold where fluid flows. Scientific-instrument elegance, light porcelain background, no numbers on the gauge.',
}
for _n, _h in HEROES.items():
    OG[_n] = 'Wide crop of the same scene as the Module hero, re-composed for 1200 x 630 with the subject in the right half: ' + _h['prompt']
