# When can AI change the cost comparison?

**All numbers here are hypothetical scenarios. No company costs have been measured.** The purpose is to make the proposal's economic claim testable.

## A more explicit break-even condition

Let `C` be baseline cross-platform labour cost for an equivalent deliverable and `N = rC` baseline dual-native labour cost. These must include equal platform coverage and quality requirements. Let `sN` and `sC` be the shares of baseline labour that AI can affect, and `aN` and `aC` the proportional reductions within those shares. Let `FN` and `FC` be additional strategy-specific costs not already counted in baseline labour (for example incremental model fees), and `d = (FN − FC) / C`.

Then native breaks even when:

```text
r(1 − sN·aN) + d ≤ 1 − sC·aC

aN ≥ (r − 1 + sC·aC + d) / (r·sN), for sN > 0
```

If the required `aN` exceeds 100%, break-even is impossible under those assumptions even if all addressable native work disappears. If the threshold is below zero, no native improvement is needed for parity in that scenario. If `sN = 0`, AI cannot change native labour cost through this channel. The implemented scenario grid covers nonnegative time reductions; real slowdowns require extending the parameter range.

Equal hourly rates, equivalent scope, and fixed quality are simplifying assumptions, not facts. If native and cross-platform labour rates differ, put that difference into the baseline monetary ratio, not just hours. If maintenance is in the baseline, do not count it again as an extra cost. Define the maintenance horizon and discount future cash flows when relevant.

## Worked examples

| Hypothetical baseline and assumptions | Required native improvement |
|---|---:|
| 200 native hours / 120 cross-platform hours; all labour addressable; cross-platform improves 20% | 52.0% of native labour |
| Same baseline; only 60% of each strategy's labour addressable; cross-platform addressable portion improves 20% | 78.7% of the native addressable portion |
| Native baseline twice cross-platform; only 40% addressable in each; cross-platform addressable portion improves 20% | 135.0%: infeasible under these assumptions |

The second row yields approximately a **47.2% total native reduction**, because 60% × 78.7% ≈ 47.2%. Do not compare 78.7% directly with a total-project effect. The cross-platform total reduction in that row is 12%, not 20%.

![Hypothetical thresholds](../results/figures/hypothetical-cost-thresholds.png)

The [144-scenario CSV](../results/cost-sensitivity.csv) varies baseline ratio, addressable share, and cross-platform improvement. It uses equal addressable shares and zero extra-cost difference for transparency; the formula supports unequal shares and a fee difference. These ranges illustrate sensitivity and carry no assigned probabilities.

## Migration is a separate investment

For an existing application, compare continuing the present architecture with migration over the same horizon. Include rewrite labour, parallel operation, regression testing, training, release risk, and opportunity cost. Only include costs that differ between the choices; sunk historical development costs are not recoverable savings. If migration costs `M` and steady-state annual savings are `S`, the simple undiscounted payback `M/S` exists only for positive `S` and stable savings. Neither `M` nor `S` has been measured here.

## What the experiment must collect

Measure implementation, build/integration, review/rework, platform-specific adaptation, testing, and maintenance separately. Record tool fees, labour rates, equivalent acceptance criteria, and a defined horizon. Test how a new feature propagates to both operating systems. Match AI access in both strategies and distinguish reduced typing from reduced accepted-work cost. Without these measurements, “AI negates the cross-platform advantage” remains conditional speculation.

Run `.venv/bin/python analysis/cost_sensitivity.py` to regenerate the table. The script checks analytic boundary cases and substitutes each threshold into the cost equation to verify parity.
