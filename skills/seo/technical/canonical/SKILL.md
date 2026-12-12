---
name: canonical-tag
description: Audits and fixes duplicate-page canonicalization across HTTP/HTTPS, www/apex host, slash, extension, case, and tracking-parameter variants. For URL hierarchy use url-structure; for indexing errors use indexing; for redirects use site-crawlability.
metadata:
  version: 2.0.0
---

# Canonicalization

> Read root `{project}.md` first if present to align with preferred scheme/host, path conventions, CDN/proxy layer, and locale structure.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Preferred URL selection, duplicate clusters, `www`/apex & `HTTP`/`HTTPS` consolidation, canonical signals | **canonical-tag** |
| Human-readable folder taxonomy and per-page slug wording | **url-structure**, **url-slug-generator** |
| Multilingual URL relationships and reciprocal `hreflang` alignment | **localization-strategy** |
| Multi-hop redirect cleanup, pagination links, faceted crawl budget | **site-crawlability** |
| Page-level `noindex`, `X-Robots-Tag`, and soft-404 triage | **indexing** |
| Publishing only canonical indexable URLs in XML sitemaps | **xml-sitemap** |
| Inspecting User-declared vs. Google-selected canonicals in GSC | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) |

Do not assume similar-looking URLs are duplicates without comparing HTTP responses and primary content, do not use `robots.txt`, `noindex`, or GSC Removals as substitutes for canonicalization, and do not deploy production redirects or DNS changes without explicit authorization.

## Inputs and canonical decision hierarchy

Establish preferred **HTTPS** scheme, preferred host (**`www`** vs. **apex/bare domain**), trailing-slash and casing conventions, and which query parameters alter primary content versus attribution only.

Google weighs canonical signals from strongest to weakest: **3xx permanent redirects (`301`/`308`)** > **HTML `<link rel="canonical">` / HTTP `Link` header** > **XML sitemap inclusion**.

| Situation | Primary action |
| --- | --- |
| Retired duplicate (`http`, non-preferred `www`/apex, `.html`, `/index.html`) | Single-hop `301`/`308` at CDN/edge or server to the preferred URL |
| Accessible duplicate or attribution variant (`utm_*`, `gclid`, print view) | Preserve access; emit absolute `rel="canonical"` to the clean URL |
| Canonical HTML page or paginated series (`/page/2/`) | Self-referencing canonical on each distinct page (never point page 2+ to page 1) |
| Non-HTML duplicate (PDF, asset) | HTTP header `Link: <https://example.com/preferred>; rel="canonical"` |
| Localized/regional variant | Self-referencing canonical per language/region aligned with mutual `hreflang` |

## Variant audit matrix and common pitfalls

| Dimension | Variants to test | Expected invariant |
| --- | --- | --- |
| **Scheme & Host** | `http://`, `https://`, `www`, apex/bare domain, aliases | All 4 scheme × host variants reach the one preferred `https://` host in `<=1` hop |
| **Trailing / Repeated slash** | `/page`, `/page/`, `/a//b` | Consistent convention; double slashes collapse without breaking `://` |
| **Default doc & Extension** | `/index.html`, `/guide.html` | Maps 1:1 to preferred `/guide` (never mass-redirected to homepage) |
| **Case & Tracking params** | `/Guide` vs `/guide`, `?utm_*`, `?gclid` | Equivalent routes normalize cleanly; attribution intact, clean canonical |

Common failure modes: placing `<link rel="canonical">` inside `<body>` instead of `<head>` (ignored by Google), using relative URLs instead of absolute `https://` URLs, combining `noindex` with a `rel="canonical"` pointing to a different target URL (conflicting directives cause Google to ignore canonical consolidation), emitting multiple conflicting canonical tags from CMS + framework overlap, creating canonical chains/loops, and allowing preview domains (e.g., `*.vercel.app`) to index without redirect or `noindex`.

## Signal consistency, verification commands, and deliverable

Verify in **initial server HTML** (not only client-hydrated DOM) that redirects, `<link rel="canonical">` / HTTP `Link` header, internal links, XML sitemaps, `hreflang`, and JSON-LD URLs all name the identical canonical URL:

```bash
curl -sIL https://example.com/target-path | grep -iE "^HTTP/|^location:|^link:"
curl -sS https://example.com/target-path | grep -iE "rel=[\"']canonical[\"']"
```
*(Inspect redirects hop-by-hop with `-sIL`; fetch the exact URL with `curl -sS` without `-L` when checking its own raw `<head>` so redirects do not mask missing self-canonicals.)*

Cross-check User-declared vs. Google-selected canonical in GSC URL Inspection. Deliver findings separated into **observed** matrix tests, **inferred** signal conflicts, **proposed** layer-owned fixes (CDN/proxy for scheme+host, router for paths, metadata for tags), and **unverified** production/GSC items.

## Primary references

- [Google Search Central — Canonicalization overview](https://developers.google.com/search/docs/crawling-indexing/canonicalization)
- [Google Search Central — Consolidate duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)
- [Google Search Central — Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)
- [Google Search Central — URL structure best practices](https://developers.google.com/search/docs/crawling-indexing/url-structure)

## Related Skills

- **url-structure**, **url-slug-generator** — human-readable hierarchy, path taxonomy, and clean slug naming
- **localization-strategy** — canonical and `hreflang` alignment across locales
- **xml-sitemap** — canonical indexable URL inclusion
- **indexing** — indexability, `noindex`, and soft-404 triage
- **site-crawlability** — multi-hop redirect chains, pagination links, crawl budget
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) — inspecting Google-selected canonicals
