---
name: serp-features
description: Audits SERP feature layouts, rich-result eligibility, AI answer summaries, and zero-click tradeoffs to guide keyword and page strategy. Use for SERP diagnosis and routing. For JSON-LD use schema-markup; for snippet copy use featured-snippet.
metadata:
  version: 2.0.0
---

# SERP features

> Read root `{project}.md` first if present to align with target markets, priority queries, and commercial conversion goals.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Live SERP layout audit, rich-result eligibility triage, zero-click risk, feature routing | **serp-features** |
| Schema.org type selection, `@id` graphs, JSON-LD implementation & validation | **schema-markup** |
| Answer-first paragraph, list, and table structure for Position Zero extraction | **featured-snippet** |
| Brand/author entities, Knowledge Panel alignment, `sameAs` consolidation | **entity-seo** |
| Local Pack eligibility, Google Business Profile, NAP consistency | **local-seo** |
| Keyword demand screening and query clustering using SERP signals | **keyword-research** |
| Cross-engine AI citation strategy beyond traditional SERP blocks | **generative-engine-optimization** |

Never promise that Schema.org markup or formatting guarantees a rich result or AI citation, and never forecast clicks using generic third-party CTR averages. Distinguish search-engine SERP features from standalone chat engines (`ChatGPT`, `Perplexity`).

## Inputs and SERP inspection workflow

Before recommending feature targets for any keyword cluster, inspect:
1. **Live SERP composition** across target locale and mobile/desktop viewports (note top modules, AI summaries, ads, local packs, and video/image carousels).
2. **Google Search Console Performance**: review `Search appearance` breakdowns alongside generative AI exposure metrics where available rather than guessing click impact.

## SERP feature landscape and current eligibility

- **AI summaries & extracted answers**: **AI Overviews / AI Mode** (Google) and **Bing Copilot Search** synthesize multi-source answers above or alongside organic links; Google documents that no proprietary AI schema is required beyond standard crawlability, clarity, and helpful content. **Featured Snippets** extract a single-page paragraph, list, or table above results, while **People Also Ask (PAA)** surfaces natural Q&A matches (not triggered by FAQ schema).
- **Structured rich results**: Powered by Schema.org JSON-LD (`Product`/`Offer`/Merchant listings, Review snippets, `VideoObject`, `BreadcrumbList`, `Event`, `JobPosting`, `Course List` via `ItemList` + `Course`, `LocalBusiness`, `Recipe`). Always verify live rules in Google Search Gallery and hand implementation to **schema-markup**. Do not chase retired Google rich results: FAQ rich results (discontinued May 2026), standalone `Course Info` plus Book Actions / Claim Review / Estimated Salary / Learning Video / Special Announcement / Vehicle Listing (retired June 2025–Jan 2026), step-by-step how-to rich results (retired 2023), sitelinks search box (retired Nov 2024; organic sitelinks depend on clear site architecture, internal links, and brand demand), and legacy publisher long-form blocks are discontinued.
- **Universal, local, knowledge, and paid blocks**: **Top Stories / News** (publisher eligibility), **Image Pack** (`image-optimization`), **Video** carousels (often favoring hosted platforms like YouTube alongside `VideoObject`), **Shopping** listings, **Local Pack** (**Google Business Profile** + local signals), **Knowledge Panel** (**entity-seo**), and **Google Ads** / Shopping placements.

## Zero-click triage and optimization routing

| Query intent | Typical zero-click pressure | Strategic priority & routing |
| --- | --- | --- |
| **Informational / definitional** | High (AI summaries, Featured Snippets, PAA satisfy simple answers) | Target citation visibility, answer-first structure (**featured-snippet**), and deeper tools/data that earn follow-on visits (**keyword-research**) |
| **Commercial / comparison / transactional** | Lower to moderate (buyers click to compare specs, pricing, reviews) | Prioritize **Product**/Review rich results (**schema-markup**), Shopping feeds, original comparisons, and clear value differentiation |
| **Brand / navigational** | Moderate (owned SERP real estate matters most) | Protect organic sitelinks, clean Knowledge Panel facts (**entity-seo**), and **Google Business Profile** (**local-seo**) |

## Deliverable

Deliver an audit separating **observed** SERP modules and GSC appearance data, **inferred** click vs. zero-click citation impact, **proposed** feature priorities with downstream skill routing, and **unverified** locales, devices, or unindexed templates.

## Primary references

- [Google Search Central — Visual Elements Gallery](https://developers.google.com/search/docs/appearance/visual-elements-gallery)
- [Google Search Central — Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- [Google Search Central — AI features and your website](https://developers.google.com/search/docs/appearance/ai-features)
- [Google Search Central — Featured snippets](https://developers.google.com/search/docs/appearance/featured-snippets)
- [Google Search Console — Performance report](https://support.google.com/webmasters/answer/7576553)

## Related Skills

- **schema-markup** — Schema.org selection, JSON-LD implementation, and validation
- **featured-snippet** — Answer-first paragraph, list, and table extraction patterns
- **entity-seo** — Brand and author entities for Knowledge Panel alignment
- **keyword-research** — Keyword screening and prioritization by SERP intent
- **local-seo** — Local Pack and Google Business Profile optimization
- **generative-engine-optimization** — Cross-platform AI citation and GEO strategy
