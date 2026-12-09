# Validation — December 9, 2026, final pass

- All nine analysis commands in README completed successfully in the existing pinned Python 3.12.14 environment: METR reproduction, sensitivity and paper audit; Copilot aggregate audit; METR history and MobileDev-Bench dataset audits; benchmark-table arithmetic; hypothetical cost sensitivity; and figure generation.
- Five synthetic dataset-parser tests passed: native/string nested storage, nonstandard NaN diagnosis, duplicate/missing-transition records, malformed nested JSON/blank commands, and rejection of unmapped repositories.
- METR history audit verified the pinned CSV hash and read all four reachable main-history snapshots from a non-shallow clone. All retain 246 rows and 16 missing review times, with unchanged core model columns and identical regression code.
- Dataset audit verified pinned card/data hashes, 407 unique IDs, 19 matching repository counts, framework totals, base SHA syntax and patch presence. Findings include 165 records with nonstandard NaN, 12 unusable test commands, mixed nested representation and four absent card-described fields. Findings are retained, not treated as passing execution tests.
- `pip check` passed. Source/result JSON, unique source IDs, artifact/source hash agreement, local Markdown file links and `git diff --check` passed. Previously committed numerical outputs and figures are unchanged apart from run timestamps.

Original raw datasets remain in ignored cache. No dataset command/patch, mobile build, container or model evaluation was executed. Syntax/count checks do not establish that base commits are buildable, tests pass, or paper-era model scores are reproducible. The METR missingness discrepancy and benchmark execution/denominator gaps remain open.

---

# Validation — December 9, 2026, second pass

- Retrieved the versioned Copilot paper (S16); its PDF hash matches the source register and manual extraction. Figures 1 and 4 were rendered and visually inspected for task scope and compensation.
- Executed `analysis/copilot_summary_audit.py`. Published rounded means yield a 55.7648% conditional time reduction, matching the reported 55.8%; joint task/survey completion arithmetic is preserved separately from author-reported task success.
- Independently checked the mean-time calculation and joint-completion difference with exact rational arithmetic. Verified rejection of inconsistent group totals, impossible completion counts, a zero group size and a non-finite time mean.
- Reran `analysis/reproduce_metr.py` and `analysis/metr_paper_audit.py`; compared their outputs to the previous commit. Existing METR numeric results are unchanged; only the reproduction timestamp changed.
- `pip check` passed. All source/result JSON parsed, source IDs were unique, local Markdown file links resolved, and `git diff --check` passed.

This is an aggregate arithmetic audit and primary-source appraisal. Copilot participant-level records were not retrieved; p-values, confidence intervals, outlier robustness and exact task-only success denominators were not independently reproduced. No pooled effect, original mobile experiment or new human study was performed. Other unchanged analyses were not rerun in this pass; their prior validation is recorded below.

---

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
