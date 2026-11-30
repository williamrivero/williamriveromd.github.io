/* Nephrology Visual Atlas: interactive 3D models (Dr. Rivero, Nov 29 2026).
   Source file. Bundled with three.js by tools/atlas/build_atlas_3d.py into assets/atlas-3d.<hash>.js (do not edit that copy).
   Every model is built in code here (no downloaded meshes): schematic, not to scale.
   Coordinates: y up; the camera starts in front (+z), so for whole-body models the patient's RIGHT is on the image LEFT (-x). */
import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/examples/jsm/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/examples/jsm/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/examples/jsm/postprocessing/GTAOPass.js';
import { OutputPass } from 'three/examples/jsm/postprocessing/OutputPass.js';

/* Model files made by the Codex pack (docs/atlas/atlas-3d-models-spec.md), written in by build_atlas_3d.py:
   { id: 'file name with content hash' }. A model with a file loads it; the others use the shapes built below. */
const GLB = /*__GLB__*/ {};
const GLBSZ = /*__GLBSZ__*/ {};  // bytes per model file, written by build_atlas_3d.py — the list and the loading note show the download size
const GLB_DIR = '/models/atlas-3d/';
// Toggles for the model files: [label, on, nodes shown when on, nodes hidden when on]
const GLB_TOGGLES = {
  'kidney-section': [['Cut open', true, [], ['front_half']], ['Blood vessels', true, ['group_vessels'], []]],
  'kidney-hilum': [['Fat and fascia', false, ['group_wraps'], []]],
  'retroperitoneum': [['Liver and spleen', true, ['group_liver_spleen'], []]],
  'glomerulus': [['Bowman capsule', true, ['bowman_capsule'], []]],
  'nephron': [['Cortex and medulla bands', true, ['band_cortex', 'band_medulla'], []]],
  'av-fistula': [['Needles', true, ['group_needles'], []]],
  'tunneled-catheter': [['Skin outline', true, ['group_skin'], []]],
  'pd-catheter': [['Body outline', true, ['group_skin'], []], ['Bowel loops', true, ['group_bowel'], []]],
  'heart-kidney': [['Venous congestion', false, ['ivc_congested', 'renal_veins_congested', 'kidneys_congested'], ['inferior_vena_cava', 'renal_veins', 'kidney_in_a_tight_capsule']]],
  'liver-kidney': [['Hepatorenal physiology', true, ['renal_arteries_constricted', 'ascites'], ['renal_arteries_normal']]],
};
/* Realistic models (Dr. Rivero, Nov 29 2026): lifelike textured models with numbered parts; where one exists it replaces
   the schematic model (LIFE_SWITCH = false: no Labeled/Realistic switch).
   Made from Codex multi-view reference images with Meshy 7.5, catheter clamps recolored, compressed with gltf-transform
   (sources: ~/Downloads/Imago/meshy-pilot/v2). The file is models/atlas-3d/<file>.glb. */
// parts: [name, [x, y, z] label point on the model surface (picked on an orthographic render, Nov 29 2026), gloss]
// A gloss left empty is taken from the labeled model's part of the same name.
const LIFE = {
  // Meshy exported the kidney facing -z (checked: the pelvis is nearest +z), so it is viewed from -z: the anterior surface.
  'kidney-hilum': { file: 'kidney-hilum-lifelike', short: 'Vein, artery and pelvis at the hilum, front to back', view: { pos: [-0.55, 0.15, -3], target: [0, 0, 0], zoom: 1.06 },
    what: 'A left kidney seen from the front: the hilum faces the midline (image left), with the renal vein (blue) in front, the renal artery (red) behind it and the pelvis at the back, narrowing into the ureter. Turn it to look into the hilum.',
    parts: [
      ['Renal vein (front)', [0.4721, 0.2356, -0.1638], ''],
      ['Renal artery (middle)', [0.354, 0.3891, -0.0749], ''],
      ['Renal pelvis (back)', [0.1887, 0.0938, -0.0348], ''],
      ['Ureter', [0.3068, -0.473, -0.0112], ''],
      ['Hilum', [0.2241, 0.4717, -0.1103], ''],
      ['Upper and lower poles', [-0.0475, 0.826, -0.1753], ''],
    ] },
  'tunneled-catheter': { file: 'tunneled-catheter-lifelike', view: { pos: [0.25, 0.1, 3], target: [-0.12, 0.08, 0], zoom: 0.85 }, short: 'Exit site, cuff, tunnel over the clavicle, right IJ, SVC, tip in the right atrium',
    what: 'A chest seen from the front (the patient\'s right is on the image left) with a tunneled dialysis catheter in place. It leaves the skin on the upper right chest, runs up under the skin with its cuff, crosses over the collarbone, loops into the right internal jugular vein and runs down inside the brachiocephalic vein and superior vena cava, with its tip in the opened right atrium.',
    parts: [
      ['Exit site', [-0.5581, 0.0722, 0.348], 'Where the catheter leaves the skin on the upper chest, below the collarbone. Kept clean and dry.'],
      ['Dacron cuff (under the skin)', [-0.5059, 0.2752, 0.3535], 'Tissue grows into it within weeks; it anchors the catheter and seals the tunnel against infection.'],
      ['Subcutaneous tunnel', [-0.4508, 0.4289, 0.2653], 'The catheter runs under the skin and over (in front of) the collarbone, never under it.'],
      ['Venotomy loop', [-0.2188, 0.5448, 0.1465], 'One smooth curve at the base of the neck where the catheter enters the vein; a kink here blocks flow.'],
      ['Right internal jugular vein', [-0.1898, 0.7536, 0.1107], 'The preferred vein: the straightest path to the heart.'],
      ['Superior vena cava', [-0.1579, -0.0583, 0.4159], 'The catheter runs down inside it from the right brachiocephalic vein.'],
      ['Left brachiocephalic vein', [0.2016, 0.3332, 0.2445], 'Crosses the midline to join the right one and form the superior vena cava.'],
      ['Catheter tip (right atrium)', [-0.1173, -0.3772, 0.4458], 'The tip sits in the upper to mid right atrium for good blood flow.'],
      ['Right atrium (opened)', [-0.1608, -0.5222, 0.4038], 'Its front wall is cut away to show the tip.'],
      ['Arterial limb (red)', [-0.6103, -0.3569, 0.4653], 'Draws blood out to the machine.'],
      ['Venous limb (blue)', [-0.5059, -0.3627, 0.5053], 'Returns cleaned blood to the patient.'],
      ['Hub', [-0.5407, -0.1163, 0.4419], 'Where the two limbs join the single catheter.'],
      ['Common carotid artery', [-0.0449, 0.6956, 0.1571], 'Lies just medial to the internal jugular vein; the vein is found with ultrasound to avoid it.'],
      ['Clavicle', [-0.7553, 0.4173, -0.0962], 'The collarbone; the tunnel crosses in front of it.'],
      ['Heart', [0.2306, -0.3482, 0.5267], 'The catheter tip must stay in the right atrium, not reach the right ventricle.'],
    ] },
  'kidney-section': { file: 'kidney-section-lifelike', view: { pos: [-0.45, 0.1, 3], target: [0, 0, 0], zoom: 1.04 },
    what: 'A left kidney cut in the coronal plane, seen from the front: the cortex outside, the striated medullary pyramids pointing inward, and the calyces draining into the renal pelvis, which leaves at the hilum (image left) as the ureter. Turn it to see the intact back.',
    parts: [
      ['Renal capsule', [0.5453, 0.2912, 0.1881], ''],
      ['Renal cortex', [0.2419, 0.8253, 0.1911], ''],
      ['Medullary pyramid', [0.1933, 0.1456, 0.2028], ''],
      ['Renal column', [0.2904, -0.0001, 0.1988], ''],
      ['Papilla and minor calyx', [0.0477, 0.0727, 0.1413], ''],
      ['Major calyx', [-0.098, 0.4126, 0.1598], ''],
      ['Renal pelvis', [-0.2437, 0.1213, 0.208], ''],
      ['Ureter', [-0.4622, -0.607, 0.1761], ''],
      ['Renal sinus fat', [-0.3165, -0.0729, 0.2043], ''],
      ['Renal artery', [-0.535, 0.2184, 0.118], ''],
      ['Renal vein', [-0.5835, 0.097, 0.2197], ''],
    ] },
  // Meshy exported the dialyzer facing -z (the side ports point to image right only from -z), so it is viewed from -z.
  'dialyzer': { file: 'dialyzer-lifelike', view: { pos: [-0.45, 0.1, -3], target: [0, 0, 0], zoom: 1.04 },
    what: 'A hollow-fiber dialyzer standing upright. Blood enters at the red bottom port and leaves at the blue top port, inside thousands of hollow fibers; dialysate enters the upper side port and leaves by the lower one, flowing the opposite way to the blood (countercurrent).',
    parts: [
      ['Blood in (arterial line)', [0.1076, -0.8125, -0.0574], ''],
      ['Blood out (venous line)', [0.1076, 0.9185, -0.0563], ''],
      ['Dialysate in', [-0.2557, 0.5765, -0.0668], ''],
      ['Spent dialysate out', [-0.2557, -0.5347, -0.0669], ''],
      ['Hollow fibers', [0.1931, -0.0005, -0.1394], ''],
      ['Dialysate compartment', [0.0648, -0.2142, -0.168], ''],
      ['Potting (end seal)', [0.2144, 0.6193, -0.1379], ''],
      ['Header (end cap)', [0.2144, 0.7261, -0.1601], ''],
    ] },
  'pd-catheter': { file: 'pd-catheter-lifelike', short: 'Coiled tip, two cuffs, swan-neck bend and adapter', view: { pos: [0.3, 0.1, 3], target: [0, 0, 0], zoom: 1.04 },
    what: 'The catheter itself, out of the body: the coiled tip with its side holes, the deep cuff, the preformed swan-neck bend, the superficial cuff and the titanium adapter on the outside end.',
    parts: [
      ['Coiled tip', [-0.4531, -0.7703, 0.0283], 'The coiled end lies low in the pelvis inside the peritoneal cavity; dialysate flows in and out through its holes.'],
      ['Side holes', [-0.1473, -0.0001, 0.0321], 'Many small holes along the inner segment let dialysate flow even if one opening is blocked.'],
      ['Deep cuff', [-0.136, 0.6116, 0.0527], ''],
      ['Swan-neck bend', [0.1133, 0.9287, 0.0306], 'A preformed bend between the two cuffs, so the outer end leaves the skin pointing downward without strain on the tube.'],
      ['Superficial cuff', [0.4531, 0.2265, 0.0526], ''],
      ['External segment and stripe', [0.4531, -0.2266, 0.0327], 'The part outside the body. The blue line is a radiopaque stripe that shows the catheter on an X-ray.'],
      ['Titanium adapter', [0.4531, -0.793, 0.0379], 'Joins the catheter to the transfer set tubing used for each exchange.'],
    ] },
  'retroperitoneum': { file: 'retroperitoneum-lifelike', view: { pos: [0.15, 0.1, 3], target: [0, 0, 0], zoom: 1.0 },
    short: 'Kidneys, great vessels, adrenals and ureters on the back wall',
    what: 'The kidneys in place on the back wall of the abdomen, seen from the front (the patient\'s right is on the image left): the inferior vena cava and the aorta in the middle, the right kidney lower than the left, the adrenal glands on top and the ureters running down on the psoas muscles.',
    parts: [
      ['Right kidney', [-0.6022, 0.2089, 0.2714], ''],
      ['Left kidney', [0.4709, 0.3921, 0.2842], ''],
      ['Right adrenal gland', [-0.3666, 0.6277, 0.1547], 'Pyramid-shaped; caps the right upper pole. The adrenal glands make aldosterone, cortisol and adrenaline.'],
      ['Left adrenal gland', [0.34, 0.8109, 0.1807], 'Crescent-shaped; lies along the upper inner border of the left kidney.'],
      ['Inferior vena cava', [-0.2096, -0.0004, 0.1767], ''],
      ['Abdominal aorta', [0.0521, 0.0519, 0.2235], ''],
      ['Left renal vein', [0.1306, 0.3659, 0.3099], ''],
      ['Right renal vein', [-0.3143, 0.2089, 0.2318], 'Short (about 2 to 3 cm); drains straight into the IVC.'],
      ['Right renal artery', [-0.3666, 0.2743, 0.1752], ''],
      ['Left renal artery', [0.2222, 0.4314, 0.1986], 'Runs from the side of the aorta to the left hilum, behind the left renal vein.'],
      ['Superior mesenteric artery', [0.0914, 0.5099, 0.2614], 'Leaves the front of the aorta just above the left renal vein, which passes between the two (cut here).'],
      ['Right ureter', [-0.3928, -0.2622, 0.1797], 'Carries urine from the right renal pelvis down on the psoas and across the iliac vessels at the pelvic brim.'],
      ['Left ureter', [0.2615, -0.2622, 0.2086], 'Carries urine from the left renal pelvis down on the psoas and across the iliac vessels at the pelvic brim.'],
      ['Psoas muscle', [0.4709, -0.393, 0.1722], ''],
      ['Spine (T11 to L5)', [-0.0264, -0.6024, 0.2037], ''],
      ['Common iliac artery', [-0.2096, -0.55, 0.2441], 'The aorta divides at about L4 into the right and left common iliac arteries (cut here).'],
      ['Common iliac veins', [-0.0787, -0.7856, 0.3209], 'Join at about L5 to form the inferior vena cava, just below the aortic division.'],
    ] },
  'glomerulus': { file: 'glomerulus-lifelike', view: { pos: [0.3, 0.15, 3], target: [0, 0, 0], zoom: 1.04 },
    what: 'A renal corpuscle, greatly enlarged. A window in the Bowman capsule shows the knot of capillary loops where blood is filtered. The wider afferent arteriole brings blood in and the narrower efferent arteriole takes it out at the top (vascular pole); the filtrate leaves at the bottom into the proximal tubule.',
    parts: [
      ['Afferent arteriole', [-0.2378, 0.7847, 0.1189], ''],
      ['Efferent arteriole', [0.2139, 0.7847, 0.193], ''],
      ['Macula densa', [-0.0001, 0.5708, 0.2218], ''],
      ['Vascular pole', [-0.0714, 0.4995, 0.225], 'Where the two arterioles enter and leave the capsule; the juxtaglomerular apparatus (renin-making cells and the macula densa) sits here.'],
      ['Capillary loops', [-0.0001, 0.0478, 0.3553], ''],
      ['Bowman capsule and space', [-0.428, 0.0478, 0.2806], ''],
      ['Urinary pole and proximal tubule', [-0.1189, -0.4871, 0.1649], ''],
      ['Proximal convoluted tubule', [-0.1902, -0.7129, 0.1841], 'Takes back about two-thirds of the filtered salt and water and nearly all the glucose and amino acids.'],
    ] },
  'nephron': { file: 'nephron-lifelike', view: { pos: [0.2, 0.1, 3], target: [0, 0, 0], zoom: 1.02 },
    short: 'Glomerulus to collecting duct, segment by segment',
    what: 'One nephron, the kidney\'s working unit, laid out flat. Blood is filtered in the corpuscle at the top; the filtrate then runs through the proximal tubule, down and back up the loop of Henle, through the distal tubule and into the collecting duct on the right. Each segment has its own color.',
    parts: [
      ['Afferent arteriole', [-0.4289, 0.9044, 0.0434], ''],
      ['Efferent arteriole', [-0.1464, 0.9383, 0.019], ''],
      ['Glomerulus', [-0.2933, 0.701, 0.0801], ''],
      ['Bowman capsule', [-0.4063, 0.588, 0.0457], ''],
      ['Proximal convoluted tubule', [-0.3385, 0.3845, 0.0429], ''],
      ['Descending thin limb', [-0.2707, -0.2258, 0.0416], ''],
      ['Loop of Henle', [-0.1803, -0.8813, 0.0371], ''],
      ['Thin ascending limb', [-0.0898, -0.6326, 0.0338], 'Rises from the hairpin; lets salt out passively but not water.'],
      ['Thick ascending limb', [-0.0672, 0.0003, 0.0699], ''],
      ['Macula densa', [-0.2142, 0.8366, 0.0704], ''],
      ['Distal convoluted tubule', [0.1136, 0.7236, 0.0442], ''],
      ['Connecting tubule', [0.317, 0.6558, 0.0501], 'Links the distal tubule to the collecting duct; it also responds to aldosterone.'],
      ['Collecting duct', [0.43, -0.1127, 0.0632], ''],
    ] },
  'filtration-barrier': { file: 'filtration-barrier-lifelike', view: { pos: [0.4, 0.8, 3], target: [0, 0, 0], zoom: 1.0 },
    what: 'A cut block of the glomerular capillary wall, greatly enlarged. The blood side is at the top, with a red blood cell resting on the porous endothelium; the basement membrane is in the middle; the interlocking podocyte foot processes are on the urine side below, bridged by slit diaphragms.',
    parts: [
      ['Red blood cells', [-0.0002, 0.4029, 0.2606], ''],
      ['Fenestrated endothelium', [-0.4741, 0.1778, 0.3562], ''],
      ['Glomerular basement membrane', [-0.4741, 0.0949, 0.3562], ''],
      ['Podocyte foot processes', [-0.2963, -0.071, 0.3449], ''],
      ['Slit diaphragm', [-0.3911, -0.1065, 0.3063], ''],
      ['Podocyte cell body', [-0.6636, -0.2842, 0.2488], ''],
      ['Neighboring podocyte', [0.4737, -0.2369, 0.332], 'Foot processes from two neighboring podocytes interlock, with a slit diaphragm across every gap.'],
    ] },
  'av-fistula': { file: 'av-fistula-lifelike', view: { pos: [0.5, 0.1, 3], target: [0, 0, 0], zoom: 1.02 },
    short: 'Radial artery, arterialized cephalic vein and the anastomosis',
    what: 'A wrist fistula (radiocephalic, Brescia-Cimino), with a window cut through the skin on the thumb side of the forearm (palm up, elbow at the top). The end of the cephalic vein is joined to the side of the radial artery near the wrist, and the vein, now carrying arterial blood, has grown wide and thick on its way to the elbow.',
    parts: [
      ['Radial artery', [-0.092, 0.1057, 0.1677], ''],
      ['Arterialized cephalic vein', [0.0887, 0.212, 0.2033], ''],
      ['Anastomosis', [-0.0389, -0.1281, 0.1915], ''],
      ['Ligated distal vein', [0.0462, -0.3406, 0.184], ''],
      ['Skin and depth', [0.1099, -0.2131, 0.147], 'Skin and fat are removed here to show the vessels. In life the vein should lie within about 6 mm of the skin for easy needling.'],
      ['Elbow end (outflow)', [0.0037, 0.8921, 0.1353], 'Arterialized blood flows up the vein toward the elbow and the heart; the dialysis needles go into this outflow vein.'],
    ] },
  'heart-kidney': { file: 'heart-kidney-lifelike', view: { pos: [0, 0.1, 3], target: [0, 0, 0], zoom: 1.0 },
    short: 'Heart, great vessels and kidneys: forward flow and back-pressure',
    what: 'The heart and kidneys in one specimen, seen from the front (the patient\'s right is on the image left). Blood leaves the left ventricle through the aorta to the renal arteries and returns through the renal veins and the inferior vena cava to the right atrium. In heart failure both ends matter: low forward flow and high back-pressure in the veins each reduce kidney filtration, and the kidneys then hold on to salt and water.',
    parts: [
      ['Superior vena cava', [-0.2853, 0.6934, 0.0082], 'Brings blood from the head and arms into the right atrium.'],
      ['Aortic arch', [0.173, 0.743, -0.0187], 'Gives off the arteries to the head and arms; the aorta then runs down behind the heart.'],
      ['Right atrium', [-0.372, 0.3714, 0.1338], ''],
      ['Right ventricle', [-0.149, 0.2476, 0.2667], 'Pumps blood to the lungs. When it fails, pressure backs up into the right atrium and the veins.'],
      ['Left ventricle', [0.2225, 0.2476, 0.2928], 'Pumps blood to the body. Low output reduces blood flow to the kidneys.'],
      ['Inferior vena cava', [-0.2234, -0.1983, 0.0717], ''],
      ['Aorta (forward flow)', [-0.0004, -0.5451, -0.0058], ''],
      ['Renal arteries', [0.1854, -0.285, -0.0392], 'Bring blood from the aorta; when cardiac output falls, kidney perfusion falls with it.'],
      ['Renal veins', [0.0244, -0.3469, 0.0973], ''],
      ['Right kidney', [-0.5206, -0.3717, 0.068], 'Lower than the left. Together the kidneys receive about a fifth of the cardiac output.'],
      ['Kidney in a tight capsule', [0.4455, -0.2478, 0.0663], ''],
    ] },
  'liver-kidney': { file: 'liver-kidney-lifelike', view: { pos: [0, 0.1, 3], target: [0, 0, 0], zoom: 1.0 },
    short: 'Liver, portal vein and kidneys: why the kidneys clamp down in cirrhosis',
    what: 'The liver and kidneys in one specimen, seen from the front (the patient\'s right is on the image left): the liver over the right kidney with the gallbladder beneath it, the portal vein and hepatic artery entering it, and the inferior vena cava running up behind it. In cirrhosis the gut arteries widen and blood pools there; the kidneys sense too little volume and clamp down their arteries (hepatorenal syndrome), even though the kidney tissue itself is usually normal.',
    parts: [
      ['Liver', [-0.4371, 0.5835, 0.4053], 'In cirrhosis, scarring and nodules raise resistance to portal blood flow (portal hypertension).'],
      ['Gallbladder', [-0.3788, -0.0583, 0.3012], 'Stores bile under the lower edge of the liver.'],
      ['Portal vein', [-0.1308, 0, 0.2762], ''],
      ['Hepatic artery', [0.0005, 0.0876, 0.2317], 'Branch of the celiac trunk carrying oxygen-rich blood to the liver.'],
      ['Celiac trunk', [0.2339, 0.0292, 0.1041], 'First front branch of the abdominal aorta: to the liver, stomach and spleen.'],
      ['Hepatic veins', [0.1318, 0.7002, -0.351], 'Drain the liver into the inferior vena cava just below the heart (turn the model to see them from behind).'],
      ['Inferior vena cava', [-0.1162, -0.5834, 0.0375], 'Runs up behind the liver, receiving the hepatic veins and both renal veins.'],
      ['Aorta', [0.1756, -0.5834, 0.0632], 'Its branches to the gut widen in cirrhosis (splanchnic vasodilation), so less blood is effectively available to the kidneys.'],
      ['Renal arteries', [0.2485, -0.2188, 0.0622], 'Low effective arterial volume triggers RAAS, sympathetic activity and vasopressin: the kidney arteries tighten (hepatorenal syndrome).'],
      ['Renal veins', [0.0589, -0.2917, 0.1195], 'Drain both kidneys into the inferior vena cava; the left is long and crosses in front of the aorta.'],
      ['Right kidney', [-0.5246, -0.5251, 0.0383], 'Tucked under the liver, so it sits lower than the left. In hepatorenal syndrome the kidney tissue is usually normal.'],
      ['Left kidney', [0.6424, -0.2334, 0.0548], 'Higher than the right. Because the kidneys themselves are not damaged, function often recovers after liver transplant.'],
    ] },
  'kidney-transplant': { file: 'kidney-transplant-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.0 },
    what: 'The abdomen and pelvis from the front (the patient\'s right is on the image left) after a kidney transplant. The new kidney sits low in the right iliac fossa, its artery and vein joined to the side of the external iliac artery and vein, and its short ureter tunneled into the bladder. The two small native kidneys are still in place high in the back.',
    parts: [
      ['Transplanted kidney', [-0.4856, -0.0488, 0.3358], ''],
      ['Graft artery anastomosis', [-0.2112, -0.1209, 0.3297], ''],
      ['Graft vein anastomosis', [-0.2607, -0.2199, 0.3347], ''],
      ['External iliac artery', [-0.2748, -0.3118, 0.2914], ''],
      ['External iliac vein', [-0.3328, -0.4815, 0.3395], ''],
      ['Transplant ureter', [-0.289, -0.4108, 0.3597], ''],
      ['Bladder', [0.0321, -0.5042, 0.4821], ''],
      ['Native kidneys', [-0.2819, 0.6754, 0.2257], ''],
      ['Native ureters', [-0.1829, -0.0007, 0.2607], 'Still drain the native kidneys into the base of the bladder.'],
      ['Aorta', [0.0943, 0.4858, 0.2851], ''],
      ['Inferior vena cava', [-0.0302, 0.4858, 0.2889], ''],
      ['Pelvis (iliac bones)', [-0.7232, 0.0785, 0.163], ''],
      ['Psoas muscle', [0.4422, 0.2341, 0.0036], 'The native ureters run down on it.'],
    ] },
  'hydronephrosis': { file: 'hydronephrosis-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.0 },
    what: 'Both kidneys cut open from the front (the patient\'s right is on the image left), with the ureters and bladder. On the patient\'s right a stone is stuck low in the ureter: above it the ureter, pelvis and calyces are swollen with urine and the kidney tissue is thinned. The left side is normal, for comparison.',
    parts: [
      ['Ureteric stone', [-0.2989, -0.4744, 0.0845], ''],
      ['Dilated ureter (hydroureter)', [-0.3468, -0.1868, 0.0827], ''],
      ['Dilated renal pelvis', [-0.235, 0.3458, 0.0903], ''],
      ['Clubbed calyces', [-0.5066, 0.6654, 0.104], 'The cup-shaped calyces are pushed out into rounded sacs (blunting, clubbing).'],
      ['Thinned cortex', [-0.6531, 0.4257, 0.1275], 'Long-standing back pressure thins the working kidney tissue; the loss can become permanent.'],
      ['Normal kidney', [0.6253, 0.6388, -0.0341], ''],
      ['Normal calyces and pyramids', [0.5054, 0.3192, 0.0186], 'Cup-shaped calyces hold the tips of the pyramids.'],
      ['Normal ureter', [0.319, -0.1336, 0.0389], ''],
      ['Bladder', [-0.0006, -0.7195, 0.4585], ''],
      ['Renal artery and vein', [-0.1604, 0.5589, 0.038], 'Enter at the hilum, in front of the pelvis.'],
      ['Spine', [0.0127, 0.1328, 0.1149], 'Lumbar vertebrae and sacrum, for orientation.'],
      ['Psoas muscle', [-0.4533, -0.3999, -0.0329], 'The ureters run down on it.'],
    ] },
  'polycystic-kidney': { file: 'polycystic-kidney-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.0 },
    what: 'A normal kidney (image left) beside a kidney with autosomal dominant polycystic kidney disease (image right), both cut open at the front. The polycystic kidney is about twice as long and is filled with cysts of many sizes, some dark from old bleeding, with only thin strands of squeezed kidney tissue left between them.',
    parts: [
      ['Normal kidney cortex', [-0.6203, -0.0006, 0.2234], 'The outer layer holding the filters (glomeruli).'],
      ['Normal pyramids', [-0.3362, -0.0508, 0.2985], 'The medulla, where urine is concentrated.'],
      ['Normal renal pelvis', [-0.4949, -0.3098, 0.2657], 'Collects urine from the calyces.'],
      ['Renal artery and vein', [-0.7568, -0.3015, 0.2111], 'Enter and leave at the hilum.'],
      ['Ureter', [-0.6927, -0.7193, 0.2036], 'Carries urine to the bladder.'],
      ['Surface cysts', [0.7558, 0.1721, 0.2717], 'Bulge from the outside of the kidney and distort its outline.'],
      ['Large fluid-filled cyst', [0.3574, 0.5203, 0.3217], 'Cysts grow slowly from the tubules over many years.'],
      ['Hemorrhagic cyst', [0.4326, 0.147, 0.2847], 'Dark from old bleeding; bleeding into a cyst causes pain or blood in the urine.'],
      ['Compressed kidney tissue', [0.2098, -0.0508, 0.3062], 'Thin strands of working tissue squeezed between the cysts.'],
      ['Distorted collecting system', [0.1597, 0.1721, 0.299], 'The calyces and pelvis are stretched around the cysts.'],
    ] },
  'av-graft': { file: 'av-graft-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.2 },
    what: 'A forearm, palm up, with the elbow at the top. A window in the skin shows a synthetic graft laid as a loop under the skin, its bend toward the wrist. One end is joined to the brachial artery (red) and the other to a vein (blue) at the elbow; just beyond the venous join the vein bulges and then narrows, the usual place a graft fails.',
    parts: [
      ['Graft loop', [-0.0487, -0.4057, 0.2534], ''],
      ['Arterial limb of the graft', [0.0621, -0.0004, 0.2404], 'Blood enters the loop here from the artery; the arterial needle goes in this limb.'],
      ['Venous limb of the graft', [-0.135, -0.0004, 0.2492], 'Blood leaves the loop toward the vein; the venous needle goes in this limb.'],
      ['Arterial anastomosis', [0.0731, 0.3694, 0.1729], ''],
      ['Venous anastomosis', [-0.1594, 0.3185, 0.1742], ''],
      ['Dilated vein before the narrowing', [-0.1682, 0.3938, 0.1766], 'The vein widens just upstream of a narrowing.'],
      ['Venous outflow stenosis', [-0.1594, 0.5045, 0.1528], ''],
      ['Brachial artery', [0.0864, 0.5665, 0.0962], 'The main artery at the elbow; it feeds the graft.'],
      ['Radial and ulnar arteries', [0.1484, 0.0727, 0.133], 'Continue down the forearm to supply the hand.'],
      ['Wrist and hand', [0.0001, -0.8619, 0.3021], 'Check the hand for coldness, pain or numbness (steal), which can follow access surgery.'],
    ] },
  'kidney-biopsy': { file: 'kidney-biopsy-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 0.85 },
    what: 'The lower back seen from behind, as the patient lies face down for a kidney biopsy (the patient\'s left is on the image left). A window through the skin, fat and back muscles shows the left kidney below the 11th and 12th ribs, with the spleen above it. An ultrasound probe on the skin guides a thin needle in a straight line into the cortex of the lower pole, away from the pelvis and the hilum vessels.',
    parts: [
      ['Lower pole cortex (target)', [-0.4422, -0.2847, 0.5743], 'The needle tip stops in the outer cortex of the lower pole, where the glomeruli are, away from big vessels.'],
      ['Biopsy needle', [-0.5742, -0.426, 0.5987], ''],
      ['Ultrasound probe', [-0.7063, -0.3522, 0.5948], ''],
      ['Collecting system', [-0.3316, -0.0144, 0.4887], 'The pelvis and calyces; the needle stays away from them to avoid bleeding into the urine.'],
      ['Renal cortex', [-0.218, 0.0808, 0.4505], 'The outer layer of the kidney.'],
      ['Hilum vessels', [-0.1811, -0.0605, 0.5414], 'The renal artery and vein lie deep and toward the midline; the needle stays lateral to them.'],
      ['11th and 12th ribs', [-0.4053, 0.3633, 0.4665], ''],
      ['Spleen', [-0.4053, 0.222, 0.459], 'Lies above the left kidney; the needle stays below the ribs, away from it.'],
      ['Back muscles', [-0.7063, -0.0881, 0.4179], ''],
      ['Perirenal fat', [-0.5374, 0.09, 0.3851], 'The fat around the kidney.'],
      ['Spine', [0.1014, 0.0808, 0.624], ''],
      ['Skin of the back', [-0.8199, -0.5764, 0.5687], 'Cleaned and numbed with local anesthetic before the needle goes in.'],
    ] },
  'vasa-recta': { file: 'vasa-recta-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.1 },
    what: 'A juxtamedullary nephron laid on a slab colored from pale cortex (top) to deep red inner medulla (bottom), the deepening color standing for the rising salt gradient. Its loop of Henle reaches the bottom; beside it, hairpin blood vessels (vasa recta) run down (red) and back up (blue) from the efferent arteriole.',
    parts: [
      ['Juxtamedullary glomerulus', [-0.2281, 0.6595, 0.1324], ''],
      ['Bowman capsule', [-0.3227, 0.7274, 0.1064], 'Collects the filtrate from the glomerulus.'],
      ['Afferent arteriole', [-0.3785, 0.8899, 0.0893], 'Brings blood into the glomerulus.'],
      ['Efferent arteriole', [-0.4318, 0.6376, 0.137], 'Leaves the glomerulus and gives rise to the vasa recta.'],
      ['Descending vasa recta', [-0.4706, -0.1361, 0.0398], ''],
      ['Ascending vasa recta', [-0.4051, -0.1361, 0.0423], ''],
      ['Proximal tubule', [-0.1893, 0.3223, 0.1637], 'Reabsorbs most of the filtered salt, water, glucose and bicarbonate.'],
      ['Descending thin limb', [-0.216, -0.4053, 0.1051], ''],
      ['Thin ascending limb', [-0.0413, -0.5387, 0.0901], 'Lets salt out passively in the inner medulla.'],
      ['Thick ascending limb', [0.0533, 0.4048, 0.1132], 'Pumps salt out without water, building the gradient (the countercurrent multiplier).'],
      ['Distal tubule', [0.1624, 0.7807, 0.1012], 'Fine-tunes salt and calcium.'],
      ['Collecting duct', [0.4316, -0.1361, 0.1016], ''],
      ['Cortex', [0.565, 0.5382, 0.0165], 'Salt concentration about the same as blood.'],
      ['Outer medulla', [0.565, 0.0798, 0.016], 'Saltier.'],
      ['Inner medulla', [0.565, -0.6745, 0.0181], 'The saltiest part, at the tip of the papilla.'],
    ] },
  'pd-catheter-abdomen': { file: 'pd-catheter-abdomen-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 1.0 },
    what: 'The lower abdomen and pelvis from the front (the patient\'s right is on the image left), with the front wall removed and a stepped window through the wall on the patient\'s left lower side. A peritoneal dialysis catheter leaves the skin pointing downward, passes through a tunnel in the fat with its two cuffs, crosses the rectus muscle and the peritoneum, and coils deep in the pelvis behind the bladder, where the dialysis fluid pools.',
    parts: [
      ['Exit site', [0.6524, -0.2852, 0.5909], ''],
      ['Titanium adapter', [0.6493, -0.4905, 0.6447], 'Connects the catheter to the transfer set and the bags.'],
      ['Superficial cuff', [0.5574, -0.1503, 0.6181], ''],
      ['Subcutaneous tunnel', [0.4501, -0.0553, 0.5395], 'The catheter curves through the fat between the two cuffs (swan-neck bend), so the exit site points down.'],
      ['Deep cuff', [0.3122, 0.0122, 0.5705], ''],
      ['Rectus muscle', [0.3673, 0.1348, 0.4561], 'The deep cuff sits in it, just outside the peritoneum.'],
      ['Abdominal wall layers', [0.68, 0.4076, 0.2846], ''],
      ['Skin', [0.7903, -0.0001, 0.3393], 'The exit site is kept clean and dry every day.'],
      ['Coiled tip in the pelvis', [-0.0005, -0.4507, 0.275], 'Lies deep in the pelvis behind the bladder, where fluid drains best.'],
      ['Dialysate', [-0.5737, -0.135, 0.1862], ''],
      ['Small bowel', [-0.1354, 0.3279, 0.4315], 'The fluid bathes the bowel loops; constipation can push the catheter out of place and block drainage.'],
      ['Bladder', [-0.0832, -0.6254, 0.6098], ''],
      ['Rectovesical pouch', [-0.0005, -0.3281, 0.1925], 'The lowest part of the peritoneal cavity, behind the bladder.'],
    ] },
  'hd-circuit': { file: 'hd-circuit-lifelike', view: { pos: [0, 0.05, 3], target: [0, 0, 0], zoom: 0.85 },
    what: 'A tabletop model of the hemodialysis circuit. Blood leaves the arm\'s fistula through the arterial needle (red), passes the arterial pressure monitor and the roller pump, takes in heparin, rises through the dialyzer from the red bottom port to the blue top port, then returns through the venous drip chamber, the air detector and the line clamp to the venous needle. Dialysate (green lines) enters the dialyzer at the upper side port and leaves at the lower one, against the blood flow.',
    parts: [
      ['Arterial needle (red)', [-0.7591, -0.1571, 0.2049], 'Draws blood out; it sits nearer the anastomosis (toward the wrist here).'],
      ['Venous needle (blue)', [-0.67, 0.179, -0.0895], 'Returns blood; it sits farther along the vein, toward the heart.'],
      ['Arteriovenous fistula', [-0.7016, 0.2911, -0.2671], ''],
      ['Arterial line', [-0.6183, -0.2979, 0.3012], ''],
      ['Arterial pressure monitor', [-0.3683, -0.4272, 0.3095], 'Measures the suction before the pump (negative pressure); a falling value can mean poor access flow.'],
      ['Blood pump', [-0.0638, -0.4272, 0.2793], ''],
      ['Heparin pump', [0.1258, -0.1887, 0.1727], ''],
      ['Heparin line', [0.2063, -0.4272, 0.1805], 'Joins the arterial line after the pump and before the dialyzer.'],
      ['Dialyzer', [0.4792, -0.0594, 0.048], ''],
      ['Blood in (red port)', [0.4792, -0.364, 0.0744], 'Blood enters at the bottom and rises inside the fibers.'],
      ['Blood out (blue port)', [0.4792, 0.2423, 0.0754], 'Cleaned blood leaves at the top.'],
      ['Dialysate in', [0.6373, 0.1245, -0.0488], 'Fresh dialysate enters near the blood outlet.'],
      ['Dialysate out', [0.6373, -0.2577, -0.0184], 'Spent dialysate and removed fluid leave near the blood inlet.'],
      ['Dialysate supply', [0.7982, -0.4444, -0.3199], 'Mixes and warms the dialysate in the real machine.'],
      ['Venous line', [0.3988, 0.4032, -0.0802], ''],
      ['Venous drip chamber', [0.1258, 0.3859, -0.0707], ''],
      ['Venous pressure monitor', [0.2695, 0.61, -0.0724], 'Measures the pressure returning blood meets; a rise can mean a narrowed vein or a clot.'],
      ['Air detector', [-0.0638, 0.3715, -0.0841], 'Stops the pump if air is seen in the returning blood.'],
      ['Line clamp', [-0.3051, 0.3715, -0.1174], 'Closes the line at once with the air detector: the last safety step before the patient.'],
    ] },
};
// Dr. Rivero (Nov 29 2026): where a realistic model exists it replaces the schematic one; no switch.
const LIFE_SWITCH = false;
const LIFE_VIEW = { pos: [0.55, 0.15, 3], target: [0, 0, 0], zoom: 1.06 };
const hasLife = id => !!(LIFE[id] && GLB[LIFE[id].file]);
const FLOW_COLORS = { blood: 0xff5a4e, arterial: 0xff5a4e, fistula: 0xff6b5e, hand: 0xff6b5e, splanchnic: 0xff7a6e, venous: 0x6f9bff, filtrate: 0xfff3b0, water: 0x7fd3e6, dialysate: 0x4fd1c5 };
const keyOf = (name) => name.toLowerCase().replace(/[^a-z0-9]+/g, '_').replace(/^_|_$/g, '');

