# METR full-paper appraisal and release concordance

**December 9, 2026 — first of three requested passes.** This installment closes the previous access gap for the METR paper and reruns every existing analysis. It does not add a human experiment or a native/cross-platform comparison.

## Source and scope

Becker, J., Rush, N., Barnes, B., & Rein, D. (2025). *Measuring the impact of early-2025 AI on experienced open-source developer productivity* (arXiv:2507.09089v2, July 25). https://arxiv.org/abs/2507.09089v2

The full PDF was retrieved directly from arXiv and its relevant methods, results, exclusions, sensitivity and empirical-strategy sections were inspected. The versioned PDF has SHA-256 `3e18d9e097a3163dbae662e8b7c68ace0510be433891994b136ae7730beab25c`. It is registered as **S15**, separately from the code/data source **S1**. Locators below use printed PDF page numbers. The prior reports remain dated records; their statements that the paper was unavailable no longer describe current access.

## Design and interpretation

The study recruits experienced contributors through professional networks and outreach to large open-source repositories, pays $150/hour, and measures work on familiar projects (section 2.1, p. 4). Developers define tasks and forecast their duration before randomization. Most tasks receive a fair-coin assignment; 25 early tasks used a different scheme (section 2.2 and footnote 5, p. 5). The treatment permits AI use rather than requiring it, so the appropriate interpretation is the effect of **allowing AI under this protocol**, not the effect of each AI request or every possible model.

Total self-reported implementation time includes work before and after pull-request review (sections 2.2–2.3, pp. 5–6). The regression adjusts log total time for log forecasted no-AI time. The adjusted estimate should not be confused with the raw ratio of average times: the paper reports a raw difference of about 34%, versus an adjusted 19% (footnote 12, p. 9). Appendix D.3 explicitly states the residual-distribution assumptions needed to interpret the exponentiated coefficient as a conditional arithmetic-mean time ratio (pp. 29–30).

This is useful evidence about experienced developers maintaining familiar repositories with early-2025 tools. It does not estimate a mobile-stack interaction, current-model performance, novice productivity, dual-platform delivery cost, or migration return on investment. Do not extrapolate the observed slowdown to those targets.

## What matches the released artifacts

The [machine-readable audit](../results/metr-paper-audit.json) compares manually extracted paper claims with the checksum-verified CSV at S1's pinned commit. The [extraction](../sources/extractions/metr-paper-v2.json) preserves section/page locators.

| Measure | Paper v2 | Pinned released data | Assessment |
|---|---:|---:|---|
| Completed issues | 246 | 246 | Matches |
| Developers | 16 | 16 | Matches |
| AI-allowed issues | 136 | 136 | Matches |
| AI-disallowed issues | 110 | 110 | Matches |
| Missing/imputed post-review times | 27 | 16 | Unresolved discrepancy |
| Adjusted time increase | 19%, rounded | 18.839994% | Matches rounding |

The paper describes 27 unreviewed issues and approximately 12% missingness in section C.3.4 (p. 27). The pinned CSV has 7 missing review times among 110 no-AI tasks and 9 among 136 AI-allowed tasks: 16/246, or 6.50%. The code comments also describe approximately 12%. This identifies a documentation/data discrepancy; it does **not** establish which artifact is wrong or when values changed. Do not silently change the released data or the paper's count to make them agree. Version-history investigation remains outstanding.

Using only the missing entries in the released CSV, the paper's described extreme imputations give:

| Imputed no-AI review time | Imputed AI-allowed review time | Adjusted time effect |
|---:|---:|---:|
| 60 minutes | 0 minutes | +14.20% |
| 0 minutes | 60 minutes | +22.94% |

Observed review times are unchanged. The pair matches the paper's rounded 14% and 23% sensitivity results (C.3.4, p. 27). This numerical agreement does not resolve the count discrepancy. These are specified scenarios, not mathematical bounds, confidence intervals, or independent studies. The extraction stores the paper's two percentages without imposing a scenario-to-value mapping from its wording.

## Confidence intervals and exclusions

The paper states that **HC3** is its default covariance estimator (D.2, p. 28). The pinned upstream script's docstring says the paper uses non-robust errors, while the actual code computes non-robust, HC3 and developer-clustered intervals with normal critical values. Preserve this difference between documentation and executable behavior. On the released data, the HC3 normal-reference interval is **+1.30% to +39.41%**. Our earlier exploratory developer-clustered *t* interval, **+0.25% to +40.88%**, uses a different reference distribution and is not the paper's default interval.

The earlier bootstrap resamples developers and retains their tasks. The paper also describes a two-stage bootstrap resampling developers **and then issues** (D.2 and Figure 15, pp. 28–29). Our bootstrap must not be labeled a reproduction of that two-stage method.

The study's activity-label analysis is a subset: 128 initially labeled recordings totaling 143 hours become 74 recordings totaling 84 hours after filtering (p. 8). Its activity shares should not be presented as measurements from all 246 tasks. Appendix G.6 reports excluding all issues from three developers whose participation ended: two because development paused in their repositories and one because of widespread cheating (p. 45). These are source-reported exclusions, not independently audited participant records.

## Changes to the planned mobile study

1. Define tasks, acceptance criteria and no-AI forecasts before treatment assignment; log the randomization scheme and deviations.
2. Analyze AI availability as assigned, record actual usage separately, and preserve failed/timed-out work in reporting.
3. Count review and rework, distinguish self-reported time from observed active time, and report which records support each measure.
4. Freeze source versions and missing-data counts before analysis. Name covariance estimators, reference distributions and bootstrap stages explicitly.
5. Retain stack-by-AI interactions and equivalent iOS-plus-Android delivery as the target comparison. METR motivates these controls but supplies no stack ranking.

## Reproduce and continue

```sh
.venv/bin/python analysis/reproduce_metr.py
.venv/bin/python analysis/metr_paper_audit.py
```

The audit checks the released data hash, compares five counts and computes both extreme scenarios. It writes disagreements as findings rather than treating disagreement with a paper as a software failure. It does not fetch or execute PDF content. Existing sensitivity, benchmark arithmetic, cost scenarios and figures were also rerun; see [validation](../results/VALIDATION.md).

For the next pass, inspect a contrasting productivity study such as the already-listed Peng et al. lead, verify its full text and outcomes, and compare study conditions without pooling incompatible effects. A later pass can investigate METR version history and mobile benchmark artifacts. No new evidence from those sources is claimed here.

## December 9 final-pass history follow-up

The [public-history audit](13-artifact-history-and-dataset-audit.md) now checks every ancestor of the pinned main tip. All four snapshots contain 16 missing review times and identical core regression columns; the visible CSV change is auxiliary cleanup. The paper/data discrepancy remains unresolved. This narrows the investigated version history without assuming anything about unpublished records. The contrasting productivity-study follow-up was completed in [pass 2](12-copilot-metr-comparison.md).
