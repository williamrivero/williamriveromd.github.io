# Nephrology Visual Atlas — 3D model pack (Codex handoff, Nov 29 2026)

Purpose: replace the simple code-built shapes in the Atlas 3D viewer (`/guides/nephrology-atlas-3d`) with proper, anatomically accurate 3D models. The viewer (orbit controls, numbered labels, Explore / Flashcards / Quiz me modes, flow animation) is already built; it will load your files and find each part by its node name.

## Deliverables

- One binary glTF per model: `~/Downloads/Imago/3d/<id>.glb` (12 files, ids below). Also a preview render per model, `~/Downloads/Imago/3d/previews/<id>-front.png` and `<id>-oblique.png` (1600×1200), for the audit.
- `~/Downloads/Imago/3d/production/` : your build scripts (Blender bpy or Python trimesh/pygltflib), a validation log (Khronos glTF-Validator: 0 errors), and an audit note per model. Mark each model final in its note.
- Tools: build the meshes procedurally in code (Blender Python is ideal). No downloaded or third-party meshes (license), no photogrammetry, no image generation for geometry.

## Technical rules (every file)

- glTF 2.0 binary, Y up, +Z = toward the viewer (anterior), patient's RIGHT on -X for whole-body views. Model fits inside a box about 4 units tall, centered near the origin. Units arbitrary; consistent scale within a model.
- File size: ≤ 3 MB each, plain glTF (no Draco, no KTX2). Total triangles ≤ 250k per model. Smooth shading, clean normals, closed watertight shells for organs.
- Materials: PBR metallic-roughness, metallic 0, roughness 0.4–0.7, base colors from the palette below; small baked textures (≤ 1024 px, PNG/JPEG embedded) allowed for striations, fiber texture or cuff felt. Translucent shells (skin, capsule, fascia, Bowman capsule, ascites, housing) use alphaMode BLEND, opacity 0.12–0.35, doubleSided.
- **Node names are the contract.** Each part listed below is ONE named node (a mesh or a group) with exactly that name. The viewer reads `<key>` for picking and highlighting and places the label at the optional empty node `<key>__label` (put it on the visible surface of the part), else at the node's bounding-box center. Extra decorative nodes are fine; prefix them `x_`. A part with no physical structure of its own (for example `salt_retention_loop`, `capillary_lumen_blood_side`, `bowman_space_urine_side`, `hilum`) is an empty node placed where its label belongs.
- Flow paths: where listed, add each path as a mesh with a single LINE_STRIP primitive (or a chain of empties named `<path>_000`, `<path>_001`, …) in flow order; the viewer animates particles along them. Paths are invisible in the viewer.
- Toggle groups: where listed, the named group node must contain exactly those meshes.
- Text: none in the models (labels are HTML). No logos. American English in all notes and file names.
- Palette: artery #C0392B · vein #2F5FB0 · cortex #D99A86 · medulla #8F3A3E · capsule #B5655A · sinus fat #ECD9A0 · calyx/pelvis #F2E6CC · ureter #E2C86F · bone #E8E1D3 · muscle #A8584A · liver #8B3A2E · adrenal #D99A3E · heart #B33A3A · PCT #C97B3A · thin limbs #7AA6C9 · TAL #2F7F8A · DCT #8A6BBF · collecting duct #C9A227 · GBM #8FA3C0 · podocyte #6AA77A · catheter #F4F4F2 · Dacron cuff #F1E6C8 · dialysate #1A8F99.
- Accuracy: follow Constitution v1.0 Layer A anatomy (kidney convex border lateral, hilum medial, VAU front to back, calyces drain inward, arteries thick-walled, veins wide and thin-walled, ureters thin and muscular). Schematic proportions are acceptable; wrong relations are not.

## Models

### kidney-section.glb — Kidney: coronal cut section

