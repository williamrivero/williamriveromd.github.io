# Codex handoff — Loop diuretics guide images

**From:** Claude (renalcarematters.com build session, November 30, 2026)
**To:** Codex
**Task:** Produce the 14 images in `IMAGE-PROMPTS.md` with the GPT image model and save them as PNG files. Then audit them.

## Where things are

| What | Path |
|---|---|
| Working folder (Mac) | `~/Downloads/Loop Diuretics/` |
| Prompt pack | `~/Downloads/Loop Diuretics/IMAGE-PROMPTS.md` |
| Blueprint (context only) | `~/Downloads/Loop Diuretics/GUIDE-BLUEPRINT-v2.md` |
| Output folder | `~/Downloads/Loop Diuretics/images/` |

## Rules

1. One prompt = one image. Use each prompt block as written; keep the negative and quality-check lines.
2. Save each result as **PNG** with the **exact FILE NAME** in its block, directly in `images/` (no subfolders).
3. Sizes: F0 2048 × 2048; F1–F7 1792 × 1024; F8 1024 × 1536; F9, F10 1536 × 1152; OG1 and OG2 1200 × 630; T1 1024 × 1024.
4. Check every image against its QUALITY CHECK. Regenerate or retouch if any word is misspelled, a number differs from the prompt, an extra number appears, the attribution is missing (all except F0 and T1), or the background is dark.
5. Anatomy must be exact (see the house rules at the top of the prompt pack): the thick ascending limb **rises** back to the cortex and is thicker-walled; the loop returns to its **own** glomerulus at the macula densa; NKCC2 and ROMK are on the **urine (lumen)** side, the Na⁺/K⁺-ATPase and ClC-Kb on the **blood** side; furosemide binds NKCC2 **from the lumen**.
6. F3: TAL-β (purple, claudins 16 and 19) appears only in the cortex/outer-stripe panel, never in the inner-stripe panel.
7. Numbers that must be exact: F6 (six hours, clock labels only), F8 (40 mg; 2 ×; ≥70 mmol/L; ≥100 mL/h; 500 mg; 25, 50, 100 mg; eGFR >50, 20–50, <20; 600 mg; 1,000 mg; 2–6 h). No other figure carries numbers or doses.
8. Transporter and drug names exactly: NKCC2, ROMK, ClC-Kb, Kir4.1, Na⁺/K⁺-ATPase, claudin 10b, claudins 16 and 19, furosemide, bumetanide, torsemide, acetazolamide, hydrochlorothiazide, chlorthalidone, metolazone, amiloride, spironolactone, eplerenone, finerenone, ibuprofen, naproxen, mefenamic acid.
9. F0 and T1 have **no text at all**. F0 must show a white margin around a circle that never touches the canvas edge, and the scale display must be unreadable.
10. American English spelling in every label.

## Order (most teaching value first)

F2 → F1 → F8 → F7 → F4 → F5 → F6 → F3 → F10 → F9 → F0 → T1 → OG1 → OG2

## When done

Write `~/Downloads/Loop Diuretics/images/AUDIT.md` listing each file, its pixel size, and "pass" or the fix you made.

**Do not** place images in the repo, run any pipeline, commit or push. Claude reviews every image and builds a local review copy; nothing goes live until Dr. Rivero approves.
