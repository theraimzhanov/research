# Ten additional research ideas — December 6, 2026

These are **proposed studies, not new empirical findings**. They extend Project 2: how generative AI changes the relative costs and quality of native and cross-platform mobile development. “Additional” means ten distinct operational questions within this project, not a claim that nobody has studied them before. Literature searches are still needed to establish originality.

Earlier installments covered general productivity, migration evidence, and lifecycle costs. These ideas isolate mechanisms that those broad comparisons could hide. Some build on previously mentioned themes; the new contribution here is a specific intervention, measurable outcome, and alternative explanation for each.

Source IDs refer to the [existing bibliography](../sources/references.md) and [pinned source register](../sources/register.json). An evidence anchor motivates a question; it does not prove its hypothesis. Suggested search strings below have **not** been executed as a new literature search. No people were recruited, models benchmarked, or devices tested for this installment.

## At a glance

| ID | Research angle | Main distinction |
|---|---|---|
| I01 | Consistency between two native apps | Shared contracts versus duplicated implementation drift |
| I02 | Recovery after SDK changes | Current documentation versus outdated assumptions |
| I03 | Native UI with shared logic | A third architecture beyond the simple binary |
| I04 | Human review and AI disclosure | Provenance effects on reviewer behaviour |
| I05 | Localization after an English prototype | Whether initial gains survive locale requirements |
| I06 | Learning retained without AI | Immediate speed versus delayed understanding |
| I07 | Dependency recommendation mistakes | Verification cost before integration |
| I08 | Energy and responsiveness | Initial generation versus optimization cost |
| I09 | Maintaining two versions during migration | Rewrite effort versus transition effort |
| I10 | Interrupted AI sessions | Recovery cost and checkpoint effectiveness |

## I01 — Can AI keep two native apps consistent?

**Research question:** Does a shared machine-readable API contract reduce the extra effort of maintaining separate Kotlin and Swift implementations?

**Hypothesis:** Contract-guided AI assistance will reduce cross-platform behavioural mismatches more than unconstrained prompting, potentially narrowing a specific dual-native maintenance disadvantage.

**Experiment:** Use identical API fixtures for nullable fields, unknown enum values, time zones, and versioned responses. Compare contract-guided and ordinary AI workflows within each stack. Use the same fixtures against the Android and iOS clients and against each cross-platform implementation. If time allows, include deterministic schema/code generation as a non-LLM comparator; otherwise the benefit cannot be attributed specifically to generative AI.

**Primary outcome:** Number of contract-defined behaviours that disagree between platforms after a fixed effort budget.

**Secondary outcomes:** Total time to pass all contract cases; corrective edits; reviewer time; generation/tool cost.

**Evidence against the hypothesis:** No meaningful reduction in mismatches, or the same improvement from deterministic code generation at lower cost.

**Limitations:** A shared test oracle can be wrong, and generated code may agree while violating product requirements. Portable contract tests are a Linux-feasible pilot, but they do not validate iOS builds or UI behaviour.

**What this adds:** Tests synchronization between separate implementations, rather than treating native cost as two independent coding tasks.

**Evidence anchor:** S14 motivates separating shared logic from native interfaces; it does not establish an AI synchronization benefit.

**Feasibility:** Moderate; contract-only pilot possible on Linux; full claim requires Android and iOS execution.

**Suggested literature search:** `AI assisted cross platform behavioral consistency API contract Swift Kotlin schema generation`

## I02 — Who recovers fastest after an SDK change?

**Research question:** After a documented breaking SDK/API change, is recovery effort determined more by framework choice or by the availability of current documentation to the AI assistant?

**Hypothesis:** Giving the assistant version-matched documentation will reduce outdated-API errors; the size of that benefit may differ between native and cross-platform stacks.

**Experiment:** Freeze a buildable before-version, upgrade to a selected after-version, and introduce the same affected capability in each implementation. Compare AI with and without a fixed documentation bundle, keeping all other context equal. Record framework adapters and plugins separately. Do not pretend that different ecosystems receive identical SDK shocks: match the required behaviour and describe remaining differences.

