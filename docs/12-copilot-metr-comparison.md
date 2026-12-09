# Why the Copilot and METR results answer different questions

**December 9, 2026 — pass 2 of 3.** This installment adds a directly inspected positive productivity study to the evidence base. It audits published aggregate arithmetic and compares study designs. It does not reproduce the Copilot trial from participant records, run a mobile experiment, or estimate a combined AI effect.

## Primary source

Peng, S., Kalliamvakou, E., Cihon, P., & Demirer, M. (2023). *The impact of AI on developer productivity: Evidence from GitHub Copilot* (arXiv:2302.06590v1) [Preprint]. https://arxiv.org/abs/2302.06590v1

The versioned PDF is **S16** in the [source register](../sources/register.json), SHA-256 `60d9bbb58e67a3ba5c5df28926227994086baa9767c0b0f4bc61b11035c15a9c`. Main text, results and limitations were read; the recruitment posting and task specification were also rendered and visually inspected (Figures 1 and 4, pp. 11 and 14). The paper lists Microsoft Research and GitHub affiliations for three authors and MIT for the fourth (p. 1); those affiliations are relevant study context, not evidence that its findings are invalid. The inspected artifact is a preprint; no final publication status was verified.

## What the experiment measured

The study recruited professional programmers on Upwork in 2022 and randomized 95 accepted participants: 45 to Copilot access and 50 to control (pp. 3, 5). Treatment participants received a short introductory video. The paper reports that five treatment participants started without completing Copilot signup (p. 3); it does not supply their individual outcomes here. Access assignment and actual tool use must remain distinct.

The standardized task is more limited than a production web server. Figure 4 explicitly asks for a **toy HTTP request/response string engine**, without real network requests (p. 14). Participants could see twelve acceptance tests but could not alter them. Completion time runs from repository creation to the first commit passing all twelve tests (p. 4). This is an elapsed workflow clock, not a measured sum of active coding, review and maintenance time. The posted compensation ranges from $20 to $160 depending on speed, with less for unsuccessful candidates (Figure 1, p. 11); this differs from METR's hourly compensation.

The reported means, **conditional on completing the task**, are 71.17 minutes with Copilot and 160.89 minutes in control (p. 5). Their ratio is 0.44235, giving a **55.7648% time reduction**, which rounds to the paper's 55.8%. The paper reports a 95% interval of 21%–89% and a t-test p-value of 0.0017. Those inferential results are retained as author-reported; we have not recomputed them without participant-level observations and the original estimation code.

The paper identifies four completion-time outliers above 300 minutes, all in control, and says its result is robust to dropping them (p. 5). We have not recovered the underlying observations or independently reproduced that robustness check. The paper also explicitly says it does not examine effects on code quality (p. 8). Passing twelve visible tests therefore cannot stand in for measured security, performance, maintainability or release readiness.

## Completion and denominator cautions

The Results section says 35 developers from each group completed the task and survey (p. 5). Read literally as a **joint task-and-survey count**, that yields 35/45 = 77.78% versus 35/50 = 70.00%, a difference of 7.78 percentage points. It leaves 25 randomized participants outside the joint count. Their task failures, incomplete work and survey nonresponse cannot be separated from that statement alone.

The paper separately reports a task-success difference of 7 percentage points with a 95% interval of −11 to +25 percentage points (pp. 5–6). The [aggregate audit](../results/copilot-summary-audit.json) retains this separately from the derived 7.78-point joint-count difference. It does not silently overwrite the paper, infer exact task-only denominators, or declare a transcription error. The precise relationship requires more granular outcome records.

Random assignment does not remove selection introduced by analyzing only successful completion times. If Copilot affects whether someone completes, the completers in each arm need not be comparable populations. An imprecise success-rate difference is not proof of equal completion probabilities. The conditional time comparison is informative for this task, but it is not automatically an all-randomized-participant completion-time effect.

