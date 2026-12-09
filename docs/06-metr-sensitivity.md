# METR released data: exploratory sensitivity analysis

## Scope

This analysis extends the exact reproduction from installment 1. The source remains the checksum-verified CSV at S1's pinned commit. These specifications were selected **after seeing the published estimate**, so they are exploratory, not preregistered robustness criteria. At the December 5 analysis, the full paper was inaccessible. It was inspected on December 9; see the [paper/release concordance](11-metr-paper-concordance.md). These exploratory checks do not duplicate its complete sensitivity appendix.

All models below regress log completion time on AI assignment and log predicted no-AI time. The final row additionally includes developer fixed effects. Positive effects mean longer completion time with AI allowed. Confidence intervals use developer-clustered standard errors with a t reference distribution and 15 degrees of freedom, unlike the original script's normal-reference intervals. The paper v2 default is HC3 with a normal reference distribution; our clustered-t intervals are an exploratory alternative. Imputation uncertainty is not fully propagated by these regression intervals.

| Specification | Tasks | Adjusted time effect | Exploratory 95% clustered-t interval |
|---|---:|---:|---:|
| Published mean-imputation specification | 246 | +18.84% | +0.25% to +40.88% |
| Complete cases | 230 | +20.12% | +1.15% to +42.64% |
| Treatment-group median imputation | 246 | +18.66% | −0.07% to +40.89% |
| Missing review times set to zero | 246 | +18.22% | −0.48% to +40.43% |
| Initial implementation time only | 246 | +19.83% | −2.07% to +46.61% |
| Developer fixed effects | 246 | +14.93% | −5.47% to +39.72% |

![Exploratory effects and uncertainty](../results/figures/metr-sensitivity.png)

The baseline effect matches the earlier reproduction to numerical tolerance. The intervals differ because their reference distribution differs; this is not a failure to reproduce the original code. The initial-time-only row changes the outcome, not just missing-data handling. The fixed-effect row changes the conditional model. These are related diagnostics, not six independent studies.

## Missingness and influence

There are seven missing post-review times among 110 AI-disallowed tasks and nine among 136 AI-allowed tasks. Similar missingness percentages do not establish missing-at-random. The observed mean review times are approximately 9.71 and 14.94 minutes respectively; these descriptive means are not adjusted treatment effects.

Leaving out each of the 16 developers in turn gives point estimates from **+15.09% to +24.49%**. Treatment-group mean imputation is recomputed after each omission. This suggests the direction is not driven solely by one observed developer under this particular model; it does not establish generalizability beyond the sample.

A developer-cluster bootstrap resamples 16 developers with replacement, retaining each selected developer's tasks and recomputing mean imputation within each draw. With 2,000 draws and seed 20261205, its exploratory percentile interval is **+2.16% to +37.37%**. Only 16 original clusters are available. The bootstrap is not randomization inference, does not recreate task assignment, and cannot solve population selection or systematic measurement error.

## What can and cannot be concluded

Across the selected alternatives the point estimates remain positive. Whether an interval excludes zero changes with assumptions. Report the effect sizes, uncertainty, and method dependence rather than vote-counting “significant” specifications. A zero-time imputation scenario is not a mathematical lower bound on the treatment effect. Complete-case analysis may introduce selection bias; fixed effects can change precision and weighting; none is automatically the correct replacement for the published specification.

Do not use these results as an anti-AI claim, a current-model prediction, or a framework ranking. They strengthen the argument for measuring accepted work and uncertainty in the planned mobile experiment.

## Reproduction

```sh
.venv/bin/python analysis/reproduce_metr.py
.venv/bin/python analysis/metr_sensitivity.py
```

Outputs: [JSON](../results/metr-sensitivity.json) and [specification CSV](../results/metr-specifications.csv). All six specifications and all leave-one-developer-out effects are retained. No original source data or authors' code was modified.
