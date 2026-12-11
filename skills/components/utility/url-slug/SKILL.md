---
name: url-slug-generator
description: Generates and audits concise, lowercase hyphenated URL slugs for individual pages when drafting or revising permalinks. For site-wide path hierarchies and parameter policy, use url-structure; for duplicate consolidation, use canonical-tag.
metadata:
  version: 2.0.0
---

# URL Slug Generator

> Read `.context/{project}.md` first if present to align with brand terminology, target locale, and existing URL conventions.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| Per-page slug wording, casing, hyphens, and transliteration | **url-slug-generator** | Single path segment only; no site-wide routing changes |
| Directory depth, trailing slashes, and query parameters | **url-structure** | Governs folder taxonomy and parameter handling |
| Duplicate URL consolidation and `rel="canonical"` tags | **canonical-tag** | Governs canonical hints across existing URL variants |
| Page templates and CMS route scaffolding | [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`, `blog-page-generator`, `products-page-generator`) | Implements page templates consuming clean slugs |

Do not cite unverified ranking-length percentages or fabricated traffic guarantees, do not invent audit metrics, and never modify live CMS routes, server rewrite rules, or production redirect tables without explicit approval.

## Formatting and character rules

| Rule | Standard | Avoid |
|------|----------|-------|
| **Word separator** | Hyphens (`-`) treated as word breaks by Google | Underscores (`_`), spaces, dots, or run-together words |
| **Casing** | Lowercase only (`a-z`, `0-9`, `-`) | Mixed or uppercase paths (URL paths are case-sensitive) |
| **Transliteration** | Map Latin accents to ASCII (`cafe`, `jalapeno`) | Raw symbols or unencoded spaces violating RFC 3986 |
| **Non-Latin scripts** | Transliterate to ASCII unless localized UTF-8 IRIs are required | Mixed encoding schemes or broken percent-encoding |
| **Opaque tokens** | Descriptive words reflecting target audience language | Auto-generated IDs (`/post/12847`), UTM tags, or session IDs |

## Intent, conciseness, and evergreen naming

- **One primary intent per slug**: Align the slug with the page's core topic, title, and H1 so sibling pages do not cannibalize the same target intent.
- **Condense without losing meaning**: Distill long titles to core concepts (typically 3–5 descriptive words) instead of pasting full headlines or stuffing keywords.
- **Stop-word discretion**: Drop filler words (`the`, `a`, `an`, `and`, `or`) when meaning stays intact, but keep structural phrases like `how-to` or `vs` when they clarify intent.
- **Omit years on evergreen pages**: Exclude dates or years (e.g., `-2026`) on evergreen guides so annual content updates do not require changing the URL; reserve dates for news or dated event archives.

## Changing live slugs and redirect safety

- **Stage 1:1 permanent redirects**: Changing an indexed slug requires a single-hop `301` or `308` redirect to the exact equivalent target; never bulk-redirect deprecated slugs to a homepage or unrelated category (risks Soft 404).
- **Avoid redirect chains**: Point legacy URLs directly to the final destination and keep redirects active for at least one year per Google Search Central guidance.
- **Sync downstream signals**: Update internal links, XML sitemaps, and self-referencing `rel="canonical"` tags whenever a slug changes.

## Slug generation workflow

1. Extract the primary intent or target phrase from the page brief or title.
2. Trim non-essential modifiers and stop words while preserving core intent words.
3. Normalize to lowercase ASCII with single hyphens (`-`) and strip leading/trailing hyphens.
4. Check site-wide uniqueness against existing slugs and sibling intent boundaries.
5. If revising a published URL, output the 1:1 `301`/`308` redirect pair alongside sitemap and canonical updates.

## Verification and deliverable

Validate syntax locally (`python -c "import re; assert re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug)"`) and verify live redirects before deploying (`curl -I <old-url>` confirms single-hop `301`/`308` to `<new-url>` returning `200`). Structure deliverables into **observed** (existing slugs, HTTP statuses, canonicals), **inferred** (intent overlap or truncation risks), **proposed** (recommended slugs, alternatives, and 1:1 redirect map), and **unverified** (untested server rewrites or live search impact).

## Primary references

- [Google Search Central: URL Structure Best Practices](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- [Google Search Central: Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Google Search Central: Consolidate Duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [IETF RFC 3986: Uniform Resource Identifier (URI) Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986)
- [IETF RFC 3987: Internationalized Resource Identifiers (IRIs)](https://datatracker.ietf.org/doc/html/rfc3987)

## Related Skills

- **url-structure**: Site-wide URL hierarchy, directory depth, trailing slashes, and parameter rules
- **canonical-tag**: Duplicate URL consolidation and `rel="canonical"` annotations
- **xml-sitemap**: Updating sitemaps when new slugs launch or old slugs redirect
- **internal-links**: Updating internal anchor targets to point directly to final canonical URLs
- [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`, `blog-page-generator`, `products-page-generator`): Page templates and route generation using clean slugs