**Primary outcome:** Effort to restore the predefined feature and pass its regression tests.

**Secondary outcomes:** Unsupported/deprecated API suggestions; time waiting for dependency support; failed builds; manual documentation lookups.

**Evidence against the hypothesis:** Documentation availability does not improve recovery, or plugin/toolchain readiness dominates the result irrespective of AI output.

**Limitations:** This is a study of adaptation under selected upgrades, not general language ability or a model-training cutoff measurement. Dependency support can make a task temporarily impossible; record that as a separate outcome.

**What this adds:** Treats documentation freshness and ecosystem release lag as interacting factors, rather than ordinary feature implementation.

**Evidence anchor:** S3–S5 document changing framework workflows and APIs; their release notes do not measure AI upgrade productivity.

**Feasibility:** Moderate for Android-only work; high for a matched dual-platform upgrade.

**Suggested literature search:** `LLM coding SDK upgrade documentation retrieval API deprecation mobile framework migration`

## I03 — Is native UI with shared logic a better third option?

**Research question:** Does AI change the cost of a hybrid architecture—native interfaces plus shared business logic—relative to fully separate native apps and shared-UI frameworks?

**Hypothesis:** A shared logic layer may remove duplicated work while preserving native UI flexibility; AI could change the integration overhead enough to alter the cost ranking.

**Experiment:** Build one small, fixed feature under three architecture families: separate native logic and UI; native UI with an explicitly chosen shared logic technology; and shared UI/logic using React Native or Flutter. Use a maintenance change after the initial implementation to expose boundary costs. Compare AI-on and AI-off only if a legitimate human control is available; an agent-only comparison answers a narrower question.

**Primary outcome:** Combined implementation and maintenance effort to meet the same two-platform acceptance criteria.

**Secondary outcomes:** Boundary/glue-code defects; build integration effort; amount of truly shared logic; platform-specific customization effort.

**Evidence against the hypothesis:** Interop and tooling overhead erase the benefits of shared logic, or the ordering is unchanged by AI availability.

**Limitations:** Technology choice within the hybrid family is a major factor. One shared-logic implementation cannot represent all hybrid architectures. Keep backend/design costs consistent across strategies.

**What this adds:** Adds an architectural alternative to the proposal’s binary comparison and tests the interface between shared and native code.

**Evidence anchor:** S14 directly documents a shared-C++/native-interface pattern; it is architectural background, not evidence that any hybrid wins.

**Feasibility:** High; best as a later extension or tightly scoped literature-plus-design project.

**Suggested literature search:** `AI assisted native UI shared business logic Kotlin Multiplatform architecture development cost`

## I04 — Does knowing code came from AI change review quality?

**Research question:** Do reviewers inspect identical mobile patches differently when AI provenance is disclosed versus hidden?

**Hypothesis:** Provenance information may change review effort and missed-defect rates, adding a human cost channel that code-generation benchmarks omit.

**Experiment:** Use consented reviewers and a balanced set of patches with independently verified defects and clean controls. Randomize truthful provenance disclosure versus no provenance information, with separate participants or matched patch sets to avoid repeated-patch memory. Cross disclosure with framework only if reviewer competence and sample size permit. Use a blinded grading rubric for the review outcomes.

**Primary outcome:** Validated defects missed and false alarms on clean patches, reported separately.

**Secondary outcomes:** Review time; confidence calibration; requested changes; differences by framework familiarity.

**Evidence against the hypothesis:** Disclosure has no practically meaningful effect at useful precision, or differences are explained by reviewer expertise rather than disclosure.

**Limitations:** Requires human participation, consent, and university ethics guidance. No deceptive origin labels are necessary. Repeated observations from one reviewer are not independent participants.

**What this adds:** Studies reviewer response to provenance, rather than an AI model’s code-review score.

**Evidence anchor:** S7 motivates distinguishing defect detection from false alarms; it does not test human provenance effects.

**Feasibility:** Moderate to high; feasible only if appropriate reviewers and approvals are available.

