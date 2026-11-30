# Codex handoff — ANCA Vasculitis guide images

**From:** Claude (renalcarematters.com build session, November 30, 2026)
**To:** Codex
**Task:** Produce the 14 images in `IMAGE-PROMPTS.md` with the GPT image model and save them as PNG files.

## Where things are

| What | Path |
|---|---|
| Working folder (Mac) | `~/Downloads/ANCA-Vasculitis-Guide/` |
| Prompt pack | `~/Downloads/ANCA-Vasculitis-Guide/IMAGE-PROMPTS.md` (also `docs/anca-vasculitis/IMAGE-PROMPTS.md` in the repo) |
| Output folder | `~/Downloads/ANCA-Vasculitis-Guide/images/` (create it if missing) |
| Guide (live after push) | `https://renalcarematters.com/guides/anca-vasculitis` |
| Placement script (repo) | `tools/anca/place_images.py` |

## Rules

1. One prompt = one image. Paste each prompt block exactly as written. Do not shorten the negative or quality-check lines.
2. Save each result as **PNG** with the **exact FILE NAME** in its block. No other names, no subfolders.
3. Sizes: F0 2048 × 2048; F1–F5, F7–F9 1792 × 1024; F6 1024 × 1536; F10 1536 × 1152; OG1 and OG2 1200 × 630; T1 1024 × 1024. If the generator returns a different size of the same aspect ratio, keep it; the placement script resizes.
4. Check every image against its QUALITY CHECK before saving. Regenerate if any label is misspelled, a number differs from the prompt, the attribution is missing (all except F0 and T1), or the background is dark.
5. Numbers that must be exact: F6 (KDIGO 9.1.1, 9.3.1.1 1B, 9.3.1.9, 9.3.2.1 1C, 9.3.1.7; 3.4 and 4 mg/dL; 354 µmol/L), F7 (1, 27, 21, 49, 46, 85, 160, 135), F8 (dates), F9 (points and 0%, 26%, 68%; 0%, 27%, 78%).
6. F0 and T1 have **no text at all**. F0 must show a white margin around a circle that never touches the canvas edge.
7. American English spelling in every label.

## Order (most teaching value first)

F2 → F5 → F7 → F6 → F9 → F3 → F1 → F4 → F10 → F8 → F0 → T1 → OG1 → OG2

## When done

Write `~/Downloads/ANCA-Vasculitis-Guide/images/DONE.txt` listing each file and any regenerations. Then, in the repo on the Mac:

```bash
python3 tools/anca/place_images.py --src ~/Downloads/ANCA-Vasculitis-Guide/images --status
python3 tools/anca/place_images.py --src ~/Downloads/ANCA-Vasculitis-Guide/images
./tools/anca/pipeline.sh
```

Revert unrelated churn from the site-wide vignette patcher if any, commit the guide, images and `assets/theme-dim-groups.json`, and push to `main`. (Or leave the PNGs in the folder and ask Claude to place them.)