Also distinguish **time reduction** from **throughput increase**. The inverse ratio of the two mean times is about 2.261, not 1.558. That reciprocal is only a units illustration: it is not observed tasks per hour, average individual speedup, or evidence of a 126% organization-wide output gain. Use the measured time outcome rather than relabeling the headline percentage as universal productivity or cost savings.

## Comparison with METR

METR is represented by S1 (released code/data) and S15 (paper v2), which are two artifacts of **one study**. See the [full-paper appraisal](11-metr-paper-concordance.md) for its methods and unresolved paper/data count difference.

| Dimension | Copilot trial, S16 | METR trial, S1/S15 | Implication for this project |
|---|---|---|---|
| Tool period | Copilot in 2022 | Primarily Cursor and Claude 3.5/3.7 in early 2025 | Different tools and dates; this is not a controlled trend in model capability. |
| Work | One standardized JavaScript toy HTTP engine | Real issues in mature, familiar repositories | Task context and integration burden differ. |
| Participants | Upwork professionals; 95 randomized | 16 experienced repository contributors in released analysis | Recruitment, experience and familiarity differ. |
| Assignment | Developer-level access assignment | Issue-level AI-allowed assignment, with an early randomization exception | Analysis units and dependence differ. |
| Outcome clock | Repository creation to first all-tests-passing commit, conditional on completion | Self-reported pre- and post-review implementation time, with imputation | Elapsed time and reviewed implementation time are not interchangeable. |
| Headline estimate | Unadjusted ratio of completer mean times; −55.8% | Forecast-adjusted log-linear estimate; +18.84% on released data | Opposite signs do not identify which design difference caused the contrast. |
| Quality coverage | Twelve visible tests; broader quality effects not examined | Normal repository review and rework in the workflow | Neither establishes equal long-term software quality across mobile stacks. |
| Incomplete records | Joint completion/survey counts and noncompliance require care | Missing review times and participant exclusions require care | Keep denominators, exclusions and missingness explicit. |
| Target mobile question | No native/cross-platform treatment factor | No native/cross-platform treatment factor | Neither estimates the stack-by-AI interaction. |

The two studies support a **context-dependent hypothesis**, not a pooled estimate. A task may show a large conditional time saving with an AI tool while another setting shows longer reviewed implementation time. The sources do not isolate whether familiarity, incentives, task type, tool interface, measurement or some combination explains the difference. Do not infer that newer AI is worse or that one mobile framework benefits more.

## Implications for the planned mobile pilot

Before data collection, define the denominator as all assigned attempts and publish both completion status and time outcomes. A time-to-success analysis should retain unsuccessful attempts under a prespecified time budget and distinguish timeouts from administrative missingness. Show completer-only time summaries separately, labeled as conditional. Do not invent unobserved completion times for failures or treat the time cap as their true completion time.

Freeze acceptance criteria, task variants, visibility of tests and tool versions. Measure elapsed time, active work, build/wait time and review/rework separately. Require independent quality checks beyond visible tests, including platform lifecycle and accessibility checks in the existing protocol. Record familiarity and previous AI use, counterbalance order, and analyze assignment separately from uptake.

The proposed comparison remains **equivalent iOS-plus-Android delivery**, with native/cross-platform strategy and AI availability as distinct factors. These two studies inform measurement and limitations; they supply no observed native/cross-platform cost ratio and cannot justify the proposal's unsupported “over 40%” claim.

## Audit and remaining evidence gaps

```sh
.venv/bin/python analysis/copilot_summary_audit.py
```

Inputs are [manually extracted claims with page locators](../sources/extractions/copilot-paper-v1.json). Outputs contain arithmetic from rounded means, joint completion fractions, author-reported intervals and explicit limitations. No raw participant data are manufactured, no confidence intervals or p-values are recomputed, and no meta-analysis is performed.

Remaining gaps: participant-level Copilot data/code and exact outcome definitions; balanced additional field evidence; METR version-history reconciliation; and directly inspected mobile task/run artifacts. The next scheduled pass should prioritize the existing METR and mobile-artifact follow-up, while keeping the month-long research scope unchanged.
