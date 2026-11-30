# Codex handoff — CAKUT guide images

**From:** Claude (renalcarematters.com build session, November 30, 2026)
**To:** Codex
**Task:** Produce the 14 images in `IMAGE-PROMPTS.md` with the GPT image model and save them as PNG files. Then audit them.

## Where things are

| What | Path |
|---|---|
| Working folder (Mac) | `~/Downloads/CAKUT/` |
| Prompt pack | `~/Downloads/CAKUT/IMAGE-PROMPTS.md` |
| Blueprint (context only) | `~/Downloads/CAKUT/CAKUT-GUIDE-BLUEPRINT-v2.md` |
| Output folder | `~/Downloads/CAKUT/images/` |

## Rules

1. One prompt = one image. Use each prompt block as written; keep the negative and quality-check lines.
2. Save each result as **PNG** with the **exact FILE NAME** in its block, directly in `images/` (no subfolders).
3. Sizes: F0 2048 × 2048; F1–F5, F8, F9 1792 × 1024; F6, F7 1536 × 1152; F10 1024 × 1536; OG1 and OG2 1200 × 630; T1 1024 × 1024.
4. Check every image against its QUALITY CHECK. Regenerate or retouch if any word is misspelled, a number differs from the prompt, an extra number appears, the attribution is missing (all except F0 and T1), or the background is dark.
5. Numbers that must be exact: F3 (31, 61), F4 (4.9%, 7.4%, 11.1%, 9.3%, 12.5%, 9.1%; 1,052), F5 (21 of 100 and 36 of 100 filled), F8 (4–5, 32–36), F9 (31, 61, 76.4%, 70.7%, 15, 3,165, 30).
6. Gene names exactly: HNF1B, PAX2, EYA1, GATA3, PBX1.
7. F0 and T1 have **no text at all**. F0 must show a white margin around a circle that never touches the canvas edge.
8. F4 must not copy any published photograph; draw a simple eye.
9. American English spelling in every label.

## Order (most teaching value first)

F8 → F4 → F5 → F2 → F3 → F1 → F10 → F9 → F6 → F7 → F0 → T1 → OG1 → OG2

## When done

Write `~/Downloads/CAKUT/images/AUDIT.md` listing each file, its pixel size, and "pass" or the fix you made.

**Do not** place images in the repo, run any pipeline, commit or push. Claude reviews every image and builds a local review copy; nothing goes live until Dr. Rivero approves.
