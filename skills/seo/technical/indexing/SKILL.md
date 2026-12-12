---
name: indexing
description: Troubleshoots search indexing status, noindex and X-Robots-Tag directives, soft-404 errors, page removals, and Google Indexing API eligibility. For robots.txt use robots-txt; for redirects/crawl budget use site-crawlability; for Bing push use indexnow.
metadata:
  version: 2.0.0
---

# Indexing

> Read root `{project}.md` first if present to align with framework stack, CDN/proxy layer, canonical host, and priority acquisition routes.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Index status triage, `noindex` / `X-Robots-Tag`, soft-404, removals, Indexing API policy | **indexing** |
| Path-level `Disallow`/`Allow` and AI bot user-agent rules | **robots-txt** |
| Redirect chains, HTTP status hygiene, pagination, crawl budget | **site-crawlability** |
| Duplicate URL consolidation and canonical signal alignment | **canonical-tag** |
| Canonical indexable URL discovery in XML sitemaps | **xml-sitemap** |
| Initial-HTML visibility and SSR-to-CSR fallback debugging | **rendering-strategies** |
| Bing/Yandex instant URL submission | **indexnow** |
| Search Console Performance and Coverage reporting | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) |

Never treat `site:` search counts as an indexing verification gate, never use the Google Indexing API for general blogs or SaaS/product pages, and never alter production headers, robots, or redirects without explicit approval.

## Inputs and GSC status triage

Treat **Google Search Console Page Indexing** and **URL Inspection** as the authoritative truth source.

| GSC status | Root cause | Primary fix |
| --- | --- | --- |
| **Discovered - currently not indexed** | URL known, not yet crawled (crawl-rate limits, weak internal links, or large low-value URL pool) | Strengthen contextual internal links, prune parameter traps, resolve `5xx` latency |
| **Crawled - currently not indexed** | Fetched and declined (thin/duplicate copy, CSR empty shell, canonical conflict, site quality) | Improve uniqueness and SSR/initial HTML (**rendering-strategies**); align canonicals rather than spamming Request Indexing |
| **Excluded by noindex** | HTML `meta robots` or HTTP `X-Robots-Tag` blocks indexing | Verify intentional vs. accidental preview/CDN rule; remove if public acquisition page |
| **Soft 404** | HTTP `200` returning empty/error-like content | Return true `404`/`410` for missing URLs, or render substantive initial HTML for valid routes |
| **Duplicate / Canonical** | Multiple URL variants competing | Consolidate via **canonical-tag** and 301s |

Framework build chunks or deploy-parameter URLs (e.g., `/_next/static/`, `?dpl=`) under `Crawled - currently not indexed` are expected and harmless—never disallow `/_next/` in `robots.txt` or CSS/JS rendering breaks.

## Noindex, X-Robots-Tag, and de-indexing workflow

- **Directive selection**: Use `<meta name="robots" content="noindex,follow">` in HTML templates, and HTTP `X-Robots-Tag: noindex` for PDFs, non-HTML assets, or staging/preview hostnames at the CDN/edge layer. Use `noindex,follow` for conversion/utility endpoints (thank-you, internal search, low-value filters) and `noindex,nofollow` for login, admin, or private staging paths. Note that Google treats persistent long-term `noindex, follow` URLs as `noindex, nofollow` over time—never rely on `noindex, follow` pages as permanent internal-link equity hubs.
- **3-step safe de-indexing order**: (1) remove the URL from XML sitemaps and return `noindex` (`meta` or `X-Robots-Tag`) on an accessible HTTP `200` response; (2) wait until GSC confirms de-indexing; (3) optionally disallow the path in `robots.txt` afterward. Never block a `noindex` page in `robots.txt` prematurely—crawlers must fetch the URL to read `noindex`.
- **GSC Removals tool**: Provides temporary (~6-month) search hiding only; always pair it with permanent `noindex`, `404`/`410`, or authentication.

## Page removal and Google Indexing API policy

- **Page removal decisions**: When an equivalent replacement or merged target exists, serve a single-hop `301`/`308` to that exact replacement (never mass-redirect removed pages to the homepage). When permanently removed with no replacement, return `410` or `404` and clean internal links and sitemaps. When still user-accessible without search value, apply `noindex`.
- **Google Indexing API eligibility**: Google officially permits the Indexing API **only** for short-lived **`JobPosting`** pages and **`BroadcastEvent`** livestream pages nested in `VideoObject`. Submitting general articles, landing pages, or e-commerce URLs violates policy and risks API revocation. For general Google discovery, maintain XML sitemaps (`lastmod`) and internal links; use **indexnow** for Bing and Yandex.

## Verification commands and deliverable

Inspect HTTP headers, `X-Robots-Tag`, and initial-HTML robots tags directly:

```bash
curl -sIL https://example.com/target-path | grep -iE "^HTTP/|^location:|^x-robots-tag:"
curl -sL https://example.com/target-path | grep -iE "<meta[^>]+robots"
```

Cross-check with GSC URL Inspection (Live Test + Rendered HTML). Deliver findings separated into **observed** headers and GSC states, **inferred** causes, **proposed** fixes, and **unverified** post-deploy checks.

## Primary references

- [Google Search Central — Page Indexing report](https://support.google.com/webmasters/answer/7440203)
- [Google Search Central — Block Search indexing with `noindex`](https://developers.google.com/search/docs/crawling-indexing/block-indexing)
- [Google Search Central — Robots meta tag and `X-Robots-Tag` specifications](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)
- [Google Search Central — Indexing API quickstart & eligibility](https://developers.google.com/search/apis/indexing-api/v3/quickstart)
- [Google Search Central — HTTP status codes](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)

## Related Skills

- **robots-txt** — path-level crawl control and AI bot access
- **site-crawlability** — redirects, HTTP status hygiene, pagination, crawl budget
- **canonical-tag** — duplicate URL consolidation
- **xml-sitemap** — canonical indexable URL submission
- **rendering-strategies** — initial-HTML content and hydration visibility
- **indexnow** — Bing and Yandex instant URL notification
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) — GSC Coverage and URL Inspection workflows
