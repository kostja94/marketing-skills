---
name: mobile-friendly
description: Audits mobile-first indexing parity, responsive viewport setup, tap/readability hygiene, and intrusive interstitial compliance. Use for mobile SEO and UX audits. For LCP/INP/CLS tuning use core-web-vitals; for SSR/JS visibility use rendering-strategies.
metadata:
  version: 2.0.0
---

# Mobile-friendly SEO

> Read root `{project}.md` first if present to align with stack, templates, and priority acquisition routes.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Mobile-first parity, viewport config, responsive hygiene, intrusive dialogs | **mobile-friendly** |
| LCP, INP, and CLS thresholds and field/lab tuning | **core-web-vitals** |
| Initial-HTML delivery, SSR/RSC/hydration visibility | **rendering-strategies** |
| Title, description, robots meta, canonical, hreflang | **page-metadata** |
| JSON-LD structured data emission and validation | **schema-markup** |
| Crawl directives, HTTP status codes, XML sitemaps | **site-crawlability** |

Do not assume desktop DOM matches mobile output, and do not modify production CSS, templates, or modal components without explicit approval.

## Inputs and mobile-first parity

Google crawls, indexes, and ranks the web predominantly using `Googlebot Smartphone` (universal mobile-first indexing). Responsive web design on a single URL is strongly preferred over dynamic serving or separate `m.` subdomains.

Verify strict parity between mobile and desktop versions across every acquisition template:
- **Primary content**: All main copy, headings, internal links, images, and videos present on desktop must exist in the mobile DOM without requiring user taps to fetch critical text.
- **Metadata & directives**: `<title>`, `meta description`, `meta robots`, `rel="canonical"`, and `hreflang` annotations must match across desktop and mobile responses.
- **Structured data**: JSON-LD blocks on mobile must include identical schema types, entities, URLs, and properties as desktop.
- **Asset crawlability**: Do not block mobile CSS, JS, or image paths in `robots.txt`; use valid `<img>` URLs and avoid lazy-loading mechanisms that fail without scroll or click events.

## Viewport, responsive hygiene, and intrusive dialogs

1. **Viewport configuration**: Include `<meta name="viewport" content="width=device-width, initial-scale=1">` in `<head>`. Never set `user-scalable=no` or `maximum-scale=1`, which break accessibility zoom and trigger audit failures.
2. **Layout & overflow**: Check target breakpoints (`360px`–`430px`) for unintended horizontal scrolling (`document.documentElement.scrollWidth <= window.innerWidth`), clipped tables/code blocks, or sticky headers eating vertical screen space.
3. **Typography & tap targets**: Keep body text legible without pinch-zooming and maintain sufficient spacing between adjacent interactive links and buttons to prevent mis-taps.
4. **Intrusive interstitials & dialogs**: Avoid full-screen pop-ups, overlays, or newsletter gates that obstruct primary content right after navigating from search results. Use compact banners (`banner` or native app-install strips); legally mandated dialogs (cookie consent, age gates) remain acceptable when dismissible and usable.

## Verification and deliverable

Google retired the standalone mobile testing tool and Search Console mobile usability report. Verify mobile readiness using modern tools:
- **Chrome DevTools Device Mode** (`375px` / `390px` viewport): inspect overflow, zoom rules, font scaling, tap target spacing, and initial pop-up coverage.
- **Lighthouse Mobile Audit / PageSpeed Insights**: verify mobile accessibility, SEO viewport/tap checks, and page-experience diagnostics.
- **GSC URL Inspection**: test a live URL with `Googlebot Smartphone` and inspect rendered HTML plus mobile screenshot for missing copy or blocked assets.

Do not rely on retired standalone mobile testing tools, legacy Search Console mobile usability reports, obsolete browser plugins, or deprecated accelerated mobile page frameworks. Deliver an audit separating **observed** mobile defects, **inferred** template causes, **proposed** fixes, and **unverified** templates or post-login states.

## Primary references

- [Google Search Central — Mobile-first indexing best practices](https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing)
- [Google Search Central — Understanding page experience](https://developers.google.com/search/docs/appearance/page-experience)
- [Google Search Central — Avoid intrusive interstitials and dialogs](https://developers.google.com/search/docs/appearance/avoid-intrusive-interstitials)

## Related Skills

- **core-web-vitals** — LCP, INP, and CLS targets and remediation
- **rendering-strategies** — initial-HTML vs. JS hydration visibility
- **page-metadata** — head tags, canonicals, and hreflang parity
- **schema-markup** — server-emitted JSON-LD validation
- **site-crawlability** — robots rules and asset crawl access
