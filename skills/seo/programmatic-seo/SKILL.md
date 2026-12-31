---
name: programmatic-seo
description: Evaluates and improves programmatic SEO (pSEO) page families built from structured data. Use for scaled landing pages, URL eligibility, data quality, anti-templating, launch pilots, indexation and pruning. Use a page builder for UI implementation.
metadata:
  version: 2.1.0
---

# Programmatic SEO

Read root `{project}.md` first if present. Establish the product, audience, market, locale, search task, candidate rows, existing URLs, data owners and authorized scope. Work from verified inputs if no project file exists. Record unknowns. The checks below and the two bundled references work without other skills or private project conventions.

## Scope and boundaries

| Request | Decision to make | Limit |
|---|---|---|
| Plan a page family | Which tasks warrant new URLs, existing pages or in-page modes? | A keyword list alone does not justify a build |
| Audit a template or batch | Which rows have reliable data, useful outputs and clear copy? | A good sample cannot clear unchecked rows |
| Edit existing copy | Apply the [copy review](references/homogenization-and-pruning.md) to the requested fields | Copy approval confers no permission to publish or change URLs |
| Evaluate a live family | Investigate search visibility, usage and maintenance cost | Missing measurements are unknown, never zero |

Separate the decisions to write copy, create a URL, seek indexing and expand a family. Respect review-only requests. Require explicit authorization for changes to live content, publishing, redirects, canonical or indexing directives, removals and bulk operations. Never promise rankings, traffic gains or a fixed indexing date.

## 1. Map demand to existing assets

1. Group queries by the action, audience, inputs and expected result. Inspect representative search results for the target market and language. Record date, query, dominant page types and exceptions. Use search data, actual user requests and product evidence to test demand. If results or inventory are unavailable, label the map provisional and hold expansion. Continue scoped audits and authorized edits to existing copy.
2. Inventory existing pages and tools from navigation, sitemaps and available site records. Open relevant pages where possible. Check what users can actually do, the destination after the main action and what a sibling already covers.
3. Choose a disposition per candidate. **Reuse** a page serving the task. **Improve** it or add a mode when a new input or filter fits the same result. **Review consolidation** when several URLs serve one task. **Propose a URL** only for a supported task with a useful contribution no adequate existing asset supplies. **Defer** unsupported or uncertain rows.
4. Write a short reason for each proposed URL. Identify who needs it, in what situation, what they can do or decide, and what the closest alternative lacks. A shared dataset can support distinct workflows, constraints, calculations or outputs. A renamed heading alone cannot.

For example, two export formats may fit one converter. A migration guide with field mappings, incompatibilities and a recovery procedure may warrant its own URL when demand and product support are verified.

## 2. Decide whether a pilot is justified

Check the [data tiers, field requirements and eight page patterns](references/data-tiers-and-patterns.md). Assess the source, rights, freshness and coverage of each required field. Verify a representative output for each proposed pattern. Distinguish a required field failure from an optional module with no evidence.

Screen for scaled content abuse and doorway abuse. Investigate large sets made primarily to manipulate rankings with little user value, and near-identical query or location pages that funnel readers through unnecessary intermediate steps. Shared templates or a common checkout alone do not establish abuse. A page promising a usable calculator must provide that utility. Unique prose cannot rescue a missing result.

| Recommendation | Evidence | Next step |
|---|---|---|
| Go to pilot preparation | Demand, distinct task, usable evidence and an accountable owner are established | Limit the pilot to eligible rows and run preflight |
| Hold | Unknown coverage, unavailable sources, missing rights, incomplete utility or unresolved intent overlap | Name the affected rows, missing checks and owner |
| No-go for this pattern | Only token swaps or an unnecessary funnel remain after comparison | Prefer the existing asset, a mode, or a different product solution |

Keep unresolved rows out of the eligible set. A shared defect blocks every dependent row. A recommendation is not publication approval.

## 3. Design the system and review copy