**Suggested literature search:** `AI generated code provenance disclosure automation bias human code review randomized study`

## I05 — Does AI’s productivity advantage survive localization?

**Research question:** When an English-first mobile feature must support right-to-left layout, plural rules, and long translations, which development strategy incurs the least correction effort?

**Hypothesis:** An apparent speed advantage on English-only screens may shrink after internationalization exposes assumptions in generated layouts and formatting.

**Experiment:** Start from functionally equivalent screens, then apply the same localization specification and curated language resources. Include a right-to-left language and a locale with contrasting plural/number/date rules. Compare the increase in effort within each stack rather than attributing all language differences to the framework. Use native-language reviewers for linguistic quality if available; otherwise restrict claims to testable layout and formatting behaviour.

**Primary outcome:** Additional effort to meet a frozen localization acceptance checklist after the initial English version.

**Secondary outcomes:** Clipping/overflow; reading order; plural and date-format failures; regressions in the original locale.

**Evidence against the hypothesis:** The relative effort advantage remains stable, or failures arise from translation resources rather than generated application logic.

**Limitations:** Do not treat machine-translated text as a human quality standard. Font, screen size, locale, and OS settings must be controlled.

**What this adds:** Measures how localization changes the apparent productivity ranking, rather than adding a generic UI-quality score.

**Evidence anchor:** S8 includes internationalization as an artifact type, which motivates the workload but does not establish the proposed effect.

**Feasibility:** Moderate; Android-only layout pilot possible, with narrower conclusions.

**Suggested literature search:** `AI code generation mobile internationalization RTL localization Flutter SwiftUI Compose React Native`

## I06 — Does faster AI-assisted learning last without the assistant?

**Research question:** Do students who complete native or cross-platform tasks with AI retain enough understanding to debug related problems later without AI?

**Hypothesis:** Immediate completion time and later unaided debugging ability may diverge; that tradeoff could depend on prior stack experience.

**Experiment:** Recruit only with appropriate consent and university approval. Assess prior skills, assign matched learning tasks with AI access randomized where feasible, then administer an unseen unaided transfer task after a fixed delay. Keep task difficulty, instructional time, and external-resource rules comparable. Measure retention and transfer rather than asking students to repeat the same solution.

**Primary outcome:** Correctness on the delayed unaided transfer task.

**Secondary outcomes:** Initial completion time; explanation accuracy; debugging time; confidence; longer-term maintenance readiness.

**Evidence against the hypothesis:** Faster initial completion accompanies equal or better delayed performance, or any apparent gap disappears after accounting for baseline skill.

**Limitations:** This requires a genuine no-AI human comparison. A single student’s self-experiment cannot support a population-level learning claim. Delayed testing and attrition consume real calendar time.

**What this adds:** Extends development cost to skill formation and future independence, rather than immediate output alone.

**Evidence anchor:** S1 concerns experienced developers, so it cannot answer this student-learning question; the population difference is the motivation.

**Feasibility:** High for a credible study; keep as a proposal unless recruitment and ethics are practical.

**Suggested literature search:** `AI coding assistants novice programmers delayed transfer retention mobile programming education`

## I07 — Do suggested dependencies create hidden verification costs?

**Research question:** How often does AI recommend nonexistent, incompatible, or unsuitable dependencies for the same mobile capability, and what does verifying those suggestions cost?

**Hypothesis:** Differences in package recommendations and version compatibility may offset some initial code-generation gains, with effects varying by stack.

**Experiment:** Give equivalent feature requests and fixed toolchain versions to the same model. Record package identifiers and versions before corrections. Verify existence, supported platforms, version constraints, maintenance evidence, and license metadata against authoritative registries/repositories. Separate nonexistent packages from valid but unsuitable ones. Use read-only verification first; any execution must use reviewed dependencies in an isolated test environment.

**Primary outcome:** Share of suggestions that fail a prespecified, independently checked suitability rubric.

**Secondary outcomes:** Human verification time; corrections required; dependency count; time to a reproducible build after verification.

