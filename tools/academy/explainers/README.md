# Cartoon explainers (Nov 28 2026)

Short animated explainers for Academy pages, made in the sandbox: an original cartoon guide (nurse in teal scrubs)
whose mouth follows the voice, drawn on a canvas (`anim.html`, `render(frame)`), voiced with Piper "Lessac"
(en-us-lessac-medium, from the rhasspy/piper v0.0.2 GitHub release; Hugging Face is blocked in the sandbox).

Per explainer folder: `script.txt` (one line per scene), `timeline.json` (scene frame counts, speech length,
per-frame mouth amplitude), `anim.html` (scenes), `render.py` (Playwright frames -> one MP4 per scene).
Pipeline: Piper each line -> pad 0.5 s / 0.8 s -> timeline.json -> render.py -> concat -> add voice (AAC)
-> watermark "© renalcarematters.com" (drawtext, top right) -> `videos/academy/<name>.mp4` + poster `.jpg`.
Pages show them in a `details.rl-xpl` ("Watch the 1-minute explainer", preload none, transcript).
Clinical lines need Dr. Rivero's check.

Per-explainer voices: Lessac (female guide) for megacode, med-scheduler, interaction-checker, calculo, disaster-drills, study-tools (folder has head.js / scenes.js / tail.js, cat them into anim.html); Ryan high (male guide, `head.js` in `paratus/`) for paratus and drug-index (same guide, teal badge; `still.py` renders check frames). `tl.py` builds `timeline.json` + `voice.wav` from `s1..sN.wav`; `render.py [scene ...]` re-renders only the listed scenes.

Embedding (Nov 28 2026): every page shows an explainer as a small thumbnail card that opens a full-width video lightbox, from `explainer_embed.py` at the repo root (add the video to its `VIDEOS`). The watch pages keep their own full player.

study-tools (Nov 29 2026, Dr. Rivero): "how to use them and how they can navigate through each module" — 16 scenes, 3 min 6 s, female guide, Lessac (Focus mode scene and a closing thank-you added the same day at his request). Scenes time their actions to the spoken words with `tw('<phrase>')` (the phrase's place in the line, scaled to the speech length; `SC` is set in tail.js). Embedded in the landing page's Study tools section by `apply_study_tools.py`; watch page /watch/study-tools.

- `emergency-readiness/` (Nov 29 2026): "Welcome to Emergency Readiness", 2:19, female guide (Lessac), 10 scenes. Scene code is `helpers.js` + `scenes_main.js` (anim.html = head.js + helpers.js + scenes_main.js + tail.js). Scene 3 shows the real quick card 3 text; keep it in step with `tools/academy/emergency_cards_data.py`.

- `guides/` (Nov 29 2026, Dr. Rivero): "How to use the Guides", 1:51, 10 scenes, Ryan high voice, narrated by **Dr. Rivero's own cartoon avatar** (his image, `avatar-original.jpg`) instead of a drawn guide: `make_avatar.py` cuts it out (rembg) and recolors the navy suit jacket to a white lab coat at his request (shirt, tie and cuff kept), and makes `jaw.png`, a feathered patch that drops with the voice; `part_guide.js` draws it with the smile-shaped mouth opening. anim.html = part_head + part_guide + part_caption + part_helpers + part_scenes + tail.js. Video `videos/guides/guides-explainer.mp4`; card in the guides index hero (`patch_guides_explainer.py`, GUIDES-EXPLAINER markers); watch page /watch/guides. The mock screens use placeholder bars, never invented clinical numbers or citations.
- `atlas/` (redone Nov 30 2026, Dr. Rivero: "use cartoon style, talking head, like the rest" and "make sure it's a good walk through"): "How to use the Nephrology Visual Atlas", 2:04, 12 scenes, Ryan high voice, his avatar (part_guide.js), cartoon mock screens with real plate thumbnails: search and the Try chips, the nine categories and Recently added, filter chips / grid-list / Saved plates, a plate (title, description, five teaching points), In plain words / See it on real images / Read more in the guides, the toolbar (Full screen, Share, Copy link, Save, Test yourself, Print) and Previous/Next, Quiz me, the 3D models (still renders of the realistic GLBs, keyed to transparency, `img/3d-*.png`; numbered parts on the HD circuit), the radiology and biopsy cases (real markers from radiology_cases.py / pathology_cases.py), Imago. anim.html = part_head + part_guide + part_caption + part_helpers + part_scenes + tail.js; images in /tmp/ax/img (plates from images/*.webp, cases from images/atlas-radiology|pathology). render.py / still.py wait for `window.plates===window.NIMG`. Card in the Atlas header under the Try chips (`patch_guides_explainer.py`, ATLAS-EXPLAINER markers); watch page /watch/atlas. Re-render when the counts (212 plates, 9 categories, 20 3D models) or the plate toolbar change.
