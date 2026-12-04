# Initial evidence review

**Scope:** targeted source discovery and one secondary-analysis reproduction. This is a working research memo, not a comprehensive literature review. Source IDs refer to the [register](../sources/register.json) and [references](../sources/references.md).

## 1. Separate the claims before testing them

The proposal connects three different propositions: (a) AI reduces native implementation effort, (b) the reduction makes two native applications economically competitive with shared cross-platform code, and (c) this causes large companies to migrate. Evidence for one does not establish the next.

A native productivity improvement can coexist with a larger cross-platform improvement. Lower code-generation time can also coexist with more testing or review work. A company migration might instead reflect platform APIs, accessibility, team expertise, historical technical debt, performance requirements, or changes in product scope. These alternatives must be recorded rather than treated as noise.

We therefore replace the leading question “How is AI driving the shift?” with “Does AI change relative lifecycle costs, and what evidence connects AI adoption to migration decisions?” This preserves the topic while allowing a negative or mixed answer.

## 2. What the accessible evidence supports

### AI productivity is a measured outcome, not an assumption

METR's public repository contains a dataset and the core regression for its study of experienced open-source developers (S1). Running the released code at the recorded commit reproduced an adjusted time effect of **+18.84%** when AI was allowed. The dataset contains **246 issues from 16 developers**, with **136 AI-allowed** and **110 AI-disallowed** issues. The authors' homoskedastic 95% interval is approximately **+1.26% to +39.48%**; the developer-clustered interval is approximately **+1.63% to +38.96%**.

The implementation regresses log total completion time on AI assignment and log predicted no-AI time, then reports `exp(beta_AI) - 1`. Positive values mean longer time, despite the script's “speedup” label. This is a model-based adjusted effect; it is not a raw arithmetic mean ratio that we independently calculated.

There is a provenance issue to preserve: the source code comments describe roughly 12% missing post-review times, but this pinned CSV contains **16 missing entries out of 246 (6.50%)**. The reproduction uses the authors' treatment-group mean imputation unchanged. Resolve this discrepancy against the full paper and version history before interpreting missingness. Reproduction does not validate the assumptions behind imputation, the original measurements, or the study's external validity.

**Implication:** these results justify measuring total task time and avoiding a universal benefit assumption. They do not show that AI harms native development, that cross-platform is superior, or that the same effect holds for current tools. The full paper was not accessible in this pass, so randomization details, exclusions, and broader sensitivity analyses still require review.

### Cross-platform frameworks also have AI tooling and evolving workflows

Flutter's official `evals` repository describes a framework for evaluating AI agents' ability to write Dart and Flutter code (S6). React Native's April 2026 release documentation describes simultaneous debugger connections for clients including AI agents (S4). These are verified tooling descriptions, **not productivity measurements**. They make an AI-free cross-platform control an unfair comparator for an AI-assisted native treatment.

React Native's framework guidance recommends Expo for new applications while continuing to support other approaches (S3). A practical comparison should therefore specify whether React Native includes Expo and its managed workflow. Comparing a polished native template with an intentionally bare cross-platform setup would confound framework choice with setup effort.

### Company and performance evidence needs careful attribution

The React Native showcase snapshot lists applications including Discord, Microsoft Teams, Microsoft Outlook, and Amazon Shopping (S2). This is a framework-maintained list, not an independent audit of architecture or continued use in every product surface. It is useful for discovering cases; it cannot estimate adoption shares or disprove a net migration trend.

React Native's April 2025 release notes report a Discord startup improvement of 400 ms (12%) on a Samsung A14 after changing JavaScript bundle compression (S5). That is a project-reported, device-specific result with a storage tradeoff. It is not our measurement, an AI effect, or a controlled native-versus-cross-platform comparison. It illustrates why performance needs a defined workload, device, framework version, and build configuration.

No read source in this installment establishes an **industry-wide AI-caused return to native**. Absence from this restricted source set does not establish that such migrations do not occur. We still need dated first-party migration accounts and contrary cases, with the exact app and platform scope specified.

### Mobile benchmarks are promising but not interchangeable

The independent Mobile Bench repository covers review and implementation tasks across Android, iOS, Flutter, and React Native (S7). Its implementation README explicitly says real-app tasks are still being collected and there are no real-app results yet. Its review documentation describes draft labels, possible public-code contamination, and no second human label review.

The review README also says “61 tasks (30 bugs and 33 clean pull requests),” whose subtotals sum to 63. We have not resolved this discrepancy. We therefore do not quote its leaderboard as validated comparative evidence. It is a methodological lead, not proof of relative development cost. Review accuracy and implementation productivity are different outcomes.

## 3. Provisional interpretation

The defensible conclusion is currently about **research design**, not which stack wins. The proposal's causal chain remains unproven by this installment. We need comparisons where AI availability, model, task, developer skill, quality gates, and platform coverage are controlled, alongside company evidence that explicitly documents motivation.

A percentage reduction in boilerplate cannot by itself show lower total cost. Define boilerplate independently, separate generated from accepted code, and include debugging, tests, review, release engineering, maintenance, and subscriptions. For an iOS-and-Android product, count both native implementations and verify both cross-platform builds.

## 4. Limitations and next evidence needed

- Academic discovery APIs, arXiv, METR's article, and company engineering blogs were blocked by the network proxy. GitHub access worked. This creates strong availability and vendor-selection bias.
- Most sources are repository documentation, not peer-reviewed comparative studies. Multiple React Native documents are not independent corroborating studies.
- No verified native migration case, human participant experiment, survey, or lifecycle cost dataset has yet been collected.
- Newer mobile benchmarks surfaced through an independent repository's related-work page. Their claims remain unverified until the original sources are read.
- Positive, negative, and null AI productivity studies must all be included in the next search; the accessible negative result is not a balanced literature review.

Next: enable the recorded research domains, retrieve original papers, screen recent mobile-specific work, and extract balanced company cases using the protocol.