const V3 = (x, y, z) => new THREE.Vector3(x, y, z);
const C = {
  capsule: 0xb5655a, cortex: 0xd99a86, medulla: 0x8f3a3e, stria: 0x6e2a2f, fat: 0xecd9a0, calyx: 0xf2e6cc,
  ureter: 0xe2c86f, artery: 0xc0392b, vein: 0x2f5fb0, bone: 0xe8e1d3, muscle: 0xa8584a, liver: 0x8b3a2e,
  skin: 0xe8b89a, adrenal: 0xd99a3e, heart: 0xb33a3a, cath: 0xf4f4f2, cuff: 0xf1e6c8, teal: 0x1a8f99,
  pct: 0xc97b3a, thin: 0x7aa6c9, tal: 0x2f7f8a, dct: 0x8a6bbf, cd: 0xc9a227, gbm: 0x8fa3c0, podo: 0x6aa77a,
};

/* ---------- Realistic rendering (Nov 29 2026, Dr. Rivero: "photorealistic") ----------
   Studio image-based lighting, filmic tone mapping, soft shadows and ambient occlusion, and physically based tissue
   materials: a wet clear-coat film over each organ, fine surface grain, mottled color and small surface vessels, all
   made in the shader from 3D noise (no texture downloads). Presets are chosen by the model's material names. */
const NOISE = `
varying vec3 vRcmP; uniform float uRcmF, uRcmMot, uRcmVein, uRcmBump, uRcmBF, uRcmRV;
float rcmH(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float rcmN(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(rcmH(i), rcmH(i + vec3(1,0,0)), f.x), mix(rcmH(i + vec3(0,1,0)), rcmH(i + vec3(1,1,0)), f.x), f.y),
             mix(mix(rcmH(i + vec3(0,0,1)), rcmH(i + vec3(1,0,1)), f.x), mix(rcmH(i + vec3(0,1,1)), rcmH(i + vec3(1,1,1)), f.x), f.y), f.z); }
float rcmF(vec3 p){ float a = 0.5, s = 0.0; for (int i = 0; i < 4; i++) { s += a * rcmN(p); p = p * 2.03 + 17.1; a *= 0.5; } return s / 0.9375; }
`;
const PRESET = [
  // [name test, physical props, shader props]
  [/catheter/, { roughness: 0.26, clearcoat: 1, clearcoatRoughness: 0.08 }, { mot: 0.02, vein: 0, bump: 0.02, bf: 40, rv: 0.1 }],
  [/cuff/, { roughness: 0.95, sheen: 1, sheenRoughness: 0.7, sheenColor: 0xffffff }, { mot: 0.08, vein: 0, bump: 0.55, bf: 140, rv: 0.1 }],
  [/gray/, { roughness: 0.32, clearcoat: 0.6, clearcoatRoughness: 0.2 }, { mot: 0.02, vein: 0, bump: 0, bf: 1, rv: 0.05 }],
  [/dialysate|invisible/, { roughness: 0.06, clearcoat: 1, clearcoatRoughness: 0.03 }, { mot: 0, vein: 0, bump: 0, bf: 1, rv: 0 }],
  [/bone/, { roughness: 0.72, clearcoat: 0.15, clearcoatRoughness: 0.5 }, { mot: 0.14, vein: 0, bump: 0.35, bf: 26, rv: 0.25 }],
  [/skin/, { roughness: 0.5, sheen: 0.5, sheenRoughness: 0.5, sheenColor: 0xffe2d0 }, { mot: 0.07, vein: 0, bump: 0.18, bf: 120, rv: 0.2 }],
  [/fat/, { roughness: 0.34, clearcoat: 0.55, clearcoatRoughness: 0.2, sheen: 0.6, sheenRoughness: 0.4, sheenColor: 0xfff0b8 }, { mot: 0.12, vein: 0.25, bump: 0.6, bf: 18, rv: 0.25 }],
  [/artery|vein|ureter/, { roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.14 }, { mot: 0.08, vein: 0.12, bump: 0.12, bf: 22, rv: 0.2 }],
  [/capsule|translucent/, { roughness: 0.22, clearcoat: 0.9, clearcoatRoughness: 0.1 }, { mot: 0.06, vein: 0.18, bump: 0.08, bf: 20, rv: 0.15 }],
  [/heart|muscle/, { roughness: 0.4, clearcoat: 0.6, clearcoatRoughness: 0.22, sheen: 0.25, sheenRoughness: 0.6, sheenColor: 0xffb0a0 }, { mot: 0.13, vein: 0.3, bump: 0.3, bf: 30, rv: 0.25 }],
  [/./, { roughness: 0.42, clearcoat: 0.6, clearcoatRoughness: 0.24, sheen: 0.25, sheenRoughness: 0.6, sheenColor: 0xffc8b8 }, { mot: 0.14, vein: 0.35, bump: 0.28, bf: 24, rv: 0.25 }],
];
function realMaterial(old, freq) {
  const n = (old.name || '').toLowerCase(), [, phys, sh] = PRESET.find(([re]) => re.test(n));
  const m = new THREE.MeshPhysicalMaterial(Object.assign({
    color: old.color ? old.color.clone() : new THREE.Color(0xffffff), metalness: 0, transparent: old.transparent, opacity: old.opacity,
    depthWrite: old.depthWrite, side: old.side, vertexColors: old.vertexColors, name: old.name, envMapIntensity: 1,
  }, phys));
  if (phys.sheenColor != null) m.sheenColor = new THREE.Color(phys.sheenColor);
  if (old.emissive) { m.emissive.copy(old.emissive); m.emissiveIntensity = old.emissiveIntensity; }
  if (old.transparent && old.opacity < 1) { m.specularIntensity = 1; m.depthWrite = false; }
  const u = { uRcmF: { value: freq }, uRcmMot: { value: sh.mot }, uRcmVein: { value: sh.vein }, uRcmBump: { value: sh.bump }, uRcmBF: { value: sh.bf }, uRcmRV: { value: sh.rv } };
  m.userData.rcm = u;
  m.onBeforeCompile = sp => {
    Object.assign(sp.uniforms, u);
    sp.vertexShader = 'varying vec3 vRcmP;\n' + sp.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\n vRcmP = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    sp.fragmentShader = NOISE + sp.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
        vec3 rcmP = vRcmP * uRcmF;
        float rcmM = rcmF(rcmP * 3.0);
        diffuseColor.rgb *= 1.0 + uRcmMot * (rcmM - 0.5) * 2.2;
        float rcmV = 1.0 - smoothstep(0.0, 0.045, abs(rcmF(rcmP * 2.2 + 7.3) - 0.5));
        rcmV *= smoothstep(0.35, 0.75, rcmF(rcmP * 1.3 + 3.1));
        diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(0.62, 0.36, 0.42), rcmV * uRcmVein);`)
      .replace('#include <roughnessmap_fragment>', `#include <roughnessmap_fragment>
        roughnessFactor = clamp(roughnessFactor * (1.0 + uRcmRV * (rcmF(rcmP * 9.0 + 2.0) - 0.5) * 2.0), 0.04, 1.0);`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
        if (uRcmBump > 0.0) {
          float rcmBf = uRcmF * uRcmBF;
          float rcmHt = uRcmBump * (rcmF(vRcmP * rcmBf) + 0.35 * rcmN(vRcmP * rcmBf * 4.1)) / rcmBf;
          vec3 rcmDx = dFdx(-vViewPosition), rcmDy = dFdy(-vViewPosition);
          float rcmHx = dFdx(rcmHt), rcmHy = dFdy(rcmHt);
          vec3 rcmR1 = cross(rcmDy, normal), rcmR2 = cross(normal, rcmDx);
          float rcmDet = dot(rcmDx, rcmR1);
          vec3 rcmG = sign(rcmDet) * (rcmHx * rcmR1 + rcmHy * rcmR2);
          normal = normalize(abs(rcmDet) * normal - rcmG);
        }`);
  };
  m.customProgramCacheKey = () => 'rcm-real';
  return m;
}
// Swap every standard material in a model for its realistic version; freq sets the grain size to the model's size.
function realize(root, radius) {
  const freq = 4 / Math.max(radius, 0.01), done = new Map();
  root.traverse(o => {
    if (!o.isMesh || o.isInstancedMesh || !o.material) return;
    const one = x => {
      if (!x.isMeshStandardMaterial) return x;
      // Textured (photoreal) model files keep their own maps; only the plain-color ones get the shader-made detail.
      if (x.isMeshPhysicalMaterial || x.map || x.normalMap || x.roughnessMap) return x;
      if (!done.has(x)) done.set(x, realMaterial(x, freq));
      return done.get(x);
    };
    const was = o.material; o.material = Array.isArray(was) ? was.map(one) : one(was);
    const solid = !(Array.isArray(o.material) ? o.material[0] : o.material).transparent;
    o.castShadow = solid; o.receiveShadow = true;
  });
  done.forEach((n, x) => x.dispose());
}

/* ---------- small geometry helpers ---------- */
function mat(color, o = {}) {
  const t = o.op != null && o.op < 1;
  return new THREE.MeshStandardMaterial({
    color, roughness: o.r != null ? o.r : 0.55, metalness: 0, transparent: t, opacity: t ? o.op : 1,
    depthWrite: !t || o.op > 0.6, side: o.side || THREE.FrontSide, emissive: 0x000000,
  });
}
function mesh(geo, color, o) { const m = new THREE.Mesh(geo, mat(color, o)); return m; }
function curve(pts, closed) {
  return new THREE.CatmullRomCurve3(pts.map(p => (p.isVector3 ? p : V3(p[0], p[1], p[2]))), !!closed, 'centripetal');
}
// A tube along points; r0 -> r1 tapers the radius from start to end.
function tube(pts, r0, color, o = {}) {
  const cv = pts.isCurve ? pts : curve(pts, o.closed);
  const seg = o.seg || 96, rs = o.rs || 16, r1 = o.r1 != null ? o.r1 : r0;
  const g = new THREE.TubeGeometry(cv, seg, 1, rs, !!o.closed);
  const p = g.attributes.position, n = g.attributes.normal, c = V3();
  for (let i = 0; i <= seg; i++) {
    const t = i / seg, rad = r0 + (r1 - r0) * (o.ease ? o.ease(t) : t);
    cv.getPointAt(Math.min(t, 1), c);
    for (let j = 0; j <= rs; j++) {
      const k = i * (rs + 1) + j;
      p.setXYZ(k, c.x + n.getX(k) * rad, c.y + n.getY(k) * rad, c.z + n.getZ(k) * rad);
    }
  }
  p.needsUpdate = true; g.computeVertexNormals();
  const m = mesh(g, color, o); m.userData.curve = cv; return m;
}
function ball(r, color, pos, o = {}) {
  const m = mesh(new THREE.SphereGeometry(r, o.w || 32, o.h || 24), color, o);
  if (pos) m.position.copy(pos.isVector3 ? pos : V3(...pos));
  if (o.scale) m.scale.set(...o.scale);
  return m;
}
function cyl(rTop, rBot, h, color, o = {}) { return mesh(new THREE.CylinderGeometry(rTop, rBot, h, o.rs || 32, 1, !!o.open), color, o); }
// Orient an object (built along +y) from point a to point b.
function between(obj, a, b) {
  const d = V3().subVectors(b, a); obj.position.copy(a).addScaledVector(d, 0.5);
  obj.quaternion.setFromUnitVectors(V3(0, 1, 0), d.clone().normalize()); return obj;
}

