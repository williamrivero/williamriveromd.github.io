# Video Lessons pilot (Nov 30 2026)

**Name:** "Video Lessons" (page title *Video Lessons · Nephrology Visual Atlas*, breadcrumb *Atlas › Video lessons*, Atlas menu pill *Video lessons*). Dr. Rivero chose this over "Video Atlas" on Nov 30 2026, because the site menu already has "Videos" (the /watch/ how-to explainers) and the other Atlas parts are named for what you do with them (Radiology cases, Biopsy cases). The page address `nephrology-atlas-videos` and the file names stay.

**Status:** local draft. Not pushed, not indexed (`noindex, nofollow`), not linked from the Atlas landing page or the site menu.

## Files

| File | What it is |
|---|---|
| `guides/nephrology-atlas-videos.html` | The page (generated; never hand-edit) |
| `tools/atlas/build_videos.py` | Builder: `python3 tools/atlas/build_videos.py [--check]` |
| `tools/atlas/video_cases.py` | Teaching cards (questions, teaching points, "what has changed", Atlas links). `STATUS = "draft"` |
| `data/atlas-videos/sources-pilot.json` | Per video: Commons file, author, license, length, subtitle languages, date verified |

After a rebuild, run `patch_theme_modes.py` and `patch_site_nav.py` as for the radiology page.

## What is in it

There are 40 cards from 46 Commons files, about 338 minutes in total. The CDC webinar accounts for 53 of those minutes. The cards are arranged as a learning path:

