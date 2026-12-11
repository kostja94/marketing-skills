---
name: featured-snippet
description: Optimizes page copy and semantic HTML for Featured Snippets (Position Zero), PAA, and snippet controls. Use when targeting paragraph, list, or table extractions. For broader SERP features or JSON-LD, use serp-features or schema-markup.
metadata:
  version: 2.0.0
---

# SEO On-Page: Featured Snippet

> Read `.context/{project}.md` first if present to align with target queries, editorial tone, and compliance rules.

## Scope and boundaries

| Concern | Owner | Boundary |
|---|---|---|
| Answer-first copy, `<ol>`/`<ul>`/`<table>` extraction, PAA blocks, snippet controls | **featured-snippet** | No tag or schema forces Position Zero |
| Broader SERP modules and non-snippet result types | **serp-features** | Defer full SERP mix analysis here |
| Active JSON-LD types and structured data validation | **schema-markup** | Never claim `HowTo` or `FAQPage` wins snippets |
| Multi-source AI synthesis and citation strategy | **generative-engine-optimization** | Defer broader GEO campaigns here |
| FAQ page or step-by-step UI templates | [Pagina](https://github.com/kostja94/pagina) (`faq-page-generator`), [Bricks](https://github.com/kostja94/bricks) (`howto-section-generator`) | Page/component code lives in companion repos |

Do not cite unverified static CTR or SERP-share percentages as guarantees, fabricate E-E-A-T credentials or reviews, or deploy live CMS, HTML, or robots meta changes without explicit approval.

## Snippet Formats and Semantic Extraction

- **Paragraph snippets (40-60 words)**: Place a direct, self-contained answer in the first 1-2 sentences immediately below a question or topic `<h2>`/`<h3>`. Use an objective, encyclopedic tone before expanding with nuance or evidence.
- **List snippets (`<ol>`, `<ul>`)**: Use semantic `<ol>` for sequential steps or rankings and `<ul>` for unordered sets—never style `<div>` elements to mimic lists. Clear `<h2>`/`<h3>` subheadings across a guide can also be stitched into list extractions.
- **Table snippets (`<table>`)**: Structure comparisons, specs, or dimensions with semantic `<thead>`, `<th>`, `<tr>`, and `<td>` elements beneath a descriptive heading containing the target entity and attributes.
- **Visual pairing**: Place relevant, properly described images near answer blocks to support thumbnail pairing; defer full image SEO to **image-optimization**.

## AI Overviews, PAA, and Schema Reality

- **Featured Snippets vs. AI Overviews / AI Mode**: Featured Snippets quote a single high-ranking indexed page verbatim; AI Overviews and AI Mode use query fan-out and multi-source synthesis. Both share the same Search index and snippet-eligibility baseline—no special AI markup or `llms.txt` is required.
- **People Also Ask (PAA)**: Target related informational questions with dedicated `<h2>`/`<h3>` headings and concise, standalone 40-60 word answers directly underneath.
- **Schema deprecation reality**: Google retired HowTo rich results (2023) and fully retired `FAQPage` rich results along with Search Console FAQ reporting (May-August 2026). Neither `HowTo` nor `FAQPage` schema triggers Featured Snippets or active Google rich results; keep Q&A copy visible for readers and passage clarity, not deprecated accordion dropdowns.

## Snippet Controls and Technical Eligibility

- **Eligibility baseline**: Pages must be indexed, rank competitively in organic results, and permit standard text snippets; there is no opt-in markup to force a Featured Snippet.
- **Block-level exclusion (`data-nosnippet`)**: Add the boolean `data-nosnippet` attribute to `<span>`, `<div>`, or `<section>` tags (valid, properly closed HTML) to exclude proprietary or sensitive blocks from snippets without hiding the page.
- **Page-level limits (`max-snippet`, `nosnippet`)**: Use `<meta name="robots" content="max-snippet:[N]">` (or `X-Robots-Tag`) to cap snippet characters. Note that `nosnippet` or `max-snippet:0` removes standard search snippets and makes the page ineligible as a cited input in AI Overviews and AI Mode. If directives conflict, the most restrictive rule wins.

## Verification and deliverable

1. Inspect live SERPs in incognito/target locale to confirm whether Position Zero, PAA, or AI Overviews appear and which format (`paragraph`, `list`, `table`) wins.
2. Check rendered DOM and HTTP headers for semantic `<p>`, `<ol>`, `<ul>`, `<table>`, heading hierarchy, and unintended `nosnippet`, `max-snippet`, or `data-nosnippet` directives.
3. Review Google Search Console Web performance and Generative AI reports (where available) rather than relying solely on third-party trackers.
4. Separate findings in the final deliverable into **observed** (live DOM/SERP/GSC data), **inferred** (intent or format fit), **proposed** (copy/HTML/directive edits), and **unverified** (post-deploy ranking or CTR impact).

## Primary references

- [Featured Snippets and Your Website (Google Search Central)](https://developers.google.com/search/docs/appearance/featured-snippets)
- [Control your snippets in search results (Google Search Central)](https://developers.google.com/search/docs/appearance/snippet)
- [Robots meta tags, data-nosnippet, and X-Robots-Tag specifications (Google Search Central)](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [AI features and your website (Google Search Central)](https://developers.google.com/search/docs/appearance/ai-features)

## Related Skills

- **serp-features**: Broader SERP modules and zero-click landscape context
- **generative-engine-optimization**: Multi-source AI citation and answer-engine strategy
- **heading-structure**: Heading hierarchy for passage and list extraction
- **schema-markup**: Active JSON-LD schema types beyond retired FAQ/HowTo rich results
- **content-optimization**: Intent alignment and holistic on-page content refinement
- [Pagina](https://github.com/kostja94/pagina) (`faq-page-generator`) and [Bricks](https://github.com/kostja94/bricks) (`howto-section-generator`): FAQ page and step-by-step UI section templates
