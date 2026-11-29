# Atlas 3D models: photoreal rebuild (Codex handoff, Nov 29 2026)

Dr. Rivero asked for the 3D models to be photorealistic, and approved two things:

- Organ models are rebuilt on **Z-Anatomy** meshes, which are licensed **CC BY-SA 4.0**.
- Model size can be larger, with **quality first**.

The viewer at `/guides/nephrology-atlas-3d` already renders in a "Realistic" mode:

- studio reflections, Neutral tone mapping, soft shadows and ambient occlusion;
- it keeps every texture map and KHR material extension in your files.

The node-name contract in `atlas-3d-models-spec.md` is unchanged. Keep every required part key, every `<key>__label` empty, every `path_*` flow line and every toggle group. Deliver the same 12 ids.

## What photoreal means here

- Shapes are true to human anatomy, with real surface variation. No perfect tubes, ovals or extruded slabs:
  - vessels taper and branch, and have slight irregular curves;
  - organs show lobulation, sulci and capsule wrinkles where they really exist.
- Each material has full PBR texture maps baked onto a proper UV unwrap:
  - base color with natural color variation, surface capillaries and a moist sheen;
  - a tangent-space normal map for fine surface detail;
  - an ORM map (occlusion, roughness, metallic = 0).
- Translucent or wet tissue may use these extensions:
  - `KHR_materials_clearcoat` for the wet film;
  - `KHR_materials_sheen` for fat and fabric;
  - `KHR_materials_transmission` + `KHR_materials_volume` only for the dialyzer housing, dialysate and translucent skin. Use them sparingly, since they are costly on phones.
  - `KHR_materials_specular` is also allowed.
- Colors follow real tissue under neutral light, not the old flat palette:
  - kidney: red-brown capsule surface; on the cut face, cortex paler than the darker striated pyramids;
  - liver: deep red-brown;
  - fat: yellow and lobulated;
  - arteries: red; veins: dark blue-purple;
  - ureter: pale tan-pink;
  - bone: ivory;
  - psoas: red-brown with a fiber direction.
- Teaching colors stay only where the model teaches a pathway. Keep the nephron segment colors (PCT, thin limbs, TAL, DCT, collecting duct) as realistic tissue tints of those hues.
- Text and logos: none.

## Sources

- **Gross anatomy** uses Z-Anatomy meshes, with Codex's own textures and edits. The models are:
  - `kidney-section`, `kidney-hilum`, `retroperitoneum`, `heart-kidney`, `liver-kidney`.
  - Z-Anatomy is BodyParts3D-derived, CC BY-SA 4.0; take it from the official repository at github.com/LluisV/Z-Anatomy.
  - Record in `production/<id>-sources.md`: the exact source file and commit or release, the objects used, and what you changed.
  - Your derived meshes are CC BY-SA 4.0 too.
  - `kidney-section`: cut the real kidney mesh on the coronal plane. Then model the cut face:
    - cortex, columns, 8 or more pyramids with striations, papillae, minor and major calyces, pelvis and sinus fat;
    - vessels in their true positions.
- **Microscopic models** are original geometry, with no third-party meshes, at "scanning electron microscope meets histology" realism:
  - `glomerulus`: a lobulated capillary tuft of irregular loops; podocyte cell bodies with interdigitating foot processes over the loops; mesangium; parietal epithelium lining Bowman capsule; the afferent arteriole wider than the efferent; the macula densa at the vascular pole.
  - `nephron`: tubules with real wall thickness and lumen at the cut ends; brush-border texture on the PCT; the distal tubule still returns to its own glomerulus.
  - `filtration-barrier`: fenestrated endothelium with real pores; a GBM of fibrillar texture; foot processes with slit diaphragms; red cells as biconcave discs.
- **Device models** are original, with product-grade realism:
  - silicone with subsurface tint, Dacron velour cuffs, polycarbonate housing, hollow fibers, clamps and luer hubs.
  - The `av-fistula` arm is realistic skin and subcutaneous tissue in a cutaway.
  - Device models are `av-fistula`, `dialyzer`, `tunneled-catheter`, `pd-catheter`.
  - All earlier anatomy locks still apply:
    - tunneled catheter path: chest-wall exit, cuff in the tunnel, over the clavicle, one smooth loop into the low right IJV, tip in the right atrium;
    - dialyzer: blood only at the end caps, dialysate at the side ports, countercurrent;
    - PD catheter: tip in the pelvis, deep cuff preperitoneal, exit site pointing down.

## Technical rules

- glTF 2.0 binary, Y up, +Z anterior, patient's right on -X; same placement and scale as the current files so labels and camera views still fit.
- Textures: WebP via `EXT_texture_webp`, or PNG if WebP is not possible.
  - Main organ: 2048 px.
  - Other materials: 1024 px or 512 px.
  - Never KTX2 or Draco.
  - `EXT_meshopt_compression` is allowed; the viewer has the decoder.
- At most 8 MB per file and at most 400k triangles.
- **Material names must contain one of these words**, so the viewer applies the right look when a map is missing:
  - catheter, cuff, gray (plastic housing), dialysate, bone, skin, fat, artery, vein, ureter, capsule, translucent, heart, muscle, cortex, medulla, liver, pct, tal, dct, cd, podocyte, gbm.
- Every file must pass Khronos glTF-Validator with 0 errors.
- Previews: render each model front and oblique at 1600×1200, at `previews/<id>-front.png` and `previews/<id>-oblique.png`, under studio light. Check that they look like photographs of a specimen or device, not like a diagram.

## Delivery

- Files: `~/Downloads/Imago/3d/photoreal/<id>.glb`.
- Previews: `~/Downloads/Imago/3d/photoreal/previews/`.
- Production files go in `~/Downloads/Imago/3d/photoreal/production/`:
  - per-model audit notes and validator logs;
  - `<id>-sources.md` for the Z-Anatomy-based models;
  - one `CREDITS.md` with the exact attribution line for the site.
- Order: `kidney-section` first, as the pilot; stop for review after it. Then the rest:
  - `kidney-hilum`, `retroperitoneum`, `glomerulus`, `nephron`, `heart-kidney`, `liver-kidney`;
  - `filtration-barrier`, `dialyzer`, `tunneled-catheter`, `pd-catheter`, `av-fistula`.
- Mark each model final in its note.

## Credit on the site

Claude will add the credit to the 3D page footer and the Terms page once the files are placed:

> 3D anatomy based on Z-Anatomy (CC BY-SA 4.0), derived from BodyParts3D (DBCLS, CC BY-SA). Models adapted by renalcarematters.com and shared under CC BY-SA 4.0.