Left kidney, coronal section, viewed from the front. Hilum on -X (medial), convex border on +X. Cut face exactly on the z=0 plane showing: pale cortex rim 1–1.5 cm equivalent with renal columns dipping between 8 medullary pyramids (darker, striated, apex/papilla pointing toward the sinus); each papilla cupped by a minor calyx; minor calyces → 2–3 major calyces → funnel renal pelvis exiting medially at the hilum → ureter descending inferiorly. Renal sinus fat around the collecting system. Arcuate vessels along the pyramid bases, interlobar vessels in the columns, interlobular toward the capsule; renal artery and renal vein entering at the hilum (vein anterior to artery). Back half of the kidney stays solid behind the cut face; supply a separate front half node.

Required part nodes (`key` — name shown — what the viewer says about it):
- `renal_capsule` — Renal capsule — Thin, tough fibrous coat around the kidney.
- `renal_cortex` — Renal cortex — Outer layer, about 1 to 1.5 cm thick: holds the glomeruli (the filters) and the convoluted tubules.
- `medullary_pyramid` — Medullary pyramid — Cone of straight tubules and vessels (striped look). Concentrates the urine.
- `renal_column` — Renal column — Cortex reaching down between two pyramids; the interlobar vessels run here.
- `papilla_and_minor_calyx` — Papilla and minor calyx — The pyramid tip (papilla) drips urine into a cup-shaped minor calyx.
- `major_calyx` — Major calyx — Two or three minor calyces join to form a major calyx.
- `renal_pelvis` — Renal pelvis — Funnel that collects urine and leaves the kidney at the hilum, medially.
- `ureter` — Ureter — Muscular tube carrying urine to the bladder by peristalsis.
- `renal_sinus_fat` — Renal sinus fat — Fat around the calyces, pelvis and vessels inside the kidney.
- `renal_artery` — Renal artery — Brings about a fifth of the cardiac output to the kidneys.
- `renal_vein` — Renal vein — Returns blood to the inferior vena cava; it lies in front of the artery at the hilum.
- `arcuate_artery` — Arcuate artery — Arches along the pyramid base, at the junction of cortex and medulla.
- `interlobar_artery` — Interlobar artery — Runs in a renal column between pyramids toward the cortex.
- `hilum` — Hilum — Notch on the medial border where the vein, artery and pelvis enter and leave.

Toggle groups / variants: front_half (whole closed front half; hidden when 'Cut open' is on); group_vessels (all intrarenal + hilar vessels)

### kidney-hilum.glb — Kidney hilum: vein, artery, pelvis

Closed left kidney seen from front-medial. At the hilum, front to back: renal vein (widest, thin-walled, blue) → renal artery (thick muscular wall, round lumen, red) → renal pelvis → ureter (posterior, exits inferiorly). Adrenal gland capping the upper pole. Perirenal fat (translucent yellow) and Gerota fascia (translucent gray envelope enclosing kidney, adrenal and fat). Upper pole more medial and posterior than the lower pole.

Required part nodes (`key` — name shown — what the viewer says about it):
- `renal_vein_front` — Renal vein (front) — Widest, thin-walled, and the most anterior structure at the hilum.
- `renal_artery_middle` — Renal artery (middle) — Thick muscular wall, round lumen; lies behind the vein.
- `renal_pelvis_back` — Renal pelvis (back) — The most posterior structure at the hilum.
- `ureter` — Ureter — Leaves the pelvis and runs down on the psoas muscle to the bladder.
- `hilum` — Hilum — Medial notch of the kidney, facing the spine.
- `upper_and_lower_poles` — Upper and lower poles — Upper pole is more medial and posterior; the lower pole is more lateral and anterior.
- `adrenal_gland` — Adrenal gland — Sits on the upper pole, inside Gerota fascia.
- `perirenal_fat` — Perirenal fat — Cushioning fat around the kidney.
- `gerota_renal_fascia` — Gerota (renal) fascia — Envelope around the kidney, adrenal and perirenal fat.

Toggle groups / variants: group_wraps (perirenal fat + Gerota fascia; hidden by default)

### retroperitoneum.glb — Kidneys in the body (retroperitoneum)

