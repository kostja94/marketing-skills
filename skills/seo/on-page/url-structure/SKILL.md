---
name: url-structure
description: Designs crawlable URL hierarchies, path conventions, localization routing, and 1:1 301 migration plans. Use when planning site paths or restructuring routes; use url-slug-generator for slug wording and canonical-tag for duplicate URL consolidation.
metadata:
  version: 2.0.0
---

# SEO On-Page: URL Structure

> Read `.context/{project}.md` first if present to align with site architecture, active locales, trailing-slash conventions, and indexed route constraints before proposing URL changes.

## Scope and boundaries

| Concern | Owner | Boundary |
|---|---|---|
| Path hierarchy, folder depth, route templates | **url-structure** | Owns site-wide path patterns and locale routing |
| Individual page slug phrasing | **url-slug-generator** | Owns per-page slug wording and conciseness |
| Canonical headers, param consolidation, case/slash variants | **canonical-tag** | Owns duplicate signal consolidation across variants |
| Top-level information architecture and hub taxonomy | **website-structure** | Owns IA hierarchy before route templates are locked |
| Category and product page templates | [Pagina](https://github.com/kostja94/pagina) (`category-page-generator`, `products-page-generator`) | Owns page-level commercial route implementations |

- Never invent traffic, ranking, or CTR impact percentages as static benchmarks.
- Never alter live production redirects, CDN edge rules, or indexed routes without explicit user approval and an audited 1:1 migration map.
- Never fabricate case studies, reviews, benchmark figures, or crawler diagnostics not observed in site data.

## Path formatting and hierarchy standards

- **IETF STD 66 / RFC 3986 compliance:** Use unreserved lowercase ASCII characters, percent-encode reserved characters, UTF-8 encode non-ASCII paths when needed, and avoid URL fragments (`#`) for distinct indexable states (use History API `pushState` with real paths).
- **Readable hyphenated segments:** Separate words with hyphens (`-`), not underscores (`_`) or spaces; omit technology file extensions (`.html`, `.php`, `.aspx`) so URLs outlive stack changes.
- **Shallow, predictable hierarchy:** Keep core content 1-3 path segments deep (e.g., `/blog/topic-slug` or `/docs/feature-name`) and define one route template per content type so editors do not invent ad-hoc prefixes.
- **Query string discipline:** Standardize key-value pairs with `=` and `&` (never non-standard delimiters like `:` or `,,`). Convert high-value taxonomy dimensions into clean path segments; route sorting, pagination, UTM, and filter variants to **canonical-tag** and **robots-txt** (keeping in mind Google removed the GSC URL Parameters tool, so parameter governance must be enforced server-side).

## Trailing slash, case sensitivity, and localization paths

- **Enforce one trailing-slash convention globally:** Pick either slash (`/category/`) or no-slash (`/category`) across internal links, XML sitemaps, and canonicals; return `301` from the non-preferred form rather than serving `200 OK` on both.
- **Standardize on lowercase:** Paths are case-sensitive under RFC 3986 and Googlebot. Force lowercase at routing or edge level and `301` legacy mixed-case hits rather than relying solely on canonical hints.
- **Explicit locale routing:** Use distinct URLs per language/region—subdirectories (`/en/`, `/zh/`, `/de/`) under one gTLD, subdomains, or ccTLDs—paired with bidirectional `hreflang` annotations. Never auto-redirect users or Googlebot by IP or `Accept-Language` without allowing direct crawler access to every locale URL.

## Live URL changes and 1:1 301 migrations

- **Never change live indexed URLs lightly:** Changing an indexed path resets historical signals unless backed by a complete migration plan. Preserve stable URLs whenever content updates can stay on the existing route.
- **Exact 1:1 mapping over wildcards:** Map each retired pathname to its closest semantic target (`301` or `308`) and preserve query strings when needed, avoiding blanket redirects to the homepage or wildcards that clobber live sibling routes.
- **Prevent chains and align signals:** Update internal navigation, canonical tags, and **xml-sitemap** entries directly to the final `200 OK` destination in the same release, and keep permanent redirects active for at least one year.

## Verification and deliverable

1. Crawl or inspect target routes (`curl -sIL <url>`) to confirm `200 OK` on canonical paths, single-hop `301` on legacy or variant paths, and zero redirect loops or mixed-case/slash duplicates.
2. Cross-check internal links, `<link rel="canonical">`, `hreflang` clusters, and XML sitemaps for exact URL parity.
3. Structure deliverables explicitly into:
   - **Observed:** Current route patterns, HTTP status codes, and duplicate variants verified via crawl or headers.
   - **Inferred:** Structural bottlenecks or crawl-budget risks deduced from route depth and parameter patterns.
   - **Proposed:** Target route templates, trailing-slash/case rules, and 1:1 `301` mapping table ready for review.
   - **Unverified:** Routes, edge configs, or Search Console metrics not yet inspected.

## Primary references

- [Google Search Central: URL structure best practices](https://developers.google.com/search/docs/crawling-indexing/url-structure)
- [Google Search Central: Site moves with URL changes](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes)
- [Google Search Central: Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Google Search Central: Managing multi-regional and multilingual sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
- [IETF RFC 3986 (STD 66): Uniform Resource Identifier Generic Syntax](https://datatracker.ietf.org/doc/html/rfc3986)

## Related Skills

- **website-structure**: Plans top-level site taxonomy and folder architecture before URL conventions are applied
- **url-slug-generator**: Crafts concise, keyword-relevant per-page slugs within the chosen URL hierarchy
- **canonical-tag**: Consolidates duplicate URL variants across parameters, hosts, trailing slashes, and case
- **localization-strategy**: Aligns multilingual `hreflang` clusters and regional content strategy with locale URL paths
- **robots-txt**: Controls crawler access to low-value dynamic parameter combinations
- [Pagina](https://github.com/kostja94/pagina) (`category-page-generator`, `products-page-generator`): Implements commercial category and product page templates on defined route patterns