- Define stable URL keys, locale boundaries and the preferred version of each resource. Use a browsable hub, meaningful category paths and useful sibling links. Prefer a simple subfolder when it fits the site. Avoid generating every combination of attributes or filters.
- Map each module to its fields, required conditions, fallback and owner. Use a consistent layout for comparison. Change emphasis or module selection when the data changes what the reader needs. Omit empty optional modules. Preserve required notices.
- Ground claims in verified inputs. Never invent numbers, quotes, customer stories, capabilities or outcomes at any tier. Keep source dates and constraints with the row through rendering.
- Review every candidate for distinct user value. Titles, hero copy, evidence, evaluation weights, FAQs and calls to action may coincide when justified. Run the [six diagnostic checks and coordinated batch review](references/homogenization-and-pruning.md). Do not rotate synonyms, use Spintax or shuffle sections for novelty.
- Plan an indexable set separately from navigation-only and campaign variants. Include preferred, indexable URLs in XML sitemaps. Segment by pattern, category or locale when it supports monitoring. Do not rely on excluded variants as the only route to important pages.

## 4. Verify before release

Run row checks over the full proposed batch. Reconcile counts for eligible, held and rejected rows. Inspect rendered examples across common, sparse, boundary and exceptional rows for each template and locale. Expand review when a defect recurs.

| Check | Pass condition |
|---|---|
| Data and utility | Required fields are supported, current and authorized. Test the promised action with valid, invalid and empty inputs and check the actual output |
| Copy and rendering | The visible promise matches the result, limits and UI. No empty headings, unresolved tokens or unsupported claims. Compare the rendered title and meta description with the page task. Parse any structured data and check each claim against the visible page and source row |
| Discovery | Intended search pages return the expected success response, are crawlable, lack unintended indexing blocks, use consistent canonical signals and have working internal links |
| Measurement and recovery | Record baseline, release cohort, success event, guardrails, owner and a rollback path for content, template and URL changes |

Report checks that could not run. Do not describe a mock, staging response or proposed fix as live verification. If a template is broken, hold the affected set, repair it and retest before requesting release.

## 5. Pilot, evaluate and maintain

Choose a representative cohort sized to inventory, risk, demand and review capacity. A large catalog might start with 50–100 eligible URLs. A small family may need only a handful. Define the observation period and decision criteria before release. Four to six weeks is an example, adjustable for crawl discovery, seasonality and signal volume. These are planning examples, not search engine requirements.

After an authorized release, validate live responses and key actions. Compare like cohorts by template, age, locale and query intent. Track submitted and indexed URLs, exclusion reasons, impressions, clicks, completed tasks, conversions and maintenance costs. Record denominators, date range and missing instrumentation. Compare with a prior period or suitable baseline and flag confounders.

- **Expand** in stages when the agreed quality and outcome criteria hold, with no unresolved shared failures.
- **Hold and investigate** when evidence is sparse, queries overlap, or the visible result fails to match expectations.
- **Pause or recommend rollback** for reproducible regressions. Identify affected rows, obtain authorization, restore the last verified state and recheck it.
- Assign refresh owners and revisit data expiry, product changes, broken outputs and shared templates. Use the [live URL review matrix](references/homogenization-and-pruning.md) before proposing any removal.

## Verification and deliverable

Return only the relevant parts for the requested scope. Separate **observed** facts and dates, **inferred** explanations, **proposed** actions and **unverified** items. Distinguish recommended, authorized, executed and verified changes.

For a full strategy, include the demand map, family decision, data coverage, page and linking plan, review findings, pilot criteria, measurement gaps and next owner. For each exception give the URL or row, reason, evidence, smallest remedy and retest. Keep copy changes separate from URL and indexing decisions.

## Primary references

- [Google Search spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Building and submitting sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Consolidating duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Blocking indexing with noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [HTTP status codes and Google crawlers](https://developers.google.com/crawling/docs/troubleshooting/http-status-codes)

## Related Skills

Optional handoffs for deeper work when available.

- **keyword-research** and **keyword-mapping** for demand and existing URL coverage
- **content-strategy** for editorial planning outside programmatic sets
- **website-structure**, **url-structure** and **internal-links** for navigation and discovery
- **schema-markup**, **canonical-tag** and **xml-sitemap** for implementation checks
- Use any suitable page builder, component library and analytics tools. Examples include Pagina, Bricks, Open Analytics and Search Console
