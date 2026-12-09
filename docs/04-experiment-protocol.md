# Proposed experiment and cost model

**Not executed.** Executed work consists of secondary analyses, published-table audits and hypothetical cost calculations; no original mobile experiment has been run. This protocol requires pilot calibration and supervisor review before data collection.

## Fair comparison

Treat stack and AI availability as separate factors. Compare Kotlin/Jetpack Compose, Swift/SwiftUI, React Native (explicitly record Expo configuration), and Flutter under AI-allowed and AI-disallowed conditions. Use a common task specification and frozen acceptance tests. Keep model/tool version, prompt policy, context allowance, hardware, and dependency versions recorded.

An agent-only benchmark cannot serve as a human no-AI control. If human-assisted productivity is the research target, participants must implement tasks in both treatment conditions, with consent and an appropriate design. For a one-student project, a small within-person pilot may be feasible, but learning and skill differences prevent broad causal claims.

Use matched task variants and counterbalance order. Do not solve the identical task first without AI and then with AI without addressing memory/carryover. Record developer experience by language/framework and use practice tasks before measured work. Finalize task count after a feasibility pilot and precision/power assessment; do not invent a justified sample size.

## Candidate tasks and quality gates

| Task family | Required behaviour | Quality checks |
|---|---|---|
| Offline list/edit | Create, edit, persist, and restore records | Restart persistence, validation, empty/error states |
| Network data | Fetch paginated records with retry/cancellation | Deterministic local test service, offline errors, stale-response handling |
| Platform integration | Permission-aware camera or notification flow | Permission denial, lifecycle changes, OS-version behaviour |
| Maintenance | Change schema/API and fix a seeded defect | Regression suite, compatibility, review of unintended changes |

Use real simulator/emulator builds, not screenshots or syntactic plausibility alone. Set accessibility and correctness gates before measuring performance. Validate cross-platform implementations on both target OSs. Ensure task design does not privilege a specific library or language idiom.

## Measurements

Primary: elapsed time to acceptance and successful task completion under a prespecified time budget. Report unsuccessful and timed-out tasks explicitly. Do not analyse only successful attempts without showing the selection effect.

Separate active human time, model waiting, dependency/build time, debugging, review, and rework. Record AI requests and actual billed cost where available; do not treat an assistant usage limit as an experimental productivity measure. Secondary outcomes: passed acceptance tests, validated defects, accessibility failures, reviewer time, and measured runtime performance under a fixed workload. Lines of code and generated-code acceptance are supplementary, not cost proxies.

Boilerplate must have a documented coding rubric and human review. If it cannot be measured reliably, remove the “40% boilerplate reduction” claim rather than replacing it with generated line counts.

## Statistical plan

For an adequately sized human experiment, estimate the interaction between AI availability and stack while accounting for participant/task pairing and clustering. Specify direction and units before analysing. Show distributions, estimates, uncertainty, completion rates, and failures. A tiny pilot should use transparent descriptive summaries rather than overconfident significance claims. Model/version changes require separate strata, not silent pooling.

## Lifecycle cost framework

For each delivery strategy over a specified horizon:

`total cost = labour rate × (implementation + integration + testing + review/rework + maintenance + release effort) + tools/API/CI/device costs + migration costs`

Dual-native cost must include iOS and Android. Shared design/backend work should be counted consistently. Cross-platform cost includes native modules and platform-specific fixes. Cost of a future migration is not the same as the cost of a greenfield build; analyse separately and include the payback horizon.

A simple development-time illustration is:

`N × (1 − aN) <= C × (1 − aC)`

where `N` and `C` are baseline effort for equivalent complete deliverables and `aN`, `aC` are proportional time reductions with AI. This simplified equation excludes maintenance, quality differences and fees, which must be added in the real model.

**Hypothetical only:** if dual-native work initially takes 200 hours and cross-platform takes 120 hours, and AI reduces cross-platform time by 20%, native must fall to 96 hours or less: a reduction of at least **52%**. A 40% native reduction would yield 120 hours and would not break even in this scenario. These are invented illustrative inputs, not measured results or industry estimates.

Use a sensitivity grid rather than one assumed percentage. Vary baseline effort, AI effects for both strategies, maintenance horizon, rework, and staff rates. Do not apply an implementation-time effect to all lifecycle costs.

## Data and ethics

Use public or consented tasks, keep credentials and personal data out of prompts/logs, record relevant licensing, and disclose model use. Store anonymized task-level logs and an audit trail. Grade security issues with explicit criteria; do not assume generated code is secure because it compiles.

## Protocol clarification after full-paper review — December 9

The [METR paper appraisal](11-metr-paper-concordance.md) motivates additional recordkeeping: collect task definitions and no-AI forecasts before randomization; save assignment deviations and actual AI use separately; distinguish self-reported time from observed time; freeze missing-data counts; and specify covariance estimators, reference distributions and bootstrap stages. Analyze assigned availability as the primary treatment. Keep participant exclusions, task failures and recording-quality exclusions separately auditable. These are proposed procedures, not completed study activities.

## Completion and clock clarification — December 9, pass 2

The [Copilot–METR comparison](12-copilot-metr-comparison.md) makes the outcome denominator explicit: report all assigned attempts, their completion status, timeouts and administrative missingness. Prespecify a time budget; do not give failures invented completion times or treat the cap as their true time to success. Label completer-only timing summaries as conditional. Record task completion and survey response separately, as well as elapsed, active, waiting and review time. Fix test visibility and independent quality checks before assignment; estimate assigned AI availability separately from actual tool uptake. These remain proposed procedures, not collected results.