/* ---------- kidney shape (one function for the 3D surface and the 2D coronal outline) ---------- */
// s = +1: hilum on +x; s = -1: hilum on -x.
function kshape(nx, ny, nz, s) {
  const m = Math.max(0, nx * s);
  const dent = 0.42 * Math.exp(-(ny * ny) / 0.09) * Math.pow(m, 1.5);
  const taper = 1 - 0.06 * ny;
  return [0.62 * nx * taper * (1 - dent), ny, 0.36 * nz * (1 - 0.35 * dent)];
}
function kidneyGeo(s, half) { // half: 'back' (z<=0), 'front' (z>=0) or undefined (whole)
  const start = half === 'back' ? Math.PI : 0, len = half ? Math.PI : Math.PI * 2;
  const g = new THREE.SphereGeometry(1, 96, 72, start, len);
  const p = g.attributes.position;
  for (let i = 0; i < p.count; i++) { const q = kshape(p.getX(i), p.getY(i), p.getZ(i), s); p.setXYZ(i, q[0], q[1], q[2]); }
  g.computeVertexNormals(); return g;
}
function kOutline(s, n = 180) {
  const pts = [];
  for (let i = 0; i < n; i++) { const t = (i / n) * Math.PI * 2, q = kshape(Math.cos(t), Math.sin(t), 0, s); pts.push(new THREE.Vector2(q[0], q[1])); }
  return pts;
}
function kidney(s, color, o = {}) { return mesh(kidneyGeo(s), color != null ? color : C.capsule, o); }

/* ---------- flowing particles along curves ---------- */
function flow(curves, o = {}) {
  const n = o.count || 40, g = new THREE.SphereGeometry(o.size || 0.03, 10, 8);
  const im = new THREE.InstancedMesh(g, new THREE.MeshStandardMaterial({ color: o.color || 0xffffff, roughness: 0.4, emissive: o.color || 0xffffff, emissiveIntensity: 0.25 }), n);
  im.userData.noPick = true;
  const st = []; const lens = curves.map(c => c.getLength());
  for (let i = 0; i < n; i++) st.push({ c: i % curves.length, t: Math.random() });
  const m4 = new THREE.Matrix4(), p = V3();
  function place() {
    for (let i = 0; i < n; i++) { curves[st[i].c].getPointAt(st[i].t, p); m4.makeTranslation(p.x, p.y, p.z); im.setMatrixAt(i, m4); }
    im.instanceMatrix.needsUpdate = true;
  }
  place();
  im.userData.update = function (dt, k) {
    const sp = (o.speed || 0.5) * (k == null ? 1 : k);
    for (let i = 0; i < n; i++) { st[i].t += (sp * dt) / lens[st[i].c]; if (st[i].t >= 1) st[i].t -= 1; }
    place();
  };
  return im;
}

/* =====================================================================================================
   MODELS. Each: id, set, title, short, plain (patient words), points (teaching), view, build(api).
   build() adds meshes to api.root, registers parts with api.part(mesh|null, name, gloss, anchor) and may
   register toggles with api.toggle(key, label, on, fn) and animations with api.anim(fn).
   ===================================================================================================== */
const MODELS = [];

/* ---- 1. Kidney coronal cut section ---- */
MODELS.push({
  id: 'kidney-section', set: 'Kidney anatomy', title: 'Kidney: coronal cut section',
  short: 'Cortex, medulla, calyces, pelvis and blood supply',
  plain: 'The kidney cut open like a bean split lengthwise. The outer layer (cortex) holds the filters; the darker triangles (pyramids) hold the long tubes that concentrate urine. Urine drips from the pyramid tips into cups (calyces), collects in the funnel (pelvis) and leaves through the ureter.',
  points: [
    'Left kidney viewed from the front: the hilum faces the spine (medially), the convex border faces outward.',
    'Cortex (outer 1 to 1.5 cm) holds the glomeruli; renal columns are cortex reaching down between the pyramids.',
    'Medullary pyramids point their apex (papilla) inward; each papilla drains into a minor calyx.',
    'Minor calyces join into major calyces, then the renal pelvis, which leaves at the hilum as the ureter.',
    'Arcuate vessels run along the corticomedullary junction at the pyramid bases; interlobar vessels run in the columns.',
  ],
  view: { pos: [0.4, 0.2, 3.9], target: [-0.1, 0, 0] },
  build(api) {
    const s = -1, R = api.root;
    const back = mesh(kidneyGeo(s, 'back'), C.capsule, { side: THREE.DoubleSide, r: 0.7 }); R.add(back);
    const front = mesh(kidneyGeo(s, 'front'), C.capsule, { r: 0.6 }); front.visible = false; R.add(front);
    const outline = kOutline(s);
    const cortex = mesh(new THREE.ShapeGeometry(new THREE.Shape(outline)), C.cortex, { side: THREE.DoubleSide });
    cortex.position.z = 0.002; R.add(cortex);
    const Cn = new THREE.Vector2(-0.06, 0);           // sinus center
    const angs = [-128, -92, -58, -22, 22, 58, 92, 128].map(d => (d * Math.PI) / 180);
    const at = (t) => { const q = kshape(Math.cos(t), Math.sin(t), 0, s); return new THREE.Vector2(q[0], q[1]); };
    const pyr = [], apexes = [], stria = [];
    const medMat = mat(C.medulla, { side: THREE.DoubleSide });
    angs.forEach((t, i) => {
      const P = at(t), d = P.clone().sub(Cn), L = d.length(), u = d.clone().normalize(), w = new THREE.Vector2(-u.y, u.x);
      const B = Cn.clone().add(d.clone().multiplyScalar(0.84)), A = Cn.clone().add(d.clone().multiplyScalar(0.42));
      const hw = 0.13 * L, b1 = B.clone().add(w.clone().multiplyScalar(hw)), b2 = B.clone().sub(w.clone().multiplyScalar(hw));
      const sh = new THREE.Shape(); sh.moveTo(A.x, A.y); sh.lineTo(b1.x, b1.y);
      const cp = Cn.clone().add(d.clone().multiplyScalar(0.9)); sh.quadraticCurveTo(cp.x, cp.y, b2.x, b2.y); sh.lineTo(A.x, A.y);
      const m = new THREE.Mesh(new THREE.ShapeGeometry(sh), medMat); m.position.z = 0.004; R.add(m); pyr.push(m); apexes.push(A);
      for (let k = 1; k < 6; k++) { // striations (straight tubules and vasa recta)
        const f = -1 + (2 * k) / 6, e = B.clone().add(w.clone().multiplyScalar(hw * f * 0.92));
        stria.push(A.x + (e.x - A.x) * 0.12, A.y + (e.y - A.y) * 0.12, 0.006, e.x, e.y, 0.006);
      }
      pyr[i].userData.B = B; pyr[i].userData.u = u; pyr[i].userData.L = L;
    });
    const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.Float32BufferAttribute(stria, 3));
    const sl = new THREE.LineSegments(sg, new THREE.LineBasicMaterial({ color: C.stria, transparent: true, opacity: 0.55 })); sl.userData.noPick = true; R.add(sl);
    const sinus = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(new THREE.EllipseCurve(-0.2, 0, 0.2, 0.36).getPoints(64))), mat(C.fat, { side: THREE.DoubleSide }));
    sinus.position.z = 0.003; R.add(sinus);
    // collecting system: minor calyx cups at each papilla -> major calyces -> pelvis -> ureter
    const H = V3(-0.42, -0.04, 0.03), pelvisC = V3(-0.24, -0.02, 0.04), Mu = V3(-0.14, 0.28, 0.04), Ml = V3(-0.14, -0.3, 0.04);
    const cal = new THREE.Group(); R.add(cal); const calyces = [];
    apexes.forEach((A, i) => {
      const u = pyr[i].userData.u, tip = V3(A.x - u.x * 0.035, A.y - u.y * 0.035, 0.04);
      const cup = cyl(0.052, 0.024, 0.06, C.calyx, { open: true, side: THREE.DoubleSide });
      between(cup, V3(tip.x - u.x * 0.07, tip.y - u.y * 0.07, 0.04), tip); cal.add(cup); calyces.push(cup);
      const M = A.y > 0.02 ? Mu : A.y < -0.02 ? Ml : pelvisC;
      cal.add(tube([tip.clone().addScaledVector(V3(u.x, u.y, 0), -0.06), M], 0.03, C.calyx, { r1: 0.045, seg: 24, rs: 10 }));
    });
    const majU = tube([Mu, V3(-0.2, 0.12, 0.04), pelvisC], 0.05, C.calyx, { r1: 0.08, seg: 32 }); cal.add(majU);
    const majL = tube([Ml, V3(-0.2, -0.14, 0.04), pelvisC], 0.05, C.calyx, { r1: 0.08, seg: 32 }); cal.add(majL);
    const pelvis = tube([pelvisC, V3(-0.34, -0.06, 0.035), H, V3(-0.5, -0.2, 0.03)], 0.12, C.calyx, { r1: 0.055, seg: 48 }); cal.add(pelvis);
    const ureter = tube([V3(-0.5, -0.2, 0.03), V3(-0.56, -0.5, 0.0), V3(-0.55, -1.05, -0.02), V3(-0.5, -1.6, -0.02)], 0.055, C.ureter, { r1: 0.045 }); R.add(ureter);
    // vessels: renal artery and vein at the hilum, interlobar in the columns, arcuate along the pyramid bases
    const ves = new THREE.Group(); R.add(ves);
    const artIn = tube([V3(-1.45, 0.1, 0.07), V3(-0.8, 0.08, 0.07), V3(-0.4, 0.06, 0.07)], 0.06, C.artery); ves.add(artIn);
    const veinIn = tube([V3(-1.45, -0.04, 0.11), V3(-0.8, -0.02, 0.11), V3(-0.4, 0.0, 0.1)], 0.075, C.vein); ves.add(veinIn);
    const arcs = [], inter = [];
    for (let i = 0; i < angs.length; i++) {
      const B = pyr[i].userData.B, u = pyr[i].userData.u, L = pyr[i].userData.L, w = V3(-u.y, u.x, 0);
      const hw = 0.13 * L;
      const a1 = V3(B.x + w.x * hw, B.y + w.y * hw, 0.03), a2 = V3(B.x - w.x * hw, B.y - w.y * hw, 0.03);
      const mid = V3(B.x + u.x * 0.03, B.y + u.y * 0.03, 0.03);
      const arc = tube([a1, mid, a2], 0.016, C.artery, { seg: 24, rs: 8 }); ves.add(arc); arcs.push(arc);
      if (i < angs.length - 1) { // interlobar artery in the column between pyramid i and i+1
        const tm = (angs[i] + angs[i + 1]) / 2, P = at(tm), d = P.clone().sub(Cn);
        const p0 = V3(Cn.x + d.x * 0.36, Cn.y + d.y * 0.36, 0.03), p1 = V3(Cn.x + d.x * 0.86, Cn.y + d.y * 0.86, 0.03);
        const il = tube([V3(-0.36, 0.05, 0.05), p0, p1], 0.02, C.artery, { r1: 0.014, seg: 32, rs: 8 }); ves.add(il); inter.push(il);
        for (let k = -1; k <= 1; k += 2) { // interlobular branches toward the capsule
          const q = d.clone().normalize(), w2 = V3(-q.y, q.x, 0);
          const s0 = V3(p1.x + w2.x * 0.03 * k, p1.y + w2.y * 0.03 * k, 0.03);
          ves.add(tube([s0, V3(Cn.x + d.x * 0.97 + w2.x * 0.04 * k, Cn.y + d.y * 0.97 + w2.y * 0.04 * k, 0.03)], 0.008, C.artery, { seg: 8, rs: 6 }));
        }
      }
    }
    api.part(front, 'Renal capsule', 'Thin, tough fibrous coat around the kidney.', V3(0.55, 0.62, 0.05), back);
    api.part(cortex, 'Renal cortex', 'Outer layer, about 1 to 1.5 cm thick: holds the glomeruli (the filters) and the convoluted tubules.', V3(0.5, -0.25, 0.01));
    api.part(pyr[2], 'Medullary pyramid', 'Cone of straight tubules and vessels (striped look). Concentrates the urine.', V3(0.3, -0.42, 0.01));
    api.part(cortex, 'Renal column', 'Cortex reaching down between two pyramids; the interlobar vessels run here.', at(0).clone().multiplyScalar(0.62).toArray().concat([0.01]).reduce((v, x, i) => (i === 0 ? V3(x, 0, 0) : (i === 1 ? (v.y = x, v) : (v.z = x, v))), null));
    api.part(calyces[3], 'Papilla and minor calyx', 'The pyramid tip (papilla) drips urine into a cup-shaped minor calyx.', V3(apexes[3].x, apexes[3].y, 0.06));
    api.part(majU, 'Major calyx', 'Two or three minor calyces join to form a major calyx.', Mu.clone().add(V3(0.0, 0.05, 0.03)));
    api.part(pelvis, 'Renal pelvis', 'Funnel that collects urine and leaves the kidney at the hilum, medially.', V3(-0.32, -0.08, 0.1));
    api.part(ureter, 'Ureter', 'Muscular tube carrying urine to the bladder by peristalsis.', V3(-0.55, -1.0, 0));
    api.part(sinus, 'Renal sinus fat', 'Fat around the calyces, pelvis and vessels inside the kidney.', V3(-0.24, -0.3, 0.01));
    api.part(artIn, 'Renal artery', 'Brings about a fifth of the cardiac output to the kidneys.', V3(-1.1, 0.12, 0.08));
    api.part(veinIn, 'Renal vein', 'Returns blood to the inferior vena cava; it lies in front of the artery at the hilum.', V3(-1.1, -0.06, 0.13));
    api.part(arcs[5], 'Arcuate artery', 'Arches along the pyramid base, at the junction of cortex and medulla.', arcs[5].userData.curve.getPointAt(0.5));
    api.part(inter[1], 'Interlobar artery', 'Runs in a renal column between pyramids toward the cortex.', inter[1].userData.curve.getPointAt(0.55));
    api.part(back, 'Hilum', 'Notch on the medial border where the vein, artery and pelvis enter and leave.', V3(-0.4, 0.2, 0.02));
    api.toggle('cut', 'Cut open', true, on => { front.visible = !on; [cortex, sinus, sl, cal, ves].concat(pyr).forEach(m => (m.visible = on)); });
    api.toggle('vessels', 'Blood vessels', true, on => { ves.visible = on; });
  },
});

/* ---- 2. Hilum: vein, artery, ureter (VAU) and the fat and fascia around the kidney ---- */
MODELS.push({
  id: 'kidney-hilum', set: 'Kidney anatomy', title: 'Kidney hilum: vein, artery, pelvis',
  short: 'Front-to-back order at the hilum, perirenal fat and Gerota fascia',
  plain: 'Three tubes enter or leave each kidney at the notch facing the spine: the vein in front, the artery in the middle and the urine funnel (pelvis) at the back. Memory aid: V-A-U, front to back.',
  points: [
    'At the hilum, from front to back: renal vein, renal artery, renal pelvis and ureter (VAU).',
    'Arteries have a thick muscular wall; veins are wider and thin-walled; the ureter is a narrow muscular tube.',
    'Perirenal fat and Gerota (renal) fascia enclose the kidney and the adrenal gland.',
    'The upper pole sits more medial and more posterior than the lower pole.',
    'Surgeons control the artery before the vein in nephrectomy; the ureter is divided last.',
  ],
  view: { pos: [-2.6, 0.5, 2.9], target: [-0.3, -0.1, 0] },
  build(api) {
    const R = api.root, s = -1;
    const k = kidney(s); R.add(k);
    const vein = tube([V3(-0.34, 0.06, 0.2), V3(-0.8, 0.1, 0.24), V3(-1.6, 0.18, 0.26)], 0.11, C.vein); R.add(vein);
    const art = tube([V3(-0.34, 0.1, 0.03), V3(-0.8, 0.16, 0.02), V3(-1.6, 0.26, 0.0)], 0.075, C.artery); R.add(art);
    const art2 = tube([V3(-0.34, 0.1, 0.03), V3(-0.3, 0.32, 0.08)], 0.04, C.artery, { seg: 16 }); R.add(art2);
    const pel = tube([V3(-0.28, -0.06, -0.12), V3(-0.46, -0.16, -0.17), V3(-0.55, -0.4, -0.2)], 0.12, C.calyx, { r1: 0.06, seg: 48 }); R.add(pel);
    const ur = tube([V3(-0.55, -0.4, -0.2), V3(-0.6, -0.9, -0.22), V3(-0.55, -1.7, -0.2)], 0.055, C.ureter, { r1: 0.045 }); R.add(ur);
    const fat = mesh(new THREE.SphereGeometry(1, 48, 36), C.fat, { op: 0.22 }); fat.scale.set(0.95, 1.35, 0.7); fat.position.set(0.02, 0.08, 0); fat.renderOrder = 2; R.add(fat);
    const fas = mesh(new THREE.SphereGeometry(1, 48, 36), 0xbfc8d6, { op: 0.12, side: THREE.DoubleSide }); fas.scale.set(1.05, 1.5, 0.8); fas.position.set(0.02, 0.15, 0); fas.renderOrder = 3; R.add(fas);
    const adr = mesh(new THREE.ConeGeometry(0.28, 0.3, 24), C.adrenal, { r: 0.7 }); adr.position.set(-0.08, 1.1, -0.02); adr.rotation.z = 0.35; adr.scale.set(1, 1, 0.45); R.add(adr);
    api.part(vein, 'Renal vein (front)', 'Widest, thin-walled, and the most anterior structure at the hilum.', V3(-1.2, 0.15, 0.36));
    api.part(art, 'Renal artery (middle)', 'Thick muscular wall, round lumen; lies behind the vein.', V3(-1.2, 0.22, 0.02));
    api.part(pel, 'Renal pelvis (back)', 'The most posterior structure at the hilum.', V3(-0.48, -0.17, -0.3));
    api.part(ur, 'Ureter', 'Leaves the pelvis and runs down on the psoas muscle to the bladder.', V3(-0.6, -1.2, -0.22));
    api.part(k, 'Hilum', 'Medial notch of the kidney, facing the spine.', V3(-0.34, -0.25, 0.1));
    api.part(k, 'Upper and lower poles', 'Upper pole is more medial and posterior; the lower pole is more lateral and anterior.', V3(0.1, 0.95, 0.15));
    api.part(adr, 'Adrenal gland', 'Sits on the upper pole, inside Gerota fascia.', V3(-0.08, 1.2, 0.1));
    api.part(fat, 'Perirenal fat', 'Cushioning fat around the kidney.', V3(0.6, -0.5, 0.35));
    api.part(fas, 'Gerota (renal) fascia', 'Envelope around the kidney, adrenal and perirenal fat.', V3(0.9, 0.7, 0.3));
    api.toggle('wraps', 'Fat and fascia', false, on => { fat.visible = fas.visible = on; });
  },
});

/* ---- 3. Kidneys in the retroperitoneum ---- */
MODELS.push({
  id: 'retroperitoneum', set: 'Kidney anatomy', title: 'Kidneys in the body (retroperitoneum)',
  short: 'Spine, aorta, IVC, liver, adrenals and ureters',
  plain: 'The kidneys sit high in the back of the belly, on each side of the spine, behind the lining of the abdomen. The right kidney sits a little lower because the liver is above it.',
  points: [
    'Front view: the patient\'s right kidney is on the image left. It sits lower than the left because of the liver.',
    'The kidneys span roughly T12 to L3; upper poles tilt medially and backward.',
    'The aorta lies just left of midline, the inferior vena cava (IVC) to the right.',
    'The long left renal vein crosses in front of the aorta; the right renal artery passes behind the IVC.',
    'Each ureter runs down on the psoas muscle and crosses the iliac vessels at the pelvic brim.',
  ],
  view: { pos: [0, 0.3, 6.6], target: [0, 0.15, 0] },
  build(api) {
    const R = api.root;
    const spine = new THREE.Group(); R.add(spine); const verts = [];
    const lv = ['T11', 'T12', 'L1', 'L2', 'L3', 'L4', 'L5'];
    lv.forEach((n, i) => {
      const y = 1.75 - i * 0.42, v = cyl(0.27, 0.27, 0.3, C.bone, { r: 0.8 }); v.position.set(0, y, -0.55); spine.add(v); verts.push([n, y]);
      const sp = mesh(new THREE.BoxGeometry(0.12, 0.2, 0.5), C.bone, { r: 0.8 }); sp.position.set(0, y, -1.0); spine.add(sp);
      if (i < lv.length - 1) { const d = cyl(0.26, 0.26, 0.1, 0xc9d3dd); d.position.set(0, y - 0.21, -0.55); spine.add(d); }
    });
    const psoasL = tube([V3(0.32, 1.0, -0.6), V3(0.55, -0.5, -0.45), V3(0.85, -1.4, -0.2)], 0.16, C.muscle, { r1: 0.24 }); R.add(psoasL);
    const psoasR = tube([V3(-0.32, 1.0, -0.6), V3(-0.55, -0.5, -0.45), V3(-0.85, -1.4, -0.2)], 0.16, C.muscle, { r1: 0.24 }); R.add(psoasR);
    const place = (k, x, y, side) => { k.scale.setScalar(0.62); k.position.set(x, y, -0.25); k.rotation.set(-0.25, side * 0.5, side * 0.25); };
    const kL = kidney(-1); place(kL, 1.0, 0.75, 1); R.add(kL);     // patient left (image right), hilum faces -x
    const kR = kidney(1); place(kR, -1.0, 0.45, -1); R.add(kR);    // patient right (image left), hilum faces +x
    const aorta = tube([V3(0.15, 2.5, -0.15), V3(0.16, 0.5, -0.15), V3(0.12, -1.1, -0.12)], 0.13, C.artery); R.add(aorta);
    const ilL = tube([V3(0.12, -1.1, -0.12), V3(0.5, -1.6, -0.05), V3(0.75, -2.1, 0.05)], 0.09, C.artery); R.add(ilL);
    const ilR = tube([V3(0.12, -1.1, -0.12), V3(-0.3, -1.6, -0.05), V3(-0.6, -2.1, 0.05)], 0.09, C.artery); R.add(ilR);
    const ivc = tube([V3(-0.35, 2.5, -0.1), V3(-0.33, 0.5, -0.08), V3(-0.25, -1.2, -0.05)], 0.15, C.vein); R.add(ivc);
    const hL = V3(0.78, 0.72, -0.2), hR = V3(-0.78, 0.45, -0.2);
    const raL = tube([V3(0.2, 0.75, -0.18), V3(0.5, 0.74, -0.22), hL], 0.05, C.artery, { seg: 32 }); R.add(raL);
    const raR = tube([V3(0.08, 0.72, -0.2), V3(-0.33, 0.62, -0.3), hR], 0.05, C.artery, { seg: 32 }); R.add(raR); // behind the IVC
    const rvL = tube([hL.clone().add(V3(0, -0.04, 0.12)), V3(0.45, 0.66, 0.08), V3(0.15, 0.62, 0.08), V3(-0.25, 0.6, -0.06)], 0.065, C.vein, { seg: 48 }); R.add(rvL); // in front of the aorta
    const rvR = tube([hR.clone().add(V3(0, -0.04, 0.1)), V3(-0.5, 0.4, -0.04), V3(-0.38, 0.42, -0.06)], 0.07, C.vein, { seg: 24 }); R.add(rvR);
    const urL = tube([V3(0.74, 0.5, -0.24), V3(0.62, -0.4, -0.3), V3(0.58, -1.55, 0.06), V3(0.35, -2.3, 0.35)], 0.04, C.ureter); R.add(urL);
    const urR = tube([V3(-0.74, 0.22, -0.24), V3(-0.62, -0.5, -0.3), V3(-0.42, -1.55, 0.06), V3(-0.25, -2.3, 0.35)], 0.04, C.ureter); R.add(urR);
    const adrL = mesh(new THREE.ConeGeometry(0.2, 0.24, 20), C.adrenal, { r: 0.7 }); adrL.position.set(0.85, 1.42, -0.3); adrL.rotation.z = 0.4; adrL.scale.set(1, 1, 0.45); R.add(adrL);
    const adrR = mesh(new THREE.ConeGeometry(0.2, 0.24, 20), C.adrenal, { r: 0.7 }); adrR.position.set(-0.85, 1.12, -0.3); adrR.rotation.z = -0.4; adrR.scale.set(1, 1, 0.45); R.add(adrR);
    const liver = ball(1, C.liver, [-1.0, 1.85, 0.1], { op: 0.28, scale: [1.1, 0.45, 0.8] }); liver.renderOrder = 3; R.add(liver);
    const spleen = ball(1, 0x7a3550, [1.45, 1.55, -0.35], { op: 0.45, scale: [0.28, 0.42, 0.2] }); R.add(spleen);
    api.part(kR, 'Right kidney', 'On the image left in this front view; lower than the left because of the liver.', V3(-1.25, 0.25, 0.0));
    api.part(kL, 'Left kidney', 'Higher; its upper pole reaches the 11th to 12th rib level.', V3(1.25, 0.6, 0.0));
    api.part(liver, 'Liver', 'Sits above the right kidney and pushes it down.', V3(-1.2, 1.9, 0.6));
    api.part(aorta, 'Abdominal aorta', 'Just left of midline; gives the renal arteries at about L1 to L2.', V3(0.18, 1.6, 0.0));
    api.part(ivc, 'Inferior vena cava', 'Right of midline; receives both renal veins.', V3(-0.35, 1.6, 0.05));
    api.part(rvL, 'Left renal vein', 'Long; crosses in front of the aorta (it can be squeezed between the aorta and the superior mesenteric artery).', V3(0.15, 0.62, 0.15));
    api.part(raR, 'Right renal artery', 'Passes behind the IVC to reach the right kidney.', V3(-0.55, 0.57, -0.3));
    api.part(adrL, 'Adrenal glands', 'Cap the upper poles; they make aldosterone, cortisol and adrenaline.', V3(0.85, 1.55, -0.2));
    api.part(psoasL, 'Psoas muscle', 'The kidneys and ureters lie on it.', V3(0.62, -0.7, -0.35));
    api.part(urR, 'Ureters', 'Run down on the psoas and cross the iliac vessels at the pelvic brim.', V3(-0.5, -1.5, 0.08));
    api.part(spine, 'Spine (T11 to L5)', 'The kidneys span about T12 to L3.', V3(0, -0.7, -0.35));
    api.toggle('liver', 'Liver and spleen', true, on => { liver.visible = spleen.visible = on; });
  },
});

