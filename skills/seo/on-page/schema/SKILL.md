---
name: schema-markup
description: Audits, designs, and implements Schema.org JSON-LD for pages and sites. Use for schema selection, @id graphs, validation, and CMS/framework output checks. For full head metadata use page-metadata; for SERP strategy use serp-features.
metadata:
  version: 2.0.0
---

# Schema markup

## Scope and boundaries

Keep three layers distinct: **Schema.org object semantics**, **platform display eligibility**, and **site implementation policy**. Passing syntax validation does not guarantee rich results, rankings, or AI citations.

| Concern | Owner |
|---|---|
| Structured data modeling, JSON-LD implementation, output parity audit | **schema-markup** |
| Full `<head>` metadata lifecycle, canonical, hreflang, OG/Twitter | **page-metadata** |
| Brand/author entity strategy and Knowledge Panel alignment | **entity-seo** |
| SERP feature landscape and zero-click evaluation | **serp-features** |
| Video structured data (`VideoObject`, thumbnails, key moments) | **video-optimization** |
| Market localization and translation workflows | **localization-strategy**, **translation** |
| Complete page and UI component construction | **Pagina**, **Bricks** |

Do not invent page content or ratings to satisfy markup, and do not rewrite visible page copy or UI components without authorization.

## Inputs and evidence

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project material and record unknowns.

Separate **observed production initial HTML**, **canonical maintenance source** (shared schema builders, CMS fields, templates, plugins), and **proposed changes**. Never infer current production JSON-LD from source code alone.

- **Check initial server HTML** (SSR, SSG, or built HTML), not only post-hydration browser DOM; non-JS crawlers may miss client-only injection. JSON-LD never substitutes for missing `<title>` or visible content.
- **Audit CMS/plugin auto-injection** (such as Ghost, WordPress, or framework defaults) for duplicate or conflicting blocks—for example, default `Article` emitted on `/about` or `Organization.url` mispointed to `/blog/` instead of the root domain.

## Modeling and data rules

- **Model real page objects**: choose types from actual page entities and relationships instead of applying a universal P0/P1 checklist. Never mark index, category, author, or glossary pages as a single `Article`. Load [type mapping and eligibility reference](references/type-mapping.md) when selecting types or checking current platform deprecations.
- **Single source of truth (SSOT) derivation**: derive titles, dates, authors, FAQs, breadcrumbs, images, prices, currencies, and localized URLs from the same canonical source that renders the visible page, head metadata, and sitemap. Omit empty or draft schema blocks (never emit empty `FAQPage`, fabricated dates, or placeholder avatars); update `dateModified` only on substantive content changes.
- **Entity identity and structure**: keep shared `@id` constants in one place so `Organization`, `WebSite`, or `Person` never splits into conflicting `@id`s across pages. Entity `@id` fragments (such as `#organization` or `#person`) are graph identifiers, not required DOM anchors. Either a single `@graph` or multiple `<script type="application/ld+json">` blocks are valid as long as nodes do not contradict each other. For multi-domain brands, bidirectional `sameAs` declares shared identity without transferring penalties or replacing canonical strategy.
- **Visible-content parity and authenticity**: names, dates, authors, prices, ratings, steps, and Q&A in markup must match visible page facts. Do not conflate user-expandable UI (accordions or tabs) with JSON-LD-only hidden content. Keep `author`, `editor`, `reviewer`, and `publisher` distinct; never invent human personas or mark AI tools as `Person` authors.
- **Multilingual alignment**: set `inLanguage` (BCP 47) and localize URLs, labels, and currencies to align with canonical and `hreflang`.

## Implementation and verification

Prefer JSON-LD (Google's recommendation; Microdata and RDFa remain valid where required) rendered through a centralized, XSS-safe `<script type="application/ld+json">` builder/component that escapes `<` as `\u003c`. Never inject JSON-LD via Next.js `metadata.other['script:ld+json']`, which renders an ignored `<meta>` tag instead of `<script type="application/ld+json">`. Load [implementation patterns](references/implementation-patterns.md) for verified templates and build checks.

- **Pre-release gate**: inspect built or preview initial server HTML for representative routes and locales to verify:
  1. valid JSON parsing across all `<script type="application/ld+json">` blocks;
  2. expected `@type` cardinality (no unintended duplicate injection);
  3. parity with source data, visible DOM, canonical URL, `hreflang`, and social images (`og:image`);
  4. live HTTP 200 targets for breadcrumb items and referenced media assets.
- **External validation**: verify vocabulary and syntax with [Schema Markup Validator](https://validator.schema.org/), and Google feature eligibility with [Rich Results Test](https://search.google.com/test/rich-results).
- **Post-release**: recheck representative production raw HTML after deployment and monitor Search Console enhancement reports when available.

## Deliverable

Report scope, observed live/CMS findings (including duplicates or conflicts), canonical maintenance source, page-type-to-schema mapping, exact code or CMS changes, verification results (separating *observed*, *proposed*, and *unverified/pending*), and rollback notes for live changes.

## Primary references

- [Google Structured Data intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data)
- [Google Structured Data policies](https://developers.google.com/search/docs/appearance/structured-data/sd-policies)
- [Google Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery)
- [Schema.org](https://schema.org/)
- [Bing Webmaster Structured Data](https://www.bing.com/webmasters/help/marking-up-your-site-with-structured-data-3a93e731)

## Related Skills

- **page-metadata**: Full head metadata lifecycle, canonicals, hreflang, and OG/Twitter cards
- **entity-seo**: Brand and author entity strategy, `sameAs`, and Knowledge Panel alignment
- **serp-features**: SERP feature landscape and zero-click evaluation
- **video-optimization**: `VideoObject`, thumbnails, and key moments
- **localization-strategy**: Market localization boundaries and hreflang strategy
- **canonical-tag**: Canonical URL alignment across pages and variants