| # | Section | Cards |
|---|---|---|
| 1 | How the kidney works | Renal anatomy and physiology |
| 2 | Acute kidney injury | Prerenal, intrarenal, postrenal |
| 3 | Chronic kidney disease and its drivers | CKD, diabetic kidney disease, polycystic kidney disease, hypertension, renal artery stenosis |
| 4 | Nephrotic syndromes | Minimal change, FSGS, membranous, amyloidosis |
| 5 | Nephritic syndromes | IgA nephropathy, lupus nephritis, MPGN/C3G, crescentic GN (RPGN), Alport |
| 6 | Electrolytes and acid-base | Hyperkalemia, hypokalemia, hypercalcemia, hyperphosphatemia, hypomagnesemia, RTA |
| 7 | Urinary tract infection | UTI (plain-language), acute pyelonephritis, chronic pyelonephritis |
| 8 | Stones and obstruction | Kidney stones, hydronephrosis, real ultrasound case (UOTW #10, 3 clips) |
| 9 | Dialysis access and treatment | Ultrasound-guided jugular catheter insertion (CC BY 3.0, 79 s), ultrasound checks of guidewire position (5 clips, CC BY 2.0, Gillman 2010), CDC "Speak Up" (patients), CDC "Optimal Vascular Access" (53-minute webinar) |
| 10 | Complications of dialysis | Catheter infection and sepsis (VideoWiki), endocarditis, uremic and dialysis pericarditis, dialysis-related amyloidosis (via carpal tunnel syndrome), atrial fibrillation on dialysis, hepatitis B and C in the unit |

**Hidden "No video yet" cards** (Dr. Rivero, Nov 30 2026: "hide section with no video yet"). The teaching content is written and kept in `video_cases.py` with `clips=[]`. The builder skips these cards and lists them when it runs. Each comes back automatically once a video is added:

| id | Topic | Why it's hidden |
|---|---|---|
| `hd-acute` | Short-term complications during a session: hypotension, cramps, disequilibrium, dialyzer reactions, air embolism, hemolysis, needle dislodgement, arrhythmia (links to the Emergency Quick Cards) | No open video on Commons |
| `hd-session` | A hemodialysis session, start to finish | No open video on Commons |
| `hdf` | Hemodiafiltration (CONVINCE) | No open video on Commons |
| `avf-create` | Creating an AV fistula or graft | No open video on Commons |
| `tunneled` | Tunneled cuffed catheter (Permcath) insertion | No open video on Commons |

These five are the best candidates for Dr. Rivero's own explainer videos.

Sources:
- **Osmosis:** 29 animated explainers, CC BY-SA 4.0, made 2016–2018.
- **Ultrasound of the Week:** 1 real ultrasound case, CC BY-SA 4.0. The "Our reading" answers are Claude's draft from viewing the clips and need sign-off.
- **CDC:** 2 videos, public domain (US federal government works).
- **Wikipedia VideoWiki:** 1 video (the UTI overview), marked public domain on its Commons page.

## Curation log (Nov 30 2026)

**How the videos were chosen:**
- Core nephrology, at the level of the Academy and the guides.
- One best video per topic; no two cards teach the same thing.
- Every card links to at least one illustrated Atlas plate, including the landmark-trial plates (lm2, lm4, lm7, lm16, lm17, lm25, lm26) where they apply.
- The license is on the allow-list.
- Each card's "What has changed" box carries the current guidance.

**Available on Commons but left out:**

| Video | Why it was left out |
|---|---|
| Goodpasture syndrome; Vasculitis (14 min) | Covered by the crescentic GN card, which teaches all three immunofluorescence patterns; the vasculitis video spans every vasculitis, most of them non-renal |
| Hypocalcemia, hypophosphatemia, hypermagnesemia | Lower yield for this audience; the CKD-MBD story is carried by the hyperphosphatemia card |
| VideoWiki "Hypertension" | Duplicates the Osmosis hypertension video, which has subtitles in 8 languages |
| Preeclampsia and eclampsia | Obstetric scope; reconsider when a pregnancy and kidney guide links to it (plate kb12) |
| Renal cell carcinoma, Wilms tumor, angiomyolipoma | Oncology and urology scope; reconsider for an onconephrology section |
| Medullary sponge kidney, horseshoe kidney, renal agenesis, multicystic dysplastic kidney, nephronophthisis, renal cortical necrosis, Nutcracker syndrome | Rare or congenital; low yield for the main path. Candidates for a later "Rare and congenital" section |
| Gout, heart failure, cirrhosis, shock, sickle cell anemia, pulmonary edema | Systemic topics outside the kidney focus |
| UOTW #32 (transplant, POD 7) | No answer key on Commons; can't be read confidently without the published case |
| "Human Kidney Ultrasound Scan" | 7-second clip with no description |
| AVF time-resolved MR angiography clips (Sci Rep 2017) | 2–3-second research clips in Ogg format, which Chrome won't play |
| CDC webinars on bloodstream infection and other infection-prevention topics | Each about an hour long; one access webinar is enough for the pilot |

## Transcripts (checked Nov 30 2026)

**Full English subtitles on Commons (12 videos):** prerenal, intrarenal and postrenal AKI, polycystic kidney disease, minimal change disease, FSGS, membranous nephropathy, MPGN, Alport syndrome, atrial fibrillation, and the VideoWiki UTI and sepsis videos.

**Arabic or no subtitles:** the remaining Osmosis videos and the CDC videos. The UOTW and guidewire clips are silent ultrasound loops, and the jugular-access video has English captions burned in.

## Viewer notes from the transcripts (Nov 30 2026)

Dr. Rivero asked: "If there are current updates and corrections (verify from transcript), please include a note for the viewer." Every one of the 12 English transcripts was read in full. **42 timestamped notes on 12 cards** are kept in `CORRECTIONS` in `video_cases.py`. They show in a "RENALCAREMATTERS NOTES: corrections and updates" box at the top of the card (heading renamed by Dr. Rivero, Nov 30 2026), and tapping a time jumps the video there.

Examples:
- The shared AKI intro treats the BUN:creatinine ratio as a molecule count.
- Interstitial nephritis is said to progress to papillary necrosis, and urine eosinophils are offered as a test.
- MN is called inflammatory and treated with steroids alone.
- FSGS gets steroids without separating primary from maladaptive disease.
- MPGN uses the old type I/II/III scheme.
- Alport is described as "renovascular" hypertension, and carriers are dismissed as benign.
- The sepsis video uses "severe sepsis", qSOFA screening, ScvO2 targets and tight glucose control.
- The UTI video recommends nitrofurantoin and phenazopyridine with no warning for kidney disease.
- The AF video presents pacing as AF prevention.

Cards whose video has no English transcript show "Not yet checked against a transcript". Once Phase 2 of the handoff produces transcripts for those videos, they get the same review.

## Rules the pilot follows

1. **Stream, never copy.** Every video streams unmodified from Wikimedia's servers. It plays in a native `<video>` using Commons' own versions: 480p VP9 WebM first, then the 360p MPEG-4 .mov for older iPhones, then 240p. Clips under 30 s play the original file. Subtitles come from the Commons TimedText API as WebVTT, which allows cross-site loading with `origin=*`; English is on by default. If a browser can't play any version, the Commons embed player (`?embedplayer=yes`) takes over in the same box. No video file enters the repo, which keeps it clear of the Pages 25 MB file limit and the 20,000-file deploy limit.
2. **Plays in the box, beside the teaching points** (Dr. Rivero, Nov 30 2026: the lightbox hid the card). `preload="none"`: only the poster loads until Play. On phones the playing video sticks to the top of the screen while the card scrolls under it. The multi-clip ultrasound case has a clip switcher under the player.
3. **License allow-list.** The builder accepts only CC BY-SA 4.0, CC BY 4.0, CC0, and public domain. ND and NC licenses are refused. Each credit line gives the author, links the Commons page, and names the license.
4. **Our teaching, not a summary.** Each card has questions to hold while watching, our own teaching points, and a **What has changed since this video** box. The box exists because every video dates from 2014–2020. It covers KDIGO 2024 CKD, SGLT2 inhibitors, the four pillars in DKD, KDIGO 2025 IgAN (proteinuria below 0.5 g/day, ideally below 0.3), tolvaptan, the newer potassium binders, and ACR–NKF 2020 contrast risk.
5. **The builder stops on errors:** an unknown plate or radiology id, a license not on the allow-list, or a source that no card uses.

## Before going live (Dr. Rivero) — done Nov 30 2026, except the quarterly re-check

- [x] Clinical sign-off of all 40 cards and the 42 viewer notes, including the UOTW #10 reading (Dr. Rivero, Nov 30 2026).
- [x] Set `STATUS = "signed"` in `video_cases.py` and rebuild. The page then becomes indexed and the pilot banner disappears.
- [x] Link it from the Atlas: add a "Video lessons" banner beside Radiology and Biopsy cases in `build_atlas.py` (`nrx` / `npx` pattern), and add "Video lessons" to `ATLAS_LINKS` in the site menu.
- [x] Share card `images/og/nephrology-atlas-videos-og.jpg`.
- [x] Imago: videos stream and are not saved offline. Say so in the Imago drawer.
- [ ] Re-check licenses and links every quarter. A Commons file can be deleted or renamed.

## Next steps worth considering

- **Filipino subtitles.** None of these videos has Tagalog, Cebuano, or Kapampangan subtitles on Commons. CC BY-SA permits translations, and Commons hosts subtitles as TimedText pages. Subtitles added there show up in this page's player and help every Filipino viewer of the video everywhere it's used.
- **Clinical skills gap.** Commons has no openly licensed AVF examination, cannulation, or PD exchange videos. These would come from your own recordings (with consent, or using a simulator arm or manikin) or from YouTube embeds of society channels (embedding only, case by case).

## Physiology course links (Nov 30 2026)

Eleven cards are shown as "Introductory video lesson" boxes inside Normal Kidney Physiology modules 1, 2, 4, 5, 7, 8, 9 and 11 (`tools/physiology/video_links.json`); each card links back under "In the physiology course".