Anterior view, patient's right on the image left (-X). Spine T11–L5 with discs; psoas muscles diverging inferolaterally; both kidneys T12–L3 with the RIGHT kidney lower, upper poles tilted medially and posteriorly, hila facing anteromedially; aorta just left of midline (+X), bifurcating into common iliacs; IVC right of midline (-X); left renal vein long and crossing ANTERIOR to the aorta; right renal artery passing BEHIND the IVC; adrenals on the upper poles; ureters running down on the psoas and crossing the iliac vessels at the pelvic brim; liver (translucent) above the right kidney; spleen (translucent) above the left.

Required part nodes (`key` — name shown — what the viewer says about it):
- `right_kidney` — Right kidney — On the image left in this front view; lower than the left because of the liver.
- `left_kidney` — Left kidney — Higher; its upper pole reaches the 11th to 12th rib level.
- `liver` — Liver — Sits above the right kidney and pushes it down.
- `abdominal_aorta` — Abdominal aorta — Just left of midline; gives the renal arteries at about L1 to L2.
- `inferior_vena_cava` — Inferior vena cava — Right of midline; receives both renal veins.
- `left_renal_vein` — Left renal vein — Long; crosses in front of the aorta (it can be squeezed between the aorta and the superior mesenteric artery).
- `right_renal_artery` — Right renal artery — Passes behind the IVC to reach the right kidney.
- `adrenal_glands` — Adrenal glands — Cap the upper poles; they make aldosterone, cortisol and adrenaline.
- `psoas_muscle` — Psoas muscle — The kidneys and ureters lie on it.
- `ureters` — Ureters — Run down on the psoas and cross the iliac vessels at the pelvic brim.
- `spine_t11_to_l5` — Spine (T11 to L5) — The kidneys span about T12 to L3.

Toggle groups / variants: group_liver_spleen

### nephron.glb — The nephron, segment by segment

Single cortical/juxtamedullary nephron on a cortex/outer medulla/inner medulla background (three translucent bands). Glomerular tuft in Bowman capsule (cortex) with afferent (wider) and efferent arterioles at the vascular pole; convoluted proximal tubule → straight descending into medulla → thin descending limb → hairpin loop → thin ascending → thick ascending limb returning to touch its own glomerulus (macula densa plaque) → distal convoluted tubule → connecting tubule → collecting duct running down to the papilla, joined by a second collecting tubule. Segment colors: PCT orange-brown, thin limbs light blue, TAL teal, DCT purple, collecting duct gold.

Required part nodes (`key` — name shown — what the viewer says about it):
- `glomerulus` — Glomerulus — A knot of capillaries that filters plasma into Bowman capsule (about 180 L a day from both kidneys).
- `bowman_capsule` — Bowman capsule — Cup around the glomerulus that collects the filtrate.
- `afferent_arteriole` — Afferent arteriole — Brings blood into the glomerulus; wider than the efferent.
- `efferent_arteriole` — Efferent arteriole — Carries blood out; its narrowing keeps filtration pressure up.
- `proximal_convoluted_tubule` — Proximal convoluted tubule — Takes back about two-thirds of salt and water, nearly all glucose (SGLT2) and most bicarbonate.
- `descending_thin_limb` — Descending thin limb — Water leaves into the salty medulla; salt stays in.
- `loop_of_henle` — Loop of Henle — Hairpin turn deep in the medulla; builds the salt gradient that lets urine be concentrated.
- `thick_ascending_limb` — Thick ascending limb — NKCC2 pumps out about a quarter of filtered sodium, no water. Loop diuretics block NKCC2.
- `macula_densa` — Macula densa — Senses salt reaching the distal tubule and signals the glomerulus and renin (tubuloglomerular feedback).
- `distal_convoluted_tubule` — Distal convoluted tubule — NCC fine-tunes sodium (thiazide target); also handles calcium and magnesium.
- `collecting_duct` — Collecting duct — Aldosterone adjusts sodium and potassium; vasopressin opens water channels (aquaporin-2) to concentrate urine.
- `cortex` — Cortex — Outer kidney: glomeruli and convoluted tubules.
- `medulla` — Medulla — Inner kidney: loops and collecting ducts in a salty gradient.

