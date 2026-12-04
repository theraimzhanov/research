# Generative AI and native versus cross-platform mobile development

University research project based on **Project 2** of the supplied proposal. Working question: **Under what conditions does generative AI change the relative cost and quality of native and cross-platform mobile development?**

**Status: first research installment, December 4, 2026. Not a completed paper or systematic review.** Literature access is incomplete, and no original mobile experiments have been run. The proposal's industry-wide migration claim and “over 40%” improvement are hypotheses, not findings.

## Read in order

1. [Initial evidence review](docs/01-evidence-review.md)
2. [Search and screening protocol](docs/02-search-protocol.md)
3. [Four-week research plan](docs/03-month-plan.md)
4. [Experiment and cost-model protocol](docs/04-experiment-protocol.md)
5. [References and unverified leads](sources/references.md)
6. [Progress and resumption checklist](PROGRESS.md)

## What has actually been done

- Inspected primary repository documentation at pinned commits; recorded source hashes and limits in [the source register](sources/register.json).
- Reproduced METR's published regression using its released data/code: approximately 18.8% longer completion time with AI allowed in that study. This is **not** a native/cross-platform comparison.
- Identified mobile-specific evaluation resources, including Flutter's evaluation repository and an experimental independent mobile benchmark.
- Prepared a falsifiable research design and a month-long work plan.

## Reproduce the secondary analysis

Python 3.12 was used. From this repository:

```sh
python3 -m venv .venv
.venv/bin/pip install -r analysis/requirements.txt
.venv/bin/python analysis/reproduce_metr.py
```

The script downloads two files from the pinned METR commit into ignored `.cache/`, verifies SHA-256 checksums, runs the authors' regression, and writes [results](results/metr-reproduction.json). The input files and original source code are not republished here. Inspect downloaded code before executing it. Package and Python versions are recorded; this is a reproduction of released analysis, not an independent replication of data collection.

## Scope and integrity

English and APA-style references are provisional defaults pending any university rubric. Read sources are separated from unverified leads. No invented participants, measurements, quotations, or citations. Student authors should verify claims, disclose AI assistance according to university policy, and take responsibility for the submitted work.

The requested overnight cutoff is December 4, 2026, 07:00 America/Chicago (13:00 UTC). No automatic hourly restart has been configured; usage-limit renewal cannot be monitored from this session. The repository provides a durable checkpoint for continuation.
