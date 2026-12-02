# Approved clinical score checks

These Playwright checks use independent point-table fixtures and the proportional contrast convention explicitly selected by Dr. Rivero on December2,2026. They never import a site scoring engine to generate expected answers.

Requires Python with Playwright and its Chromium browser. Start separate static servers for the frozen baseline and changed worktree. The current audit uses baseline8876 and changed8875.

```sh
python tests/clinical-approved/score_boundaries.py --phase before --port 8876
python tests/clinical-approved/score_boundaries.py --phase after --port 8875
python tests/clinical-approved/mehran_proportional.py --phase before --port 8876
python tests/clinical-approved/mehran_proportional.py --phase after --port 8875
```

Add `--output /absolute/path/to/evidence` to choose where results are saved. Defaults are under `work/clinical-approved`. Both harnesses run at1280px and390px with service workers blocked, record exact inputs/expected/observed outputs and the original HTTP response SHA256, and save selected phone screenshots. Baseline failures show the approved defects; the proportional harness exits nonzero if an after case fails.

`score_boundaries.py` covers GRACE SBP bins and risk boundaries; all13 REVEAL parameters and threshold labels; integer Mehran bands; Cigarroa300mL cap; and raw SPARK boundaries/excluded eGFR. `mehran_proportional.py` covers0,50,99,100,101,150,199 and200mL; totals5,5.5,6,10,10.5,11,15,15.5 and16; and cross-unit parity with matching factors.

Sources: Granger2003,doi10.1001/archinte.163.19.2345(originalnomogram reproduced in2014AHA/ACC Figure2A); Benza2019,doi10.1016/j.chest.2019.02.004, with the full13-variable table reproduced in Benza2021 Table1,doi10.1016/j.chest.2020.08.2069; Mehran2004,doi10.1016/j.jacc.2004.06.068; Cigarroa1989,doi10.1016/0002-9343(89)90437-3; Park2019,doi10.1681/ASN.2018070757.

The original Mehran strata were integer categories. Fractional contrast points and continuous intervals<6,6–<11,11–<16,≥16 are Dr. Rivero’s explicit convention. Published cohort-group CIN/dialysis rates are not claimed as precise individual calibration for fractional scores.
