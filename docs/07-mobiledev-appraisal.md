# Critical appraisal: MobileDev-Bench

**Source S8:** Fakorede, Upadhyay, Siddique, and Farooq (2026), *MobileDev-Bench: A Benchmark for Issue Resolution in Mobile Application Development*. The inspected author-hosted PDF says **Preprint**. Its filename contains “NeurIPS,” which does not establish acceptance or peer review. The arXiv version was not retrieved and may differ. See immutable link and checksum in the [source register](../sources/register.json).

## What it measures

The paper builds issue-resolution tasks from real open-source mobile repositories, with developer fixes and test patches. The pipeline retains 407 manually verified tasks from 19 repositories after filtering 74,195 PRs. Section 3.4 uses instance-specific tests and excludes Android instrumentation tests requiring emulators. The paper reports Agentless-based automated and oracle-retrieval experiments across four models. These are single-pass repair results, not human productivity measurements or a full shipped-app acceptance test.

The approach is relevant because mobile correctness involves build systems and multiple artifact types. However, eligibility requires issue-linked PRs with changed tests and reproducible builds. This selects a particular subset of mobile work; it does not sample all UI iteration, maintenance, product development, or commercial apps.

## Coverage audit

We transcribed Table 2 and checked it against the rendered PDF. Counts sum correctly to 407 and match Table 7:

| Framework | Tasks | Repositories | Share of tasks |
|---|---:|---:|---:|
| Native Android | 328 | 13 | 80.59% |
| Flutter | 63 | 2 | 15.48% |
| React Native | 16 | 4 | 3.93% |

![Framework composition](../results/figures/mobiledev-composition.png)

Four repositories supply **74.45%** of all tasks. Zulip supplies **80.95%** of Flutter tasks, and NMF-earth supplies **68.75%** of React Native tasks. The 407 tasks are not 407 independent organizational comparisons. There are no native Swift/Objective-C iOS tasks. Cross-platform repository inclusion also does not by itself show that every patch was tested on both Android and iOS.

Consequently, a framework ranking would need comparable tasks, repository-aware uncertainty, and adequate coverage. Pooling the benchmark into a claim about the economy of dual-native development is unsupported.

## Outcomes and denominator handling

The authors report 3.23%–4.23% automated resolution and at most 5.69% oracle resolution. Table 9's caption explicitly excludes instances without submitted predictions in the automated setting. Thus dividing each resolved count by the nominal 407 tasks does not reproduce the published percentages.

For transparency, [our arithmetic audit](../results/mobiledev-audit.json) also reports all-407 rates, treating every task outside the reported success count as not successfully resolved. For example, 17/407 is **4.18%**, while the table reports 4.23%. The three other automated models each have 13 reported successes, which is **3.19%** of 407 despite differing reported percentages. This is a denominator-standardization exercise, **not a rerun or a correction to the authors' chosen estimand**. Exact per-model exclusion counts and oracle denominators still require released run records. Infrastructure failures and missing predictions should be distinguished from model failures in any future reproduction.

The paper's statement that automated 6+-file tasks had zero successes is supported by Table 9. It must not be generalized to all retrieval conditions: the oracle GPT-5.2 row contains two successes in the 6–10-file bin. Record model, setting, and denominator with every rate.

## Does oracle retrieval isolate localization?

Not cleanly from the described protocol. Appendix E.3 says automated retrieval uses greedy and diverse patch samples followed by ranking, with reasoning-mode restrictions. The oracle description says one greedy sample and no reasoning overrides. Changing retrieval, sampling, and reasoning configuration together prevents attributing the score difference solely to localization. This is a confounding concern based on the written methods, not proof that the experiments were implemented incorrectly.

The “oracle” condition supplies the ground-truth file set but does not guarantee that the model will use it correctly. Nor is the observed result a universal upper bound for a different iterative agent workflow. The paper's own limitations acknowledge single-pass evaluation and incomplete coverage from repository tests.

## Paper/code version alignment

The currently inspected code repository (S9) documents a **mini-swe-agent** inference path, while the inspected preprint describes an extended **Agentless** pipeline. Its inference guide also references `scripts/download_dataset.py`, which is absent from the inspected tracked file list. These are reproducibility questions, not grounds to combine the current code with the old scores silently. Locate the matching historical implementation, dataset version, model identifiers, prompts, sampling budget, and result records before attempting a score reproduction.

We did not install this benchmark, invoke models, or run its containers. API spending and a benchmark-scale run are outside this installment.

## Decision for our study

Include the preprint as relevant mobile-repair methodology with limitations. Do not use its pooled rate to estimate human hours saved, compare SwiftUI with Flutter, or infer an AI-driven company migration. Use it to justify workload strata: single/multiple files, source-only/multiple artifacts, UI/lifecycle/permission work, and maintenance versus greenfield features. Our proposed experiment must keep the assistant configuration fixed across stacks and validate both target platforms for cross-platform claims.

Reproduce arithmetic only with `.venv/bin/python analysis/benchmark_audit.py`. Inputs are transparent transcriptions in `sources/extractions/`; no model predictions were generated.

## December 9 artifact follow-up

The released dataset is now retrieved at an immutable Hugging Face revision as S18. All 407 instance IDs are unique and all 19 per-repository counts match Table 2. The [artifact audit](13-artifact-history-and-dataset-audit.md) documents nonstandard NaN values, mixed nested representations and 12 missing Talawa test commands. These are structural findings, not failed model evaluations. Matching paper-era harness/run records and exact per-model denominators remain unresolved; no benchmark models were rerun.