/* ---- 4. Nephron ---- */
MODELS.push({
  id: 'nephron', set: 'Microanatomy', title: 'The nephron, segment by segment',
  short: 'Glomerulus to collecting duct, with filtrate flowing',
  plain: 'Each kidney has about a million tiny units called nephrons. The ball of blood vessels (glomerulus) filters the blood; the long tube that follows takes back what the body needs and leaves the waste as urine.',
  points: [
    'The glomeruli filter about 180 liters of plasma a day; about 1 to 2 liters leave as urine.',
    'Proximal tubule: takes back about two-thirds of filtered salt and water, nearly all glucose (the SGLT2 inhibitor target) and most bicarbonate.',
    'Thick ascending limb: NKCC2 takes back about a quarter of filtered sodium but no water (loop diuretic target), diluting the urine.',
    'Distal convoluted tubule: NCC fine-tunes sodium (thiazide target), calcium and magnesium.',
    'Collecting duct: aldosterone (ENaC, potassium secretion) and vasopressin (aquaporin-2) set the final salt and water.',
  ],
  view: { pos: [0.2, -0.1, 6.4], target: [0, -0.2, 0] },
  build(api) {
    const R = api.root;
    const band = (y0, y1, color, op) => { const m = mesh(new THREE.PlaneGeometry(4.4, y1 - y0), color, { op, side: THREE.DoubleSide }); m.position.set(0, (y0 + y1) / 2, -0.7); m.userData.noPick = true; R.add(m); return m; };
    band(0.3, 2.5, 0xe9b8a8, 0.45); band(-1.0, 0.3, 0xc98a8a, 0.4); band(-2.7, -1.0, 0xb07474, 0.4);
    const G = V3(-1.1, 1.75, 0);
    const caps = ball(0.36, 0xd7e3ea, G, { op: 0.35 }); caps.renderOrder = 2; R.add(caps);
    const tuft = new THREE.Group(); tuft.position.copy(G); R.add(tuft);
    for (let i = 0; i < 9; i++) { const a = (i / 9) * Math.PI * 2; tuft.add(ball(0.11, C.artery, [Math.cos(a) * 0.14, Math.sin(a) * 0.12, Math.sin(a * 2) * 0.08])); }
    const aff = tube([V3(-1.7, 2.35, 0.05), V3(-1.25, 2.05, 0.02), V3(-1.12, 1.92, 0)], 0.05, C.artery, { seg: 24 }); R.add(aff);
    const eff = tube([V3(-1.02, 1.92, 0), V3(-0.85, 2.15, -0.05), V3(-0.6, 2.4, -0.1)], 0.035, C.artery, { seg: 24 }); R.add(eff);
    const pctPts = [V3(-0.88, 1.5, 0)];
    for (let i = 1; i <= 14; i++) { const t = i / 14; pctPts.push(V3(-0.75 + t * 0.55 + 0.18 * Math.sin(t * 9), 1.55 + 0.25 * Math.cos(t * 7) - t * 0.35, 0.18 * Math.sin(t * 6))); }
    pctPts.push(V3(-0.15, 0.85, 0), V3(-0.2, 0.3, 0));
    const pct = tube(pctPts, 0.07, C.pct, { seg: 220 }); R.add(pct);
    const dtl = tube([V3(-0.2, 0.3, 0), V3(-0.22, -1.0, 0), V3(-0.22, -2.05, 0)], 0.035, C.thin, { seg: 60 }); R.add(dtl);
    const bend = tube([V3(-0.22, -2.05, 0), V3(-0.16, -2.3, 0), V3(-0.04, -2.3, 0), V3(0.02, -2.05, 0)], 0.035, C.thin, { seg: 30 }); R.add(bend);
    const atl = tube([V3(0.02, -2.05, 0), V3(0.03, -1.4, 0), V3(0.04, -0.95, 0)], 0.035, C.thin, { seg: 30 }); R.add(atl);
    const tal = tube([V3(0.04, -0.95, 0), V3(0.05, 0.4, 0), V3(-0.25, 1.4, 0.15), V3(-0.72, 1.98, 0.2)], 0.06, C.tal, { seg: 120 }); R.add(tal);
    const md = ball(0.075, 0x135a62, [-0.74, 1.99, 0.21], { scale: [1.4, 0.8, 0.8] }); R.add(md);
    const dctPts = [V3(-0.72, 1.98, 0.2)];
    for (let i = 1; i <= 10; i++) { const t = i / 10; dctPts.push(V3(-0.5 + t * 1.15 + 0.12 * Math.sin(t * 8), 2.0 + 0.18 * Math.sin(t * 7), 0.15 * Math.cos(t * 6))); }
    dctPts.push(V3(0.85, 1.85, 0));
    const dct = tube(dctPts, 0.055, C.dct, { seg: 160 }); R.add(dct);
    const cd = tube([V3(0.85, 1.85, 0), V3(1.05, 1.5, 0), V3(1.1, 0, 0), V3(1.12, -2.45, 0)], 0.075, C.cd, { r1: 0.1, seg: 80 }); R.add(cd);
    const cd2 = tube([V3(1.7, 2.3, -0.2), V3(1.5, 1.4, -0.1), V3(1.12, 0.6, 0)], 0.06, C.cd, { seg: 40 }); R.add(cd2); // another nephron joining
    const all = [pct, dtl, bend, atl, tal, dct, cd].map(m => m.userData.curve);
    const path = new THREE.CurvePath(); all.forEach(c => path.add(c));
    const fl = flow([{ getPointAt: (t, p) => p.copy(path.getPointAt(t)), getLength: () => path.getLength() }], { count: 70, speed: 0.55, size: 0.028, color: 0xfff3b0 });
    R.add(fl); api.anim((dt, k) => fl.userData.update(dt, k));
    api.part(tuft, 'Glomerulus', 'A knot of capillaries that filters plasma into Bowman capsule (about 180 L a day from both kidneys).', G.clone().add(V3(0, 0.05, 0.3)));
    api.part(caps, 'Bowman capsule', 'Cup around the glomerulus that collects the filtrate.', G.clone().add(V3(-0.3, -0.2, 0.15)));
    api.part(aff, 'Afferent arteriole', 'Brings blood into the glomerulus; wider than the efferent.', V3(-1.45, 2.2, 0.08));
    api.part(eff, 'Efferent arteriole', 'Carries blood out; its narrowing keeps filtration pressure up.', V3(-0.8, 2.2, 0));
    api.part(pct, 'Proximal convoluted tubule', 'Takes back about two-thirds of salt and water, nearly all glucose (SGLT2) and most bicarbonate.', V3(-0.4, 1.35, 0.2));
    api.part(dtl, 'Descending thin limb', 'Water leaves into the salty medulla; salt stays in.', V3(-0.22, -0.9, 0.05));
    api.part(bend, 'Loop of Henle', 'Hairpin turn deep in the medulla; builds the salt gradient that lets urine be concentrated.', V3(-0.1, -2.3, 0.05));
    api.part(tal, 'Thick ascending limb', 'NKCC2 pumps out about a quarter of filtered sodium, no water. Loop diuretics block NKCC2.', V3(0.05, -0.2, 0.08));
    api.part(md, 'Macula densa', 'Senses salt reaching the distal tubule and signals the glomerulus and renin (tubuloglomerular feedback).', V3(-0.74, 2.05, 0.3));
    api.part(dct, 'Distal convoluted tubule', 'NCC fine-tunes sodium (thiazide target); also handles calcium and magnesium.', V3(0.3, 2.08, 0.15));
    api.part(cd, 'Collecting duct', 'Aldosterone adjusts sodium and potassium; vasopressin opens water channels (aquaporin-2) to concentrate urine.', V3(1.12, -0.8, 0.1));
    api.part(null, 'Cortex', 'Outer kidney: glomeruli and convoluted tubules.', V3(-1.85, 0.6, -0.6));
    api.part(null, 'Medulla', 'Inner kidney: loops and collecting ducts in a salty gradient.', V3(-1.85, -1.6, -0.6));
    api.toggle('flow', 'Show filtrate flow', true, on => { fl.visible = on; });
  },
});

/* ---- 5. Glomerulus ---- */
MODELS.push({
  id: 'glomerulus', set: 'Microanatomy', title: 'The glomerulus and its arterioles',
  short: 'Capillary tuft, Bowman capsule, juxtaglomerular apparatus',
  plain: 'A glomerulus is a tiny ball of looping blood vessels inside a cup. Blood pressure pushes water and small waste out of the loops into the cup; blood cells and protein stay in the blood.',
  points: [
    'Blood enters by the afferent arteriole and leaves by the narrower efferent arteriole; both sit at the vascular pole.',
    'Filtration pressure in the tuft depends on the tone of both arterioles: afferent dilation or efferent constriction raises it.',
    'Angiotensin II constricts the efferent arteriole; ACE inhibitors and ARBs relax it and lower glomerular pressure.',
    'SGLT2 inhibitors restore tubuloglomerular feedback, constricting the afferent arteriole.',
    'Filtrate collects in Bowman space and leaves at the urinary pole into the proximal tubule.',
  ],
  view: { pos: [0.6, 0.4, 4.2], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const caps = ball(1, 0xd7e3ea, [0, 0, 0], { op: 0.18, side: THREE.DoubleSide, w: 48, h: 36 }); caps.renderOrder = 4; R.add(caps);
    const vp = V3(0, 0.95, 0), ain = V3(-0.12, 0.92, 0), aout = V3(0.12, 0.92, 0);
    const aff = tube([V3(-1.6, 1.9, 0.2), V3(-0.7, 1.35, 0.1), ain], 0.12, C.artery, { r1: 0.1, seg: 48 }); R.add(aff);
    const eff = tube([aout, V3(0.6, 1.3, -0.1), V3(1.5, 1.8, -0.2)], 0.075, C.artery, { seg: 48 }); R.add(eff);
    const loops = [], rnd = (a) => (Math.sin(a * 12.9898) * 43758.5453) % 1;
    for (let i = 0; i < 11; i++) {
      const a = (i / 11) * Math.PI * 2, r = 0.45 + 0.2 * Math.abs(rnd(i + 1)), y = -0.35 + 0.5 * Math.abs(rnd(i + 7));
      const p1 = V3(Math.cos(a) * r, y + 0.25, Math.sin(a) * r), p2 = V3(Math.cos(a + 0.5) * (r + 0.1), y - 0.25, Math.sin(a + 0.5) * (r + 0.1));
      const lp = tube([ain, V3(Math.cos(a) * 0.25, 0.55, Math.sin(a) * 0.25), p1, p2, V3(Math.cos(a + 0.9) * 0.3, 0.5, Math.sin(a + 0.9) * 0.3), aout], 0.045, 0xc94b45, { seg: 64, rs: 10 });
      R.add(lp); loops.push(lp);
    }
    const mes = new THREE.Group(); R.add(mes);
    for (let i = 0; i < 6; i++) { const a = i; mes.add(ball(0.08, 0xd9c27a, [Math.cos(a) * 0.15, 0.25 + Math.sin(a) * 0.08, Math.sin(a) * 0.15])); }
    const podo = new THREE.Group(); R.add(podo);
    loops.forEach((lp, i) => { for (let k = 0; k < 2; k++) { const p = lp.userData.curve.getPointAt(0.35 + 0.3 * k); podo.add(ball(0.055, C.podo, p.clone().multiplyScalar(1.08), { scale: [1.2, 0.8, 1] })); } });
    const pt = tube([V3(0, -0.98, 0), V3(0.1, -1.4, 0.1), V3(0.6, -1.9, 0.2), V3(1.4, -2.1, 0.1)], 0.16, C.pct, { r1: 0.13, seg: 64 }); R.add(pt);
    const talT = tube([V3(1.6, 0.4, 0.6), V3(0.5, 1.12, 0.35), V3(-0.4, 1.15, 0.45), V3(-1.5, 0.6, 0.6)], 0.11, C.tal, { seg: 64 }); R.add(talT);
    const md = ball(0.09, 0x135a62, [0.05, 1.12, 0.42], { scale: [2.2, 0.8, 1] }); R.add(md);
    const jg = ball(0.06, 0xe0a030, [-0.45, 1.27, 0.18]); R.add(jg);
    const fl = flow(loops.map(l => l.userData.curve), { count: 90, speed: 0.6, size: 0.03, color: 0xff7a6e }); R.add(fl);
    const fil = flow([curve([V3(0.3, -0.2, 0.4), V3(0.2, -0.7, 0.2), V3(0, -1.0, 0), V3(0.3, -1.6, 0.15), V3(1.3, -2.08, 0.1)]),
      curve([V3(-0.4, 0, -0.3), V3(-0.25, -0.7, -0.2), V3(0, -1.0, 0), V3(0.3, -1.6, 0.15), V3(1.3, -2.08, 0.1)])], { count: 24, speed: 0.45, size: 0.028, color: 0xfff3b0 });
    R.add(fil); api.anim((dt, k) => { fl.userData.update(dt, k); fil.userData.update(dt, k); });
    api.part(aff, 'Afferent arteriole', 'Wider vessel bringing blood in. Its wall holds renin-making (juxtaglomerular) cells.', V3(-1.0, 1.6, 0.2));
    api.part(eff, 'Efferent arteriole', 'Narrower vessel taking blood out. Angiotensin II constricts it; ACE inhibitors and ARBs relax it.', V3(1.0, 1.6, -0.1));
    api.part(loops[2], 'Capillary loops', 'Where filtration happens; their wall is the filtration barrier (see the next model).', loops[2].userData.curve.getPointAt(0.45));
    api.part(podo, 'Podocytes', 'Cells wrapping the capillaries with interlocking foot processes.', podo.children[6].position.clone());
    api.part(mes, 'Mesangium', 'Supporting cells and matrix between the loops; IgA deposits here in IgA nephropathy.', V3(0.0, 0.3, 0.25));
    api.part(caps, 'Bowman capsule and space', 'The cup and the space that collects filtrate.', V3(-0.7, -0.55, 0.45));
    api.part(pt, 'Urinary pole and proximal tubule', 'Filtrate leaves here into the proximal tubule.', V3(0.5, -1.85, 0.25));
    api.part(md, 'Macula densa', 'Salt-sensing cells of the distal tubule touching the vascular pole.', V3(0.05, 1.18, 0.55));
    api.part(jg, 'Juxtaglomerular cells', 'Release renin when pressure or salt delivery falls.', V3(-0.45, 1.33, 0.25));
    api.toggle('flow', 'Show blood and filtrate flow', true, on => { fl.visible = fil.visible = on; });
    api.toggle('capsule', 'Bowman capsule', true, on => { caps.visible = on; });
  },
});

/* ---- 6. Filtration barrier ---- */
MODELS.push({
  id: 'filtration-barrier', set: 'Microanatomy', title: 'The filtration barrier up close',
  short: 'Fenestrated endothelium, basement membrane, podocyte slits',
  plain: 'The wall of each glomerular capillary is a three-layer sieve. Water and small waste pass through; blood cells and albumin are held back. Protein in the urine (albuminuria) means this sieve is damaged.',
  points: [
    'Layer 1, fenestrated endothelium: open pores stop blood cells; its surface coat repels proteins.',
    'Layer 2, glomerular basement membrane (GBM): type IV collagen gel, the main size barrier; abnormal in Alport syndrome.',
    'Layer 3, podocyte foot processes with slit diaphragms (nephrin, podocin): the final filter; gene variants cause nephrotic syndrome.',
    'Albumin is mostly kept back by size and charge; albuminuria is an early marker of barrier injury and of risk.',
    'Lowering glomerular pressure (ACE inhibitor or ARB, SGLT2 inhibitor) reduces albuminuria.',
  ],
  view: { pos: [2.6, 1.2, 4.6], target: [0, 0.1, 0] },
  build(api) {
    const R = api.root;
    const sh = new THREE.Shape(); sh.moveTo(-2, -1.2); sh.lineTo(2, -1.2); sh.lineTo(2, 1.2); sh.lineTo(-2, 1.2); sh.lineTo(-2, -1.2);
    for (let x = -1.7; x <= 1.7; x += 0.42) for (let z = -0.9; z <= 0.9; z += 0.45) { const hole = new THREE.Path(); hole.absarc(x + ((Math.round(z * 10) % 2) * 0.12), z, 0.09, 0, Math.PI * 2, true); sh.holes.push(hole); }
    const endo = mesh(new THREE.ExtrudeGeometry(sh, { depth: 0.08, bevelEnabled: false, curveSegments: 16 }), 0xe08a8a, { r: 0.6 });
    endo.rotation.x = Math.PI / 2; endo.position.y = 0.8; R.add(endo);
    const gbm = mesh(new THREE.BoxGeometry(4, 0.32, 2.4), C.gbm, { op: 0.82 }); gbm.position.y = 0.48; R.add(gbm);
    const feet = new THREE.Group(); R.add(feet);
    const xs = []; for (let x = -1.85; x <= 1.86; x += 0.28) xs.push(x);
    xs.forEach((x, i) => { const f = mesh(new THREE.CapsuleGeometry(0.1, 2.1, 6, 16), i % 2 ? C.podo : 0x5a9468, { r: 0.6 }); f.rotation.x = Math.PI / 2; f.position.set(x, 0.18, 0); feet.add(f); });
    const slits = new THREE.Group(); R.add(slits);
    xs.slice(0, -1).forEach(x => { const s = mesh(new THREE.PlaneGeometry(0.08, 2.2), 0x2f4f3a, { op: 0.6, side: THREE.DoubleSide }); s.rotation.x = Math.PI / 2; s.position.set(x + 0.14, 0.1, 0); slits.add(s); });
    const body = ball(1, 0x6aa77a, [0, -0.75, 0], { op: 0.85, scale: [1.2, 0.35, 0.8] }); R.add(body);
    const rbc = new THREE.Group(); R.add(rbc);
    [[-1.2, 1.55, 0.3], [0.2, 1.7, -0.4], [1.3, 1.5, 0.5]].forEach(p => { const t = mesh(new THREE.TorusGeometry(0.17, 0.08, 12, 24), 0xc0392b); t.position.set(...p); t.rotation.x = 1.2; rbc.add(t); });
    const albP = [[-0.6, 1.3, 0.2], [0.8, 1.32, -0.3], [-1.5, 1.28, -0.5], [0.1, 1.27, 0.6]];
    const alb = new THREE.Group(); R.add(alb); albP.forEach(p => alb.add(ball(0.09, 0x8e44ad, p)));
    const paths = []; xs.slice(0, -1).forEach((x, i) => { if (i % 2) return; paths.push(curve([V3(x + 0.1, 1.6, (i % 3 - 1) * 0.4), V3(x + 0.12, 0.85, (i % 3 - 1) * 0.4), V3(x + 0.14, 0.45, (i % 3 - 1) * 0.4), V3(x + 0.14, 0.1, (i % 3 - 1) * 0.4), V3(x + 0.14, -0.35, (i % 3 - 1) * 0.4)])); });
    const water = flow(paths, { count: 60, speed: 0.5, size: 0.035, color: 0x7fd3e6 }); R.add(water);
    api.anim((dt, k) => { water.userData.update(dt, k); alb.children.forEach((a, i) => { a.position.y = 1.3 + 0.06 * Math.sin(performance.now() / 500 + i) * (k ? 1 : 0); }); });
    api.part(endo, 'Fenestrated endothelium', 'Inner lining with open pores (about 70 to 100 nm): stops blood cells.', V3(1.95, 0.88, 1.1));
    api.part(gbm, 'Glomerular basement membrane', 'Type IV collagen gel; the main size barrier. Abnormal in Alport syndrome; antibodies target it in anti-GBM disease.', V3(1.95, 0.48, 1.25));
    api.part(feet, 'Podocyte foot processes', 'Interlocking feet of podocytes covering the outside of the capillary.', V3(1.85, 0.18, 1.2));
    api.part(slits, 'Slit diaphragm', 'Zipper-like protein bridge (nephrin, podocin) between feet: the last filter.', V3(-0.25, 0.08, 1.15));
    api.part(body, 'Podocyte cell body', 'Floats in Bowman space; podocytes cannot divide, so their loss is permanent.', V3(0.9, -0.8, 0.55));
    api.part(alb, 'Albumin', 'Mostly kept in the blood by size and charge; albumin in urine marks injury.', V3(0.8, 1.42, -0.3));
    api.part(rbc, 'Red blood cells', 'Too big for the endothelial pores. Red cells in urine suggest glomerular bleeding.', V3(1.3, 1.65, 0.5));
    api.part(water, 'Water and small solutes', 'Pass freely: about 180 liters of filtrate a day.', V3(-1.6, -0.3, 0.4));
    api.part(null, 'Capillary lumen (blood side)', '', V3(-1.9, 1.75, 0));
    api.part(null, 'Bowman space (urine side)', '', V3(-1.9, -0.55, 0.9));
    api.toggle('flow', 'Show filtration', true, on => { water.visible = on; });
  },
});

/* ---- 7. Radiocephalic AV fistula ---- */
MODELS.push({
  id: 'av-fistula', set: 'Dialysis access and devices', title: 'Arteriovenous fistula (radiocephalic)',
  short: 'Anastomosis, arterialized vein and needle placement',
  plain: 'For dialysis, a surgeon joins an artery to a vein at the wrist. Fast arterial blood makes the vein grow big and strong so two needles can be placed in it at each session.',
  points: [
    'Radiocephalic fistula: the cephalic vein is joined end-to-side to the radial artery at the wrist.',
    'Arterial blood flows up the vein, which enlarges and thickens over 6 to 8 weeks or more (maturation).',
    'Rule of 6s (KDOQI): flow over 600 mL/min, diameter at least 6 mm, no deeper than 6 mm, at about 6 weeks.',
    'The arterial needle draws blood to the machine; the venous needle, placed farther up and pointing toward the heart, returns it.',
    'Feel for a continuous thrill and listen for a continuous bruit at every session.',
  ],
  view: { pos: [0.0, 0.4, 5.6], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const arm = tube([V3(-3.0, 0, 0), V3(0, 0.02, 0), V3(3.0, 0.05, 0)], 0.6, C.skin, { r1: 0.82, op: 0.22, seg: 60, rs: 40 }); arm.renderOrder = 4; R.add(arm);
    const hand = ball(1, C.skin, [-3.45, 0, 0], { op: 0.18, scale: [0.6, 0.75, 0.4] }); R.add(hand);
    const rad = tube([V3(3.0, 0.3, 0.05), V3(0, 0.3, 0.08), V3(-2.0, 0.28, 0.1), V3(-3.2, 0.3, 0.05)], 0.06, C.artery, { r1: 0.05 }); R.add(rad);
    const uln = tube([V3(3.0, -0.35, -0.05), V3(0, -0.4, -0.05), V3(-3.2, -0.38, -0.05)], 0.055, C.artery, { op: 0.6 }); R.add(uln);
    const A = V3(-2.0, 0.28, 0.16);
    const vein = tube([A, V3(-1.8, 0.33, 0.34), V3(-1.2, 0.36, 0.45), V3(0, 0.4, 0.5), V3(1.5, 0.38, 0.5), V3(3.0, 0.36, 0.45)], 0.07, C.vein, { r1: 0.15, ease: t => Math.min(1, t * 2.2), seg: 120 }); R.add(vein);
    const stump = tube([V3(-2.45, 0.34, 0.36), V3(-2.12, 0.33, 0.3)], 0.05, C.vein, { seg: 8 }); R.add(stump);
    const lig = cyl(0.065, 0.065, 0.03, 0x333333); between(lig, V3(-2.12, 0.33, 0.3), V3(-2.08, 0.33, 0.29)); R.add(lig);
    const needle = (x, dir, color) => {
      const g = new THREE.Group(), base = V3(x, 0.4, 0.5), tipLen = 0.55;
      const d = V3(dir * Math.cos(0.45), 0, -Math.sin(0.45)).normalize();
      const tip = base.clone().addScaledVector(d, 0.12), back = base.clone().addScaledVector(d, -tipLen);
      g.add(between(cyl(0.012, 0.012, tipLen + 0.12, 0xc7ccd3, { r: 0.25 }), back, tip));
      const hub = cyl(0.05, 0.05, 0.18, color); between(hub, back.clone().addScaledVector(d, -0.18), back); g.add(hub);
      const w1 = mesh(new THREE.BoxGeometry(0.3, 0.02, 0.12), color); w1.position.copy(back); g.add(w1);
      return g;
    };
    const nA = needle(-0.6, -1, C.artery); R.add(nA);   // arterial needle, pointing toward the anastomosis
    const nV = needle(1.6, 1, C.vein); R.add(nV);        // venous needle, pointing toward the heart
    const pa = curve([V3(3.0, 0.3, 0.05), V3(0, 0.3, 0.08), V3(-1.95, 0.28, 0.1), V3(-1.8, 0.33, 0.34), V3(-1.2, 0.36, 0.45), V3(0, 0.4, 0.5), V3(1.5, 0.38, 0.5), V3(3.0, 0.36, 0.45)]);
    const pb = curve([V3(3.0, 0.3, 0.05), V3(0, 0.3, 0.08), V3(-2.0, 0.28, 0.1), V3(-3.2, 0.3, 0.05)]);
    const fl = flow([pa, pa, pa, pb], { count: 80, speed: 1.2, size: 0.035, color: 0xff6b5e }); R.add(fl);
    api.anim((dt, k) => fl.userData.update(dt, k));
    api.part(rad, 'Radial artery', 'Supplies the fistula; flow runs from elbow to wrist.', V3(1.0, 0.36, 0.1));
    api.part(vein, 'Arterialized cephalic vein', 'Enlarges and thickens with arterial flow; this is where the needles go.', V3(0.6, 0.5, 0.62));
    api.part(vein, 'Anastomosis', 'Vein end joined to the side of the radial artery near the wrist.', V3(-2.0, 0.3, 0.3));
    api.part(stump, 'Ligated distal vein', 'The vein end toward the hand is tied off.', V3(-2.35, 0.4, 0.45));
    api.part(nA, 'Arterial needle (red)', 'Draws blood to the dialyzer; placed a safe distance from the anastomosis.', V3(-0.4, 0.42, 0.75));
    api.part(nV, 'Venous needle (blue)', 'Returns cleaned blood; placed higher up, pointing toward the heart.', V3(1.3, 0.42, 0.78));
    api.part(uln, 'Ulnar artery', 'Second artery to the hand: check hand circulation before surgery.', V3(0.5, -0.4, 0.0));
    api.part(arm, 'Skin and depth', 'For easy needling the vein should lie within about 6 mm of the skin.', V3(2.4, 0.72, 0.45));
    api.toggle('flow', 'Show blood flow', true, on => { fl.visible = on; });
    api.toggle('needles', 'Needles', true, on => { nA.visible = nV.visible = on; });
  },
});

