---
name: rendering-strategies
description: Audits and selects web rendering strategies (SSG, SSR, ISR, RSC, CSR) for search engine and AI crawler visibility. Use for initial-HTML checks, JavaScript SEO debugging, streaming SSR, and component renderability. For crawl access use site-crawlability.
metadata:
  version: 2.0.0
---

# Rendering strategies

> Read root `{project}.md` first if present to align with stack, hosting, and indexed route priorities.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| HTML delivery, SSR/SSG/ISR/RSC/CSR, hydration & JS visibility | **rendering-strategies** |
| Crawl directives, HTTP status codes, canonicals, pagination | **site-crawlability** |
| LCP/INP/CLS tuning and asset payload optimization | **core-web-vitals** |
| Meta tags, Open Graph, and indexation directives | **page-metadata** |
| JSON-LD structured data emission and validation | **schema-markup** |
| Viewport config, responsive UX, mobile parity | **mobile-friendly** |
| Interactive UI layout components (tabs, carousels, hero, navigation) | Component generation only; renderability stays here |

Do not infer live HTML from source files alone, and do not alter CDN, edge-routing, or production build settings without explicit approval.

## Inputs and three-layer verification model

Inspect three separate layers on target templates before diagnosing indexing failures:
1. **Source code**: component boundaries (`use client`, data fetching, conditional rendering).
2. **Initial HTTP response HTML**: exact bytes returned on first GET before JavaScript runs.
3. **Rendered DOM**: post-hydration tree after client scripts, API fetches, and streaming boundaries settle.

A framework configured for server rendering can silently fall back to an empty client shell on runtime errors inside error boundaries or stream critical `<title>`, canonical, and brand copy too late. Always verify layer 2 directly.

## Rendering strategies and modern framework guidance

| Pattern | Initial HTML | Best fit | SEO watchout |
| --- | --- | --- | --- |
| **SSG / Pre-render** | Complete static HTML | Marketing pages, docs, posts | Rebuild or revalidate stale pricing/availability |
| **ISR / On-demand revalidation** | Cached full HTML | Large catalogs, multi-locale hubs | Ensure stale-while-revalidate serves valid canonical HTML |
| **SSR + RSC & Streaming** | Server-rendered HTML | Personalized/live-data public routes | Keep metadata, canonicals, and core H1/copy outside deferred suspense boundaries |
| **CSR (SPA)** | Minimal shell + JS bundle | Authenticated apps, dashboards | Invisible to non-JS crawlers; avoid for acquisition URLs |

Modern frameworks (Next.js App Router with React Server Components, Astro Islands, Nuxt, Remix) deliver static or streamed server HTML by default. Keep pages-router legacy patterns out of new builds. **Dynamic rendering** (serving separate pre-rendered snapshots only to bots) is explicitly deprecated by Google as a legacy workaround due to cloaking and content-drift risk; migrate directly to SSR, SSG, or hydration.

## Crawler reality, components, and JavaScript SEO rules

- **Search vs. AI crawlers**: Googlebot and Bingbot execute JavaScript in a two-wave queue, whereas many AI crawlers (such as OAI-SearchBot, GPTBot, ClaudeBot, PerplexityBot) and social link unfurlers parse only initial HTTP HTML. Critical copy, headings, internal links, and JSON-LD must exist in layer 2.
- **Initial-HTML `noindex` trap**: If the initial server response contains `noindex` (such as a loading/error shell), Google may drop the page before JavaScript runs to remove it.
- **Interactive UI components**: Tabs, accordions, and carousels do not fail indexing simply by hiding inactive panels, provided the content exists in initial HTML, loads without requiring interaction-triggered API calls, and stays crawlable via real `<a href>` links (not `onClick` handlers or synthetic state alone). Do not lazy-load above-the-fold LCP hero media.

## Verification commands and deliverable

Compare unexecuted HTTP HTML against the live DOM and search index view:

```bash
curl -sSL -D - -o /dev/null https://example.com/target-path
curl -sS -A "Mozilla/5.0" https://example.com/target-path | grep -E "<title>|rel=\"canonical\"|robots|<h1"
```

Cross-check with Google Search Console URL Inspection (rendered HTML & screenshot) or headless Playwright DOM inspection. Deliver an audit separating **observed** layer-2 vs. layer-3 diffs, **inferred** root cause, **proposed** rendering/boundary changes, and **unverified** routes or behind-auth views.

## Primary references

- [Google Search Central — JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Google Search Central — Fix Search-related JavaScript problems](https://developers.google.com/search/docs/crawling-indexing/javascript/fix-search-javascript)
- [Google Search Central — Dynamic rendering (deprecated)](https://developers.google.com/search/docs/crawling-indexing/javascript/dynamic-rendering)
- [Next.js Documentation — Server & Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components)

## Related Skills

- **site-crawlability** — robots rules, canonicals, and status codes
- **core-web-vitals** — LCP, INP, and CLS optimization
- **page-metadata** — head tags and indexation directives
- **schema-markup** — server-emitted JSON-LD validation
- **mobile-friendly** — mobile-first parity and viewport hygiene
