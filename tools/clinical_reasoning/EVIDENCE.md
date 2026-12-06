# Evidence-first developments

December 6, 2026: all 50 developments reviewed. Fifteen now contain a purposeful
interpretation task; the remaining 35 omit a visual rather than repeating the
narrative as an image. There are 68 questions, never more than two per development.

`evidence.py` owns the evidence registry, narrative overrides, interpretation
questions, measured observations, text alternatives and credits. Initial visual
questions replace the generic primer; later evidence tasks precede the management
question. Interpretation is revealed after an answer, or explicitly through the
read-all teaching control. Without JavaScript, explanations remain closed native
details that the reader can open. Source links and equivalent observations remain
available without requiring a visual answer.

## Evidence inventory

- AKI: medication/exposure timeline, to identify interacting hemodynamic stresses.
- HD instability: prescription/treatment record, to calculate prescribed UF rate.
- Active sediment: authentic reference micrograph, to recognize a cellular cast.
- Hyponatremia: sodium, potassium and recent urine-output observations.
- Missed HD: admission strip and paired before/after strips at identical scale.
- Dialysis initiation: oxygen, urine intervals, balance and biochemical record.
- Catheter infection: external device/exit-site mannequin illustration and an
  after-answer anatomy schematic. Neither proves tip position, tunnel tenderness
  or infection status; bedside assessment and cultures are required.
- Transplant: exposure timeline, then structured biopsy findings without a
  pre-announced Banff classification. No synthetic histology is presented.
- PD: simulated optical-clarity comparison and a serial effluent-cell-count plot.
- Transition: referral/task board exposing unowned or incomplete handoffs.
- Nutrition: intake, function, edema/weight, inflammation and electrolyte worksheet.
- Pneumonia/HF: joint respiratory/fluid/creatinine record.

## Provenance and limits

`images/clinical-reasoning/evidence/urine-field.jpg`: Rian Kabir, 2022, reference
micrograph distributed under CC BY 2.0 at
https://commons.wikimedia.org/wiki/File:Red_blood_cell_cast_in_urine_sediment.jpg
Original clinical pixels unchanged. Canonical RCM identity added in a surrounding
SVG frame; the frame does not imply authorship of the micrograph. Attribution,
source and license are visible in the case. No scale/magnification is invented.

`access-model.jpg` and `effluent-model.jpg`: built-in image_gen illustrations of
training models, not authentic patient photographs or samples. Explicitly labeled
AI-generated wherever used. Checked for the stated external features only; they
are not clinically validated diagnostic imagery. The access image has a right
chest exit, two capped limbs and no exposed cuff. The cuff/tunnel/internal route is
explained in a separate schematic after the answer. The PD comparison demonstrates
optical turbidity, not an organism or diagnosis. Do not use these assets to train
or validate a clinical diagnostic model.

ECGs: deterministic, lead-II-style teaching simulations; not patient recordings.
At 5 SVG units/mm, 25 mm/s and 10 mm/mV, QRS widths of 20 and 10 SVG units measure
160 and 80 ms. RR spacing is 100 units (75/min). The renderer preserves scale in
both axes; there is a 1-mV calibration pulse. `ecg-calibration.json` records these
values. Geometric checks are reproducible; no independent clinician validation is
claimed. The intended interpretation is grounded in UKKA guidance, not a promise
that every patient produces this morphology or response.

Charts and records: fictional observations derived from the case. No new measured
intermediate values are invented. i2/t2/v0 scores specify the already established
teaching Banff IA biopsy; no glomerular image is fabricated. Sodium/PD connecting
lines visualize direction between observations, not unmeasured values. The urine
output range is two unconnected points, not a time series.

Primary interpretation references checked:
- UKKA July 2026 hyperkalemia guideline: https://guidelines.ukkidney.org/hyperkalaemia/
- Current Banff reference: https://banfffoundation.org/central-repository-for-banff-classification-resources-3/
- ISPD peritonitis guidance: https://ispd.org/guidelines/
- CDC dialysis infection prevention: https://www.cdc.gov/dialysis-safety/hcp/clinical-safety/
- Urinalysis reference: https://www.ncbi.nlm.nih.gov/books/NBK557685/
- Other clinical principles use the existing primary references on each case.

## Build and verify

Run `python3 tools/clinical_reasoning/render_evidence.py`, then `build.py`,
`build_landing_og.py`, and `validate.py`. `render_inline.py` is now only a
compatibility entry point; it never regenerates paragraph screenshots.

Browser checks cover all 204 option/check paths, initially concealed explanations,
restart, read-all, no-JavaScript access, image decoding, evidence-before-question
order and phone/tablet/desktop overflow. Inspect ECG and catheter review renders.

## Catheter anatomy correction

The original block schematic was replaced with an AI-generated atlas-style
illustration. The accepted version shows right-sided IJV/SVC/RA relationships,
heart chambers, clavicles, a buried cuff and a single continuous catheter curve
without a closed neck loop. Tip position is shown in the right atrium, not the
right ventricle. The full-size image and its synthetic origin are disclosed in
the after-answer caption. This illustration is not procedural guidance or
clinical image validation.
