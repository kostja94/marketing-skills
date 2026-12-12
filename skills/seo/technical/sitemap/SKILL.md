---
name: xml-sitemap
description: Audits, designs, and implements XML sitemaps and sitemap indexes for search engine URL discovery. Use for sitemap generation, bad-URL cleanup, lastmod accuracy, multilingual sitemaps, and HTML-response debugging. For push notifications use indexnow.
metadata:
  version: 2.0.0
---

# XML sitemap

## Scope and boundaries

An XML sitemap is a **URL discovery hint**—it does not guarantee crawling, indexing, or rankings, and cannot replace internal linking. Splitting sitemaps by page family or locale aids management and monitoring, not ranking weight.

| Concern | Owner |
|---|---|
| XML sitemap/index architecture, URL inclusion audit, `lastmod` & SSOT rules, delivery verification | **xml-sitemap** |
| Crawl rules and `Sitemap:` declaration | **robots-txt** |
| Canonical URL selection and variant consolidation | **canonical-tag** |
| Indexing directives (`noindex`, HTTP status, indexing diagnosis) | **indexing** |
| Push notifications for URL additions, updates, or removals | **indexnow** |
| Multilingual URL and `hreflang` channel strategy | **localization-strategy** |
| Image and video sitemap extensions | **image-optimization**, **video-optimization** |
| Search Console sitemap reporting and Page indexing analysis | **Open Analytics** (`google-search-console`) |

Do not treat "not yet indexed" as an automatic sitemap defect without separating content inventory, sitemap entries, internal-link discovery, crawling, and indexing. Do not modify production routes, redirects, or `robots.txt` without authorization.

## Inputs and production audit

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project material and record unknowns.

Separate **observed production XML**, **canonical content source** (CMS, static registry, route config), and **proposed changes**.

- **Build the production baseline**: read production `robots.txt` and every declared XML file, retaining the source file per URL. Normalize host, casing, and trailing slashes to detect **intra-file and cross-file duplicates**.
- **Check beyond HTTP 200**: inspect first-hop status, redirect chains, actual rendered body and language (catching hollow shells or homepage-fallback soft-404s), `robots`/`noindex`, and canonical alignment. Keep actively submitted bad URLs separate from unsubmitted probe or legacy paths.

## Architecture, inclusion, and data rules

- **Protocol limits, directory scoping, and splitting**: keep each sitemap **≤50,000 URLs** and **≤50 MB uncompressed**, UTF-8 encoded, with properly XML-escaped absolute URLs. Use a `<sitemapindex>` when exceeding limits or when logical grouping helps monitoring; **never nest `<sitemapindex>` inside `<sitemapindex>`** (each `<sitemap>` entry must point to a `<urlset>` XML file). Note directory scoping: unless verified via Search Console/`robots.txt` cross-submission rules, a sitemap hosted in a subdirectory (e.g., `/blog/sitemap.xml`) may only list URLs under that path prefix (`/blog/...`), so serve global sitemaps from root (`/sitemap.xml`). Assign each page family to **one canonical sub-sitemap**; never list sitemap `.xml` files or non-HTML assets inside `<urlset>`.
- **Inclusion policy and SSOT**: include only canonical, indexable, HTTP 200 pages backed by real published content. Exclude drafts, 3xx redirect sources, 4xx/5xx, `noindex`, parameter/session URLs, and untranslated combinatorial locale×slug URLs. Do not blindly exclude categories, authors, or pagination by label alone. Derive URLs (and feed/IndexNow inputs) from one canonical content source.
- **`lastmod`, `changefreq`, and `priority`**: update `<lastmod>` only on substantive content changes (W3C Datetime); **omit `<lastmod>` when no reliable modification date exists** rather than fabricating it or stamping build time (`new Date()`). Google ignores `<changefreq>` and `<priority>`—do not design artificial priority ladders or frequency tiers for Google.
- **Multilingual sitemaps**: emit only published locale URLs; using `xhtml:link` hreflang inside XML sitemaps is optional alongside HTML `<head>` or HTTP headers. When used, include full reciprocal alternates plus `x-default`.

## Remediation order and verification

1. **Remove actively submitted bad URLs**: strip 404s, soft-404/homepage-fallback shells, redirect sources, `noindex` pages, and duplicates from the generator source.
2. **Fix locale mismatches and ownership**: normalize locale prefixes (such as `/ja` vs legacy `/jp`) and ensure each page family appears in only one sub-sitemap.
3. **Add verified missing canonicals**: cross-check published content registries against production XML and add missing indexable pages.
4. **Verify delivery before declaration/submission**: inspect raw HTTP headers and response body (`curl -I` and `Googlebot` UA) to confirm HTTP 200, XML `Content-Type`, and XML root element—catching silent **HTTP 200 returning `text/html`** interception from catch-all routes or i18n middleware. Load [implementation and diagnostics reference](references/implementation-and-diagnostics.md) for XML templates, framework route exclusions, and diagnostic commands.
5. **Post-release observation**: re-run the same production check after deploy, then submit and inspect `Indexing → Sitemaps` and `Indexing → Pages` (filtered by sitemap) in Search Console. Separate engineering verification (valid live XML and URL eligibility) from search-engine indexing speed.

## Deliverable

Report scope, production baseline by XML file (declared vs. unique URLs), bad-URL triage (404, soft-404/hollow shell, redirect, duplicate, locale mismatch), missing canonical candidates, canonical generator/source changes, verification evidence (*observed* vs. *proposed* vs. *unverified*), and rollback notes.

## Primary references

- [sitemaps.org Protocol](https://www.sitemaps.org/protocol.html)
- [Google: Build and submit a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Google: Localized versions](https://developers.google.com/search/docs/specialty/international/localized-versions)

## Related Skills

- **robots-txt**: Crawl directives and `Sitemap:` declaration
- **canonical-tag**: Canonical URL selection and variant consolidation
- **indexing**: Indexing directives, HTTP status codes, and indexing diagnosis
- **indexnow**: Push notifications for URL additions, updates, and removals
- **website-structure**: Site architecture and indexable page inventory planning
- **localization-strategy**: Multilingual URL and `hreflang` channel strategy
