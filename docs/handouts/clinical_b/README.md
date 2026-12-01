# Clinical-usefulness pass, non-diet handouts (agent B, December 1, 2026)

- `content.py`: all added content (patient numbers, examples, call-today / ER, teach-back, FAQ; "For your clinician"; staff boxes).
- `refs_b.py`: APA 7 references (new ones PubMed-verified; others copied from site reference lists / new/refs.py).
- `render.py`: renders content for both pipelines; KDIGO 2024 heat map (`table.rcm-heat`, cells `rk-low|rk-mod|rk-high|rk-vhigh`, legend `.rcm-heat-legend`; CSS in `downloads/_companion-links.css`).
- `hook.py`: wraps `docs/handouts/new/build_new_handouts.py` BUILDERS (adds pages, figure pages, refs, and the new `wgmr-know-your-ckd-stage`, from `ckd_stage.py`).
- `apply_engine.py`: inserts the blocks into `docs/handouts/src/` between B-ADD / B-FIG markers. Run it after `convert.py` and `content_edits_*.py`, before `engine/build.py --pdf <slug>`.
- `place_replacements.py`: places the audited Codex art at 174 mm (print copies in `images/handouts/print/`).
- `va_specs.py` + `make_va_md.py`: figure specs -> `docs/handouts/image-prompts/VISUAL-ABSTRACTS-OTHER.md`. Figure slots fill themselves when `images/handouts/<file>` exists.
