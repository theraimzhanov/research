# Validation — December 9, 2026, first pass

Executed with Python 3.12.14 and the existing pinned requirements in a fresh project virtual environment:

- All five existing analysis scripts completed successfully: exact METR reproduction, six sensitivity specifications/16 developer omissions/2,000 seeded bootstrap draws, eight benchmark table rows, 144 cost scenarios, and three figures.
- The regenerated numeric results and PNG figures match the previously committed artifacts; only run timestamps changed in the existing result files.
- `analysis/metr_paper_audit.py` verified the pinned data hash, compared five paper/data counts, and computed two extreme imputations while checking that observed review times were unchanged. Four counts agree; missing-review count disagreement is retained as an evidence finding (27 in paper, 16 in CSV).
- Extreme-imputation effects are 14.1954% and 22.9422%, consistent with the paper's rounded pair of 14% and 23%. This does not establish why missingness counts differ.
- `pip check` found no broken requirements. No dependency changes were needed.
- Source/extraction/result JSON parsed; source IDs are unique; repository-local Markdown file links resolve; `git diff --check` passed.

The METR versioned PDF was retrieved and its relevant methods/results/appendices inspected as S15. Original participant records and recordings were not audited. No MobileDev-Bench models, original mobile experiment, or new human study were run. The paper/data discrepancy remains unresolved.

---

# Validation — second installment, December 5, 2026

Executed successfully in the project Python 3.12 environment:

- `analysis/metr_sensitivity.py`: verified source SHA-256; baseline effect matches prior reproduction to 1e-10; six specifications, 16 leave-one-developer-out fits, and 2,000 seeded bootstrap draws completed.
- `analysis/benchmark_audit.py`: 19 transcribed repositories sum to 407 tasks; framework totals match the paper; all-eight-row denominator calculation completed. PDF pages 5 and 21 visually checked against transcriptions.
- `analysis/cost_sensitivity.py`: analytic boundary cases and all 144 hypothetical parity equations checked.
- `analysis/make_figures.py`: three PNG figures generated and visually inspected for labels/readability.
- `pip check`: no broken requirements. Dependency versions recorded in `analysis/requirements.txt`.
- Checked repository-local Markdown links, source IDs, JSON syntax, expected result counts, and cluster inference degrees of freedom.

This validates our computations and document structure. It does not independently validate original studies, reproduce MobileDev-Bench model runs, verify all company claims, or constitute a human mobile-development experiment. Direct research-site requests remained blocked; see the access log.
