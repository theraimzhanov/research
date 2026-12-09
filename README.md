# Generative AI and native versus cross-platform mobile development

University research project based on **Project 2** of the supplied proposal. Working question: **Under what conditions does generative AI change the relative cost and quality of native and cross-platform mobile development?**

**Status: five evidence installments plus ten additional research proposals, December 4–9, 2026. Not a completed paper or systematic review.** Literature access is incomplete, and no original mobile experiments have been run. The proposal's industry-wide migration claim and “over 40%” improvement are hypotheses, not findings.

## Latest installment

All three requested December 9 passes are complete. Read the [final artifact audit](docs/13-artifact-history-and-dataset-audit.md): METR public history, all 407 released mobile benchmark records, and reproducibility limitations.

Read the [Copilot–METR study comparison (December 9, pass 2)](docs/12-copilot-metr-comparison.md): the positive Copilot trial, an aggregate arithmetic audit, and the measurement/selection differences that prevent a pooled or mobile-stack conclusion.

The [METR full-paper appraisal and release audit (pass 1)](docs/11-metr-paper-concordance.md) documents reproduced analyses and paper/data differences.

The [ten additional research ideas (December 6)](docs/10-ten-additional-research-ideas.md) each include a hypothesis, experiment, outcomes, limitations, and feasibility assessment. These are proposals; no new experiments have been run.

## Previous evidence installment

Start with the [December 5 synthesis](docs/05-second-installment.md), then the [METR sensitivity checks](docs/06-metr-sensitivity.md), [mobile benchmark appraisal](docs/07-mobiledev-appraisal.md), [case matrix](docs/08-company-case-matrix.md), and [cost sensitivity analysis](docs/09-cost-sensitivity.md).

## Initial installment

1. [Initial evidence review](docs/01-evidence-review.md)
2. [Search and screening protocol](docs/02-search-protocol.md)
3. [Four-week research plan](docs/03-month-plan.md)
4. [Experiment and cost-model protocol](docs/04-experiment-protocol.md)
5. [References and unverified leads](sources/references.md)
6. [Progress and resumption checklist](PROGRESS.md)

## What has actually been done

- Audited METR public main history and a pinned MobileDev-Bench dataset; verified published task counts and recorded structural issues without rerunning models.
- Retrieved and appraised the Copilot trial, audited its published mean-time arithmetic, and compared its design with METR without pooling effects.
- Retrieved and appraised the METR full paper, checked its released-data counts, and reproduced two extreme-imputation scenarios.
- Inspected primary repository documentation at pinned commits; recorded source hashes and limits in [the source register](sources/register.json).
- Reproduced METR's published regression using its released data/code: approximately 18.8% longer completion time with AI allowed in that study. This is **not** a native/cross-platform comparison.
- Identified mobile-specific evaluation resources, including Flutter's evaluation repository and an experimental independent mobile benchmark.
- Prepared a falsifiable research design and a month-long work plan.
- Added ten distinct research proposals and a recommendation for a focused student pilot.

- Added a full MobileDev-Bench preprint appraisal and an arithmetic audit of its published tables (models not rerun).
- Ran six exploratory METR specifications, 16 leave-one-developer-out fits, and 2,000 developer-cluster bootstrap draws.
- Verified Zulip migration statements, separated library deprecation from app migration, and calculated 144 hypothetical cost scenarios.

## Reproduce the secondary analyses

Python 3.12 was used. From this repository:

```sh
python3 -m venv .venv
.venv/bin/pip install -r analysis/requirements.txt
.venv/bin/python analysis/reproduce_metr.py
.venv/bin/python analysis/metr_sensitivity.py
.venv/bin/python analysis/metr_paper_audit.py
.venv/bin/python analysis/copilot_summary_audit.py
.venv/bin/python analysis/metr_history_audit.py
.venv/bin/python analysis/mobiledev_dataset_audit.py
.venv/bin/python analysis/benchmark_audit.py
.venv/bin/python analysis/cost_sensitivity.py
.venv/bin/python analysis/make_figures.py
.venv/bin/python -m unittest discover -s analysis -p 'test_*.py' -v
```

The reproduction script downloads two files from the pinned METR commit into ignored `.cache/`, verifies SHA-256 checksums, runs the authors' regression, and writes [results](results/metr-reproduction.json). The history audit reads pinned Git objects from a cached clone; the dataset audit retrieves checksum-verified files from a pinned Hugging Face revision and never executes embedded commands or patches. The input files and original source code are not republished here. Inspect downloaded code before executing it. Package and Python versions are recorded; this is a reproduction of released analysis, not an independent replication of data collection.

## Scope and integrity

English and APA-style references are provisional defaults pending any university rubric. Read sources are separated from unverified leads. No invented participants, measurements, quotations, or citations. Student authors should verify claims, disclose AI assistance according to university policy, and take responsibility for the submitted work.

All three requested December 9 passes were completed before 07:00 America/Chicago. See PROGRESS.md for the completion record and remaining research gaps. No additional automatic passes were created.
