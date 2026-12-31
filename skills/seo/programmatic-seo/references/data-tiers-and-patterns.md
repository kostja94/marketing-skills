# Data Strength Tiers and Programmatic Archetypes

## 1. Data Strength Hierarchy (Defensibility)

Use these tiers to plan verification work. They are editorial heuristics, not search engine ratings. Prefer useful product outputs or first-party evidence where available. A tier alone never clears or disqualifies a row. Evaluate the actual contribution, coverage, rights and accuracy.

| Tier | Source | Examples | Checks before use |
|---|---|---|---|
| **1 — Product-generated** | Real assets created or rendered by your product | Template gallery `.json` rows, export previews, interactive calculators/generators | Test that the promised asset works and delivers the intended output |
| **2 — Product-derived** | Proprietary telemetry & warehouse aggregates | Anonymized segment benchmarks, compatibility matrices, median metrics | Enforce minimum cell sizes, privacy rules, and `as of` dates |
| **3 — UGC / customer** | Consented customer submissions & reviews | Curated showcase entries, verified reviews, community templates | Require moderation, anti-spam, consent, and accurate schema parity |
| **4 — Licensed / partner** | Contracted feeds & co-marketed datasets | Partner specs, API-fed SKUs, verified pricing tiers | Respect contract attribution/field scope and add original comparison value |
| **5 — Public / scraped** | Open directories & public entity facts | Standard specs, public listings, commodity reference data | Verify reuse rights and provenance. Add useful synthesis, calculations or decisions beyond copied listings |

### Field coverage and AI grounding

For each field record its source, permitted use, last check, refresh rule, owner and what to do if it is missing or stale. Start with verified structured rows such as CSV or JSON. Keep source facts separate from generated prose. Apply the same evidence standard at every tier.

| Field example | Validation | If missing or conflicting |
|---|---|---|
| Required input or supported format | Test against the current product and version | Hold dependent rows until verified |
| Regional availability or price | Match region, currency, plan, effective date and authorized source | Withhold an optional claim or hold the row if central to the promise |
| Example export or review | Confirm origin, permission and correspondence to the current output | Omit an optional example. Hold a gallery entry whose only preview is missing |
| Benchmark | Check aggregation, sample size, privacy limits, date and comparability | Suppress unsafe cells and unsupported comparisons |

For each candidate set count rows with every required field verified, divided by all candidate rows. Break down failures by field and pattern. A high overall rate cannot clear a failed row. Recheck dependent claims after source changes. If a shared feed fails, isolate the affected set and flag existing pages for review.

Use AI to explain verified facts and adapt emphasis to the reader. Change structure, depth or FAQs only when attributes alter the task. An identical input limit can be repeated. Explain its different consequences where useful. Do not fill gaps with fabricated figures, endorsements or outcomes.

## 2. Common Programmatic SEO Archetypes

Always verify SERP intent before choosing an archetype (for instance, `do-intent` tool queries expect a working interactive utility rather than an article). Treat these as candidate patterns. Reject combinations that add no value beyond a filter or label.

| Archetype | Search Pattern | Required Differentiator (Beyond Variable Swaps) |
|---|---|---|
| **Comparisons / Alternatives** | `[Competitor] alternatives`, `[A] vs [B]` | Decision-specific criteria, verified feature/limit diffs, honest trade-offs |
| **Integrations** | `[App A] + [App B] integration` | Working trigger/action pairs, setup prerequisites, real workflow examples |
| **Interactive Free Tools** | `[X] generator`, `[Y] calculator`, `[Z] checker` | Functional client/server utility producing immediate output + hub navigation |
| **Template Galleries** | `[Use case] template` | Distinct live preview, downloadable/usable artifact, customization inputs |
| **Catalog / Category** | `[Category] + [Attribute]` | Genuine inventory depth, unique facets worth indexing, canonicalized filters |
| **Glossary / Definitions** | `what is [term]` | Domain-specific usage boundaries, examples, and hub cross-links (never thin stubs) |
| **Location / Vertical Use Cases** | `[Service] in [City]`, `[Product] for [Role]` | Local pricing/regulations/inventory or role-specific workflow, inputs, and constraints |
| **Migrations** | `migrate from [X] to [Y]` | Concrete step-by-step mapping, incompatibilities, and data-loss risks |


### Worked decision

A catalog has 40 proposed integration rows. In this illustrative audit, 32 have current setup evidence, five have stale prerequisites and three lack verified actions. Required-field coverage is 32/40 (80%). Only those 32 proceed to the next checks. Test actual trigger/action pairs, check existing coverage and verify demand before proposing a pilot. A second label for the same workflow may need only a synonym on the existing page.
