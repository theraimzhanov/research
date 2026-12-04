# Search and screening protocol — version 0.1

Prepared before the full literature review; this is **not a registered systematic review**. Initial GitHub discovery has already occurred and is documented. Freeze or version subsequent changes to criteria.

## Research questions

- RQ1: How does AI assistance affect time and correctness within native and cross-platform development?
- RQ2: Is the relative effect different across stacks after accounting for task and developer experience?
- RQ3: Under what assumptions can dual-native lifecycle cost meet or beat cross-platform cost?
- RQ4: What direct evidence connects organizational migration decisions to AI, rather than other causes?

## Discovery plan

Search OpenAlex and Crossref for discovery, then read original papers and publisher records. Use arXiv for preprints, explicitly labelled. Add university-library access to ACM/IEEE if required, but do not assume a paywall requires credentials until tested. Inspect company engineering blogs as primary accounts and GitHub as code/data evidence. No library credentials are needed for the first public-source pass.

Initial date scope: 2021–December 4, 2026 for AI coding studies; earlier migration reports only as historical context. Record actual publication and migration dates separately. Search updates should include 2026 work, not stop at widely cited 2023–2025 studies.

Suggested queries (adapt syntax for each index):

- `(generative AI OR coding assistant OR large language model) AND (mobile development OR SwiftUI OR Jetpack Compose OR Flutter OR React Native)`
- `(AI coding OR Copilot OR Cursor OR Claude Code) AND (productivity OR completion time OR code quality OR controlled experiment)`
- `(native OR cross-platform) AND (migration OR rewrite) AND (cost OR maintenance OR AI)`
- Company-specific searches in both directions: native to cross-platform and cross-platform to native.

## Inclusion and exclusion

Include original empirical studies with identifiable tasks, models/tools, methods, and outcomes; explicit framework comparisons; and first-party migration accounts with identifiable scope and dates. Keep vendor benchmarks but label sponsorship and limits. Background productivity studies can inform methods but cannot answer a mobile-specific effect directly.

Exclude unsupported marketing numbers, reposts without an original source, AI-in-the-app features mistaken for AI-assisted development, and phone-operating-agent benchmarks used as coding benchmarks. Treat inaccessible sources as awaiting retrieval, not as negative evidence. Deduplicate preprint, conference, and repository versions under one study ID.

## Extraction and appraisal

For each source record: full bibliographic details; retrieval date; stable link/DOI/commit; study design; population; sample size; task scope; platform/framework/version; AI model/version and access condition; baseline; time definition; correctness/quality gate; estimate and uncertainty; funding/conflicts; data/code availability; threats to validity; and exactly which claim it supports.

For migration cases additionally record: organization, app/surface, OS, from/to technology, decision/announcement/rollout dates, stated reasons, evidence of actual AI use, quantified costs, and alternative explanations. A showcase entry is only a lead. A migration preceding the relevant AI adoption cannot establish that AI caused it.

Grade evidence by fitness for the claim: controlled developer-time studies; observational developer studies; case accounts; benchmark/tool documentation; unsupported claims. Do not collapse these into one numerical score. Record exclusions with reasons. Have a second human reviewer verify a sample of decisions if available; do not invent inter-rater agreement.

## Analysis rules

Do not pool different percentages unless the outcome, baseline, and unit are compatible. “Faster,” shorter duration, accepted code, lines generated, and benchmark pass rate are not interchangeable. Avoid treating PR merge latency as work time or issue counts as defect rates without exposure/label validation. Framework, organization, and developer are clustering variables, not extra independent samples.

A few migration anecdotes cannot establish an industry-wide trend without a defined sampling frame and denominator. Claim causation only with a defensible identification strategy. Otherwise describe reported motivations and associations.

## Actual first-pass search

See [access log](../sources/access-log.json) and [GitHub search records](../sources/github-searches.json). Direct requests to arXiv, METR, Shopify, React Native, and OpenAlex returned proxy tunnel 403 errors. Four targeted GitHub repository searches identified METR's released analysis and Mobile Bench. The latter supplied a lead to Flutter's official evals repository. This was a bounded, non-exhaustive search, not an academic database review.
