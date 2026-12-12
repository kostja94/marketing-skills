---
name: programmatic-seo
description: Audits, designs, and scales programmatic SEO page systems from structured data. Use for data-tier evaluation, Scaled Content Abuse and Doorway compliance, anti-templating gates, pilot rollouts, and GSC pruning. For page construction use Pagina.
metadata:
  version: 2.0.0
---

# Programmatic SEO

Programmatic SEO scales genuinely differentiated, data-backed pages for distinct search tasks without triggering Google's Scaled Content Abuse, Doorway Abuse, or index bloat.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Programmatic Go/No-Go gates, data defensibility, anti-templating, pilot rollouts, pruning | **programmatic-seo** |
| Keyword discovery, clustering, and URL-to-intent mapping | **keyword-research**, **keyword-mapping** |
| Topic clusters and non-programmatic editorial strategy | **content-strategy** |
| Site IA, subfolders, and URL conventions | **website-structure**, **url-structure** |
| JSON-LD structured data and internal link graphs | **schema-markup**, **internal-links** |
| Sub-sitemap segmentation and canonical consolidation | **xml-sitemap**, **canonical-tag** |
| Complete page and UI component construction | **Pagina**, **Bricks** |
| Search Console indexing and traffic measurement | **Open Analytics** (`google-search-console`) |

Never bulk-publish pages, apply site-wide `noindex`, or delete live URLs without authorization. Separate *observed site/GSC data*, *inferred hypotheses*, and *proposed changes*.

## Pre-build Go/No-Go and policy gates

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project facts and record unknowns.

- **Scaled Content Abuse and Doorway compliance**: Google's Scaled Content Abuse policy is method-agnostic—whether written by humans, scripts, or AI, generating many pages primarily to manipulate rankings without original user value violates spam policy. Doorway abuse includes thin regional, city, or keyword variations funneling to the same generic destination. Never promise fixed ranking timelines or traffic-lift percentages.
- **Page Existence and Information Gain gate**: validate distinct search demand and SERP page type (for example, an interactive do-intent tool vs. a comparison listicle) via **keyword-research** and **keyword-mapping** before scaling. Every candidate URL must pass the **Existence Test**: state clearly *who* it helps, *when*, *what distinct problem* it solves, and *what unique data or utility* no sibling page provides. Never rely on arbitrary word-count floors or filler paragraphs; merge, reposition, or drop weak rows instead.
- **Data defensibility first**: prioritize product-generated artifacts (templates, exports, interactive tools) and proprietary telemetry (Tiers 1–2) over commodity scraped facts (Tier 5). Load [data tiers and patterns](references/data-tiers-and-patterns.md) when evaluating data sources or selecting pSEO archetypes.

## Architecture, AI grounding, and anti-templating

- **Technical IA**: prefer subfolders over subdomains so authority consolidates on the primary domain; link programmatic sets through hub-and-spoke internal linking so pages are not orphaned; segment XML sitemaps by template, category, or locale for isolated GSC tracking; conditionally omit empty modules.
- **Template multiplicity and AI grounding**: vary layout modules and emphasis based on row attributes rather than freezing one rigid template. Keep facts strictly in the structured data layer—AI may phrase, summarize, and tailor structure from verified JSON/CSV row inputs only, and must never invent stats, quotes, or anonymous customer vignettes when verified Tier 1–3 evidence exists.
- **Anti-templating discipline**: separate **legitimate contract reuse** (shared product facts, pricing, legal disclosures, consistent card/table schemas—do not rewrite merely to lower text similarity) from **mandatory per-URL differentiation** (H1/Hero, user scenario, decision dimensions/weights, page-specific evidence, FAQs, and CTA rationale). **Never** use synonym rotation or Spintax phrase cycling to fake uniqueness. For batch or multi-agent production, single-page checks do not guarantee batch quality—always run cross-page horizontal review. Load [homogenization and pruning reference](references/homogenization-and-pruning.md) for the five anti-templating tests and batch review protocol.

## Phased rollout and GSC pruning

- **Pilot before scale**: never dump thousands of untested URLs on Day 1. Launch a controlled pilot batch (e.g., 50–100 representative URLs) inside a dedicated sub-sitemap, observe GSC Page Indexing (`Crawled - currently not indexed` vs. indexed) and impressions for 4–6 weeks, and scale only after the pattern validates.
- **Prune dead weight**: weak, unindexed, zero-impression URLs depress site-level quality evaluation and waste crawl budget. Audit 90-day GSC impressions/clicks, unique substance ratio, and internal link support to triage URLs into **Keep**, **`noindex, follow`** (needed for user navigation/filters, not search—bearing in mind Google treats persistent `noindex, follow` pages as `noindex, nofollow` over time, so never depend on them as link-equity hubs), or **`404`/`410` removal** (use `301` only when a genuinely equivalent target exists).

## Deliverable

Report scope, Go/No-Go judgment and data tier, consistency-vs-differentiation contract, IA/template/sub-sitemap plan, pilot batch criteria, anti-templating and pruning actions, and verification status (*observed* vs. *proposed* vs. *unverified*).

## Primary references

- [Google Search Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google Search Essentials](https://developers.google.com/search/docs/essentials)
- [Google: Creating helpful, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)

## Related Skills

- **keyword-research**: Demand validation and SERP page-type checks before scaling
- **keyword-mapping**: Assigning distinct search tasks to canonical URLs without cannibalization
- **content-strategy**: Hub-and-spoke topic clusters integrating programmatic sets
- **website-structure**: Subfolder IA and navigation depth before generating URL families
- **url-structure**: Clean, descriptive URL patterns without parameter bloat
- **internal-links**: Hub, sibling, and contextual linking across scaled page families
- **xml-sitemap**: Sub-sitemap segmentation for pilot and category indexation tracking
