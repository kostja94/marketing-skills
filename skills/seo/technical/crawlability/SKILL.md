---
name: site-crawlability
description: Audits crawlability, redirects, HTTP status codes, pagination, faceted navigation, orphan pages, and crawl budget for search and AI crawlers. For robots.txt use robots-txt; for noindex use indexing; for anchors use internal-links.
metadata:
  version: 2.0.0
---

# Site crawlability

> Read root `{project}.md` first if present to align with site size, URL taxonomy, hosting stack, and priority routes.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Redirect chains/loops, HTTP status codes, hierarchy/depth, pagination, faceted nav, crawl budget | **site-crawlability** |
| Path-level crawl directives (`Disallow`/`Allow`) and AI bot user-agent policy | **robots-txt** |
| Indexable URL discovery and `sitemap.xml` completeness/hygiene | **xml-sitemap** |
| Page-level `noindex`, `X-Robots-Tag`, soft-404 triage, GSC Coverage fixes | **indexing** |
| Duplicate URL consolidation and canonical signal alignment | **canonical-tag** |
| Initial-HTML delivery, SSR/RSC visibility, JS hydration links | **rendering-strategies** |
| Anchor text, link equity flow, and contextual internal link placement | **internal-links** |

Never conflate crawl control (`robots.txt`) with index control (`noindex`), and never modify production server redirects, edge routing, or CDN rules without explicit approval.

## Inputs and crawlability triage

Tailor depth to site scale and infrastructure before launching a crawl-budget overhaul:
- **Small and medium sites (`<10,000` indexable URLs)**: dedicated crawl-budget engineering is rarely needed; prioritize eliminating `5xx` errors, broken links, multi-hop redirects, orphan pages, and accidental crawl blocks.
- **Large or rapidly updating sites (`10,000+` URLs)**: govern both halves of crawl budget—**Crawl Rate Limit** (server latency, connection capacity, `5xx` spikes) and **Crawl Demand** (eliminating infinite parameter traps and duplicate/stale URLs).

## Core crawlability pillars

- **HTTP status codes and redirects**: Collapse multi-hop chains (`HTTP -> HTTPS -> www -> trailing slash`) to `<=1` hop and eliminate redirect loops. Fix internal `4xx` links (`301` moved targets or remove dead references; use `410` only when permanently removed). Resolve `5xx` server errors immediately, as sustained errors cause Googlebot to throttle crawl rate.
- **Site hierarchy and orphan pages**: Keep important acquisition pages within shallow click depth from homepage/hub navigation, and add internal links to zero-inlink orphan URLs (coordinate contextual anchors and placement with **internal-links**).
- **Pagination and incremental loading**: Google deprecated `rel="prev"`/`"next"` hints—do not rely on them. Give every paginated page a distinct `<a href>` URL (never `#` fragments), a **self-referencing canonical** (never canonicalize page 2+ back to page 1), and a true `404` for out-of-bounds pages. Infinite scroll or "Load more" UX must preserve crawlable paginated fallback URLs.
- **Faceted navigation and crawl traps**: Allow indexing only for stable, high-demand filter combinations with deterministic parameter ordering. Suppress combinatorial low-value filter/sort spaces via `robots.txt` (to protect crawl budget) or canonical/`noindex` governance—never block a URL in `robots.txt` while expecting crawlers to read a `noindex` tag on it.
- **Non-JS and AI crawler discoverability**: Keep primary navigation, pagination links, and key copy in initial server HTML so non-JS bots do not miss routes (hand SSR/hydration checks to **rendering-strategies**).

## Verification commands and deliverable

Inspect status codes and redirect hops directly from HTTP headers:

```bash
curl -sIL https://example.com/target-path | grep -iE "^HTTP/|^location:"
```

Cross-check with **Google Search Console → Settings → Crawl stats** (response time, host status, crawl volume by status code), **Indexing** reports, server access logs, and a full site crawl comparing discovered URLs against canonical indexable URLs. Deliver an audit separating **observed** defects, **inferred** crawl waste, **proposed** fixes, and **unverified** log or gated sections.

## Primary references

- [Google Search Central — Managing crawl budget](https://developers.google.com/search/docs/crawling-indexing/large-site-managing-crawl-budget)
- [Google Search Central — Pagination and incremental page loading](https://developers.google.com/search/docs/specialty/ecommerce/pagination-and-incremental-page-loading)
- [Google Search Central — HTTP status codes and network errors](https://developers.google.com/search/docs/crawling-indexing/http-network-errors)
- [Google Search Central — Redirects and Google Search](https://developers.google.com/search/docs/crawling-indexing/301-redirects)

## Related Skills

- **robots-txt** — `Disallow`/`Allow` directives and crawler user-agent access
- **xml-sitemap** — canonical indexable URL discovery
- **indexing** — `noindex`, `X-Robots-Tag`, and soft-404 remediation
- **canonical-tag** — duplicate URL consolidation
- **rendering-strategies** — initial-HTML links and JS visibility
- **internal-links** — anchor text and hub-to-spoke link equity
