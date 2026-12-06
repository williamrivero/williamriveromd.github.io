# Image plan blueprint: Module 18, Reliever and Per Diem Nurses

Prepared Dec 6 2026 for Dr. Rivero's review, before any prompt is sent to Codex. Governing skills: williamriveromd-infographic-generator (Constitution v1.0, layers A to G and QA checklist) and the site house style in GPT-IMAGE-PROMPTS-ADDENDUM-M13.md. Logo rules: brand/README.md (Care Loop v2, approved Dec 4 2026; the `brand/care-loop-v2/` assets are on the `feat/app-hub` branch family and not yet on `main`). Full prompts: GPT-IMAGE-PROMPTS-ADDENDUM-M18.md; manifest: image-prompts-addendum5-manifest.json. Nothing has been generated.

## House rules applied to all five images
- Light background, Inter, navy #0f1e2e, teal #1a6b72; GPT-rendered illustrated look, never flat SVG. American English.
- Footer "© renalcarematters.com" bottom right on figures and the share card (not the hero or tile).
- Care Loop v2 logo: never AI-drawn and never the retired kidney-and-leaf mark. Each figure and the share card leaves an empty logo zone; the canonical SVG from `brand/care-loop-v2/` is composited afterward (reverse or color variant to suit the background).
- A WebP companion for every image, same name and pixels (share card: JPEG plus WebP; tile: 1280 × 720 master plus 640 × 360 WebP card).
- No invented numbers, doses, alarm limits, or targets; no named hospital or brand-name machine; no blood in any line.

## Figure list
| ID | Image | Purpose (job) | Layout | Verbatim labels (summary) | QA notes |
|---|---|---|---|---|---|
| 18-H0 | Hero vignette: the shift-start check at the machine | Show orientation as a calm, shared check, not a test | 2048 × 2048 circular vignette, two nurses at a generic machine with an alarm quick-reference card; left 20-25% title-safe | None (no text anywhere) | Cast distinct from other heroes; screen unreadable; no patient connected |
| 18-A | Four layers of orientation | Module section `layers`: owner and proof for each layer | 1792 × 1024 rising four-step staircase of cards | Layer names, owners, proofs, "Credentials get you on the list. Sign-offs decide what you may do on the day." | No specific certification named; thresholds exactly "3 months" and "two paired shifts" |
| 18-B | Ten confirmations | Module section `confirm`: the pre-connection ten | 1536 × 1152, 2 × 5 grid of numbered cards plus banner | The ten confirmations as written in the module | Exactly ten, in order; no alarm values or brands |
| 18-OG | Share card | Open Graph card with the module title and Care Loop mark | 1200 × 630 crop of 1536 × 1024 art; text left, vignette right; logo zone top left | Eyebrow, title, subtitle, one line of benefit | Text inside the central safe area; logo composited from canonical SVG |
| 18-T | Tile image | Hub tile picture (`tile_img.py`) | 1280 × 720 master, 640 × 360 WebP card; no text; calm lower third | None | No text or logo; two distinct people |

## Reviewer questions for Dr. Rivero
1. Confirm the hero cast (a woman reliever and a male charge nurse) and the Marilao-area stand-alone unit setting.
2. Confirm the share-card benefit line: "Ten confirmations. Two paired shifts. One handover before you leave."
3. Confirm the Care Loop composite positions (top left on the share card, bottom left on figures).