/* ---- 8. Tunneled cuffed dialysis catheter (right internal jugular) ---- */
MODELS.push({
  id: 'tunneled-catheter', set: 'Dialysis access and devices', title: 'Tunneled dialysis catheter (right IJ)',
  short: 'Exit site, cuff, tunnel, internal jugular, tip in the right atrium',
  plain: 'A long-term dialysis catheter leaves the skin on the upper chest, runs under the skin over the collarbone, enters the big neck vein low in the neck, and its tip sits in the upper heart chamber. A felt cuff under the skin anchors it and blocks germs.',
  points: [
    'Front view: the patient\'s right is on the image left; the whole catheter stays on the patient\'s right.',
    'Exit site on the right upper chest below the clavicle; the Dacron cuff sits inside the tunnel just above it.',
    'The tunnel runs over (in front of) the clavicle and makes one smooth curve into the low right internal jugular vein.',
    'Inside: internal jugular vein, right brachiocephalic vein, superior vena cava, tip in the upper to mid right atrium.',
    'The right side is preferred: the left brachiocephalic vein is long and crosses the midline, so left-sided catheters work less well.',
  ],
  view: { pos: [-0.9, 1.1, 5.6], target: [-0.25, 1.15, 0.2] },
  build(api) {
    const R = api.root;
    const torso = mesh(new THREE.CylinderGeometry(1.5, 1.4, 3.0, 48, 1, true), C.skin, { op: 0.16, side: THREE.DoubleSide }); torso.scale.z = 0.55; torso.position.y = 0.55; torso.renderOrder = 5; R.add(torso);
    const neck = mesh(new THREE.CylinderGeometry(0.5, 0.55, 1.1, 32, 1, true), C.skin, { op: 0.16, side: THREE.DoubleSide }); neck.position.y = 2.55; neck.renderOrder = 5; R.add(neck);
    const clR = tube([V3(-0.16, 1.75, 0.46), V3(-0.6, 1.8, 0.4), V3(-1.0, 1.92, 0.22), V3(-1.38, 1.98, 0.0)], 0.06, C.bone, { r: 0.8 }); R.add(clR);
    const clL = tube([V3(0.16, 1.75, 0.46), V3(0.6, 1.8, 0.4), V3(1.0, 1.92, 0.22), V3(1.38, 1.98, 0.0)], 0.06, C.bone, { r: 0.8 }); R.add(clL);
    const stern = mesh(new THREE.BoxGeometry(0.28, 1.6, 0.1), C.bone, { r: 0.8, op: 0.7 }); stern.position.set(0, 0.95, 0.48); R.add(stern);
    const heart = ball(1, C.heart, [0.18, 0.15, 0.0], { op: 0.3, scale: [0.72, 0.58, 0.48] }); heart.renderOrder = 3; R.add(heart);
    const ra = ball(0.26, 0x5a4aa0, [-0.28, 0.28, 0.1], { op: 0.55 }); R.add(ra);
    const ijR = tube([V3(-0.33, 3.05, 0.04), V3(-0.35, 2.3, 0.07), V3(-0.37, 1.7, 0.1)], 0.085, C.vein, { op: 0.55 }); R.add(ijR);
    const ijL = tube([V3(0.33, 3.05, 0.04), V3(0.35, 2.3, 0.07), V3(0.37, 1.7, 0.1)], 0.08, C.vein, { op: 0.45 }); R.add(ijL);
    const scR = tube([V3(-1.25, 1.82, 0.05), V3(-0.7, 1.72, 0.1), V3(-0.37, 1.7, 0.1)], 0.07, C.vein, { op: 0.45 }); R.add(scR);
    const scL = tube([V3(1.25, 1.82, 0.05), V3(0.7, 1.72, 0.1), V3(0.37, 1.7, 0.1)], 0.07, C.vein, { op: 0.45 }); R.add(scL);
    const bcR = tube([V3(-0.37, 1.7, 0.1), V3(-0.3, 1.45, 0.13), V3(-0.24, 1.2, 0.14)], 0.1, C.vein, { op: 0.5 }); R.add(bcR);
    const bcL = tube([V3(0.37, 1.7, 0.1), V3(0.15, 1.5, 0.2), V3(-0.24, 1.2, 0.14)], 0.09, C.vein, { op: 0.45 }); R.add(bcL);
    const svc = tube([V3(-0.24, 1.2, 0.14), V3(-0.25, 0.85, 0.13), V3(-0.27, 0.5, 0.12)], 0.12, C.vein, { op: 0.5 }); R.add(svc);
    const car = tube([V3(-0.16, 3.05, -0.05), V3(-0.17, 2.2, -0.05), V3(-0.12, 1.45, -0.08)], 0.055, C.artery, { op: 0.35 }); R.add(car);
    const arch = tube([V3(0.05, 0.5, -0.05), V3(0.0, 1.15, -0.08), V3(0.3, 1.2, -0.25), V3(0.4, 0.6, -0.35)], 0.11, C.artery, { op: 0.3 }); R.add(arch);
    // catheter path, in order (anatomy lock)
    const E = V3(-0.75, 0.95, 0.66), CF = V3(-0.7, 1.16, 0.62);
    const cpts = [E, CF, V3(-0.62, 1.45, 0.6), V3(-0.52, 1.85, 0.56), V3(-0.46, 2.12, 0.46), V3(-0.4, 2.24, 0.28), V3(-0.36, 2.12, 0.12), V3(-0.355, 1.95, 0.08),
      V3(-0.37, 1.7, 0.1), V3(-0.3, 1.45, 0.13), V3(-0.24, 1.2, 0.14), V3(-0.25, 0.85, 0.13), V3(-0.27, 0.5, 0.12), V3(-0.28, 0.26, 0.11)];
    const cath = tube(cpts, 0.032, C.cath, { seg: 260, r: 0.35 }); R.add(cath);
    const cuff = cyl(0.052, 0.052, 0.13, C.cuff, { r: 0.95 }); between(cuff, V3(-0.715, 1.1, 0.63), V3(-0.685, 1.22, 0.615)); R.add(cuff);
    const hub = cyl(0.06, 0.05, 0.14, 0xdddddd); between(hub, V3(-0.75, 0.82, 0.72), E); R.add(hub);
    const limb = (dx, col) => { const g = new THREE.Group(); g.add(tube([V3(-0.75, 0.82, 0.72), V3(-0.75 + dx, 0.6, 0.76), V3(-0.75 + dx * 1.4, 0.35, 0.78)], 0.022, 0xeeeeee, { seg: 24 }));
      const cl = mesh(new THREE.BoxGeometry(0.12, 0.05, 0.08), col); cl.position.set(-0.75 + dx * 1.2, 0.5, 0.775); g.add(cl);
      const cap = cyl(0.035, 0.035, 0.08, col); cap.position.set(-0.75 + dx * 1.4, 0.31, 0.78); g.add(cap); return g; };
    const red = limb(-0.08, 0xd03a2f), blue = limb(0.08, 0x2f63c0); R.add(red, blue);
    const exitRing = mesh(new THREE.TorusGeometry(0.06, 0.012, 8, 24), 0x8a4b3a); exitRing.position.copy(E); exitRing.position.z += 0.005; R.add(exitRing);
    api.part(exitRing, 'Exit site', 'Right upper chest below the clavicle; keep it clean and dry.', E.clone().add(V3(-0.12, -0.02, 0.05)));
    api.part(cuff, 'Dacron cuff (under the skin)', 'Felt cuff inside the tunnel: tissue grows into it, anchoring the catheter and sealing the tunnel against infection.', V3(-0.62, 1.2, 0.66));
    api.part(cath, 'Subcutaneous tunnel', 'Runs under the skin and over (in front of) the clavicle.', V3(-0.55, 1.6, 0.62));
    api.part(cath, 'Venotomy loop into the internal jugular', 'One smooth curve entering the low right internal jugular vein.', V3(-0.42, 2.25, 0.3));
    api.part(ijR, 'Right internal jugular vein', 'Lateral to the carotid artery; the preferred vein for dialysis catheters.', V3(-0.36, 2.6, 0.1));
    api.part(bcR, 'Right brachiocephalic vein', 'Short and straight path to the superior vena cava.', V3(-0.3, 1.45, 0.2));
    api.part(svc, 'Superior vena cava', 'Carries the catheter into the right atrium.', V3(-0.26, 0.85, 0.2));
    api.part(ra, 'Catheter tip in the right atrium', 'Tip sits in the upper to mid right atrium for the best flow.', V3(-0.3, 0.26, 0.24));
    api.part(red, 'Arterial limb (red)', 'Draws blood out to the machine.', V3(-0.88, 0.4, 0.8));
    api.part(blue, 'Venous limb (blue)', 'Returns blood to the patient.', V3(-0.6, 0.4, 0.8));
    api.part(bcL, 'Left brachiocephalic vein', 'Long and crosses the midline: why left-sided catheters are a second choice.', V3(0.1, 1.5, 0.25));
    api.part(clR, 'Clavicle', 'The tunnel passes in front of it, never under it.', V3(-1.0, 1.98, 0.25));
    api.toggle('skin', 'Skin outline', true, on => { torso.visible = neck.visible = on; });
  },
});

/* ---- 9. Dialyzer hollow fibers ---- */
MODELS.push({
  id: 'dialyzer', set: 'Dialysis access and devices', title: 'Dialyzer: hollow fibers and countercurrent flow',
  short: 'Blood inside the fibers, dialysate outside, opposite directions',
  plain: 'A dialyzer is a tube packed with thousands of hair-thin hollow fibers. Blood runs inside the fibers; cleaning fluid (dialysate) runs outside them the opposite way. Waste moves across the fiber walls from blood into the fluid.',
  points: [
    'Blood enters at one end cap and leaves at the other, flowing inside thousands of hollow fibers.',
    'Dialysate flows outside the fibers in the opposite direction (countercurrent), keeping a concentration gradient along the whole length.',
    'Solutes move by diffusion across the semipermeable fiber wall; water is removed by ultrafiltration (pressure).',
    'Dialysate enters at the end where blood leaves, and exits at the end where blood enters.',
    'High-flux membranes have larger pores that also clear middle molecules such as beta-2 microglobulin.',
  ],
  view: { pos: [2.6, 0.6, 4.4], target: [0, 0, 0] },
  build(api) {
    const R = api.root, H = 3.0, RAD = 0.55;
    const back = mesh(new THREE.CylinderGeometry(RAD, RAD, H, 48, 1, true, Math.PI / 2, Math.PI), 0xd5dde6, { op: 0.35, side: THREE.DoubleSide }); R.add(back);
    const front = mesh(new THREE.CylinderGeometry(RAD, RAD, H, 48, 1, true, -Math.PI / 2, Math.PI), 0xd5dde6, { op: 0.12, side: THREE.DoubleSide }); front.renderOrder = 5; R.add(front);
    const fibers = new THREE.InstancedMesh(new THREE.CylinderGeometry(0.028, 0.028, H - 0.3, 8, 1, true), mat(0xf3efe6, { op: 0.7, side: THREE.DoubleSide }), 120);
    const fpos = []; let n = 0; const m4 = new THREE.Matrix4();
    for (let r = 0.06; r < RAD - 0.06 && n < 120; r += 0.09) { const k = Math.max(1, Math.round((2 * Math.PI * r) / 0.09)); for (let i = 0; i < k && n < 120; i++) { const a = (i / k) * 2 * Math.PI; fpos.push([Math.cos(a) * r, Math.sin(a) * r]); m4.makeTranslation(fpos[n][0], 0, fpos[n][1]); fibers.setMatrixAt(n++, m4); } }
    fibers.count = n; R.add(fibers);
    const pot = (y) => { const p = cyl(RAD, RAD, 0.12, 0xe8dcc0, { r: 0.9 }); p.position.y = y; R.add(p); return p; };
    const potT = pot(H / 2 - 0.08), potB = pot(-H / 2 + 0.08);
    const capT = mesh(new THREE.SphereGeometry(RAD, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), 0x2f63c0, { op: 0.85 }); capT.scale.y = 0.45; capT.position.y = H / 2; R.add(capT);
    const capB = mesh(new THREE.SphereGeometry(RAD, 32, 16, 0, Math.PI * 2, Math.PI / 2, Math.PI / 2), 0xd03a2f, { op: 0.85 }); capB.scale.y = 0.45; capB.position.y = -H / 2; R.add(capB);
    const bOut = tube([V3(0, H / 2 + 0.2, 0), V3(0, H / 2 + 0.9, 0)], 0.09, 0x2f63c0, { seg: 8 }); R.add(bOut);
    const bIn = tube([V3(0, -H / 2 - 0.9, 0), V3(0, -H / 2 - 0.2, 0)], 0.09, 0xd03a2f, { seg: 8 }); R.add(bIn);
    const dIn = tube([V3(RAD, H / 2 - 0.45, 0), V3(RAD + 0.55, H / 2 - 0.45, 0)], 0.09, C.teal, { seg: 8 }); R.add(dIn);
    const dOut = tube([V3(RAD, -H / 2 + 0.45, 0), V3(RAD + 0.55, -H / 2 + 0.45, 0)], 0.09, 0xb07d1a, { seg: 8 }); R.add(dOut);
    const bpaths = fpos.filter((_, i) => i % 3 === 0).map(p => curve([V3(0, -H / 2 - 0.9, 0), V3(p[0] * 0.5, -H / 2 - 0.1, p[1] * 0.5), V3(p[0], -H / 2 + 0.2, p[1]), V3(p[0], H / 2 - 0.2, p[1]), V3(p[0] * 0.5, H / 2 + 0.1, p[1] * 0.5), V3(0, H / 2 + 0.9, 0)]));
    const dpaths = []; for (let i = 0; i < 10; i++) { const a = (i / 10) * Math.PI * 2, r = 0.12 + 0.3 * ((i * 7) % 10) / 10; dpaths.push(curve([V3(RAD + 0.55, H / 2 - 0.45, 0), V3(RAD - 0.05, H / 2 - 0.45, 0), V3(Math.cos(a) * r + 0.04, H / 2 - 0.55, Math.sin(a) * r + 0.04), V3(Math.cos(a) * r + 0.04, -H / 2 + 0.55, Math.sin(a) * r + 0.04), V3(RAD - 0.05, -H / 2 + 0.45, 0), V3(RAD + 0.55, -H / 2 + 0.45, 0)])); }
    const fb = flow(bpaths, { count: 90, speed: 0.7, size: 0.026, color: 0xff5a4e }); R.add(fb);
    const fd = flow(dpaths, { count: 60, speed: 0.7, size: 0.024, color: 0x4fd1c5 }); R.add(fd);
    api.anim((dt, k) => { fb.userData.update(dt, k); fd.userData.update(dt, k); });
    api.part(bIn, 'Blood in (arterial line)', 'Blood from the patient enters the lower end cap.', V3(0.18, -H / 2 - 0.7, 0));
    api.part(bOut, 'Blood out (venous line)', 'Cleaned blood leaves the upper end cap back to the patient.', V3(0.18, H / 2 + 0.7, 0));
    api.part(dIn, 'Dialysate in', 'Enters at the end where blood leaves (countercurrent).', V3(RAD + 0.55, H / 2 - 0.3, 0));
    api.part(dOut, 'Spent dialysate out', 'Leaves at the end where blood enters, carrying the removed waste.', V3(RAD + 0.55, -H / 2 + 0.3, 0));
    api.part(fibers, 'Hollow fibers', 'Thousands of hair-thin semipermeable tubes; blood flows inside them.', V3(-0.3, 0.3, 0.45));
    api.part(back, 'Dialysate compartment', 'Space outside the fibers where dialysate flows.', V3(-0.5, -0.4, -0.25));
    api.part(potT, 'Potting (end seal)', 'Resin that seals the fiber bundle and separates blood from dialysate.', V3(0.55, H / 2 - 0.08, 0.2));
    api.part(capT, 'Header (end cap)', 'Distributes blood into, and collects it from, all the fibers.', V3(-0.4, H / 2 + 0.18, 0.2));
    api.toggle('flow', 'Show flows', true, on => { fb.visible = fd.visible = on; });
  },
});

/* ---- 10. Peritoneal dialysis catheter ---- */
MODELS.push({
  id: 'pd-catheter', set: 'Dialysis access and devices', title: 'Peritoneal dialysis catheter',
  short: 'Exit site, two cuffs, coiled tip deep in the pelvis',
  plain: 'For peritoneal dialysis, a soft tube passes through the belly wall into the abdominal cavity. Cleaning fluid is run in through it, sits for a few hours using the belly lining as a filter, then drains out.',
  points: [
    'The exit site points downward, which helps drainage and lowers the risk of infection.',
    'Superficial cuff in the fat about 2 cm inside the exit site; deep cuff in the rectus muscle, outside the peritoneum.',
    'The intraperitoneal segment runs down the front of the abdomen to a coiled tip deep in the pelvis.',
    'The tip lies in the rectovesical pouch (men) or pouch of Douglas (women): between the bladder in front and the rectum behind.',
    'The peritoneum, a large lining full of capillaries, acts as the dialysis membrane.',
  ],
  view: { pos: [3.6, 0.4, 3.6], target: [0, -0.5, 0.2] },
  build(api) {
    const R = api.root;
    const body = ball(1, C.skin, [0, -0.4, 0], { op: 0.14, side: THREE.DoubleSide, scale: [1.5, 1.9, 1.05] }); body.renderOrder = 6; R.add(body);
    const peri = ball(1, 0x8fb7c9, [0, -0.45, 0.02], { op: 0.16, side: THREE.DoubleSide, scale: [1.28, 1.65, 0.8] }); peri.renderOrder = 5; R.add(peri);
    const rect = mesh(new THREE.BoxGeometry(0.42, 2.6, 0.1), C.muscle, { op: 0.55 }); rect.position.set(0.3, -0.35, 0.87); R.add(rect);
    const rectL = mesh(new THREE.BoxGeometry(0.42, 2.6, 0.1), C.muscle, { op: 0.55 }); rectL.position.set(-0.3, -0.35, 0.87); R.add(rectL);
    const umb = mesh(new THREE.TorusGeometry(0.06, 0.02, 8, 20), 0x8a5a4a); umb.position.set(0, 0, 1.04); R.add(umb);
    const bladder = ball(1, 0xe8d57a, [0, -1.55, 0.45], { op: 0.75, scale: [0.42, 0.32, 0.32] }); R.add(bladder);
    const rectum = tube([V3(0.2, -0.2, -0.55), V3(0.05, -1.2, -0.55), V3(0, -2.05, -0.35)], 0.17, 0x9b5b4b, { op: 0.8 }); R.add(rectum);
    const bowel = new THREE.Group(); R.add(bowel);
    for (let i = 0; i < 5; i++) bowel.add(tube([V3(-0.8, 0.6 - i * 0.28, -0.1), V3(0, 0.75 - i * 0.28, 0.2), V3(0.7, 0.55 - i * 0.28, -0.05)], 0.11, 0xd99a86, { op: 0.35, seg: 32 }));
    const E = V3(0.62, -0.42, 1.02);
    const pts = [V3(0.7, -0.95, 1.1), V3(0.66, -0.6, 1.08), E, V3(0.55, -0.25, 0.98), V3(0.45, -0.08, 0.9), V3(0.38, 0.0, 0.84), V3(0.34, -0.05, 0.74), V3(0.3, -0.6, 0.62), V3(0.18, -1.2, 0.3), V3(0.05, -1.6, 0.02)];
    const cath = tube(pts, 0.035, C.cath, { seg: 160, r: 0.35 }); R.add(cath);
    const coil = []; for (let i = 0; i <= 40; i++) { const a = (i / 40) * Math.PI * 2.2; coil.push(V3(0.05 + Math.sin(a) * 0.17, -1.6 - (1 - Math.cos(a)) * 0.17, 0.02 + i * 0.002)); }
    const tip = tube(coil, 0.035, C.cath, { seg: 80, r: 0.35 }); R.add(tip);
    const cuffS = cyl(0.055, 0.055, 0.12, C.cuff, { r: 0.95 }); between(cuffS, V3(0.57, -0.3, 1.0), V3(0.52, -0.2, 0.97)); R.add(cuffS);
    const cuffD = cyl(0.055, 0.055, 0.12, C.cuff, { r: 0.95 }); between(cuffD, V3(0.4, -0.04, 0.88), V3(0.36, 0.0, 0.84)); R.add(cuffD);
    api.part(cath, 'Exit site (points downward)', 'Downward exit lets sweat and fluid drain away from the tunnel.', E.clone().add(V3(0.08, -0.05, 0.08)));
    api.part(cuffS, 'Superficial cuff', 'In the fat about 2 cm inside the exit site.', V3(0.62, -0.2, 1.06));
    api.part(cuffD, 'Deep cuff', 'In the rectus muscle, just outside the peritoneum; seals the entry.', V3(0.45, 0.06, 0.92));
    api.part(rect, 'Rectus abdominis muscle', 'The catheter passes through it (paramedian approach).', V3(0.3, 0.5, 0.95));
    api.part(peri, 'Peritoneum (the dialysis membrane)', 'A large lining full of capillaries; waste and water cross it into the dialysate.', V3(-1.0, -0.2, 0.5));
    api.part(tip, 'Coiled tip in the pelvis', 'Rests in the rectovesical pouch or pouch of Douglas, the lowest part of the cavity.', V3(0.25, -1.75, 0.1));
    api.part(bladder, 'Bladder (in front)', 'Empty the bladder before catheter insertion.', V3(-0.25, -1.55, 0.7));
    api.part(rectum, 'Rectum (behind)', 'Constipation can push the catheter out of place: treat it.', V3(-0.1, -1.4, -0.7));
    api.part(bowel, 'Bowel loops', 'Float in the cavity; the catheter tip lies below them.', V3(-0.6, 0.4, 0.2));
    api.toggle('skin', 'Body outline', true, on => { body.visible = on; });
    api.toggle('bowel', 'Bowel loops', true, on => { bowel.visible = on; });
  },
});