**Evidence against the hypothesis:** Recommendations are consistently suitable at low verification cost, or the stack differences disappear once toolchain/version context is standardized.

**Limitations:** Existence and maintenance activity do not establish security. Do not call a package malicious without evidence. This proposal does not require installing suspicious packages or probing third-party systems.

**What this adds:** Measures package-selection and verification overhead separately from compiler errors or generic code security.

**Evidence anchor:** S3–S5 show dependency and tooling choices are part of the workflow; they do not quantify hallucinated dependencies.

**Feasibility:** Low to moderate for a read-only pilot; registries and model access must be available.

**Suggested literature search:** `LLM package hallucination dependency recommendation version compatibility mobile software supply chain`

## I08 — Can cheap-to-generate code be expensive to run?

**Research question:** Does AI-generated code change device energy use or responsiveness enough to alter the cost-benefit comparison between native and cross-platform apps?

**Hypothesis:** Code that passes functional tests may still trigger unnecessary redraws, polling, allocations, or background work, requiring additional optimization effort.

**Experiment:** Implement one equivalent workload, such as a long scrolling list with periodic updates, and freeze acceptance criteria. Measure release builds on the same physical device for within-OS comparisons. Fix brightness, network fixtures, refresh rate, warm-up, and background conditions; counterbalance run order. Compare initial accepted output with an optimization pass, recording developer/AI effort separately.

**Primary outcome:** Measured energy per completed workload when suitable instrumentation is available; otherwise select a narrower primary measure such as frame-time distribution before running.

**Secondary outcomes:** Jank, memory, startup latency, thermal state, and effort needed to meet the performance target.

**Evidence against the hypothesis:** Functional acceptance already yields similar resource use, or optimization overhead is negligible relative to initial savings.

**Limitations:** Emulator CPU use is not phone battery consumption. Do not compare different devices as if hardware were controlled, or label a performance proxy as measured energy.

**What this adds:** Links generation savings to subsequent runtime optimization work and user-device cost.

**Evidence anchor:** S5’s device-specific startup report motivates controlled measurement; it is not an AI-energy study.

**Feasibility:** High for energy claims; moderate for a carefully scoped responsiveness pilot.

**Suggested literature search:** `AI generated mobile code energy consumption battery performance optimization benchmark`

## I09 — Can an AI-assisted rewrite pay back while two apps coexist?

**Research question:** How much does parallel maintenance during an incremental migration change the apparent savings from AI-assisted native rewrites?

**Hypothesis:** Adding ongoing feature delivery and rollback readiness will substantially lengthen estimated payback compared with timing a one-off rewrite alone.

**Experiment:** Use a small synthetic product with staged feature changes. Compare retaining its original architecture with an incremental migration where old and new versions coexist. Apply the same product-change schedule, track duplicated fixes and data/schema compatibility, and require a tested rollback at each milestone. Keep this a controlled small-app experiment, not a simulated claim about a real company’s finances.

**Primary outcome:** Cumulative effort until the replacement meets the same release criteria, including work on both versions.

**Secondary outcomes:** Duplicated fixes; parity gaps; rollback effort; defects during transition; conditional payback across maintenance horizons.

**Evidence against the hypothesis:** Parallel operation adds little effort, or shared tooling offsets it enough that the rewrite-only estimate remains representative.

**Limitations:** A toy app cannot reproduce organizational restructuring or production rollout risk. Future savings are assumptions until observed; negative or zero savings imply no positive payback under that scenario.

**What this adds:** Turns the existing migration-cost discussion into a staged maintenance experiment with explicit coexistence and rollback.

**Evidence anchor:** S11 describes continued support of the prior app during transition; it does not measure AI’s contribution to that cost.

**Feasibility:** Moderate to high; constrain to one feature family and a short, fixed change schedule.

**Suggested literature search:** `AI assisted incremental mobile migration parallel maintenance strangler rewrite payback`

## I10 — What happens when the AI session stops halfway through?