Toggle groups / variants: the background bands are the `cortex` and `medulla` nodes (medulla = both medulla bands)

Flow paths: path_filtrate (one continuous line from Bowman space through every segment to the collecting duct end)

### glomerulus.glb — The glomerulus and its arterioles

Glomerulus with translucent Bowman capsule (sphere, parietal layer). Vascular pole on top: afferent arteriole (wider) in, efferent (narrower) out; 10–12 capillary loops forming a rounded lobulated tuft hanging from the vascular pole; mesangium at the core; podocytes (cell bodies with processes) on the outside of the loops; macula densa (distal tubule plaque) touching the vascular pole between the arterioles; juxtaglomerular (renin) cells in the afferent arteriole wall; urinary pole at the bottom opening into the proximal tubule.

Required part nodes (`key` — name shown — what the viewer says about it):
- `afferent_arteriole` — Afferent arteriole — Wider vessel bringing blood in. Its wall holds renin-making (juxtaglomerular) cells.
- `efferent_arteriole` — Efferent arteriole — Narrower vessel taking blood out. Angiotensin II constricts it; ACE inhibitors and ARBs relax it.
- `capillary_loops` — Capillary loops — Where filtration happens; their wall is the filtration barrier (see the next model).
- `podocytes` — Podocytes — Cells wrapping the capillaries with interlocking foot processes.
- `mesangium` — Mesangium — Supporting cells and matrix between the loops; IgA deposits here in IgA nephropathy.
- `bowman_capsule_and_space` — Bowman capsule and space — The cup and the space that collects filtrate.
- `urinary_pole_and_proximal_tubule` — Urinary pole and proximal tubule — Filtrate leaves here into the proximal tubule.
- `macula_densa` — Macula densa — Salt-sensing cells of the distal tubule touching the vascular pole.
- `juxtaglomerular_cells` — Juxtaglomerular cells — Release renin when pressure or salt delivery falls.

Toggle groups / variants: `bowman_capsule_and_space` is the translucent capsule node (toggled on and off)

Flow paths: path_blood_01 … path_blood_10 (afferent → each loop → efferent); path_filtrate_01, path_filtrate_02 (from the tuft surface through Bowman space to the proximal tubule)

### filtration-barrier.glb — The filtration barrier up close

A rectangular slab (about 4 × 2.4 units) of the glomerular capillary wall, blood side up: capillary lumen with red cells and albumin molecules on top; fenestrated endothelium (plate with round pores 70–100 nm scale); glomerular basement membrane (thick gray-blue gel layer); podocyte foot processes (parallel interdigitating rounded bars from two podocytes, alternate shades) with slit diaphragms (thin zipper-like bridges) in the gaps; podocyte cell body below in Bowman space.

Required part nodes (`key` — name shown — what the viewer says about it):
- `fenestrated_endothelium` — Fenestrated endothelium — Inner lining with open pores (about 70 to 100 nm): stops blood cells.
- `glomerular_basement_membrane` — Glomerular basement membrane — Type IV collagen gel; the main size barrier. Abnormal in Alport syndrome; antibodies target it in anti-GBM disease.
- `podocyte_foot_processes` — Podocyte foot processes — Interlocking feet of podocytes covering the outside of the capillary.
- `slit_diaphragm` — Slit diaphragm — Zipper-like protein bridge (nephrin, podocin) between feet: the last filter.
- `podocyte_cell_body` — Podocyte cell body — Floats in Bowman space; podocytes cannot divide, so their loss is permanent.
- `albumin` — Albumin — Mostly kept in the blood by size and charge; albumin in urine marks injury.
- `red_blood_cells` — Red blood cells — Too big for the endothelial pores. Red cells in urine suggest glomerular bleeding.
- `water_and_small_solutes` — Water and small solutes — Pass freely: about 180 liters of filtrate a day.
- `capillary_lumen_blood_side` — Capillary lumen (blood side)
- `bowman_space_urine_side` — Bowman space (urine side)

