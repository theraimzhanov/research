# Validation — second installment, December 5, 2026

Executed successfully in the project Python 3.12 environment:

- `analysis/metr_sensitivity.py`: verified source SHA-256; baseline effect matches prior reproduction to 1e-10; six specifications, 16 leave-one-developer-out fits, and 2,000 seeded bootstrap draws completed.
- `analysis/benchmark_audit.py`: 19 transcribed repositories sum to 407 tasks; framework totals match the paper; all-eight-row denominator calculation completed. PDF pages 5 and 21 visually checked against transcriptions.
- `analysis/cost_sensitivity.py`: analytic boundary cases and all 144 hypothetical parity equations checked.
- `analysis/make_figures.py`: three PNG figures generated and visually inspected for labels/readability.
- `pip check`: no broken requirements. Dependency versions recorded in `analysis/requirements.txt`.
- Checked repository-local Markdown links, source IDs, JSON syntax, expected result counts, and cluster inference degrees of freedom.

This validates our computations and document structure. It does not independently validate original studies, reproduce MobileDev-Bench model runs, verify all company claims, or constitute a human mobile-development experiment. Direct research-site requests remained blocked; see the access log.
