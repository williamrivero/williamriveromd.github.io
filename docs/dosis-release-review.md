# Dosis release review

Use the first eight rows of Review.csv for the pilot. Both independent reviews and observed sessions are pending. Existing source approvals are separate from the decisions recorded here.

## Independent review

1. Record the build commit, device, role and date. Use synthetic cases only. Open each Page link and compare Quick reference, Full monograph and the cited source. Record the exact source edition, section and link.
2. The clinical pharmacist checks indication, formulation, route, dose units, interval, maximum, interactions, contraindications, monitoring and product mapping. Check that switching formulations never combines instructions.
3. The nephrologist independently checks the kidney measure, units, boundary conditions, modality, timing and gaps. Verify that an absent recommendation remains clearly identified in the summary, comparison and print view.
4. Record Pending, Changes requested or Approved with reviewer, date and issue link. For discrepancies record the observed text, expected source text, severity and reproduction steps. Escalate unsafe discrepancies immediately to the clinical editor. Recheck the corrected source, regenerated pages and saved offline copy before closing the issue.

## Observed task script

Give participants the task without showing the path. Ask them to explain what they found and identify the source. Stop if they would act on a misread instruction. Alternate phone and desktop, including keyboard-only navigation. Use a separate session for assistive technology.

| Entry | Task |
| --- | --- |
| Apixaban | Search by brand and locate indication-specific instructions and warnings. |
| Metformin | Find the kidney measure and trace it to a source. |
| Meropenem | Find dialysis guidance and identify any missing modality. |
| Vancomycin | Distinguish routes and find monitoring information. |
| Insulin glargine | Confirm the exact formulation and strength before comparing products. |
| Tacrolimus | Find an interaction and its source in the full text. |
| Empagliflozin | Compare the overview to the full entry with the network disconnected after a visit. |
| Amlodipine and valsartan | Add the combination and amlodipine, inspect ingredient overlap and clear the list. |

Log participant code, task, device, elapsed seconds, first destination, correct answer with source, assistance, errors, observed hesitation and issue link. Record failed and abandoned attempts. Retest changed tasks with a new participant.

## Repeatable checks

Run from the repository root with Python Playwright, Chromium and a local axe-core 4.10.3 script.

    python3 tools/drugdb/check_release.py /path/to/axe.min.js light
    python3 tools/drugdb/check_release.py /path/to/axe.min.js dark
    python3 tools/drugdb/review_queue.py > Review.csv
    python3 tools/drugdb/review_queue.py Review.csv > Next.csv

Keep signed files in private review storage. Archive the prior file before each release. Compare removed IDs separately. The queue covers distinct medication-review records. Revisions include rendered sections, clinical metadata, summary and renal sources and the comparison record. Changed entries reset both decisions. Presentation-only changes require repeating interface tests. This log does not grant publication approval or alter the clinical source files.
