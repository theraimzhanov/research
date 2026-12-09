# Released-artifact audit: METR history and MobileDev-Bench data

**December 9, 2026 — pass 3 of 3.** This final scheduled installment investigates two remaining reproducibility questions. It audits public Git history and a pinned mobile benchmark dataset. It does not rerun benchmark models, execute mobile builds, or add an original experiment.

## METR: public history narrows the discrepancy without resolving it

The [first pass](11-metr-paper-concordance.md) found that paper v2 reports 27 missing/imputed review times, while the pinned CSV contains 16. Source **S17** now records an audit of all four commits reachable from the same pinned `main` tip, `7ff2d7670235f531dff77eff58355bd77392f396`, using a non-shallow clone. This is a fixed, reproducible scope; it does not cover unpublished records, deleted refs or private history.

| Public main-history commit | Commit date | CSV rows | Missing review times | Core regression fields changed from first release? |
|---|---|---:|---:|---|
| `a7fd9c1` | July 19, 2025 | 246 | 16 | Baseline |
| `4f34536` | July 19, 2025 | 246 | 16 | No |
| `3e43037` | July 21, 2025 | 246 | 16 | No |
| `7ff2d76` | February 23, 2026 | 246 | 16 | No |

There are two CSV byte versions, but the six fields used to identify developers/issues and fit the baseline model are identical row for row. The July 21 diff renames two auxiliary columns and removes a stray `x` from the external-resource-needs column of issue 178. It does not change review-time missingness. `regression.py` has the same SHA-256 in all four commits, including its approximately-12%-missing documentation.

The earliest visible main release already has 16 missing review times. Therefore, this public history does **not** support an explanation in which the observed main-history update filled 11 review times. Nor does it tell us whether the paper used unpublished records or contains a reporting error. Keep the discrepancy open; reproducing the released regression does not reconcile every paper statement.

The [history audit output](../results/metr-history-audit.json) retains every commit, file hash, count and comparison. S17 is further provenance for the same METR study represented by S1/S15, not another independent study.

## MobileDev-Bench: retrieved release and paper-count concordance

The code repository's pinned README links to the public Hugging Face dataset. Source **S18** records revision `984c521ea2ee6fc2b578fb24e6ff37f0d979472c`, including its dataset card and `data/test.jsonl`. The file is 24,561,297 bytes, SHA-256 `2cb78797ae9d2a52a9f229fdb9b3e8cd5aeb51458f2e88e0ce581351c6a80be3`. The card declares CC BY 4.0. Original artifacts remain in ignored cache; this repo publishes audit code and derived findings, not a second copy of the dataset.

The release has **407 unique instance IDs from 19 repositories**. All 19 per-repository counts match the previously transcribed paper Table 2. Using the paper's repository-to-framework mapping gives:

| Framework annotation | Released records | Paper Table 2 |
|---|---:|---:|
| Android Native | 328 | 328 |
| Flutter | 63 | 63 |
| React Native | 16 | 16 |

This verifies count concordance. It does not establish that every task, patch, prompt or test result is identical to the paper-era experiment. Framework labels are inherited from the paper mapping; they are not an independent inference from programming language. The dataset's `lang` labels count 319 Kotlin, 9 Java, 63 Dart and 16 TypeScript records. Language labels are source annotations, not an audit of each repository's complete language composition.

## Structural findings that affect reproduction

| Check | Observation | Practical consequence |
|---|---|---|
| Strict JSON parsing | 165 records contain nonstandard `NaN` tokens: 153 in `hints`, 12 in `test_command` | Strict JSON readers reject these lines; permissive Python loading can conceal the issue. |
| Usable test command | 395 nonempty strings; 12 non-finite values, all Talawa tasks | A runner that expects a command in every row needs an explicit, versioned resolution. Do not invent commands or silently drop those tasks. |
| Nested storage | For each inspected nested field, 38 records use native objects/lists and 369 use JSON strings | The loader must handle both representations or normalize a derived copy with a documented procedure. |
| Nested decoding/base SHA syntax | No decode/type errors after handling both representations; all 407 base SHAs match 40-character lowercase hexadecimal syntax | Structural consistency is established, not existence/buildability of every referenced commit. |
| Patch presence | 407 nonempty fix patches and 407 nonempty test patches | Presence is not successful application, compilation or evaluation. |
| Recorded transitions | Every record has a nonempty source-provided Fail-to-Pass or None-to-Pass map | These are stored source claims, not independently rerun tests. |
| Card/schema correspondence | `fixed_tests`, `run_result`, `test_patch_result`, `fix_patch_result` are described in the card but absent from all records | Consumers cannot assume the advertised fields exist. Transition maps do contain some source-reported test states; absence of these four fields does not mean all result information is absent. |

The [machine-readable audit](../results/mobiledev-dataset-audit.json) includes the affected IDs and storage-type counts. The parser reads the raw release without changing it, separately diagnoses strict JSON failures, and emits valid JSON results with non-finite numbers disallowed. Source commands and patches are treated as data and are never executed.

These findings are artifact limitations, **not proof that the authors' evaluation failed**. A historical harness may supply commands elsewhere, apply preprocessing, or use a different export. The matching paper-era harness and run records are still needed to assess those possibilities. The dataset inventory inspected here contains a card, `.gitattributes` and the test JSONL; it does not provide model-by-model prediction/run files. Consequently, the paper's missing-prediction exclusions and per-model denominators remain unreproduced.

## What is now supported, and what still is not

Across today's three passes, the project has added: the METR full-paper appraisal and sensitivity concordance; a contrasting Copilot primary-source appraisal and aggregate audit; and this public-history/dataset audit. These steps improve source coverage and reproducibility. They do not establish a universal productivity effect, an AI-driven migration trend, a native/cross-platform ranking, or the proposal's “over 40%” benefit.

The mobile dataset supports the earlier coverage warning: Android dominates the task count, native iOS is absent from the published framework categories, and cross-platform inclusion does not establish validation on both operating systems. Its repairs are not measurements of human implementation hours or full dual-platform delivery cost.

For a future benchmark reproduction, freeze the dataset, code, container digests, model versions and inference settings together. Preserve the original bytes. Any normalization should create a separate, hashed derivative and report every affected row. Resolve the 12 missing commands against the matching harness instead of substituting arbitrary commands; retain infrastructure failures and missing predictions in an explicit denominator ledger. Run trusted gold-patch checks before a paid model evaluation. These are next-step proposals, not activities completed here.

## Reproduce this installment

```sh
.venv/bin/python analysis/metr_history_audit.py
.venv/bin/python analysis/mobiledev_dataset_audit.py
.venv/bin/python -m unittest discover -s analysis -p 'test_*.py' -v
```

The history audit clones the public METR repo into ignored cache if absent and reads only pinned Git objects. The dataset audit downloads the two pinned files if absent and verifies their hashes before parsing. Both reuse cached artifacts and produce deterministic results. The parser tests use clearly synthetic fixtures, not invented research observations.

All three requested passes are complete. Remaining work belongs to the existing four-week research plan: obtain missing run/participant records where available, reconcile unresolved source discrepancies, broaden primary evidence, and prepare a feasible original study with explicit quality and completion outcomes. No additional automatic passes are requested or created.
