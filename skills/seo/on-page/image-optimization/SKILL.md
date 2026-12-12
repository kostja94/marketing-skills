---
name: image-optimization
description: Audits and optimizes website images for Google Images, Discover, accessibility, and LCP/CLS performance using AVIF/WebP, srcset, fetchpriority, alt text, and image sitemaps. For full CWV tuning use core-web-vitals; for social design use visual-content.
metadata:
  version: 2.0.0
---

# Image optimization

> Read root `{project}.md` first if present to align with media CDN, framework image component, visual templates, and target channels.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| HTML image discovery, formats/compression, responsive `srcset`, alt text, captions, image sitemaps | **image-optimization** |
| Runtime LCP/INP/CLS measurement, TTFB, CrUX prioritization | **core-web-vitals** |
| `ImageObject` and entity `image` JSON-LD implementation | **schema-markup** |
| Social preview image specs (`og:image`, `twitter:image`) | **open-graph**, **twitter-cards** |
| XML sitemap index rules and submission | **xml-sitemap** |
| Multi-channel visual planning and social asset repurposing | **visual-content** |

Never rely on CSS `background-image` for indexable content images, never keyword-stuff `alt` attributes or add descriptive `alt` to purely decorative visuals, and never fabricate screenshots or metadata.

## Inputs, HTML discovery, and image sitemaps

- **HTML discovery**: Google indexes images from standard `<img src>` attributes (including inside `<picture>`), not CSS background images.
- **URL reuse**: Reference one stable canonical URL whenever the same image appears across pages to protect browser/CDN caching and crawl budget.
- **Image sitemaps**: Add `<image:loc>` entries (standalone or inside the page XML sitemap via **xml-sitemap**) when images load via JavaScript, live on external CDNs, or sit in large galleries crawlers might miss.

## Modern formats, responsive markup, and CWV loading

Google Images supports **AVIF, WebP, JPEG, PNG, GIF, SVG, and BMP**. Serve **AVIF** and **WebP** via `<picture>` (or CDN/framework image optimization) with matching extensions and a standard `<img src>` fallback so non-`srcset` crawlers can still fetch the image. Use `srcset`/`sizes` to avoid shipping desktop files to mobile viewports, declare explicit `width` and `height` (or CSS `aspect-ratio`) to prevent CLS, and keep Data URIs strictly for tiny inline icons.

```html
<picture>
  <source type="image/avif" srcset="/hero-800.avif 800w, /hero-1600.avif 1600w" sizes="(max-width: 768px) 100vw, 1200px">
  <source type="image/webp" srcset="/hero-800.webp 800w, /hero-1600.webp 1600w" sizes="(max-width: 768px) 100vw, 1200px">
  <img src="/hero-1600.webp" width="1600" height="900" fetchpriority="high" alt="Workflow dashboard comparing crawl errors by template">
</picture>
```

Never add `loading="lazy"` to above-the-fold hero/LCP images (`fetchpriority="high"` instead); apply `loading="lazy"` strictly to below-the-fold images.

## Alt text, filenames, captions, and SERP / Discover

- **Alt text**: Write concise, accurate descriptions tied to the surrounding section (avoid `"image of"` filler or keyword stuffing); use `alt=""` for purely decorative visuals, and `<title>` inside accessible inline `<svg>`.
- **Filenames & context**: Use short, lowercase, hyphen-separated filenames (localized on multi-language sites), place images beside matching copy, and add `<figcaption>` where editorial context helps extraction.
- **SERP thumbnails & Google Discover**: Align representative page visuals across JSON-LD (`primaryImageOfPage` / entity `image`) and `og:image`. For **Google Discover**, provide crisp, unwatermarked images at least **`1200px` wide** and enable **`max-image-preview:large`** (no minimum KB floor—keep files well-compressed).

## Verification and deliverable

Inspect initial server HTML for `<img src>` presence, confirm `width`/`height`, verify `fetchpriority="high"` (and no `loading="lazy"`) on the LCP image, and check transferred AVIF/WebP size in Chrome DevTools Network. Deliver findings separated into **observed** markup/network issues, **inferred** LCP/indexing impact, **proposed** template/asset fixes, and **unverified** CDN or Discover checks.

## Primary references

- [Google Search Central — Google Images SEO best practices](https://developers.google.com/search/docs/appearance/google-images)
- [Google Search Central — Image sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/image-sitemaps)
- [Google Search Central — Google Discover and your website](https://developers.google.com/search/docs/appearance/google-discover)

## Related Skills

- **core-web-vitals** — LCP, INP, and CLS measurement and runtime optimization
- **schema-markup** — `ImageObject` and entity image structured data
- **open-graph** — `og:image` specs for social link previews
- **twitter-cards** — `twitter:image` card formatting
- **xml-sitemap** — sitemap structure and image sitemap submission
- **visual-content** — cross-channel visual content planning and asset creation
