# Custom Curriculum Builder: Create a Learning Path for Your Team

Sixteen scenes, 1280×720, 30 fps, 2:49.57. Existing Academy female cartoon guide,
Piper en-us-lessac-medium, speech-amplitude mouth animation, house colors, sentence
captions, and watermark. Approved narration in script.txt; captions.vtt and transcript.txt
carry the same text. Narration sets timing (timeline.json); no background music was added
to the established voice-only Academy workflow.

The screenshots are the actual current builder/learner UI, module illustrations, and
academy-certificate.js output. All samples use Maria Clara Santos, Dr. Ana Reyes, and
Sample Dialysis Center. The recording-only curriculum label is SAMPLE-CURRICULUM.
All QR codes are labeled SAMPLE-NOT-VALID. The verification screen is explicitly a
demonstration. capture.py uses the canonical HTTPS origin, fulfills site requests from the local worktree,
and stubs all /api/certs requests;
no fictional registration reaches production. The passing final test is exercised with
synthetic browser-local results and the local question bank.

## Approved revision checks

The sharing link and QR both encode `https://renalcarematters.com/academy/custom-curriculum#…`.
The certificate prints SAMPLE-NOT-VALID once beneath its QR. The recording-only title
field is widened to fit the entire title without changing the production layout.
Only scenes 5, 8, 14, and 15 (zero-based 4, 7, 13, 14) were rendered again; decoded
frame hashes confirm the other twelve scenes are identical to the approved MP4.
Narration, captions, timeline, poster, and overall duration are unchanged.

`audit_images.swift qr <image>` decodes a QR using macOS Vision; `ocr <images…>`
checks screenshot text. `audit_frames.swift <video>` scans all encoded frames for
127.0.0.1 and localhost and emits JSON. Compile with swiftc and keep module caches
and the binary in the external render directory. The old share frame is a positive
control: the scanner detects its loopback address. The final encoded share frame's
QR was decoded and compared exactly with the displayed canonical URL.

## Rebuild on the external drive

Use the Python Playwright installation and Chromium supplied for this task:

```sh
export TMPDIR=/Volumes/Lexar/tmp/custom-curriculum-explainer/cache
/Volumes/Lexar/tmp/custom-curriculum-explainer/venv/bin/python tools/academy/explainers/custom-curriculum/voice.py
/Volumes/Lexar/tmp/custom-curriculum-explainer/venv/bin/python tools/academy/explainers/custom-curriculum/capture.py
python3 tools/academy/explainers/custom-curriculum/build_anim.py
python3 tools/academy/explainers/custom-curriculum/captions.py
/Volumes/Lexar/tmp/custom-curriculum-explainer/venv/bin/python tools/academy/explainers/custom-curriculum/still.py 3:12.3 8:3 13:3
/Volumes/Lexar/tmp/custom-curriculum-explainer/venv/bin/python tools/academy/explainers/custom-curriculum/render.py
python3 tools/academy/explainers/custom-curriculum/final.py
```

render.py accepts zero-based scene indices for selective re-rendering. It streams JPEGs
to FFmpeg without storing frame sequences. Browsers and contexts close in finally blocks;
capture/render/still have internal time limits. RCM_RENDER_DIR overrides the temporary
media directory; keep it on external storage. FFmpeg is /opt/homebrew/bin/ffmpeg.

Editable parts assemble into anim.html; tw() times pointer actions and transitions to
phrases in each scene. Re-record screenshots after changing the UI. Module titles,
illustrations, and automatic reading times are retained in modules.json.

## Functional regression checks

`node tools/academy/test_curriculum.mjs` validates all 30 tracks and full-track regression.
`capture.py` is also the browser integration test: incomplete reading with a quiz pass,
a failed quiz, missing final test, actual Progress Record save and print/PDF action,
no registration before completion, completed packet, both sample QR labels, date/ID
formatting, no undefined final values, Appearance text-size controls, and desktop/phone
overflow. Certificate registration is always intercepted. Logs live in the external
render directory's capture-checks.json. Approval is required before publication.

Media: videos/academy/custom-curriculum-explainer.mp4 and .jpg.
Integration: explainer_embed.py; apply_curriculum.py; build_watch_pages.py;
/watch/custom-curriculum; Academy Videos group; Schola pages (videos stream, never cached).
