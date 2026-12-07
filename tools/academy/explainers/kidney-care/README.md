# Kidney Care Finder explainer (redone Dec 7 2026)

24 scenes, Piper Lessac voice, real Finder screenshots. Narration: `script.txt` (also the live transcript read by
`explainer_embed.py`, so edit a copy and swap it in only when the new video ships). Scene titles, crops and highlights:
`part_scn.js`. Build: `./make.sh voice|anim|render|final` (needs piper + `/tmp/voice/en-us-lessac-medium.onnx`, ffmpeg,
Playwright + `/usr/bin/google-chrome`).

The screenshots (`img/NN-*.png`, 1440 x 900, light theme) are not committed. They are on Dr. Rivero's Mac in
`~/Downloads/Data for KCF/kcf-explainer-shots/` (taken with Claude in Chrome; the map tiles only load there).
After a new render, update the length and the `v=` hash (md5 of the mp4, first 10) in `explainer_embed.py`, then run
`PYTHONPATH=. python3 tools/academy/explainers/build_watch_pages.py` (keep only the kidney-care page and card: it
re-renders every share card), `tools/locator/build_locator.py` and `tools/academy/build_paratus.py`.
