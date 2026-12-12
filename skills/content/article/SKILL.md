---
name: article-content
description: "Drafts net-new article bodies with anti-template structure, primary proof, answer-first scannability, and conversion bridges. Use for blog posts, guides, and long-form drafts; for SEO tuning use content-optimization; for Article schema use schema-markup."
metadata:
  version: 2.0.0
---

# Article Content

> Read root `{project}.md` first if present to align with target audience, brand voice, product facts, editorial contracts, and conversion goals.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Net-new article body drafting, argument flow, original proof, conversion bridges | **article-content** |
| Existing-page SEO tuning, intent coverage, semantic formatting | **content-optimization** |
| Short conversion copy, landing sections, standalone CTA variants | **copywriting** |
| Author bios, citations depth, YMYL verification, trust signals | **eeat-signals** |
| Site-wide link architecture and external link attributes | **internal-links**, **outbound-links** |
| Page templates, routing, and frontmatter layout | [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`) |
| `Article` / `BlogPosting` JSON-LD structured data | **schema-markup** |
| Ordered step UI blocks (no `HowTo` rich-result claims; retired by Google) | [Bricks](https://github.com/kostja94/bricks) (`howto-section-generator`) |

- **No fabricated claims or benchmarks**: Never invent first-hand testing, customer reviews, author personas, or static lift percentages, word-count rules, or pricing guarantees; cite dated primary sources or omit unverified numbers.
- **No unauthorized production changes**: Draft and verify source deliverables only; never push live CMS updates, overwrite canonical URLs, publish articles, or trigger paid distribution spend without explicit approval.

## Anti-template architecture and content ownership

- **Derive structure from the reader's decision path**: Reject cookie-cutter outlines (definition, benefits, steps, trends, FAQ) and noun-swapped sibling drafts; choose sections, comparison criteria, and examples unique to the specific task.
- **Run three pre-draft gates**:
  - *Standalone value test*: Name the exact audience, situation, and non-duplicative problem this piece resolves before writing; merge or narrow scope if it mirrors an existing page.
  - *Topic-swap test*: Replace the target topic or product name in the headline, thesis, and key takeaways; if the copy still holds, rewrite with domain-specific constraints and tradeoffs.
  - *Section necessity test*: Include TL;DR summaries, FAQs, tables, or code only when they clarify the reader's decision or satisfy an explicit project schema contract.
- **Enforce canonical content ownership**: Keep full definitions, pricing rules, or shared workflows on one canonical page; sibling articles provide brief contextual framing and link to the canonical owner.

## Answer-first scannability and original proof

- **Lead with the core answer**: Open the article and major sections with the direct answer, scope conditions, and reader payoff; avoid throat-clearing intros that bury main content.
- **Match format to meaning**: Use cohesive paragraphs for causation, tradeoffs, and judgment; bullet lists for parallel items; numbered lists for ordered steps; tables for multi-attribute comparisons; and code blocks for reproducible commands.
- **Ground claims in primary proof**: Separate verified product facts, dated external documentation (noting region and release stage such as `GA` vs `beta`), and real practitioner insights.
- **Use visual evidence purposefully**: Include dated official screenshots, author-owned workflow artifacts, or explanatory diagrams only when they prove or clarify a claim; avoid decorative stock filler.

## Internal links, conversion bridges, and compliance

- **Link at the point of need**: Insert internal links where a reader naturally asks a follow-up question, matching anchor text to the target page's actual answer and verified live route (never treat unpublished drafts as live links).
- **Bridge naturally to product actions**: Connect product capabilities to reader problems where they genuinely assist the decision rather than enforcing per-article CTA or paragraph quotas.
- **Meet 2025-2026 search and disclosure standards**: Avoid scaled low-value rewrites covered by Google's scaled content abuse policy, place plain-language material connection or affiliate disclosures conspicuously before recommendations per FTC Endorsement Guides, and align visible bylines/dates with page structured data.

## Verification and deliverable

1. Check target repo schema, route/slug collisions, and allowed Markdown/MDX syntax before finalizing the draft; run repo content or link validators where present (e.g., `npm run lint` or site build checks) without modifying live state.
2. Audit the draft against the standalone-value, topic-swap, and section-necessity gates, plus primary-source freshness and disclosure placement.
3. Separate final reporting cleanly into **observed** (verified files, sources, validator outputs), **inferred** (editorial structure or intent conclusions), **proposed** (unapplied edits, merges, or follow-ups), and **unverified** (missing live data, access, or unconfirmed claims).

## Primary references

- [Google Search Central: Creating helpful, reliable, people-first content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [Google Search Central: Spam policies (Scaled content abuse)](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google Search Central: Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article)
- [FTC: The FTC's Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)

## Related Skills

- [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`): Page layout, routing, and template composition
- **schema-markup**: `Article` / `BlogPosting` JSON-LD implementation and validation
- [Bricks](https://github.com/kostja94/bricks) (`howto-section-generator`): Ordered step UI components (do not target deprecated `HowTo` rich results)
- **content-optimization**: On-page SEO refinement for existing pages, intent satisfaction, and topical gaps
- **eeat-signals**: Author credentials, YMYL rigor, and page-level trust proof
- **internal-links**: Site-wide internal linking rules, anchor diversity, and hub-to-spoke routing
- **copywriting**: Short-form conversion copy, landing pages, and standalone CTA variants