Flow paths: path_water_01 … path_water_08 (straight down through a pore, the GBM and a slit into Bowman space)

### av-fistula.glb — Arteriovenous fistula (radiocephalic)

Left forearm, volar side facing the camera, wrist on -X, elbow on +X, thumb side up (+Y). Translucent skin. Radial artery along the thumb side (flow elbow → wrist); ulnar artery on the other side; cephalic vein joined END to the SIDE of the radial artery near the wrist (radiocephalic); distal vein end toward the hand ligated (short stump with tie); vein enlarging progressively from anastomosis toward the elbow (arterialized, superficial ≤ 6 mm depth). Two 15–17 gauge-looking needles in the vein, about 30° to the skin: arterial needle (red hub/wings) a safe distance from the anastomosis; venous needle (blue) farther up, tip pointing toward the heart.

Required part nodes (`key` — name shown — what the viewer says about it):
- `radial_artery` — Radial artery — Supplies the fistula; flow runs from elbow to wrist.
- `arterialized_cephalic_vein` — Arterialized cephalic vein — Enlarges and thickens with arterial flow; this is where the needles go.
- `anastomosis` — Anastomosis — Vein end joined to the side of the radial artery near the wrist.
- `ligated_distal_vein` — Ligated distal vein — The vein end toward the hand is tied off.
- `arterial_needle_red` — Arterial needle (red) — Draws blood to the dialyzer; placed a safe distance from the anastomosis.
- `venous_needle_blue` — Venous needle (blue) — Returns cleaned blood; placed higher up, pointing toward the heart.
- `ulnar_artery` — Ulnar artery — Second artery to the hand: check hand circulation before surgery.
- `skin_and_depth` — Skin and depth — For easy needling the vein should lie within about 6 mm of the skin.

Toggle groups / variants: group_needles

Flow paths: path_fistula (radial artery from elbow → anastomosis → up the vein to the elbow); path_hand (radial artery continuing to the hand)

### tunneled-catheter.glb — Tunneled dialysis catheter (right IJ)

