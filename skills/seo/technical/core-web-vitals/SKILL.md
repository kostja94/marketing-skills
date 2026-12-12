---
name: core-web-vitals
description: Audits and optimizes Core Web Vitals (LCP, INP, CLS) using CrUX field data and lab diagnostics to improve page experience. For asset compression use image-optimization; for SSR/hydration use rendering-strategies; for mobile parity use mobile-friendly.
metadata:
  version: 2.0.0
---

# Core Web Vitals

> Read root `{project}.md` first if present to align with framework stack, CDN/hosting, critical templates, and mobile vs. desktop traffic mix.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| LCP, INP, and CLS diagnosis, CrUX vs. lab prioritization, runtime tuning | **core-web-vitals** |
| Modern image formats, responsive `srcset`, compression, lazy-loading policy | **image-optimization** |
| Initial-HTML delivery, SSR/RSC/streaming boundaries, hydration delays | **rendering-strategies** |
| Mobile-first parity, viewport config, responsive overflow hygiene | **mobile-friendly** |
| Redirect chain collapse and server response health | **site-crawlability** |
| Sitewide GSC CWV URL-group tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) |

Never treat a single desktop Lighthouse score as a substitute for real-user CrUX field performance, and never remove analytics/consent scripts or alter CDN caching rules without explicit approval.

## Inputs and Field vs. Lab thresholds

Google evaluates Core Web Vitals from real-user **CrUX** field data at the **75th percentile (p75)**, tracked separately for mobile and desktop. A high Lighthouse lab score does not guarantee passing field metrics across real devices, networks, and full-session user interactions.

| Metric | Measures | Good (p75) | Needs improvement | Poor |
| --- | --- | --- | --- | --- |
| **LCP** | Loading of main above-the-fold element (supporting **TTFB** `<=800ms`) | `<=2.5s` | `2.5–4.0s` | `>4.0s` |
| **INP** | Responsiveness across the entire page visit lifecycle | `<=200ms` | `200–500ms` | `>500ms` |
| **CLS** | Unexpected visual layout shifts during load and interaction | `<=0.1` | `0.1–0.25` | `>0.25` |

## LCP, INP, and CLS remediation levers

- **LCP (`<=2.5s`)**: Reduce **TTFB** (`<=800ms` via edge caching, CDN, or static/ISR routes). Ensure the LCP hero image or text block is present in initial server HTML (**rendering-strategies**), add `fetchpriority="high"` (or `<link rel="preload" as="image" imagesrcset="..." imagesizes="..." fetchpriority="high">` for responsive hero `srcset` assets discovered late via CSS/JS, avoiding duplicate fixed-`href` preloads), never set `loading="lazy"` on above-the-fold LCP media, inline critical CSS / defer non-critical styles, and serve AVIF/WebP via **image-optimization**.
- **INP (`<=200ms`)**: Profile **Long Animation Frames (LoAF)** to isolate slow event callbacks and main-thread scripts (`>50ms` tasks). Break up heavy synchronous work with `scheduler.yield()` (or fallback yielding) and framework concurrent transitions (`useTransition`), defer or facade heavy third-party widgets, and batch DOM reads/writes to avoid forced layout thrashing.
- **CLS (`<=0.1`)**: Set explicit `width`/`height` attributes or CSS `aspect-ratio` on all images, videos, and iframes. Reserve `min-height` containers for async ads, banners, and consent dialogs. Use `font-display: swap` or `optional` with fallback metric matching, and animate only compositor properties (`transform`, `opacity`) instead of `top`/`left`/`width`.

## Verification workflow and deliverable

Inspect **GSC Core Web Vitals** URL-group reports (`Open Analytics`), **PageSpeed Insights** (CrUX field + Lighthouse mobile diagnostics), and **Chrome DevTools Performance** (LCP candidate waterfall, LoAF script attribution, and Layout Shift overlays under mobile throttling). Deliver findings separated into **observed** CrUX/lab metrics, **inferred** template causes, **proposed** impact-ranked fixes, and **unverified** 28-day post-deploy CrUX validation.

## Primary references

- [web.dev — Web Vitals overview](https://web.dev/articles/vitals)
- [web.dev — Optimize Largest Contentful Paint (LCP)](https://web.dev/articles/optimize-lcp)
- [web.dev — Optimize Interaction to Next Paint (INP)](https://web.dev/articles/optimize-inp)
- [web.dev — Optimize Cumulative Layout Shift (CLS)](https://web.dev/articles/optimize-cls)
- [Google Search Central — Understanding page experience](https://developers.google.com/search/docs/appearance/page-experience)

## Related Skills

- **image-optimization** — WebP/AVIF compression, `srcset`, below-fold lazy loading
- **rendering-strategies** — initial-HTML LCP visibility and SSR/RSC boundaries
- **mobile-friendly** — mobile-first parity and viewport hygiene
- **site-crawlability** — redirect chain cleanup and server error reduction
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) — CrUX URL-group monitoring