/* ---- 11. Heart and kidney ---- */
MODELS.push({
  id: 'heart-kidney', set: 'Kidney and the body', title: 'Heart and kidney (cardiorenal)',
  short: 'Forward flow, venous congestion and the salt-retention loop',
  plain: 'The heart and kidneys depend on each other. A weak heart sends less blood forward and, more importantly, backs blood up into the veins; the kidneys then hold salt and water, which strains the heart further.',
  points: [
    'The kidneys receive about a fifth of the cardiac output through the renal arteries.',
    'Venous congestion (high right atrial pressure) raises renal venous pressure and lowers kidney perfusion pressure.',
    'The kidney sits in a tight capsule, so congestion raises its interstitial pressure and lowers the filtration rate.',
    'Low effective flow activates renin-angiotensin-aldosterone and the sympathetic system: salt and water retention worsens congestion.',
    'Decongestion often improves kidney function in heart failure; a modest creatinine rise during decongestion is not always harmful.',
  ],
  view: { pos: [0.2, 0.5, 6.4], target: [0, 0.3, 0] },
  build(api) {
    const R = api.root;
    const heart = ball(1, C.heart, [0.2, 2.25, 0.25], { scale: [0.62, 0.72, 0.52] }); heart.rotation.z = -0.5; R.add(heart);
    const raB = ball(0.28, 0x8a2f3a, [-0.3, 2.55, 0.25]); R.add(raB);
    const aorta = tube([V3(0.25, 2.7, 0.15), V3(0.35, 3.2, 0.0), V3(0.6, 3.15, -0.25), V3(0.3, 2.4, -0.4), V3(0.15, 0.5, -0.35), V3(0.12, -1.6, -0.3)], 0.13, C.artery, { seg: 160 }); R.add(aorta);
    const ivcG = new THREE.Group(); R.add(ivcG);
    const ivcPts = [V3(-0.3, -1.6, -0.2), V3(-0.35, 0.5, -0.2), V3(-0.33, 2.0, 0.05), V3(-0.3, 2.45, 0.2)];
    let ivc = tube(ivcPts, 0.14, C.vein, { seg: 120 }); ivcG.add(ivc);
    const kL = kidney(-1); kL.scale.setScalar(0.55); kL.position.set(1.05, 0.2, -0.3); kL.rotation.set(-0.2, 0.45, 0.22); R.add(kL);
    const kR = kidney(1); kR.scale.setScalar(0.55); kR.position.set(-1.05, 0.0, -0.3); kR.rotation.set(-0.2, -0.45, -0.22); R.add(kR);
    const raL = tube([V3(0.15, 0.3, -0.35), V3(0.85, 0.22, -0.3)], 0.05, C.artery, { seg: 24 }); R.add(raL);
    const raR = tube([V3(0.13, 0.25, -0.35), V3(-0.85, 0.05, -0.32)], 0.05, C.artery, { seg: 24 }); R.add(raR);
    const vg = new THREE.Group(); R.add(vg);
    const mkVeins = (r) => { vg.clear(); vg.add(tube([V3(0.85, 0.15, -0.18), V3(0.1, 0.18, 0.0), V3(-0.33, 0.2, -0.15)], r, C.vein, { seg: 24 })); vg.add(tube([V3(-0.85, -0.02, -0.2), V3(-0.33, 0.1, -0.18)], r, C.vein, { seg: 16 })); };
    mkVeins(0.06);
    const fa = flow([aorta.userData.curve, curve([V3(0.3, 2.4, -0.4), V3(0.15, 0.5, -0.35), V3(0.15, 0.3, -0.35), V3(0.85, 0.22, -0.3)]), curve([V3(0.3, 2.4, -0.4), V3(0.15, 0.5, -0.35), V3(0.13, 0.25, -0.35), V3(-0.85, 0.05, -0.32)])], { count: 70, speed: 1.2, size: 0.04, color: 0xff5a4e });
    const fv = flow([curve(ivcPts), curve([V3(0.85, 0.15, -0.18), V3(0.1, 0.18, 0.0), V3(-0.33, 0.25, -0.15), V3(-0.33, 2.0, 0.05), V3(-0.3, 2.45, 0.2)])], { count: 50, speed: 1.0, size: 0.04, color: 0x6f9bff });
    R.add(fa, fv); let cong = false;
    api.anim((dt, k) => { fa.userData.update(dt, k * (cong ? 0.6 : 1)); fv.userData.update(dt, k * (cong ? 0.4 : 1)); });
    api.part(heart, 'Heart', 'Pumps about 5 liters a minute; about a fifth goes to the kidneys.', V3(0.55, 2.3, 0.6));
    api.part(raB, 'Right atrium', 'When its pressure rises, the back-pressure travels down the inferior vena cava to the kidneys.', V3(-0.5, 2.7, 0.4));
    api.part(aorta, 'Aorta (forward flow)', 'Low cardiac output lowers kidney perfusion.', V3(0.15, 1.2, -0.25));
    api.part(ivc, 'Inferior vena cava', 'Carries kidney blood back to the heart; it widens with congestion.', V3(-0.35, 1.2, -0.1));
    api.part(vg, 'Renal veins', 'High venous pressure here lowers the pressure gradient across the kidney.', V3(0.45, 0.2, 0.05));
    api.part(kR, 'Kidney in a tight capsule', 'Congestion raises pressure inside the kidney and lowers filtration.', V3(-1.25, -0.2, 0.1));
    api.part(kL, 'Salt-retention loop', 'Renin-angiotensin-aldosterone and sympathetic activation make the kidney hold salt and water, worsening congestion.', V3(1.3, 0.05, 0.1));
    api.toggle('cong', 'Venous congestion', false, on => {
      cong = on; ivcG.remove(ivc); ivc = tube(ivcPts, on ? 0.24 : 0.14, C.vein, { seg: 120 }); ivcG.add(ivc); mkVeins(on ? 0.1 : 0.06);
      [kL, kR].forEach(k => { k.material.color.setHex(on ? 0x8e4a72 : C.capsule); k.scale.setScalar(on ? 0.6 : 0.55); });
    });
  },
});

/* ---- 12. Liver and kidney ---- */
MODELS.push({
  id: 'liver-kidney', set: 'Kidney and the body', title: 'Liver and kidney (hepatorenal)',
  short: 'Portal hypertension, splanchnic pooling, ascites, kidney vasoconstriction',
  plain: 'In advanced liver scarring (cirrhosis), blood pools in the gut vessels and fluid leaks into the belly. The body senses too little blood in the arteries and tightens the kidney arteries, which can make the kidneys fail even though they are not damaged.',
  points: [
    'Cirrhosis raises portal pressure; nitric oxide and other mediators dilate the splanchnic (gut) arteries.',
    'Blood pools in the splanchnic bed and effective arterial blood volume falls.',
    'Renin-angiotensin-aldosterone, the sympathetic system and vasopressin are activated: salt and water retention, ascites and low sodium.',
    'The renal arteries constrict, and the filtration rate falls (hepatorenal syndrome, HRS-AKI).',
    'Management: stop diuretics and nephrotoxins (including NSAIDs), give albumin, and in HRS-AKI a vasoconstrictor such as terlipressin; liver transplant is definitive.',
  ],
  view: { pos: [0.4, 0.6, 6.2], target: [0, 0.2, 0] },
  build(api) {
    const R = api.root;
    const liver = ball(1, C.liver, [-0.75, 1.75, 0.3], { scale: [1.25, 0.6, 0.85], r: 0.85 }); R.add(liver);
    const nod = new THREE.Group(); R.add(nod);
    for (let i = 0; i < 26; i++) { const a = i * 2.4, b = (i % 5) / 5; nod.add(ball(0.11, 0x6f2c24, [-0.75 + Math.cos(a) * 1.05 * (0.6 + b * 0.4), 1.75 + Math.sin(a * 1.3) * 0.35, 0.3 + Math.sin(a) * 0.55], { r: 0.9 })); }
    const gut = new THREE.Group(); R.add(gut);
    for (let i = 0; i < 4; i++) gut.add(tube([V3(-0.9, 0.5 - i * 0.32, 0.45), V3(0, 0.62 - i * 0.32, 0.6), V3(0.9, 0.48 - i * 0.32, 0.45)], 0.13, 0xd99a86, { op: 0.8, seg: 32 }));
    const aorta = tube([V3(0.15, 2.6, -0.4), V3(0.15, -1.5, -0.35)], 0.12, C.artery, { seg: 40 }); R.add(aorta);
    const sma = tube([V3(0.15, 0.9, -0.33), V3(0.1, 0.6, 0.1), V3(0.0, 0.2, 0.4)], 0.07, C.artery, { r1: 0.11, seg: 32 }); R.add(sma);
    const portal = tube([V3(0.0, 0.1, 0.35), V3(-0.2, 0.7, 0.25), V3(-0.5, 1.4, 0.25)], 0.11, 0x5a4aa0, { r1: 0.14, seg: 40 }); R.add(portal);
    const kL = kidney(-1); kL.scale.setScalar(0.5); kL.position.set(1.0, 0.45, -0.45); kL.rotation.set(-0.2, 0.45, 0.22); R.add(kL);
    const kR = kidney(1); kR.scale.setScalar(0.5); kR.position.set(-1.0, 0.25, -0.45); kR.rotation.set(-0.2, -0.45, -0.22); R.add(kR);
    const rg = new THREE.Group(); R.add(rg);
    const mkRA = (r) => { rg.clear(); rg.add(tube([V3(0.15, 0.5, -0.38), V3(0.8, 0.48, -0.4)], r, C.artery, { seg: 16 })); rg.add(tube([V3(0.15, 0.45, -0.38), V3(-0.8, 0.28, -0.4)], r, C.artery, { seg: 16 })); };
    mkRA(0.05);
    const asc = ball(1, 0x7fc4e6, [0, -0.55, 0.25], { op: 0.28, scale: [1.35, 0.75, 0.8] }); asc.renderOrder = 4; R.add(asc);
    const fs = flow([sma.userData.curve, portal.userData.curve], { count: 40, speed: 0.6, size: 0.04, color: 0xff7a6e }); R.add(fs);
    api.anim((dt, k) => fs.userData.update(dt, k));
    api.part(liver, 'Cirrhotic liver', 'Scarring and nodules raise resistance to portal blood flow.', V3(-1.3, 2.15, 0.6));
    api.part(portal, 'Portal vein', 'Carries gut blood to the liver; its pressure rises in cirrhosis (portal hypertension).', V3(-0.35, 1.05, 0.45));
    api.part(sma, 'Splanchnic arteries', 'Dilate (nitric oxide), so blood pools in the gut circulation.', V3(0.2, 0.55, 0.35));
    api.part(asc, 'Ascites', 'Fluid leaking into the abdomen; tense ascites also raises pressure on the kidneys.', V3(0.95, -0.75, 0.55));
    api.part(rg, 'Renal arteries (constricted)', 'Low effective arterial volume triggers RAAS, sympathetic activity and vasopressin: the kidney arteries tighten.', V3(0.55, 0.55, -0.25));
    api.part(kR, 'Kidneys (structurally intact)', 'In hepatorenal syndrome the kidney tissue is usually normal; function returns after liver transplant.', V3(-1.25, 0.1, -0.1));
    api.part(gut, 'Gut', 'Its blood drains to the liver through the portal vein.', V3(0.85, 0.2, 0.75));
    api.toggle('hrs', 'Hepatorenal physiology', true, on => { mkRA(on ? 0.028 : 0.05); asc.visible = on; [kL, kR].forEach(k => k.material.color.setHex(on ? 0x9a6a5e : C.capsule)); });
  },
});

/* ---- 13. Kidney transplant ---- */
MODELS.push({
  id: 'kidney-transplant', set: 'Disease and transplant', title: 'Kidney transplant in the pelvis',
  short: 'Graft in the right iliac fossa, iliac vessels, ureter to the bladder',
  plain: 'A transplanted kidney is not put where the old kidneys are. It goes low in the front of the pelvis, usually on the right, and is joined to the large blood vessels of the leg and to the bladder. The old kidneys are usually left in place.',
  points: [
    'The graft is usually placed in the right iliac fossa, outside the peritoneum (extraperitoneal); the native kidneys usually stay in place.',
    'The donor renal artery is joined end-to-side to the external iliac artery, and the donor renal vein to the external iliac vein.',
    'The donor ureter is implanted into the bladder (ureteroneocystostomy), often over a temporary stent.',
    'Lying just under the abdominal wall, the graft can be felt, scanned with ultrasound and biopsied easily.',
    'Living donors usually give the left kidney, whose renal vein is longer.',
  ],
  view: { pos: [0, 0.2, 6.6], target: [0, -0.2, 0] },
  build(api) {
    const R = api.root;
    const spine = new THREE.Group(); R.add(spine);
    for (let i = 0; i < 6; i++) { const v = cyl(0.26, 0.26, 0.3, C.bone, { r: 0.8 }); v.position.set(0, 1.8 - i * 0.42, -0.55); spine.add(v); }
    const pelvis = new THREE.Group(); R.add(pelvis);
    [-1, 1].forEach(sd => { const w = ball(1, C.bone, [sd * 1.25, -1.25, -0.3], { scale: [0.55, 0.75, 0.18], r: 0.8 }); w.rotation.y = sd * 0.5; pelvis.add(w); });
    const kL = kidney(-1); kL.scale.setScalar(0.45); kL.position.set(0.9, 1.4, -0.3); R.add(kL);
    const kR = kidney(1); kR.scale.setScalar(0.45); kR.position.set(-0.9, 1.2, -0.3); R.add(kR);
    const graft = kidney(1); graft.scale.setScalar(0.62); graft.position.set(-1.05, -0.95, 0.25); graft.rotation.set(0, 0, 0.35); R.add(graft);
    const aorta = tube([V3(0.15, 2.4, -0.15), V3(0.12, -0.3, -0.12)], 0.12, C.artery); R.add(aorta);
    const ivc = tube([V3(-0.3, 2.4, -0.1), V3(-0.22, -0.3, -0.05)], 0.14, C.vein); R.add(ivc);
    const extA = tube([V3(0.12, -0.3, -0.12), V3(-0.45, -1.0, 0.0), V3(-0.8, -2.0, 0.2)], 0.08, C.artery); R.add(extA);
    const extV = tube([V3(-0.22, -0.3, -0.05), V3(-0.6, -1.05, 0.05), V3(-0.95, -2.05, 0.2)], 0.1, C.vein); R.add(extV);
    R.add(tube([V3(0.12, -0.3, -0.12), V3(0.6, -1.0, 0.0), V3(0.9, -2.0, 0.2)], 0.08, C.artery));
    const ga = tube([V3(-0.78, -0.95, 0.25), V3(-0.62, -1.15, 0.1), V3(-0.5, -1.25, 0.0)], 0.04, C.artery, { seg: 24 }); R.add(ga);
    const gv = tube([V3(-0.8, -1.05, 0.3), V3(-0.7, -1.3, 0.15), V3(-0.62, -1.35, 0.05)], 0.05, C.vein, { seg: 24 }); R.add(gv);
    const bladder = ball(1, 0xe3a39a, [0, -2.05, 0.35], { scale: [0.55, 0.42, 0.45], r: 0.85 }); R.add(bladder);
    const gu = tube([V3(-0.85, -1.25, 0.32), V3(-0.55, -1.7, 0.45), V3(-0.3, -1.95, 0.45)], 0.035, C.ureter, { seg: 32 }); R.add(gu);
    api.part(graft, 'Transplanted kidney', 'Placed in the right iliac fossa, outside the peritoneum.', V3(-1.35, -0.8, 0.5));
    api.part(ga, 'Graft artery anastomosis', 'Donor renal artery joined end-to-side to the external iliac artery.', V3(-0.55, -1.25, 0.1));
    api.part(gv, 'Graft vein anastomosis', 'Donor renal vein joined end-to-side to the external iliac vein.', V3(-0.65, -1.4, 0.15));
    api.part(extA, 'External iliac artery', 'Supplies the leg; it now also feeds the graft.', V3(-0.4, -0.9, 0.05));
    api.part(extV, 'External iliac vein', 'Drains the leg; the graft vein empties into it.', V3(-0.75, -1.6, 0.2));
    api.part(gu, 'Transplant ureter', 'Implanted into the bladder (ureteroneocystostomy).', V3(-0.5, -1.75, 0.5));
    api.part(bladder, 'Bladder', 'Receives the transplant ureter.', V3(0.2, -2.0, 0.75));
    api.part(kR, 'Native kidneys', 'Usually left in place; they shrink over time.', V3(-1.05, 1.2, -0.1));
    api.part(aorta, 'Aorta', 'Divides into the common iliac arteries.', V3(0.15, 1.2, 0.0));
    api.part(ivc, 'Inferior vena cava', 'Formed by the iliac veins.', V3(-0.3, 1.2, 0.05));
    api.part(pelvis, 'Pelvis (iliac bones)', 'The iliac fossa is the hollow inside each iliac wing.', V3(1.3, -1.2, -0.1));
  },
});

/* ---- 14. Hydronephrosis ---- */
MODELS.push({
  id: 'hydronephrosis', set: 'Disease and transplant', title: 'Obstructed vs normal kidney (hydronephrosis)',
  short: 'Ureteric stone, dilated ureter, pelvis and calyces, thinned cortex',
  plain: 'When a stone blocks the tube from the kidney to the bladder, urine backs up. The tube above the stone widens, the kidney\'s collecting space swells, and over time the working kidney tissue gets thinner. The other kidney, shown normal here, is for comparison.',
  points: [
    'Front view: the obstructed right kidney is on the image left, the normal left kidney on the image right.',
    'Stones lodge at the narrow points of the ureter: where it leaves the pelvis, where it crosses the iliac vessels and where it enters the bladder.',
    'Above the block the ureter (hydroureter), renal pelvis and calyces dilate; the calyces lose their cup shape and become rounded (blunted, clubbed).',
    'Long-standing obstruction thins the cortex and can cause permanent loss of function.',
    'Ultrasound shows the dilation; non-contrast CT finds the stone. An obstructed kidney with fever or infection needs urgent drainage (stent or nephrostomy).',
  ],
  view: { pos: [0, 0.2, 6.4], target: [0, -0.1, 0] },
  build(api) {
    const R = api.root;
    const kN = kidney(-1); kN.scale.setScalar(0.62); kN.position.set(1.1, 0.9, 0); R.add(kN);
    const kO = kidney(1); kO.scale.setScalar(0.7); kO.position.set(-1.1, 0.8, 0); R.add(kO);
    const pelO = ball(1, C.calyx, [-0.75, 0.75, 0.2], { scale: [0.38, 0.32, 0.25] }); R.add(pelO);
    const urO = tube([V3(-0.7, 0.4, 0.15), V3(-0.85, -0.4, 0.1), V3(-0.6, -1.2, 0.15)], 0.11, C.ureter, { seg: 32 }); R.add(urO);
    const stone = ball(0.12, 0xb08a3e, [-0.5, -1.45, 0.2], { r: 1 }); R.add(stone);
    const urO2 = tube([V3(-0.5, -1.55, 0.2), V3(-0.3, -1.9, 0.25)], 0.04, C.ureter); R.add(urO2);
    const urN = tube([V3(0.8, 0.6, 0.1), V3(0.75, -0.5, 0.1), V3(0.35, -1.9, 0.25)], 0.04, C.ureter); R.add(urN);
    const bladder = ball(1, 0xe3a39a, [0, -2.15, 0.3], { scale: [0.6, 0.42, 0.45], r: 0.85 }); R.add(bladder);
    api.part(stone, 'Ureteric stone', 'Lodged just above the bladder (the ureterovesical junction), one of the narrow points of the ureter.', V3(-0.5, -1.45, 0.4));
    api.part(urO, 'Dilated ureter (hydroureter)', 'Widened above the stone by backed-up urine.', V3(-0.95, -0.4, 0.3));
    api.part(pelO, 'Dilated renal pelvis', 'Ballooned by urine that cannot drain.', V3(-0.75, 0.75, 0.45));
    api.part(kO, 'Clubbed calyces and thinned cortex', 'The calyces lose their cup shape; long obstruction thins the working kidney tissue.', V3(-1.45, 1.0, 0.3));
    api.part(kN, 'Normal kidney', 'Normal cortex thickness, cupped calyces and a slim pelvis, for comparison.', V3(1.4, 1.0, 0.3));
    api.part(urN, 'Normal ureter', 'Slim along its whole length.', V3(0.75, -0.5, 0.25));
    api.part(urO2, 'Ureter below the stone', 'Normal width: the dilation is only above the block.', V3(-0.35, -1.85, 0.4));
    api.part(bladder, 'Bladder', 'Both ureters enter its base.', V3(0.3, -2.1, 0.7));
  },
});

/* ---- 15. Polycystic kidney ---- */
MODELS.push({
  id: 'polycystic-kidney', set: 'Disease and transplant', title: 'Normal kidney vs polycystic kidney (ADPKD)',
  short: 'Enlarged kidney filled with cysts, beside a normal kidney',
  plain: 'In polycystic kidney disease, an inherited condition, fluid-filled sacs (cysts) grow in both kidneys over many years. The kidneys get much bigger and the cysts squeeze the working tissue between them.',
  points: [
    'Autosomal dominant polycystic kidney disease (ADPKD) is inherited; most families carry a variant in PKD1 or PKD2.',
    'Cysts grow from the tubules in both kidneys; the kidneys enlarge, often to several times normal size. Total kidney volume helps predict how fast function will fall.',
    'Common problems: high blood pressure, flank pain, cyst bleeding (blood in the urine), cyst infection and kidney stones. Liver cysts are common; some families have brain aneurysms.',
    'Kidney function often stays normal for years before it declines.',
    'Care: control blood pressure; in selected adults at risk of rapid progression, tolvaptan can slow cyst growth.',
  ],
  view: { pos: [0, 0.2, 6.2], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const kN = kidney(1); kN.scale.setScalar(0.6); kN.position.set(-1.2, 0.2, 0); R.add(kN);
    const kP = kidney(1, 0x9a6a50); kP.scale.setScalar(1.15); kP.position.set(1.0, 0.1, 0); R.add(kP);
    const cysts = new THREE.Group(); R.add(cysts);
    for (let i = 0; i < 40; i++) { const a = i * 2.39, h = ((i * 37) % 100) / 100 - 0.5; cysts.add(ball(0.12 + (i % 4) * 0.05, i % 9 === 0 ? 0x6e3324 : 0xe8cf8a, [1.0 + Math.cos(a) * 0.55, 0.1 + h * 1.9, Math.sin(a) * 0.35 + 0.05], { op: 0.95 })); }
    const base = cyl(1.9, 1.9, 0.08, 0x9aa1ab); base.position.set(0, -1.35, 0); R.add(base);
    api.part(kN, 'Normal kidney', 'About 11 cm long, smooth surface, normal inner structure.', V3(-1.5, 0.5, 0.3));
    api.part(kP, 'Polycystic kidney', 'Much larger, its outline distorted by cysts.', V3(1.6, 0.9, 0.3));
    api.part(cysts, 'Cysts', 'Fluid-filled sacs of many sizes, on the surface and throughout the inside.', V3(1.0, -0.4, 0.45));
  },
});

/* ---- 16. PD catheter in place ---- */
MODELS.push({
  id: 'pd-catheter-abdomen', set: 'Dialysis access and devices', title: 'Peritoneal dialysis catheter in place',
  short: 'Exit site, cuffs, tunnel, abdominal wall layers, pelvic tip, dialysate',
  plain: 'For peritoneal dialysis, a soft tube passes through the belly wall into the space inside the abdomen. Dialysis fluid runs in, stays for some hours while the lining of the belly filters the blood, and then drains out.',
  points: [
    'The exit site points downward, which helps keep it clean and dry.',
    'The superficial cuff sits in the fat about 2 cm inside the exit site; the deep cuff sits in the rectus muscle, just outside the peritoneum. Tissue grows into both and seals the tunnel.',
    'The tip lies deep in the pelvis (behind the bladder), where fluid collects and drains best.',
    'The peritoneum is the filter: wastes pass into the fluid by diffusion, and glucose in the fluid draws out extra water (ultrafiltration).',
    'Constipation and a tip that has moved out of the pelvis are common causes of poor drainage.',
  ],
  view: { pos: [0.3, 0.2, 6.4], target: [0, -0.2, 0] },
  build(api) {
    const R = api.root;
    const wall = new THREE.Group(); R.add(wall);
    const sk = mesh(new THREE.BoxGeometry(1.4, 2.4, 0.08), C.skin); sk.position.set(1.0, -0.3, 0.9); wall.add(sk);
    const fat = mesh(new THREE.BoxGeometry(1.4, 2.4, 0.18), C.fat); fat.position.set(1.0, -0.3, 0.76); wall.add(fat);
    const rect = mesh(new THREE.BoxGeometry(1.4, 2.4, 0.2), C.muscle); rect.position.set(1.0, -0.3, 0.55); wall.add(rect);
    const per = mesh(new THREE.BoxGeometry(1.4, 2.4, 0.03), 0xe9d6cf, { op: 0.8 }); per.position.set(1.0, -0.3, 0.43); wall.add(per);
    const cath = tube([V3(1.1, -1.3, 1.1), V3(1.05, -0.9, 0.85), V3(0.85, -0.6, 0.6), V3(0.55, -0.6, 0.35), V3(0.1, -1.6, 0.0)], 0.04, C.cath, { seg: 64 }); R.add(cath);
    const c1 = cyl(0.07, 0.07, 0.16, C.cuff); c1.position.set(1.06, -0.98, 0.8); R.add(c1);
    const c2 = cyl(0.07, 0.07, 0.16, C.cuff); c2.position.set(0.8, -0.6, 0.55); c2.rotation.z = 1.2; R.add(c2);
    const bowel = new THREE.Group(); R.add(bowel);
    for (let i = 0; i < 5; i++) bowel.add(tube([V3(-1.1, 0.8 - i * 0.25, 0.1), V3(0, 0.95 - i * 0.25, 0.25), V3(1.0, 0.8 - i * 0.25, 0.1)], 0.12, 0xd99a86, { seg: 32 }));
    const fluid = ball(1, 0xf0dc8a, [0, -1.5, -0.1], { op: 0.45, scale: [1.2, 0.45, 0.6] }); R.add(fluid);
    const bladder = ball(1, 0xe3a39a, [0, -1.55, 0.45], { scale: [0.45, 0.32, 0.3] }); R.add(bladder);
    api.part(cath, 'Exit site', 'Where the catheter leaves the skin; it points downward.', V3(1.1, -1.35, 1.2));
    api.part(c1, 'Superficial cuff', 'In the fat about 2 cm inside the exit site.', V3(1.15, -0.98, 0.95));
    api.part(c2, 'Deep cuff', 'In the rectus muscle, just outside the peritoneum.', V3(0.8, -0.55, 0.7));
    api.part(rect, 'Abdominal wall layers', 'Skin, fat, rectus sheath, rectus muscle, then the peritoneum.', V3(1.5, 0.4, 0.95));
    api.part(per, 'Peritoneum', 'The thin lining of the abdomen; it acts as the dialysis filter.', V3(1.5, 0.7, 0.5));
    api.part(fluid, 'Dialysate', 'Dialysis fluid pooled low in the abdomen and pelvis.', V3(-0.8, -1.4, 0.3));
    api.part(bowel, 'Bowel', 'The fluid bathes the bowel loops; constipation can block drainage.', V3(-0.6, 0.6, 0.5));
    api.part(bladder, 'Bladder', 'The catheter tip lies behind it, deep in the pelvis.', V3(0.3, -1.5, 0.8));
  },
});

