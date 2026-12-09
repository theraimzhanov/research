# Progress and handoff

## Current checkpoint — December 9, 2026, America/Chicago

User requested three run/improve/update passes on `theraimzhanov/research` before 07:00 today, without questions. All three requested passes are complete; do not execute another December 9 pass for this automation. Continue on `main`, preserve existing work, validate meaningful changes and push without force. The December 6 checkpoint below is historical.

### Pass 3 completed — 06:00 scheduled run

- Confirmed clean `main`, pulled fast-forward-only and verified that exactly two December 9 research passes preceded this run. Pass 2 is commit `4edf8dd3626626197988e471d4d165d1bd29e846`.
- Audited the four reachable commits of METR's pinned public main history (S17). All snapshots contain 246 rows and 16 missing review times; core regression fields and regression code are unchanged. The visible history does not explain the paper's 27 count.
- Retrieved MobileDev-Bench's card and 407-record test dataset at revision `984c521ea2ee6fc2b578fb24e6ff37f0d979472c` (S18). All 407 IDs are unique and all 19 per-repository paper counts match.
- Recorded artifact limitations: 165 strict-JSON-invalid records containing NaN; 12 unusable test-command values (all Talawa); mixed object/string nested storage; four card-described fields absent. Stored test transitions are not independently verified results.
- Added reproducible history/dataset audits, deterministic JSON outputs and five synthetic parser tests, plus `docs/13-artifact-history-and-dataset-audit.md`. No commands/patches from source datasets, benchmark models, mobile builds or new human experiments were executed.
- Completed the full secondary-analysis command sequence and validation recorded in `results/VALIDATION.md`; the source discrepancies remain explicit rather than being repaired through assumptions.

### Pass 2 completed — 03:00 scheduled run

- Confirmed a clean checkout and pulled `main` with fast-forward-only; no duplicate pass 2 was present.
- Retrieved and inspected the versioned Copilot trial preprint `arXiv:2302.06590v1` as S16. Read main text/results/limitations and visually inspected recruitment and task specification figures.
- Added `docs/12-copilot-metr-comparison.md`, the structured extraction, and `analysis/copilot_summary_audit.py` with generated results. The 71.17/160.89-minute ratio yields a 55.7648% conditional time reduction, matching the paper's rounded 55.8%.
- Kept joint task/survey completion counts separate from the paper's task-success estimate; preserved author-reported intervals without claiming to reproduce them. No participant observations were invented.
- Compared task context, assignment, clocks, incentives, quality coverage and selection with METR; no pooled estimate or mobile-framework ranking. Clarified the proposed mobile study's denominator and timeout reporting.
- Reran the METR reproduction and paper audit for the comparison; existing numerical results were unchanged. New aggregate audit, dependency check, source/link checks and diff checks passed. No new human or mobile experiment was run.

### Pass 1 completed and pushed

- Research update committed and pushed as `b865e4ed6ff836e347a31360e8a7a863496db456`; remote main was verified at that commit before this scheduling-only checkpoint.
- Installed the existing pinned dependencies in a fresh Python 3.12.14 virtual environment and reran all five existing scripts successfully. Existing numeric outputs and figures reproduce; run timestamps are refreshed.
- Retrieved METR paper arXiv:2507.09089v2 directly, verified its versioned PDF hash and inspected relevant methods, results, sensitivity, empirical strategy and participant exclusions. Registered it as S15; S1 remains the released code/data source for the same study.
- Added `docs/11-metr-paper-concordance.md`, a structured extraction, and `analysis/metr_paper_audit.py` with output in `results/metr-paper-audit.json`.
- Confirmed sample/treatment counts and the rounded headline effect; documented paper missing-review count 27 versus released CSV count 16. Both extreme-imputation estimates round to the paper's 14% and 23%; the count discrepancy is still unresolved.
- Distinguished paper-default HC3 normal inference from our exploratory clustered-t intervals and developer-only bootstrap. Updated the experiment protocol and current bibliography/access status.

### Current access and next steps

The selected December 9 runtime reports unrestricted network access, and direct arXiv PDF requests succeeded. The December 4–5 proxy failures below are historical; no environment change is needed for the successful arXiv request. Other previously blocked domains have not all been retested.

1. The requested three-pass cycle is complete. Do not create or run additional passes under this request.
2. METR's missing-review discrepancy remains unresolved after visible public main-history inspection. Do not claim the released history explains 27 versus 16.
3. MobileDev-Bench still needs matching paper-era code/containers/run records, resolution of missing commands against its harness, and exact model-specific denominators before score reproduction. Structural findings do not establish failed original evaluations.
4. Copilot participant-level records/code, exact task-only success denominators and independent uncertainty reproduction remain unavailable in these passes.
5. Continue the four-week plan only in separately authorized work. The study is not a completed systematic review or original mobile experiment.

