# Second installment: testing the argument more carefully

**December 5, 2026.** This installment adds a full-paper appraisal, a company-case screening matrix, exploratory sensitivity analysis, and a more explicit cost model. It does not complete the literature review or establish that either development strategy wins.

## What changed in the evidence

The strongest new mobile-specific source is the authors' full MobileDev-Bench preprint, obtained from their GitHub project site (Fakorede et al., 2026; S8). Unlike a general coding study, it tests issue-resolution patches in mobile repositories. It covers 407 tasks from 19 applications, but it does not compare human development time with and without AI, does not cover native iOS, and is strongly concentrated in a few projects. It can inform task design and failure categories; it cannot establish dual-native economic parity.

Company evidence also changes the framing. Zulip's first-party README states that its React Native app was superseded by a Flutter app launched June 7, 2025 (S10). Its earlier Android strategy describes moving Java Android development toward React Native to share work and combine development communities (S11). These are two stages of one project's history, not independent industry observations. Neither read source attributes the decision to AI. In particular, leaving React Native does not necessarily mean leaving cross-platform development.

## Claim-by-claim position

| Claim from the proposal | Evidence now available | Defensible position |
|---|---|---|
| AI removes over 40% of native boilerplate | No read source measures this outcome for matched native and cross-platform tasks | Unverified; requires a boilerplate definition and task-level measurement |
| Native becomes as inexpensive as cross-platform | A transparent hypothetical model, no observed dual-platform cost dataset | Conditional possibility, not an empirical finding |
| Large companies are returning to native because of AI | No verified AI-attributed case in the retrieved material | Unestablished within this restricted search; not disproved |
| General coding productivity predicts mobile productivity | METR secondary data and a mobile repair benchmark measure different outcomes | Do not transfer the effect size across settings |
| A tool repository's deprecation proves an application migration | Shopify and Dropbox maintenance notices have narrower scope | Invalid inference without application-level evidence |

## Three distinctions the paper must preserve

**Code production versus accepted work.** An assistant can produce code quickly while leaving integration, permissions, lifecycle behaviour, accessibility, tests, and review unresolved. MobileDev-Bench evaluates test-passing repairs, whereas METR's released analysis uses developer completion time. Neither metric can be converted directly into “percentage of boilerplate eliminated.”

**Framework choice versus product architecture.** A product can combine native user interfaces and shared business logic. Djinni's documentation explicitly describes shared C++ connected to Java and Objective-C (S14). A strict “two separate native codebases versus one shared codebase” binary misses this possibility. Record the sharing layer—UI, logic, networking, schemas—and whether platform-specific code still exists. Keep hybrid architectures in a separate stratum rather than changing the denominator mid-study.

**Technical feasibility versus organizational choice.** Even if AI changes implementation effort, migration requires a business decision and a transition period. Existing expertise, parallel releases, testing, product priorities, and sunk investments may determine whether a technically attractive rewrite is worth doing. A greenfield break-even calculation is not evidence that an existing company should migrate.

## Interpretation of the new quantitative work

Our exploratory checks of METR's released dataset retain a positive adjusted time effect across all six selected specifications, from about +14.9% to +20.1%. Several cluster-adjusted confidence intervals include zero. This is evidence that the point estimate is reasonably stable across these particular choices while the threshold-based inference is more sensitive. The checks are post hoc, are not a substitute for the full paper, and do not establish mobile effects. See the [analysis report](06-metr-sensitivity.md).

The MobileDev-Bench table audit confirms 328 native Android, 63 Flutter, and 16 React Native tasks; 74.45% of tasks come from four repositories. The main model scores are pooled over unequal task sets. Framework-level differences would mix task difficulty, project architecture, repository selection, and tool support. See the [paper appraisal](07-mobiledev-appraisal.md).

The extended cost model distinguishes AI-addressable effort from other effort. In the same hypothetical 200-hour versus 120-hour example, assuming all work is addressable yields a 52% native reduction threshold when cross-platform improves by 20%. If only 60% of each strategy's effort is addressable, the required reduction in that native portion rises to 78.7%. These are scenarios, not industry estimates. See the [derivation](09-cost-sensitivity.md).

## What remains unresolved

Broad academic and company-blog retrieval is still blocked by the environment's network policy. The restricted evidence set is not balanced enough to support a final literature-review conclusion. We still need positive and null productivity studies, current mobile benchmarks with independently inspected datasets, full first-party migration accounts in both directions, and any measured cost data.

The next useful batch is source retrieval after the saved domain additions are applied. Independently, the current repository now contains the extraction templates, reproducible calculations, and a more defensible comparison framework for that evidence.
