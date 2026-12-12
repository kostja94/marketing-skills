---
name: video-optimization
description: Audits and optimizes website video discovery, watch pages, VideoObject schema, Key Moments, video previews, and video sitemaps. For YouTube channel SEO use youtube-seo; for creative planning use video-marketing; for JSON-LD setup use schema-markup.
metadata:
  version: 2.0.0
---

# Video optimization

> Read root `{project}.md` first if present to align with video hosting/CDN, dedicated watch routes, YouTube channel presence, and priority landing pages.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| On-site video HTML discovery, Watch Page eligibility, `VideoObject`, Key Moments, video sitemaps | **video-optimization** |
| YouTube channel growth, descriptions, playlists, YouTube Search optimization | **youtube-seo** |
| Video content strategy, formats, script/production planning | **video-marketing** |
| XSS-safe JSON-LD emission, `@id` graph alignment, build parity | **schema-markup** |
| Sitemap index structure and URL submission rules | **xml-sitemap** |
| Video search appearance and GSC Video indexing reporting | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) |

Never convert supplementary blog embeds into artificial Watch Pages solely to clear GSC notices, never use `data:` URLs for video sources, and never fabricate durations, dates, or view metrics.

## Inputs, Watch Page policy, and GSC triage

Google indexes videos into Video Mode and video rich results **only when the video is the primary focus of a dedicated Watch Page** (rendered prominently above the fold). Supplementary videos embedded inside articles, product detail pages, or multi-video category grids commonly report **"Video isn't on a watch page"** in GSC Video Indexing—treat that as expected behavior, not a technical defect, unless the URL is intentionally designed as a standalone video destination.

## HTML discovery, stable URLs, and thumbnails

- **Standard HTML embeds**: Expose videos in initial server HTML using `<video>`, `<iframe>`, or `<embed>` tags without requiring click/swipe interactions or URL `#` fragments to mount the player.
- **Stable URLs & thumbnails**: Serve `contentUrl`, `embedUrl`, and `thumbnailUrl` from non-expiring URLs (avoid short-TTL signed links that fail on recrawl). Keep the identical crawlable thumbnail URL (`>=60×30px`, opaque, supported image format) consistent across `<video poster>`, `VideoObject`, Open Graph (`og:image`), and video sitemaps.
- **Video sitemaps**: Publish a `<video:video>` sitemap extension (paired with **xml-sitemap**) for large catalogs or JS-mounted players, ensuring sitemap titles, descriptions, and thumbnails match visible copy and schema.

## VideoObject schema, Key Moments, and controls

- **VideoObject essentials**: Populate `name`, `thumbnailUrl`, and **`uploadDate`** (ISO 8601 with timezone), alongside `description`, ISO 8601 **`duration`** (e.g., `PT2M15S`), and stable **`contentUrl`** / **`embedUrl`** (hand JSON-LD templates and escaping to **schema-markup**).
- **Key Moments & previews**: Provide explicit chapter timestamps via `Clip` markup or URL timestamp templates via `SeekToAction` (for YouTube embeds, add description timestamps via **youtube-seo**). Enable video previews and auto-detected key moments by letting Googlebot fetch `contentUrl` bytes; cap preview duration with `max-video-preview` robots meta or suppress via `nosnippet`.
- **Live, expiration, and geo controls**: Add **`BroadcastEvent`** (`isLiveBroadcast`) for live streams (`LIVE` badge eligibility and Google Indexing API eligibility via **indexing**); retire expired videos via `404`/`noindex` or `expires` / `<video:expiration_date>`; restrict regions via `regionsAllowed` / `ineligibleRegion`.

## Verification and deliverable

Inspect initial server HTML for `<video>`/`<iframe>` presence, validate `VideoObject` in Rich Results Test, confirm `200 OK` crawlability on `thumbnailUrl` and `contentUrl` (unblocked in `robots.txt` and without auth gates), and cross-check GSC **Video indexing**. Deliver findings separated into **observed** embed/schema/GSC states, **inferred** watch-page eligibility, **proposed** fixes, and **unverified** CDN or post-recrawl checks.

## Primary references

- [Google Search Central — Video SEO best practices](https://developers.google.com/search/docs/appearance/video)
- [Google Search Central — Video (`VideoObject`) structured data](https://developers.google.com/search/docs/appearance/structured-data/video)
- [Google Search Central — Video sitemaps](https://developers.google.com/search/docs/crawling-indexing/sitemaps/video-sitemaps)

## Related Skills

- **youtube-seo** — YouTube search, metadata, and chapter optimization
- **video-marketing** — video format strategy and editorial planning
- **schema-markup** — `VideoObject` and `BroadcastEvent` JSON-LD implementation
- **indexing** — `BroadcastEvent` livestream Indexing API eligibility and `noindex` cleanup
- **xml-sitemap** — sitemap index and `<video:video>` extension setup
- **serp-features** — video feature evaluation across SERP layouts
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`) — GSC Video indexing and enhancement monitoring
