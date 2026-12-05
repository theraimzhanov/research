# Company and project cases: screened evidence

This is a **screening matrix**, not a completed industry migration study. We sought evidence in both directions. Available source access produced one project's documented history plus several narrower tool records. Large-company reverse migrations and their AI motivations remain unverified in the retrieved material.

| Case | Read evidence | Classification | What it does not establish |
|---|---|---|---|
| Zulip Android strategy (S11) | Plan to combine Java Android and iOS/React Native communities around shared React Native work; explicitly values implementing features once | Native Android → cross-platform **plan**, date year not established in file | Realized savings, exact completion date, AI role, or a large-company trend |
| Zulip mobile replacement (S10) | README states new Flutter app launched June 7, 2025; old React Native app unsupported | Cross-platform → cross-platform launch statement | Return to native, comparative costs, or AI motivation |
| Shopify performance library (S12) | README says package family is deprecated and no longer maintained; points generally to modern alternatives | Library maintenance change | Shopify app rewrite, departure from React Native, or AI-driven savings |
| Airbnb Native Navigation (S13) | Describes a React Native navigation library built on native platform components | Architectural/library evidence only | Verified company migration chronology or AI motivation |
| Dropbox Djinni (S14) | Describes C++ shared logic with Java/Objective-C; no longer maintained by Dropbox | Shared-logic architecture and library maintenance status | Company's app architecture today or why any app was rewritten |

Zulip's two rows belong to **one project history** and must not be counted as two independent firms. The historical strategy is a plan, whereas the later README gives a specific launch statement. Neither is an audited cost study. Avoid inferring that absence of an AI statement proves AI was not used; classify it as **not evidenced in the read source**.

## Required case fields

Record organization, product/surface, affected platforms, prior UI and shared-logic architecture, destination architecture, decision/announcement/launch dates, transition duration, stated motivations, explicit AI-tool usage, measured cost denominator, source and locator, and alternative explanations. Distinguish production replacement from a pilot, internal tool, archived library, or planned rewrite.

Evidence levels for AI attribution:

1. **No direct statement:** AI role unknown.
2. **Stated rationale:** company says AI influenced the choice; still a self-report.
3. **Measured contribution:** comparable before/after effort with scope and changes documented.
4. **Credible causal estimate:** a design that addresses competing explanations and selection.

None of the inspected cases reaches level 2 for AI attribution. Repository activity and package maintenance are not proxies for a causal AI effect.

## Why “industry-wide” requires more

A list of high-profile migrations has no denominator. Define the eligible population—company size, app class, date window, active products—and search for adopters, retainers, reverse migrations, and abandoned rewrites. Include the date a decision was made, not just the date a blog post was published. Consider survivorship and publicity bias: failed rewrites and unchanged architectures may be less visible.

The next search should retrieve first-party Shopify, Airbnb, and other migration accounts, plus contrary cases. Keep blog-only evidence distinct from measured outcomes. No author or company has been contacted.