**Research question:** Do interruptions, context loss, and resumptions affect native and cross-platform development differently, and can structured checkpoints reduce the damage?

**Hypothesis:** Structured checkpoints will reduce recovery effort and repeated mistakes, especially when a task spans multiple files or platform implementations.

**Experiment:** Compare three conditions: continuous work; interruption followed by a fresh session with only the repository and original task; and interruption followed by the same fresh context plus a structured checkpoint. Randomize matched task variants and use fixed interruption points defined by milestones or tool steps. Keep model version, total allowed budget, and starting repository fixed. Count checkpoint-writing effort. This simulates interruptions; it does not bypass or predict any service’s usage limits.

**Primary outcome:** Total effort or model cost to reach acceptance, including checkpoint creation and recovery, with completion rate reported alongside it.

**Secondary outcomes:** Repeated work; forgotten requirements; regressions; recovery latency; changes repeated across platforms.

**Evidence against the hypothesis:** Checkpoint preparation costs exceed recovery savings, or equivalent uninterrupted and restarted runs have similar outcomes.

**Limitations:** A fresh conversation models context loss, not every feature of a real rate limit or outage. An agent-only run measures agent workflow reliability, not human productivity. Paid/model access and independent sessions must be available before execution.

**What this adds:** Tests interruption resilience as a development-cost factor, directly addressing the practical usage-limit issue in this project.

**Evidence anchor:** S8 motivates multi-file tasks; our session interruptions motivate the question but are not experimental observations.

**Feasibility:** Low to moderate for a repository-only pilot; full mobile acceptance still requires the relevant toolchains.

**Suggested literature search:** `coding agents checkpoint recovery context loss interrupted sessions software engineering cost`

## Recommended choice for a one-month university project

**Start with I10, interruption recovery, as an exploratory pilot.** It matches a practical problem already encountered, can use transparent repository artifacts, and has clearly distinguishable experimental conditions. A Linux-only pilot must be labelled Android/repository workflow research; it cannot settle the complete iOS/Android architecture question.

**Use I01, contract consistency, as a companion if platform access allows.** It tests a precise mechanism by which AI might reduce the cost of maintaining two native implementations. A deterministic-code-generation comparator is especially valuable: it separates generative AI from benefits already available through ordinary tooling.

**Keep I07 as the lower-infrastructure fallback.** A read-only dependency-recommendation audit can begin before a full mobile build environment is available. Registry verification and a genuinely independent suitability rubric are still necessary.

I03 and I09 address the original economics most directly but require more implementation work. I04 and I06 depend on human-participant arrangements. I08 requires suitable physical-device measurements for energy claims. I02 and I05 are good extensions after a small buildable baseline exists. These are practical judgments, not measured feasibility scores.

Do **not** attempt all ten within a month. Select one primary question and, at most, one closely related extension. No extra tools, accounts, participant permissions, or spending have been assumed or authorized by this ideas document.

## Common rules before any experiment

- Define the actual unit: app pair, task, developer, patch, or session. Do not count repeated runs as independent people or companies.
- Freeze task variants, model/tool versions, budgets, acceptance checks, and scoring rules. Randomize or counterbalance order where possible.
- Decide the smallest practically relevant difference and sample-size/precision plan after a feasibility pilot and before a confirmatory run. A tiny pilot cannot demonstrate “no effect” just because a result is not significant.
- Record unfinished tasks, setup failures, and timeouts. Do not compare only successful attempts or silently omit time spent reviewing and correcting code.
- Keep AI access comparable across stacks. Distinguish agent-only performance from human-assisted productivity and native Android from a complete dual-native product.
- Use independent acceptance tests. If the same model writes the implementation and all tests, shared mistakes can make a flawed result appear correct.
- Report tradeoffs instead of assuming that one stack must win. None of these designs, alone, establishes an industry-wide migration trend.

The [structured idea register](../sources/research-ideas-2026-12-06.json) contains the same ten proposals for later selection and tracking. The existing month-long plan remains the overall schedule; these ideas are alternatives within it, not ten new required workstreams.
