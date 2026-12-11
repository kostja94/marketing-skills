# Data Strength Tiers and Programmatic Archetypes

## 1. Data Strength Hierarchy (Defensibility)

Prefer higher-defensibility tiers (Tiers 1–2) before scaling with public data (Tier 5).

| Tier | Source | Examples | Policy Risk & Guardrails |
|---|---|---|---|
| **1 — Product-generated** | Real assets created or rendered by your product | Template gallery `.json` rows, export previews, interactive calculators/generators | **Lowest** when each URL delivers a distinct working asset or output |
| **2 — Product-derived** | Proprietary telemetry & warehouse aggregates | Anonymized segment benchmarks, compatibility matrices, median metrics | Low when aggregated; enforce minimum cell sizes, privacy rules, and `as of` dates |
| **3 — UGC / customer** | Consented customer submissions & reviews | Curated showcase entries, verified reviews, community templates | Medium; requires moderation, anti-spam, consent, and accurate schema parity |
| **4 — Licensed / partner** | Contracted feeds & co-marketed datasets | Partner specs, API-fed SKUs, verified pricing tiers | Medium; respect contract attribution/field scope and add original comparison value |
| **5 — Public / scraped** | Open directories & public entity facts | Standard specs, public listings, commodity reference data | **Highest**; requires synthesis, unique tools/calculators, citations, and strict pruning |

### AI Grounding Rules (All Tiers)

- **Data layer owns facts**: pass structured row inputs (JSON/CSV with source provenance and freshness dates) into generation prompts; forbid invented statistics, fake customer quotes, or anonymous placeholder vignettes.
- **AI owns synthesis and framing**: vary narrative structure, emphasis, beginner-vs-advanced depth, and FAQ selection according to explicit row attributes.
- **Provenance and freshness**: log source origin and refresh cadences per field (prices, compatibility, ratings), and fail/block publishing when required data slots are empty.

## 2. Common Programmatic SEO Archetypes

Always verify SERP intent before choosing an archetype (for instance, `do-intent` tool queries expect a working interactive utility rather than an article). Route complete page layout and UI component construction to **Pagina** and **Bricks**.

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