### Requested timing

Pass 1 completed in the original active chat, pass 2 in the 03:00 scheduled run and pass 3 in the 06:00 scheduled run, all on December 9 America/Chicago and before the requested 07:00 cutoff. The confirmed schedule used two follow-up occurrences (03:00 and 06:00, COUNT=2); this is its final requested run. No additional automation or quota-renewal monitor was created. The completion guard at the top of this checkpoint prevents duplicate December 9 work.

---

## Checkpoint — December 6, 2026, America/Chicago

Topic: Project 2, generative AI's effect on native versus cross-platform mobile development. User authorized research and GitHub updates to `theraimzhanov/research`. Default deliverable: university-level English report with APA-style references; no rubric or word count supplied.

### Third installment completed — ten additional ideas

- Added `docs/10-ten-additional-research-ideas.md` with ten distinct research questions (I01–I10), hypotheses, experimental designs, primary/secondary outcomes, counterevidence, limits, and feasibility.
- Added a matching structured idea register; no new experimental results or claims of worldwide novelty.
- Recommended an interruption-recovery pilot (I10), contract-consistency extension (I01), and read-only dependency-audit fallback (I07).
- Kept the four-week plan intact: these are alternatives, not ten additional mandatory studies. Existing source records supply motivation; suggested search queries remain unexecuted.
- Runtime status still reports a restricted network with no custom research domains. No new direct access probe or draft change was necessary to complete the requested ideas.

### Second installment completed

- Rechecked runtime policy: enforced restricted network, no custom research domains applied; five direct research requests remain blocked.
- Retrieved the authors’ full MobileDev-Bench preprint via their GitHub project repository, inspected methods and limitations, and audited Tables 2 and 9. No benchmark models were rerun.
- Inspected 7 additional pinned sources (S8–S14). Verified Zulip’s React Native-to-Flutter launch statement and earlier Java-to-React-Native plan. No AI-attributed reverse migration established.
- Ran six exploratory METR specifications, 16 influence checks, and 2,000 developer-cluster bootstrap draws. All point estimates remain positive, while several confidence intervals include zero.
- Produced 144 explicitly hypothetical cost scenarios and three inspected figures.
- Added a critical synthesis and separate reports for sensitivity, benchmark appraisal, company cases, and cost assumptions.

### First installment completed

- Read the uploaded proposal and separated hypotheses from evidence.
- Cloned the initially empty research repository.
- Prepared first evidence memo, search protocol, four-week plan, and experiment/cost protocol.
- Inspected seven source records at pinned commits, including framework documentation and a mobile benchmark resource.
- Ran METR's released regression with checksum-verified source/data; reproduced the published rounded effect and confidence intervals.
- Recorded retrieval failures and unverified leads rather than fabricating access.

### Outstanding

1. Apply saved network-domain additions in environment settings; retry original sources.
2. Read full academic papers and verify bibliographic metadata before citing their findings.
3. Retrieve the MobileDev-Bench dataset and matching paper-era run records; distinguish current code from the inspected preprint protocol. Broaden beyond this one mobile benchmark.
4. Collect first-party migration cases in both directions; do not assume AI motivation.
5. Confirm paper length/rubric when available, Mac access, human-study feasibility, and any paid-tool budget before original experiments.
6. Use the ten-idea shortlist to scope one feasible pilot; confirm its required model/device/human access before execution, then draft and review the paper over the planned month.

### Network blocker

The proxy returned tunnel 403 errors for arXiv, METR, Shopify Engineering, React Native's site and OpenAlex. A draft was saved adding `arxiv.org`, `export.arxiv.org`, `api.openalex.org`, `api.crossref.org`, `metr.org`, `shopify.engineering`, `reactnative.dev`, `flutter.dev`, `medium.com`, and `github.blog`, preserving the package-manager preset. Saving the draft does not apply or publish it. Review/save the changes in environment settings and publish; verify actual access afterward. Additional domains may be needed as primary sources are discovered.

### Resume instructions

Use this existing checkout; do not create a worktree unless requested. Read `README.md`, this file, and source records. Inspect `git status` and preserve existing work. Verify network access, then continue outstanding item 2. Add claim-level citations only for read evidence. Update this checkpoint and push authorized research changes after a meaningful batch; never force-push.

### Timing

Initial requested cutoff: December 4, 2026, 07:00 America/Chicago (13:00 UTC). The user requested the next batch on December 5; this checkpoint records work actually performed in that active session. No automatic timer/resumption or quota monitoring is available. Do not claim a background scheduler is running. Resume from this checkpoint when the conversation is active and access permits.