/* ---- 17. AV graft ---- */
MODELS.push({
  id: 'av-graft', set: 'Dialysis access and devices', title: 'Arteriovenous graft (forearm loop)',
  short: 'Loop graft, arterial and venous anastomoses, venous outflow stenosis',
  plain: 'When the arm veins are not good enough for a fistula, a soft man-made tube (graft) is placed under the skin to join an artery to a vein. Dialysis needles go into the graft.',
  points: [
    'A synthetic tube, usually expanded PTFE, joins an artery to a vein under the skin; a forearm loop joins the brachial artery and a vein at the elbow.',
    'A graft can usually be used within weeks, sooner than a fistula, which needs time to mature.',
    'The most common problem is narrowing (stenosis) at or just beyond the venous anastomosis, from scar-like tissue growth; it can lead to clotting.',
    'Check the graft every day: a buzz (thrill) and a pulse that is soft, not hard and pounding. A change can be the first sign of narrowing.',
    'Grafts clot and get infected more often than fistulas.',
  ],
  view: { pos: [0, 0.2, 6], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const arm = cyl(0.75, 0.55, 4.2, C.skin, { op: 0.35 }); arm.position.set(0, 0, -0.2); R.add(arm);
    const art = tube([V3(0.25, 2.2, 0.2), V3(0.2, 1.4, 0.25), V3(0.15, -2.0, 0.1)], 0.07, C.artery); R.add(art);
    const vein = tube([V3(-0.35, 2.2, 0.25), V3(-0.38, 1.4, 0.3), V3(-0.35, 0.8, 0.3)], 0.1, C.vein); R.add(vein);
    const graft = tube([V3(0.2, 1.4, 0.3), V3(0.35, 0.2, 0.45), V3(0.2, -1.3, 0.5), V3(-0.25, -1.3, 0.5), V3(-0.4, 0.2, 0.45), V3(-0.38, 1.3, 0.35)], 0.09, 0xf2f2ee, { seg: 96 }); R.add(graft);
    const sten = ball(0.11, 0xe8dccf, [-0.37, 1.6, 0.3], { scale: [1, 1.4, 1] }); R.add(sten);
    api.part(graft, 'Graft loop', 'A synthetic tube under the skin; dialysis needles go into it.', V3(0.0, -1.4, 0.65));
    api.part(art, 'Arterial anastomosis', 'The graft joined to the side of the brachial artery near the elbow.', V3(0.35, 1.45, 0.4));
    api.part(vein, 'Venous anastomosis', 'The graft joined to the side of a vein at the elbow.', V3(-0.5, 1.35, 0.45));
    api.part(sten, 'Venous outflow stenosis', 'Narrowing just beyond the venous anastomosis, the most common site of graft failure.', V3(-0.55, 1.65, 0.45));
  },
});

/* ---- 18. Kidney biopsy ---- */
MODELS.push({
  id: 'kidney-biopsy', set: 'Disease and transplant', title: 'Ultrasound-guided kidney biopsy',
  short: 'Prone, posterior approach, needle to the lower-pole cortex',
  plain: 'For a kidney biopsy you lie face down. Using ultrasound to see the kidney, the doctor passes a thin needle through the back into the lower end of the kidney and takes a few thin cores of tissue to look at under the microscope.',
  points: [
    'The patient lies prone (face down); the kidney is approached from the back with real-time ultrasound guidance.',
    'The target is the cortex of the lower pole, away from the large vessels at the hilum and the collecting system.',
    'A spring-loaded core needle takes a few cores; they are examined by light microscopy, immunofluorescence and electron microscopy.',
    'The main risk is bleeding: blood pressure, blood counts and clotting are checked beforehand, and blood thinners are stopped as the team directs.',
    'Afterward the patient rests and is watched for some hours, including for blood in the urine.',
  ],
  view: { pos: [0, 0.4, 6], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const back = mesh(new THREE.BoxGeometry(3.2, 3.2, 0.1), C.skin, { op: 0.4 }); back.position.set(0, 0, 0.9); R.add(back);
    const mus = mesh(new THREE.BoxGeometry(1.6, 2.6, 0.35), C.muscle, { op: 0.5 }); mus.position.set(-0.7, 0, 0.6); R.add(mus);
    const k = kidney(-1); k.scale.setScalar(0.7); k.position.set(-0.7, 0.1, 0); R.add(k);
    const ribs = new THREE.Group(); R.add(ribs);
    [1.1, 1.4].forEach(y => ribs.add(tube([V3(-1.6, y - 0.2, 0.5), V3(-0.6, y, 0.6), V3(0.2, y + 0.1, 0.5)], 0.06, C.bone)));
    const spine = cyl(0.2, 0.2, 3, C.bone); spine.position.set(0.4, 0, 0.4); R.add(spine);
    const needle = tube([V3(-1.6, -1.5, 1.6), V3(-0.8, -0.45, 0.25)], 0.012, 0xcfd6dd, { seg: 8 }); R.add(needle);
    const probe = mesh(new THREE.BoxGeometry(0.5, 0.18, 0.3), 0x7f8a96); probe.position.set(-1.25, -1.15, 1.15); R.add(probe);
    api.part(k, 'Left kidney (lower pole)', 'The biopsy target: the outer cortex of the lower pole.', V3(-0.8, -0.4, 0.35));
    api.part(needle, 'Biopsy needle', 'Passes in the ultrasound plane to the cortex, away from the hilum and collecting system.', V3(-1.3, -1.1, 1.0));
    api.part(probe, 'Ultrasound probe', 'Shows the kidney and the needle in real time.', V3(-1.25, -1.15, 1.4));
    api.part(ribs, '11th and 12th ribs', 'Lie above the lower pole; the needle stays below them.', V3(-0.6, 1.4, 0.75));
    api.part(mus, 'Back muscles and fat', 'The layers the needle crosses before the kidney.', V3(-1.2, 0.5, 0.85));
    api.part(spine, 'Spine', 'Midline landmark.', V3(0.4, 0.5, 0.65));
  },
});

/* ---- 19. Vasa recta ---- */
MODELS.push({
  id: 'vasa-recta', set: 'Microanatomy', title: 'Juxtamedullary nephron and vasa recta',
  short: 'Long loop of Henle, hairpin blood vessels and the medullary salt gradient',
  plain: 'Some nephrons have very long loops that dip deep into the kidney. Together with hairpin-shaped blood vessels beside them, they build a salt gradient deep in the kidney that lets you make concentrated urine when you are short of water.',
  points: [
    'Juxtamedullary nephrons start near the border of cortex and medulla and have long loops of Henle that reach the inner medulla.',
    'The loop works as a countercurrent multiplier: the thick ascending limb pumps salt out without water, building a gradient that rises toward the papilla.',
    'The vasa recta arise from the efferent arterioles of these glomeruli and run down and back up in hairpins (countercurrent exchange), feeding the medulla without washing the gradient away.',
    'Medullary blood flow is slow and the inner medulla has little oxygen, which makes it vulnerable to injury.',
    'Antidiuretic hormone (vasopressin) opens water channels in the collecting duct; water moves into the salty medulla and the urine becomes concentrated.',
  ],
  view: { pos: [0, 0, 6.2], target: [0, -0.2, 0] },
  build(api) {
    const R = api.root;
    const zones = new THREE.Group(); R.add(zones);
    [[0xe8c9a8, 1.3], [0xd99080, -0.1], [0xa8494a, -1.5]].forEach(([c, y]) => { const z = mesh(new THREE.BoxGeometry(3.2, 1.4, 0.05), c, { op: 0.55 }); z.position.set(0, y, -0.4); zones.add(z); });
    const glom = ball(0.22, C.artery, [-0.6, 0.75, 0]); R.add(glom);
    const loopD = tube([V3(-0.4, 0.7, 0), V3(-0.35, -2.0, 0)], 0.05, C.thin); R.add(loopD);
    const loopA = tube([V3(-0.2, -2.0, 0), V3(-0.15, 0.7, 0)], 0.06, C.tal); R.add(loopA);
    const cd = tube([V3(0.7, 2.0, 0), V3(0.7, -2.2, 0)], 0.08, C.cd); R.add(cd);
    const vrD = tube([V3(-0.75, 0.6, 0.15), V3(-0.65, -2.0, 0.15)], 0.03, C.artery); R.add(vrD);
    const vrA = tube([V3(-0.5, -2.0, 0.18), V3(-0.55, 0.6, 0.18)], 0.035, C.vein); R.add(vrA);
    api.part(glom, 'Juxtamedullary glomerulus', 'Sits near the border of cortex and medulla.', V3(-0.6, 0.95, 0.2));
    api.part(loopD, 'Descending thin limb', 'Lets water out into the salty medulla.', V3(-0.4, -0.6, 0.15));
    api.part(loopA, 'Ascending limb', 'Pumps salt out without water (thick part), building the gradient.', V3(-0.15, 0.2, 0.15));
    api.part(cd, 'Collecting duct', 'Water leaves it under antidiuretic hormone, concentrating the urine.', V3(0.75, -0.6, 0.15));
    api.part(vrD, 'Descending vasa recta', 'Blood running down into the medulla.', V3(-0.75, -1.2, 0.3));
    api.part(vrA, 'Ascending vasa recta', 'Blood running back up; the hairpin keeps the gradient in place.', V3(-0.5, -1.2, 0.35));
    api.part(zones, 'Cortex to inner medulla gradient', 'Salt concentration rises from the cortex to the tip of the papilla.', V3(1.3, -1.5, -0.3));
  },
});

/* ---- 20. Hemodialysis circuit ---- */
MODELS.push({
  id: 'hd-circuit', set: 'Dialysis access and devices', title: 'The hemodialysis circuit',
  short: 'Needles, blood pump, heparin, dialyzer, venous chamber, air detector',
  plain: 'During hemodialysis, blood leaves the arm through one needle, is pumped through the dialyzer (the artificial kidney) where it is cleaned, passes an air trap and an air detector, and returns through a second needle.',
  points: [
    'Blood leaves through the arterial needle, nearer the anastomosis, and returns through the venous needle, farther along the vein toward the heart.',
    'The roller pump sits on the arterial line; the pressure before it (arterial pressure) is negative.',
    'Heparin is infused after the pump and before the dialyzer to stop the circuit clotting.',
    'In the dialyzer, blood flows one way inside the fibers and dialysate the opposite way outside them (countercurrent), keeping the gradient for diffusion.',
    'The venous drip chamber traps air and measures venous pressure; the air detector and line clamp are the last safety step before blood returns.',
  ],
  view: { pos: [0, 0.3, 6.6], target: [0, 0, 0] },
  build(api) {
    const R = api.root;
    const arm = cyl(0.3, 0.25, 2.6, C.skin); arm.rotation.z = Math.PI / 2; arm.position.set(-1.6, -1.2, 0); R.add(arm);
    const aLine = tube([V3(-2.2, -1.0, 0.2), V3(-2.0, 0.2, 0.2), V3(-0.8, 0.9, 0.2), V3(0.4, 0.9, 0.2)], 0.04, C.artery, { seg: 48 }); R.add(aLine);
    const pump = cyl(0.3, 0.3, 0.15, 0x8a95a3); pump.rotation.x = Math.PI / 2; pump.position.set(-0.6, 0.9, 0.2); R.add(pump);
    const dz = cyl(0.18, 0.18, 1.6, 0xeef2f6); dz.position.set(0.6, 0.2, 0.2); R.add(dz);
    const vLine = tube([V3(0.6, 1.1, 0.2), V3(1.4, 1.2, 0.2), V3(1.6, 0, 0.2), V3(-1.0, -1.0, 0.2)], 0.04, C.vein, { seg: 48 }); R.add(vLine);
    const vch = cyl(0.12, 0.12, 0.4, 0xdfe7ef); vch.position.set(1.55, 0.5, 0.2); R.add(vch);
    const air = mesh(new THREE.BoxGeometry(0.25, 0.25, 0.25), 0x5b6675); air.position.set(1.3, -0.3, 0.2); R.add(air);
    const hep = mesh(new THREE.BoxGeometry(0.45, 0.2, 0.2), 0xb7c2cf); hep.position.set(-0.1, 1.3, 0.2); R.add(hep);
    const dia = tube([V3(0.8, 0.8, 0.2), V3(1.0, 0.8, -0.6), V3(1.0, -0.4, -0.6), V3(0.8, -0.4, 0.2)], 0.035, C.teal, { seg: 32 }); R.add(dia);
    api.part(arm, 'Arteriovenous fistula', 'The access: blood leaves through one needle and returns through the other.', V3(-1.6, -1.45, 0.35));
    api.part(aLine, 'Arterial line', 'Carries blood from the patient to the pump and dialyzer.', V3(-1.5, 0.75, 0.35));
    api.part(pump, 'Blood pump', 'A roller pump on the arterial side.', V3(-0.6, 0.9, 0.45));
    api.part(hep, 'Heparin pump', 'Infuses heparin after the blood pump, before the dialyzer.', V3(-0.1, 1.45, 0.35));
    api.part(dz, 'Dialyzer', 'The artificial kidney: blood inside the fibers, dialysate outside, flowing opposite ways.', V3(0.6, 0.2, 0.45));
    api.part(dia, 'Dialysate lines', 'Fresh dialysate in near the blood outlet, spent dialysate out near the blood inlet.', V3(1.05, 0.2, -0.6));
    api.part(vch, 'Venous drip chamber', 'Traps air and measures venous pressure.', V3(1.55, 0.75, 0.4));
    api.part(air, 'Air detector and clamp', 'The last safety check: stops the pump and clamps the line if air is seen.', V3(1.3, -0.3, 0.45));
    api.part(vLine, 'Venous line', 'Returns cleaned blood to the patient.', V3(0.3, -0.55, 0.35));
  },
});

/* =====================================================================================================
   VIEWER
   ===================================================================================================== */
