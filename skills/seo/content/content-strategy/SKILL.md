---
name: content-strategy
description: Plans SEO topic clusters, pillar-spoke architecture, SERP-gap editorial briefs, and content lifecycle actions (create, refresh, merge, prune). Use for search-led roadmaps and cannibalization prevention; for multi-channel mix, use content-marketing.
metadata:
  version: 2.0.0
---

# SEO Content Strategy

> Read root `{project}.md` first if present to align with business goals, product positioning, existing URL inventory, and editorial capacity.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Multi-channel editorial mix & repurposing | **content-marketing** |
| Keyword discovery, intent & clustering | **keyword-research**, **keyword-clustering** |
| Query-to-URL mapping & on-page optimization | **keyword-mapping**, **content-optimization** |
| Link graph, headings & author credibility | **internal-links**, **heading-structure**, **eeat-signals** |
| Page templates, layouts & search analytics | [Pagina](https://github.com/kostja94/pagina) (`blog-page-generator`, `article-page-generator`), [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`, `traffic-analysis`, `seo-monitoring`) |

- **No static benchmarks**: Never state unverified traffic lifts, citation percentages, fixed refresh intervals, or word-count guarantees as rules.
- **No fabricated claims or personas**: Never invent author bios, synthetic credentials, fake reviews, or misleading update dates.
- **No unauthorized live mutations**: Never publish, delete, redirect live URLs, or commit production/paid spend without explicit user approval.

## Topic cluster and pillar-spoke architecture

- **One intent per URL**: Assign each target query and close variants to a single canonical URL (**keyword-mapping**); cover secondary angles via subheadings and FAQs instead of near-duplicate posts.
- **Product-led hubs**: Anchor core pillars (**seo-strategy**) to product use cases, then connect focused cluster spokes via bidirectional **internal-links** (pillar <-> spoke and related spoke <-> spoke) so priority URLs stay shallow in crawl depth.
- **Audit before expanding**: Map existing URLs into the cluster table before commissioning new pages; spokes can ship first to build topical depth and link upward once the pillar is live.

## Content lifecycle and cannibalization prevention

| Action | Trigger | Execution |
|---|---|---|
| **Create** | Uncovered search intent with clear SERP gap | Publish new spoke URL with >= 2 contextual internal links from existing cluster/pillar pages |
| **Refresh** | Existing page losing impressions, clicks, or accuracy | Update facts, workflows, dates, and intent coverage on the same URL; preserve equity |
| **Consolidate** | Multiple URLs splitting queries or impressions | Merge strongest sections into one canonical URL, apply `301` redirects, and repoint internal links |
| **Prune** | Obsolete, zero-demand, or unrecoverable thin pages | Return `404`/`410` (reserve Search Console Removals for urgent temporary hiding, never canonicalization) |

- **Spam & AI policy compliance**: Enforce authentic first-party value to avoid scaled content abuse (high-volume unoriginal pages) and site reputation abuse (third-party commercial sections exploiting host authority, which violates Google spam policy regardless of first-party editorial oversight—route host evaluation to **parasite-seo**). Both policies apply to classic Search and AI Overviews / AI Mode grounding.

## SERP-gap editorial briefs and information gain

- **Brief specification**: Define primary query, dominant SERP format (guide, comparison, glossary, interactive utility), target funnel stage, internal link targets, and at least 3 concrete gaps missing from top-ranking pages.
- **Information gain**: Differentiate through first-hand product workflows, original datasets, reproducible steps, verified tool/version screenshots, or structured decision criteria rather than paraphrasing top SERP results.
- **AI search readiness**: Maintain clean crawlability, snippet eligibility, and verifiable **eeat-signals**; ignore `llms.txt` or artificial text chunking for Google Search, as Google's generative features rely on core indexing and ranking systems.

## Verification and deliverable

- **Pre-delivery checks**: Inspect Search Console Performance query filters and URL Inspection / Page Indexing reports for query-to-URL overlap (use `site:domain.com "keyword"` strictly as a rough editorial discovery aid, never as an indexation gate), check crawl status codes for `301`/`404`/`410` chains and orphan URLs, and verify each brief has a unique canonical target and >= 2 planned inlinks.
- **Deliverable table**: Output a prioritized roadmap (`Topic/Query | Intent | Lifecycle Action | Target URL | Pillar | SERP Gap / Information Gain | Inlinks | Status`).
- **Evidence separation**: Label all findings clearly as **observed** (from crawl, analytics, or live SERP checks), **inferred** (derived from cluster patterns), **proposed** (recommended briefs or redirects), or **unverified** (assumptions lacking live Search Console or crawl data).

## Primary references

- [Creating Helpful, Reliable, People-First Content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Spam Policies for Google Web Search](https://developers.google.com/search/docs/essentials/spam-policies)
- [AI Features and Your Website (AI Overviews & AI Mode)](https://developers.google.com/search/docs/appearance/ai-features)
- [Consolidate Duplicate URLs & Canonicalization](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)

## Related Skills

- **content-marketing**: Multi-channel editorial mix, distribution formats, and repurposing beyond search
- **seo-strategy**: Product-led SEO alignment and overall search execution order
- **keyword-research**: Seed discovery, intent classification, and opportunity scoring
- **keyword-mapping**: One-to-one query-to-URL assignment to prevent cannibalization
- **internal-links**: Hub-and-spoke link placement, anchor text, and orphan-page resolution
- **content-optimization**: Page-level structure, media, and entity coverage during drafting or refresh