FOLLOW THE TUNNELED CATHETER ANATOMY LOCK EXACTLY (right IJV, anterior view, patient's right on -X; catheter never crosses the midline): 1 exit site right upper anterior chest below the clavicle, paramedian, above the nipple line; hub splitting into two short external limbs hanging down — RED clamp+cap (arterial) and BLUE clamp+cap (venous); 2 cream textured Dacron cuff INSIDE the subcutaneous tunnel just above the exit site; 3 tunnel running up under the skin passing OVER (in front of) the medial clavicle, never under it; 4 ONE smooth U-shaped curve just above the clavicle into the LOW right internal jugular vein lateral to the common carotid; 5 inside: right IJV → right brachiocephalic → superior vena cava → right atrium; 6 tip in the upper-to-mid right atrium (venous lumen tip slightly beyond the arterial). Translucent torso cropped below the chin (no face), clavicles, sternum, translucent heart with the right atrium highlighted, both IJVs, subclavian and brachiocephalic veins (left brachiocephalic long, crossing the midline in front of the aortic arch branches), faint carotid and aortic arch.

Required part nodes (`key` — name shown — what the viewer says about it):
- `exit_site` — Exit site — Right upper chest below the clavicle; keep it clean and dry.
- `dacron_cuff_under_the_skin` — Dacron cuff (under the skin) — Felt cuff inside the tunnel: tissue grows into it, anchoring the catheter and sealing the tunnel against infection.
- `subcutaneous_tunnel` — Subcutaneous tunnel — Runs under the skin and over (in front of) the clavicle.
- `venotomy_loop_into_the_internal_jugular` — Venotomy loop into the internal jugular — One smooth curve entering the low right internal jugular vein.
- `right_internal_jugular_vein` — Right internal jugular vein — Lateral to the carotid artery; the preferred vein for dialysis catheters.
- `right_brachiocephalic_vein` — Right brachiocephalic vein — Short and straight path to the superior vena cava.
- `superior_vena_cava` — Superior vena cava — Carries the catheter into the right atrium.
- `catheter_tip_in_the_right_atrium` — Catheter tip in the right atrium — Tip sits in the upper to mid right atrium for the best flow.
- `arterial_limb_red` — Arterial limb (red) — Draws blood out to the machine.
- `venous_limb_blue` — Venous limb (blue) — Returns blood to the patient.
- `left_brachiocephalic_vein` — Left brachiocephalic vein — Long and crosses the midline: why left-sided catheters are a second choice.
- `clavicle` — Clavicle — The tunnel passes in front of it, never under it.

Toggle groups / variants: group_skin (torso + neck shell)

### dialyzer.glb — Dialyzer: hollow fibers and countercurrent flow

Vertical hollow-fiber dialyzer (hemodialysis, diffusion). Clear housing (front half cut away or very transparent), about 120 visible hollow fibers inside, potting resin discs at both ends, end caps (headers). BLOOD ENTERS AT THE BOTTOM END CAP (red, from the arterial line) and LEAVES AT THE TOP END CAP (blue, venous line) along the cartridge axis — end caps carry blood only. SIDE PORTS carry dialysate only: dialysate IN at the UPPER side port (near the blood outlet), spent dialysate OUT at the LOWER side port (near the blood inlet) — countercurrent. Never attach a blood line to a side port.

Required part nodes (`key` — name shown — what the viewer says about it):
- `blood_in_arterial_line` — Blood in (arterial line) — Blood from the patient enters the lower end cap.
- `blood_out_venous_line` — Blood out (venous line) — Cleaned blood leaves the upper end cap back to the patient.
- `dialysate_in` — Dialysate in — Enters at the end where blood leaves (countercurrent).
- `spent_dialysate_out` — Spent dialysate out — Leaves at the end where blood enters, carrying the removed waste.
- `hollow_fibers` — Hollow fibers — Thousands of hair-thin semipermeable tubes; blood flows inside them.
- `dialysate_compartment` — Dialysate compartment — Space outside the fibers where dialysate flows.
- `potting_end_seal` — Potting (end seal) — Resin that seals the fiber bundle and separates blood from dialysate.
- `header_end_cap` — Header (end cap) — Distributes blood into, and collects it from, all the fibers.

Flow paths: path_blood_01 … path_blood_12 (bottom inlet → up inside a fiber → top outlet); path_dialysate_01 … path_dialysate_08 (upper side port → down between fibers → lower side port)

### pd-catheter.glb — Peritoneal dialysis catheter

Lower torso, oblique anterolateral view (+Z anterior). Translucent skin; anterior abdominal wall layers: skin, subcutaneous fat, paired rectus abdominis muscles, peritoneum (translucent membrane lining the cavity). Tenckhoff catheter: external segment hanging down from an exit site lateral and below the umbilicus that POINTS DOWNWARD; superficial cuff in the subcutaneous fat about 2 cm inside the exit; deep cuff within the rectus muscle (preperitoneal); intraperitoneal segment running down the anterior abdominal wall to a coiled (pigtail) tip deep in the pelvis, between the bladder (anterior) and the rectum (posterior) — rectovesical pouch / pouch of Douglas. Bowel loops in the cavity above the tip. Tip never in the bladder or colon.

Required part nodes (`key` — name shown — what the viewer says about it):
- `exit_site_points_downward` — Exit site (points downward) — Downward exit lets sweat and fluid drain away from the tunnel.
- `superficial_cuff` — Superficial cuff — In the fat about 2 cm inside the exit site.
- `deep_cuff` — Deep cuff — In the rectus muscle, just outside the peritoneum; seals the entry.
- `rectus_abdominis_muscle` — Rectus abdominis muscle — The catheter passes through it (paramedian approach).
- `peritoneum_the_dialysis_membrane` — Peritoneum (the dialysis membrane) — A large lining full of capillaries; waste and water cross it into the dialysate.
- `coiled_tip_in_the_pelvis` — Coiled tip in the pelvis — Rests in the rectovesical pouch or pouch of Douglas, the lowest part of the cavity.
- `bladder_in_front` — Bladder (in front) — Empty the bladder before catheter insertion.
- `rectum_behind` — Rectum (behind) — Constipation can push the catheter out of place: treat it.
- `bowel_loops` — Bowel loops — Float in the cavity; the catheter tip lies below them.

Toggle groups / variants: group_skin; group_bowel

### heart-kidney.glb — Heart and kidney (cardiorenal)

Anterior view. Heart (with right atrium distinct) at top; aortic arch and descending abdominal aorta; inferior vena cava rising to the right atrium; both kidneys with renal arteries from the aorta and renal veins to the IVC. Supply a second, 'congested' variant of the IVC and renal veins (about 1.6× diameter) and of both kidneys (slightly swollen, purplish) as separate nodes for the 'Venous congestion' toggle.

Required part nodes (`key` — name shown — what the viewer says about it):
- `heart` — Heart — Pumps about 5 liters a minute; about a fifth goes to the kidneys.
- `right_atrium` — Right atrium — When its pressure rises, the back-pressure travels down the inferior vena cava to the kidneys.
- `aorta_forward_flow` — Aorta (forward flow) — Low cardiac output lowers kidney perfusion.
- `inferior_vena_cava` — Inferior vena cava — Carries kidney blood back to the heart; it widens with congestion.
- `renal_veins` — Renal veins — High venous pressure here lowers the pressure gradient across the kidney.
- `kidney_in_a_tight_capsule` — Kidney in a tight capsule — Congestion raises pressure inside the kidney and lowers filtration.
- `salt_retention_loop` — Salt-retention loop — Renin-angiotensin-aldosterone and sympathetic activation make the kidney hold salt and water, worsening congestion.

Toggle groups / variants: ivc_congested, renal_veins_congested, kidneys_congested (hidden by default)

Flow paths: path_arterial_01..03 (aorta → each renal artery); path_venous_01..02 (renal veins → IVC → right atrium)

### liver-kidney.glb — Liver and kidney (hepatorenal)

Anterior view. Nodular cirrhotic liver (upper right of patient = -X side); gut loops; aorta with a dilated splanchnic (superior mesenteric) artery; enlarged portal vein from gut to liver; both kidneys posteriorly with thin (constricted) renal arteries; translucent ascites filling the lower abdomen. Supply normal-caliber renal arteries as a separate node for the toggle.

Required part nodes (`key` — name shown — what the viewer says about it):
- `cirrhotic_liver` — Cirrhotic liver — Scarring and nodules raise resistance to portal blood flow.
- `portal_vein` — Portal vein — Carries gut blood to the liver; its pressure rises in cirrhosis (portal hypertension).
- `splanchnic_arteries` — Splanchnic arteries — Dilate (nitric oxide), so blood pools in the gut circulation.
- `ascites` — Ascites — Fluid leaking into the abdomen; tense ascites also raises pressure on the kidneys.
- `renal_arteries_constricted` — Renal arteries (constricted) — Low effective arterial volume triggers RAAS, sympathetic activity and vasopressin: the kidney arteries tighten.
- `kidneys_structurally_intact` — Kidneys (structurally intact) — In hepatorenal syndrome the kidney tissue is usually normal; function returns after liver transplant.
- `gut` — Gut — Its blood drains to the liver through the portal vein.

Toggle groups / variants: renal_arteries_normal (hidden by default); ascites own node

Flow paths: path_splanchnic (aorta → splanchnic artery → gut → portal vein → liver)

## QA per model (audit note)

□ Every required node present with the exact name; `__label` empties sit on visible surfaces
□ Laterality and front-to-back relations as specified (check against the preview renders)
□ glTF-Validator 0 errors; ≤ 3 MB; ≤ 250k triangles
□ Translucent shells do not hide the labeled structures from the default front/oblique views
□ No text, logos or third-party meshes in the file
□ Flow paths run in the stated direction

When a batch is final, say so; I will wire the files into the viewer (it falls back to the current simple shapes until a file exists).