function start() {
  const root = document.getElementById('m3');
  if (!root) return;
  const stage = root.querySelector('.m3-stage'), canvasBox = root.querySelector('.m3-canvas'), overlay = root.querySelector('.m3-labels');
  const listBox = root.querySelector('.m3-list'), info = root.querySelector('.m3-info');
  const probe = document.createElement('canvas');
  if (!(probe.getContext('webgl2') || probe.getContext('webgl'))) {
    canvasBox.innerHTML = '<p class="m3-nogl">This browser cannot show 3D graphics (WebGL is off or not supported). The illustrated plates in the Atlas cover the same anatomy.</p>';
    return;
  }
  const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.getAttribute('data-shade') === 'epaper';
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, preserveDrawingBuffer: true });
  // Nov 30 2026: 1.5x cap. At 2x on a Retina Mac the realistic pass froze Chrome (Dr. Rivero's MacBook).
  renderer.setPixelRatio(Math.min(1.5, window.devicePixelRatio || 1));
  canvasBox.appendChild(renderer.domElement);
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(38, 1, 0.05, 100);
  const hemi = new THREE.HemisphereLight(0xffffff, 0x8a96a8, 1.15); scene.add(hemi);
  const key = new THREE.DirectionalLight(0xffffff, 1.5); key.position.set(3, 5, 6); scene.add(key); scene.add(key.target);
  const fill = new THREE.DirectionalLight(0xdfe8ff, 0.55); fill.position.set(-4, 2, -3); scene.add(fill);
  const rim = new THREE.DirectionalLight(0xfff1e6, 0); rim.position.set(-2, 3, -6); scene.add(rim);
  // Realistic mode (default; "Simple" is remembered per device): studio reflections, filmic color, shadows, ambient occlusion.
  const RKEY = 'rcm-atlas3d-real';
  const small = Math.min(screen.width, screen.height) < 700;
  let real = (() => { try { return localStorage.getItem(RKEY) !== '0'; } catch (e) { return true; } })();
  const pmrem = new THREE.PMREMGenerator(renderer);
  const envTex = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  renderer.shadowMap.type = THREE.PCFShadowMap;
  key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 4; key.shadow.bias = -0.0004; key.shadow.normalBias = 0.02;
  const AO = false;
  let composer = null, gtao = null;
  function buildComposer() {
    // Ambient occlusion (GTAO, 16 samples, redrawn every frame while the model turns) is OFF (Nov 30 2026): it saturated
    // the GPU on a MacBook until the tab froze. The realistic look keeps reflections, filmic color and shadows.
    if (!AO || composer || small) return;
    try {
      composer = new EffectComposer(renderer);
      composer.addPass(new RenderPass(scene, camera));
      gtao = new GTAOPass(scene, camera, 2, 2); gtao.blendIntensity = 0.85;
      gtao.updateGtaoMaterial({ radius: 0.35, distanceExponent: 1.6, thickness: 1.2, scale: 1.1, samples: 16 });
      composer.addPass(gtao); composer.addPass(new OutputPass());
    } catch (e) { composer = null; gtao = null; }
  }
  function applyLook() {
    renderer.toneMapping = real ? THREE.NeutralToneMapping : THREE.NoToneMapping;
    renderer.toneMappingExposure = real ? 0.9 : 1;
    renderer.shadowMap.enabled = real; key.castShadow = real;
    scene.environment = real ? envTex : null; scene.environmentIntensity = 0.55;
    hemi.intensity = real ? 0.25 : 1.15; key.intensity = real ? 2.2 : 1.5; fill.intensity = real ? 0.35 : 0.55; rim.intensity = real ? 1.1 : 0;
    if (real) buildComposer();
    scene.traverse(o => { if (o.material) (Array.isArray(o.material) ? o.material : [o.material]).forEach(x => (x.needsUpdate = true)); });
    dirty = true;
  }
  function draw() {
    if (real && composer) composer.render(); else renderer.render(scene, camera);
  }
  // Fit the shadow camera and the occlusion radius to the model.
  function lightFor(sph) {
    key.target.position.copy(sph.center); key.position.copy(sph.center).add(V3(3, 5, 6).normalize().multiplyScalar(sph.radius * 4));
    const c = key.shadow.camera, r = sph.radius * 1.3; c.left = -r; c.right = r; c.top = r; c.bottom = -r; c.near = sph.radius * 0.5; c.far = sph.radius * 8; c.updateProjectionMatrix();
    rim.position.copy(sph.center).add(V3(-2, 3, -6).normalize().multiplyScalar(sph.radius * 4));
    if (gtao) gtao.updateGtaoMaterial({ radius: sph.radius * 0.18 });
  }
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enableDamping = true; controls.dampingFactor = 0.08; controls.minDistance = 1.2; controls.maxDistance = 14;
  controls.addEventListener('change', () => (dirty = true));
  controls.addEventListener('start', () => (moved = true));
  let cur = null, parts = [], anims = [], toggles = [], sel = -1, dirty = true, playing = true, labelsOn = true, last = performance.now(), frame = 0;
  let moved = false, mode = 'explore', revealed = new Set(), quiz = null, life = false;
  const STORE = 'rcm-atlas3d-boxes';
  const boxes = () => { try { return JSON.parse(localStorage.getItem(STORE)) || {}; } catch (e) { return {}; } };
  const saveBox = (name, ok) => { try { const b = boxes(), mb = b[cur.m.id] || (b[cur.m.id] = {}); mb[name] = ok ? Math.min(5, (mb[name] || 1) + 1) : 1; localStorage.setItem(STORE, JSON.stringify(b)); } catch (e) {} };

  // ----- list of models -----
  const sets = [];
  // A model marked needsLife stays hidden until its realistic file is built (no schematic-only models on the page).
  for (let i = MODELS.length - 1; i >= 0; i--) if (MODELS[i].needsLife && !hasLife(MODELS[i].id)) MODELS.splice(i, 1);
  MODELS.forEach(m => { let s = sets.find(x => x.name === m.set); if (!s) sets.push((s = { name: m.set, items: [] })); s.items.push(m); });
  listBox.innerHTML = sets.map(s => `<div class="m3-set"><div class="m3-set-h">${s.name}</div>` + s.items.map(m =>
    `<button type="button" class="m3-pick" data-id="${m.id}"><b>${m.title}</b><span>${(hasLife(m.id) && LIFE[m.id].short) || m.short}</span>${bytesOf(m) ? `<i class="m3-size">${mbText(bytesOf(m))}</i>` : ''}</button>`).join('') + '</div>').join('');
  info.addEventListener('click', e => { const b = e.target.closest('[data-retry]'); if (b) load(b.dataset.retry, false); });
  listBox.addEventListener('click', e => { const b = e.target.closest('.m3-pick'); if (b) { load(b.dataset.id, true); if (window.innerWidth < 900) stage.scrollIntoView({ behavior: reduce() ? 'auto' : 'smooth', block: 'start' }); } });

  function disposeTree(o) { o.traverse(c => { if (c.geometry) c.geometry.dispose(); if (c.material) (Array.isArray(c.material) ? c.material : [c.material]).forEach(x => x.dispose()); }); }
  // Frame the whole model whatever the stage shape: keep the model's viewing direction, fit its bounding sphere.
  function fit(m) {
    const box = new THREE.Box3(), tmp = new THREE.Box3();
    (cur ? cur.root : scene).updateMatrixWorld(true);
    (cur ? cur.root : scene).traverseVisible(o => { if (o.isMesh && !o.isInstancedMesh && !o.userData.noPick) { if (!o.geometry.boundingBox) o.geometry.computeBoundingBox(); tmp.copy(o.geometry.boundingBox).applyMatrix4(o.matrixWorld); box.union(tmp); } });
    const sph = box.getBoundingSphere(new THREE.Sphere());
    if (cur && !cur.real) { realize(cur.root, sph.radius); cur.real = true; if (real) applyLook(); }
    lightFor(sph);
    const vw = cur && cur.life ? (LIFE[m.id].view || LIFE_VIEW) : m.view;
    const dir = V3(...vw.pos).sub(V3(...vw.target)).normalize();
    const vf = THREE.MathUtils.degToRad(camera.fov), hf = 2 * Math.atan(Math.tan(vf / 2) * camera.aspect), f = Math.min(vf, hf);
    const dist = (sph.radius * (vw.zoom || 0.82)) / Math.sin(f / 2);
    controls.target.copy(sph.center); camera.position.copy(sph.center).addScaledVector(dir, dist * 0.92);
    controls.maxDistance = dist * 2.5; controls.minDistance = dist * 0.15; controls.update(); dirty = true;
  }


  // Download size and a progress readout. The biggest models are 4-6 MB, and a bare "Loading the 3D
  // model..." line with nothing moving reads as a page that is stuck (Dr. Rivero, Nov 30 2026).
  // function declarations, not const: the model list above calls them while it renders.
  function bytesOf(m) { return GLBSZ[hasLife(m.id) ? LIFE[m.id].file : m.id] || 0; }
  function mbText(n) { return n >= 1048576 ? (n / 1048576).toFixed(1) + ' MB' : Math.max(1, Math.round(n / 1024)) + ' KB'; }
  function loadNote(m) {
    const plain = info.querySelector('.m3-plain');
    if (!plain) return { progress() {}, done() {}, fail() {} };
    const total = bytesOf(m);
    plain.insertAdjacentHTML('afterend', '<p class="m3-note" data-loading>Loading the 3D model\u2026 <span data-pct></span></p>');
    const note = info.querySelector('[data-loading]'), pct = note.querySelector('[data-pct]');
    if (total) pct.textContent = '0% of ' + mbText(total);
    const slow = setTimeout(() => {
      if (!document.body.contains(note)) return;
      note.insertAdjacentHTML('afterend', '<p class="m3-note" data-loading-slow>This is a large model' + (total ? ' (' + mbText(total) + ')' : '') + '. On mobile data it can take a while \u2014 Wi-Fi is quicker.</p>');
    }, 8000);
    const done = () => { clearTimeout(slow); const sl = info.querySelector('[data-loading-slow]'); if (sl) sl.remove(); };
    return {
      progress(e) { if (!e) return; const t = e.total || total; if (!t) return; pct.textContent = Math.min(99, Math.round(e.loaded / t * 100)) + '% of ' + mbText(t); },
      done,
      fail() {
        done(); const n = info.querySelector('[data-loading]'); if (!n) return;
        n.innerHTML = 'The 3D model could not load. Check your connection and try again. <button type="button" class="m3-retry" data-retry="' + m.id + '">Try again</button>';
      },
    };
  }

  function load(id, push) {
    const m = MODELS.find(x => x.id === id) || MODELS[0];
    if (cur) { scene.remove(cur.root); disposeTree(cur.root); }
    const group = new THREE.Group(); scene.add(group);
    parts = []; anims = []; toggles = []; sel = -1; revealed = new Set(); quiz = null;
    const api = {
      root: group,
      part(obj, name, gloss, anchor, alt) { parts.push({ obj, name, gloss, anchor: anchor.isVector3 ? anchor : V3(...anchor), alt }); if (obj) obj.userData.part = parts.length - 1; if (alt) alt.userData.part = parts.length - 1; },
      toggle(k, label, on, fn) { toggles.push({ k, label, on, fn }); },
      anim(fn) { anims.push(fn); },
    };
    if (hasLife(m.id)) { loadLife(m, group, push); return; }
    if (GLB[m.id]) {
      const dry = new THREE.Group(); const real = api.root; api.root = dry; m.build(api); disposeTree(dry); api.root = real;
      const meta = parts.map(p => ({ name: p.name, gloss: p.gloss })); parts = []; anims = []; toggles = [];
      cur = { m, root: group, loading: true }; renderInfo(); renderLabels();
      const ln = loadNote(m);
      new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync(GLB_DIR + GLB[m.id], ln.progress).then(g => {
        ln.done();
        if (!cur || cur.m !== m) return;
        group.add(g.scene); g.scene.updateMatrixWorld(true);
        g.scene.traverse(o => { if (o.userData && (o.userData.defaultVisible === false || o.userData.flowPath)) o.visible = false; if (/^x_/.test(o.name)) o.userData.noPick = true; });
        const node = k => g.scene.getObjectByName(k);
        meta.forEach(p => {
          const k = keyOf(p.name), o = node(k), lab = node(k + '__label');
          if (!o && !lab) return;
          const at = V3();
          if (lab) lab.getWorldPosition(at); else new THREE.Box3().setFromObject(o).getCenter(at);
          group.worldToLocal(at); api.part(o && o.isObject3D && (o.isMesh || o.children.length) ? o : null, p.name, p.gloss, at);
        });
        const paths = [];
        g.scene.traverse(o => { if (/^path_/.test(o.name) && (o.isLine || o.isLineSegments || o.isMesh) && o.geometry) {
          const a = o.geometry.attributes.position, pts = []; for (let i = 0; i < a.count; i++) pts.push(V3(a.getX(i), a.getY(i), a.getZ(i)).applyMatrix4(o.matrixWorld));
          o.visible = false; o.userData.noPick = true; if (pts.length > 1) paths.push([o.name, new THREE.CatmullRomCurve3(pts.map(v => group.worldToLocal(v.clone())))]); } });
        const kinds = {}; paths.forEach(([n, c]) => { const k = n.replace(/^path_/, '').replace(/_\d+$/, ''); (kinds[k] = kinds[k] || []).push(c); });
        const flows = Object.keys(kinds).map(k => { const f = flow(kinds[k], { count: Math.min(90, 14 * kinds[k].length + 20), speed: 0.7, size: 0.03, color: FLOW_COLORS[k] || 0xffffff }); group.add(f); return f; });
        if (flows.length) { anims.push((dt, k) => flows.forEach(f => f.userData.update(dt, k))); toggles.push({ k: 'flow', label: 'Show flow', on: true, fn: on => flows.forEach(f => (f.visible = on)) }); }
        (GLB_TOGGLES[m.id] || []).forEach(([label, on, show, hide]) => toggles.push({ k: label, label, on, fn: v => { show.forEach(n => { const o = node(n); if (o) o.visible = v; }); hide.forEach(n => { const o = node(n); if (o) o.visible = !v; }); } }));
        toggles.forEach(t => t.fn(t.on));
        cur.loading = false; renderInfo(); renderLabels(); fit(m);
      }).catch(() => { if (cur && cur.m === m) ln.fail(); });
      root.querySelectorAll('.m3-pick').forEach(b => b.classList.toggle('on', b.dataset.id === m.id));
      if (push) { try { history.replaceState(null, '', '#' + m.id); } catch (e) {} }
      document.title = m.title + ' · 3D Models · Nephrology Visual Atlas';
      return;
    }
    m.build(api);
    toggles.forEach(t => t.fn(t.on));
    cur = { m, root: group }; moved = false;
    root.querySelectorAll('.m3-pick').forEach(b => b.classList.toggle('on', b.dataset.id === m.id));
    renderInfo(); renderLabels(); fit(m);
    if (push) { try { history.replaceState(null, '', '#' + m.id); } catch (e) {} }
    document.title = m.title + ' · 3D Models · Nephrology Visual Atlas';
  }

  // Realistic model: the lifelike file with its numbered parts (LIFE[id].parts); its own textures and materials are kept.
  function loadLife(m, group, push) {
    cur = { m, root: group, loading: true, life: true, real: true }; moved = false;
    renderInfo(); renderLabels();
    const ln = loadNote(m);
    new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync(GLB_DIR + GLB[LIFE[m.id].file], ln.progress).then(g => {
      ln.done();
      if (!cur || cur.root !== group) return;
      g.scene.traverse(o => { if (o.isMesh) { o.castShadow = o.receiveShadow = true; } });
      group.add(g.scene); cur.loading = false;
      const meta = {}; { const dry = new THREE.Group(), keep = parts; parts = []; m.build({ root: dry, part(o, n, gl) { meta[n] = gl; }, toggle() {}, anim() {} }); disposeTree(dry); parts = keep; }
      parts = (LIFE[m.id].parts || []).map(([name, at, gloss]) => ({ obj: null, name, gloss: gloss || meta[name] || '', anchor: V3(...at) }));
      renderInfo(); renderLabels();
      fit(m); applyLook();
    }).catch(() => { if (cur && cur.root === group) ln.fail(); });
    root.querySelectorAll('.m3-pick').forEach(b => b.classList.toggle('on', b.dataset.id === m.id));
    if (push) { try { history.replaceState(null, '', '#' + m.id); } catch (e) {} }
    document.title = m.title + ' · 3D Models · Nephrology Visual Atlas';
  }
  function viewSwitch(m) {
    if (!LIFE_SWITCH || !hasLife(m.id)) return '';
    return `<div class="m3-modes m3-view" role="tablist" aria-label="Model view">${[['lab', 'Labeled model'], ['life', 'Realistic view']].map(([k, l]) => `<button type="button" role="tab" data-view="${k}" aria-selected="${(k === 'life') === life}">${l}</button>`).join('')}</div>`;
  }
  function bindView() {
    info.querySelectorAll('[data-view]').forEach(b => b.addEventListener('click', () => { const v = b.dataset.view === 'life'; if (v !== life) { life = v; load(cur.m.id, true); } }));
  }

  const badge = root.querySelector('.m3-badge');
  function renderInfo() {
    const m = cur.m;
    if (badge) badge.textContent = (cur.life ? '3D model' : 'Schematic') + ' · not to scale · © renalcarematters.com';
    if (cur.life) {
      info.innerHTML = `<div class="m3-k">${m.set}</div><h2>${m.title}</h2>${viewSwitch(m)}
        <p class="m3-plain"><b>In plain words.</b> ${LIFE[m.id].what}</p>
        ${parts.length ? `<div class="m3-modes" role="tablist" aria-label="Study mode">${[['explore', 'Explore'], ['cards', 'Flashcards'], ['quiz', 'Quiz me']].map(([k, l]) => `<button type="button" role="tab" data-mode="${k}" aria-selected="${mode === k}">${l}</button>`).join('')}</div>
        <div class="m3-sel" aria-live="polite"></div><div class="m3-q" aria-live="polite"></div>
        <h3 class="m3-ph">${mode === 'cards' ? 'Parts: tap a number to reveal its name' : 'Parts'}</h3><ol class="m3-parts">${parts.map((p, i) => `<li><button type="button" data-p="${i}"><span class="n">${i + 1}</span><span class="nm">${p.name}</span></button></li>`).join('')}</ol>
        ${mode === 'cards' ? '<div class="m3-cardbar"><button type="button" data-c="all">Reveal all</button><button type="button" data-c="none">Hide all</button></div>' : ''}` : ''}
        <h3>Teaching points</h3><ul class="m3-pts">${m.points.map(x => `<li>${x}</li>`).join('')}</ul>
        <p class="m3-note">3D model made for this site (AI-assisted from reference images, then checked against the anatomy). Tap a numbered dot or a part name to learn what it is. Not to scale. Drag to turn, pinch or scroll to zoom.</p>`;
      bindView();
      info.querySelectorAll('[data-p]').forEach(b => b.addEventListener('click', () => tapPart(+b.dataset.p, true)));
      info.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));
      info.querySelectorAll('[data-c]').forEach(b => b.addEventListener('click', () => { revealed = b.dataset.c === 'all' ? new Set(parts.map((_, i) => i)) : new Set(); syncHidden(); }));
      root.classList.toggle('m3-mode-cards', mode === 'cards' && parts.length > 0); root.classList.toggle('m3-mode-quiz', mode === 'quiz' && parts.length > 0);
      syncHidden(); if (mode === 'quiz' && parts.length) quizStart();
      return;
    }
    info.innerHTML = `<div class="m3-k">${m.set}</div><h2>${m.title}</h2>${viewSwitch(m)}
      <p class="m3-plain"><b>In plain words.</b> ${m.plain}</p>
      <div class="m3-ctl">${toggles.map((t, i) => `<label class="m3-tg"><input type="checkbox" data-t="${i}" ${t.on ? 'checked' : ''}><span>${t.label}</span></label>`).join('')}</div>
      <div class="m3-modes" role="tablist" aria-label="Study mode">${[['explore', 'Explore'], ['cards', 'Flashcards'], ['quiz', 'Quiz me']].map(([k, l]) => `<button type="button" role="tab" data-mode="${k}" aria-selected="${mode === k}">${l}</button>`).join('')}</div>
      <div class="m3-sel" aria-live="polite"></div>
      <div class="m3-q" aria-live="polite"></div>
      <h3 class="m3-ph">${mode === 'cards' ? 'Parts: tap a number to reveal its name' : 'Parts'}</h3><ol class="m3-parts">${parts.map((p, i) => `<li><button type="button" data-p="${i}"><span class="n">${i + 1}</span><span class="nm">${p.name}</span></button></li>`).join('')}</ol>
      ${mode === 'cards' ? '<div class="m3-cardbar"><button type="button" data-c="all">Reveal all</button><button type="button" data-c="none">Hide all</button></div>' : ''}
      <h3>Teaching points</h3><ul class="m3-pts">${m.points.map(x => `<li>${x}</li>`).join('')}</ul>
      <p class="m3-note">Schematic model built for this site, not to scale. Drag to turn, pinch or scroll to zoom, two-finger drag or right-drag to move.</p>`;
    bindView();
    info.querySelectorAll('[data-t]').forEach(c => c.addEventListener('change', () => { const t = toggles[+c.dataset.t]; t.on = c.checked; t.fn(t.on); dirty = true; }));
    info.querySelectorAll('[data-p]').forEach(b => b.addEventListener('click', () => tapPart(+b.dataset.p, true)));
    info.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => setMode(b.dataset.mode)));
    info.querySelectorAll('[data-c]').forEach(b => b.addEventListener('click', () => { revealed = b.dataset.c === 'all' ? new Set(parts.map((_, i) => i)) : new Set(); syncHidden(); }));
    root.classList.toggle('m3-mode-cards', mode === 'cards'); root.classList.toggle('m3-mode-quiz', mode === 'quiz');
    syncHidden(); if (mode === 'quiz') quizStart();
  }

  function setMode(k) { mode = k; if (sel >= 0) select(sel, false); quiz = null; revealed = new Set(); renderInfo(); }
  // Flashcards: names hidden until revealed. Quiz: names hidden throughout.
  function syncHidden() {
    const hide = i => mode === 'quiz' || (mode === 'cards' && !revealed.has(i));
    overlay.querySelectorAll('.m3-dot').forEach(b => b.classList.toggle('hid', hide(+b.dataset.p)));
    info.querySelectorAll('.m3-parts [data-p]').forEach(b => b.classList.toggle('hid', hide(+b.dataset.p)));
    const ph = info.querySelector('.m3-ph'), ol = info.querySelector('.m3-parts');
    if (ph) ph.hidden = ol.hidden = mode === 'quiz';
    dirty = true;
  }
  function tapPart(i, fromList, hitObj) {
    if (mode === 'cards') { if (revealed.has(i)) revealed.delete(i); else revealed.add(i); syncHidden(); select(i, true); return; }
    if (mode === 'quiz') { quizAnswer(i, hitObj); return; }
    select(i, fromList);
  }

  // ----- quiz: "find it" (tap the part) and "name it" (pick the name), missed parts come back more often -----
  function pickParts(n) {
    const b = boxes()[cur.m.id] || {};
    const pool = parts.map((p, i) => ({ i, w: 6 - (b[p.name] || 1) + Math.random() * 2 }));
    pool.sort((a, c) => c.w - a.w);
    return pool.slice(0, Math.min(n, parts.length)).map(x => x.i).sort(() => Math.random() - 0.5);
  }
  function quizStart() { quiz = { list: pickParts(8), at: 0, score: 0, done: false }; quizAsk(); }
  function quizAsk() {
    const qb = info.querySelector('.m3-q'); if (!qb) return;
    if (sel >= 0) select(sel, false);
    if (quiz.at >= quiz.list.length) {
      qb.innerHTML = `<div class="m3-qh">Round complete</div><p class="m3-qs">${quiz.score} of ${quiz.list.length} correct.</p><p>Parts you missed come back more often next round. Your progress stays on this device.</p><div class="m3-qa"><button type="button" data-q="again">New round</button><button type="button" data-q="explore">Back to explore</button></div>`;
      qb.querySelector('[data-q=again]').onclick = quizStart; qb.querySelector('[data-q=explore]').onclick = () => setMode('explore');
      return;
    }
    const t = quiz.list[quiz.at], p = parts[t];
    quiz.t = t; quiz.answered = false;
    quiz.type = (quiz.at % 2 === 0) ? 'find' : 'name';
    const head = `<div class="m3-qh">Question ${quiz.at + 1} of ${quiz.list.length} · score ${quiz.score}</div>`;
    if (quiz.type === 'find') {
      qb.innerHTML = head + `<p class="m3-qp">Find: <b>${p.name}</b></p><p class="m3-qhint">Tap its numbered dot or the structure itself.</p>`;
    } else {
      const others = parts.map((_, i) => i).filter(i => i !== t && parts[i].name !== p.name).sort(() => Math.random() - 0.5).slice(0, 3);
      const ch = others.concat([t]).sort(() => Math.random() - 0.5);
      qb.innerHTML = head + `<p class="m3-qp">What is part <span class="n">${t + 1}</span>?</p><div class="m3-qc">${ch.map(i => `<button type="button" data-ch="${i}">${parts[i].name}</button>`).join('')}</div>`;
      qb.querySelectorAll('[data-ch]').forEach(b => b.onclick = () => quizAnswer(+b.dataset.ch, null, b));
      setGlow(p.obj, true); overlay.querySelectorAll('.m3-dot').forEach(b => b.classList.toggle('ask', +b.dataset.p === t));
    }
    dirty = true;
  }
  function quizAnswer(i, hitObj, btn) {
    if (!quiz || quiz.answered || quiz.at >= quiz.list.length) return;
    if (quiz.type === 'name' && !btn) return;   // in "name it" the answer is one of the buttons
    const t = quiz.t, p = parts[t];
    let ok = i === t || parts[i].name === p.name;
    if (!ok && hitObj) { let o = hitObj; while (o) { if (o === p.obj || o === p.alt) { ok = true; break; } o = o.parent; } }
    quiz.answered = true; if (ok) quiz.score++; saveBox(p.name, ok);
    const qb = info.querySelector('.m3-q');
    if (btn) { qb.querySelectorAll('[data-ch]').forEach(b => { b.disabled = true; if (+b.dataset.ch === t) b.classList.add('ok'); }); if (!ok) btn.classList.add('no'); }
    overlay.querySelectorAll('.m3-dot').forEach(b => { b.classList.toggle('ask', false); b.classList.toggle('ok', +b.dataset.p === t); b.classList.toggle('hid', +b.dataset.p !== t); });
    setGlow(p.obj, true);
    const fb = document.createElement('div'); fb.className = 'm3-qf ' + (ok ? 'ok' : 'no');
    fb.innerHTML = `<b>${ok ? 'Correct.' : 'Not quite.'}</b> <span class="n">${t + 1}</span> ${p.name}${p.gloss ? `: ${p.gloss}` : '.'}<div class="m3-qa"><button type="button">${quiz.at + 1 < quiz.list.length ? 'Next question' : 'See score'}</button></div>`;
    qb.appendChild(fb);
    fb.querySelector('button').onclick = () => { setGlow(p.obj, false); overlay.querySelectorAll('.m3-dot').forEach(b => b.classList.remove('ok')); quiz.at++; syncHidden(); quizAsk(); };
    dirty = true;
  }

  function renderLabels() {
    overlay.innerHTML = parts.map((p, i) => `<button type="button" class="m3-dot" data-p="${i}" aria-label="${i + 1}. ${p.name}"><span class="n">${i + 1}</span><span class="t">${p.name}</span></button>`).join('');
    overlay.querySelectorAll('.m3-dot').forEach(b => b.addEventListener('click', e => { e.stopPropagation(); tapPart(+b.dataset.p, false); }));
    overlay.classList.toggle('names', labelsOn);
  }

  const glow = new THREE.Color();
  function setGlow(obj, on) {
    if (!obj) return;
    obj.traverse(c => { if (c.material && c.material.emissive) { if (on) { glow.copy(c.material.color).multiplyScalar(0.45); c.material.emissive.copy(glow); } else c.material.emissive.setHex(0); } });
  }
  function select(i, fromList) {
    if (sel >= 0 && parts[sel]) setGlow(parts[sel].obj, false);
    sel = sel === i && !fromList ? -1 : i;
    if (sel >= 0) setGlow(parts[sel].obj, true);
    const box = info.querySelector('.m3-sel');
    box.innerHTML = sel >= 0 ? `<b><span class="n">${sel + 1}</span> ${parts[sel].name}</b>${parts[sel].gloss ? `<p>${parts[sel].gloss}</p>` : ''}` : '';
    box.classList.toggle('on', sel >= 0);
    overlay.querySelectorAll('.m3-dot').forEach(b => b.classList.toggle('on', +b.dataset.p === sel));
    info.querySelectorAll('[data-p]').forEach(b => b.classList.toggle('on', +b.dataset.p === sel));
    dirty = true;
  }

  // ----- picking on the canvas -----
  const ray = new THREE.Raycaster(), ndc = new THREE.Vector2(); let down = null;
  renderer.domElement.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY]; });
  renderer.domElement.addEventListener('pointerup', e => {
    if (!down || Math.hypot(e.clientX - down[0], e.clientY - down[1]) > 6) return;
    const r = renderer.domElement.getBoundingClientRect();
    ndc.set(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1);
    ray.setFromCamera(ndc, camera);
    const hits = ray.intersectObjects(cur.root.children, true).filter(h => h.object.visible && !h.object.userData.noPick);
    for (const h of hits) { let o = h.object; while (o && o.userData.part == null) o = o.parent; if (o) { tapPart(o.userData.part, false, h.object); return; } }
    if (sel >= 0 && mode === 'explore') select(sel, false);
  });

  // ----- toolbar -----
  root.querySelector('[data-a=reset]').addEventListener('click', () => { moved = false; fit(cur.m); });
  const bL = root.querySelector('[data-a=labels]');
  bL.addEventListener('click', () => { labelsOn = !labelsOn; overlay.classList.toggle('names', labelsOn); bL.setAttribute('aria-pressed', labelsOn); });
  const bP = root.querySelector('[data-a=play]');
  const syncPlay = () => { bP.setAttribute('aria-pressed', playing); bP.querySelector('span').textContent = playing ? 'Pause motion' : 'Play motion'; };
  bP.addEventListener('click', () => { playing = !playing; syncPlay(); dirty = true; });
  const bR = root.querySelector('[data-a=spin]');
  bR.addEventListener('click', () => { controls.autoRotate = !controls.autoRotate; controls.autoRotateSpeed = 1.2; bR.setAttribute('aria-pressed', controls.autoRotate); });
  root.querySelector('[data-a=full]').addEventListener('click', () => {
    const el = stage; if (document.fullscreenElement) document.exitFullscreen(); else if (el.requestFullscreen) el.requestFullscreen().catch(() => {});
  });
  root.querySelector('[data-a=snap]').addEventListener('click', () => {
    draw();
    const a = document.createElement('a'); a.download = cur.m.id + '-3d.png'; a.href = renderer.domElement.toDataURL('image/png'); a.click();
  });
  if (reduce()) playing = false; syncPlay();
  const bQ = document.createElement('button'); bQ.type = 'button'; bQ.dataset.a = 'real';
  bQ.title = 'Switch between realistic and simple rendering (simple is faster on older phones)';
  bQ.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 3a9 9 0 0 0 0 18z" fill="currentColor"/></svg><span></span>';
  const syncReal = () => { bQ.setAttribute('aria-pressed', real); bQ.querySelector('span').textContent = real ? 'Realistic' : 'Simple'; };
  bQ.addEventListener('click', () => { real = !real; try { localStorage.setItem(RKEY, real ? '1' : '0'); } catch (e) {} syncReal(); applyLook(); });
  const bSnap = root.querySelector('[data-a=snap]'); bSnap.parentNode.insertBefore(bQ, bSnap); syncReal(); applyLook();

  // ----- size, labels, loop -----
  function resize() {
    const w = canvasBox.clientWidth, h = canvasBox.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false); if (composer) composer.setSize(w, h); const was = camera.aspect; camera.aspect = w / h; camera.updateProjectionMatrix(); if (cur && Math.abs(was - camera.aspect) > 0.15 && !moved) fit(cur.m); dirty = true;
  }
  new ResizeObserver(resize).observe(canvasBox); resize();
  const v = V3(), dir = V3();
  function placeLabels(check) {
    const w = canvasBox.clientWidth, h = canvasBox.clientHeight, dots = overlay.children;
    for (let i = 0; i < parts.length; i++) {
      const p = parts[i], el = dots[i]; if (!el) continue;
      v.copy(p.anchor); cur.root.localToWorld(v); const dist = v.distanceTo(camera.position);
      v.project(camera);
      const off = v.z > 1 || v.x < -1.05 || v.x > 1.05 || v.y < -1.05 || v.y > 1.05;
      el.style.transform = `translate(${((v.x + 1) / 2) * w}px, ${((1 - v.y) / 2) * h}px)`;
      el.style.display = off ? 'none' : '';
      if (check && !off) {
        dir.copy(p.anchor); cur.root.localToWorld(dir); dir.sub(camera.position).normalize();
        ray.set(camera.position, dir);
        const hit = ray.intersectObjects(cur.root.children, true).find(x => x.object.visible && !x.object.userData.noPick && !(x.object.material && x.object.material.transparent && x.object.material.opacity < 0.6));
        let own = false; if (hit) { let o = hit.object; while (o) { if (o === p.obj || o === p.alt) { own = true; break; } o = o.parent; } }
        el.classList.toggle('behind', !!hit && !own && hit.distance < dist - 0.08);
      }
    }
    if (labelsOn) { // names that would overlap an earlier one shrink to their number
      const boxes = [];
      for (let i = 0; i < parts.length; i++) {
        const el = dots[i]; if (!el || el.style.display === 'none') continue;
        el.classList.remove('crowd');
        const r = el.getBoundingClientRect();
        if (boxes.some(b => r.left < b.right + 2 && r.right > b.left - 2 && r.top < b.bottom + 1 && r.bottom > b.top - 1)) el.classList.add('crowd');
        else boxes.push(r);
      }
    }
  }
  let visible = true;
  document.addEventListener('visibilitychange', () => { visible = !document.hidden; last = performance.now(); });
  function loop(now) {
    requestAnimationFrame(loop);
    if (!visible || !cur) return;
    const dt = Math.min(0.05, (now - last) / 1000); last = now;
    controls.update();
    const moving = playing && anims.length;
    if (moving) { anims.forEach(f => f(dt, 1)); dirty = true; }
    if (controls.autoRotate) dirty = true;
    if (!dirty) return;
    draw();
    placeLabels(frame++ % 6 === 0 || !moving);
    dirty = false;
  }
  new MutationObserver(() => { if (reduce()) { playing = false; syncPlay(); } dirty = true; }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme', 'data-shade'] });

  const fromHash = () => { const id = (location.hash || '').slice(1); return MODELS.some(m => m.id === id) ? id : null; };
  load(fromHash() || MODELS[0].id, false);
  window.addEventListener('hashchange', () => { const id = fromHash(); if (id && (!cur || id !== cur.m.id)) load(id, false); });
  requestAnimationFrame(loop);
  root.classList.add('ready');
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
