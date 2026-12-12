# XML Sitemap Implementation and Diagnostics

## 1. Minimal Valid XML Patterns

Omit `<lastmod>` when no reliable substantive-change date exists. `<changefreq>` and `<priority>` are omitted below because Google ignores both.

### Single Sitemap (`<urlset>`)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://example.com/</loc>
    <lastmod>2026-06-15</lastmod>
  </url>
  <url>
    <loc>https://example.com/guides/getting-started</loc>
    <lastmod>2026-06-10</lastmod>
  </url>
</urlset>
```

### Sitemap Index (`<sitemapindex>`)

Use when total URLs exceed 50,000, uncompressed size exceeds 50 MB, or grouping by page family/locale helps monitoring.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <sitemap>
    <loc>https://example.com/pages-sitemap.xml</loc>
    <lastmod>2026-06-15</lastmod>
  </sitemap>
  <sitemap>
    <loc>https://example.com/blog-sitemap.xml</loc>
    <lastmod>2026-06-14</lastmod>
  </sitemap>
</sitemapindex>
```

### Multilingual Sitemap (`xhtml:link` Alternates)

Include only locales where the page actually exists. List all reciprocal alternates including self and `x-default`.

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url>
    <loc>https://example.com/page</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://example.com/page" />
    <xhtml:link rel="alternate" hreflang="zh" href="https://example.com/zh/page" />
    <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/page" />
  </url>
  <url>
    <loc>https://example.com/zh/page</loc>
    <xhtml:link rel="alternate" hreflang="en" href="https://example.com/page" />
    <xhtml:link rel="alternate" hreflang="zh" href="https://example.com/zh/page" />
    <xhtml:link rel="alternate" hreflang="x-default" href="https://example.com/page" />
  </url>
</urlset>
```

## 2. Framework Implementation and Route Exclusion

Keep sitemap paths out of i18n redirects, geo-redirects, and catch-all route matchers.

| Stack | Generator Entry | Route Exclusion / Middleware Note |
|---|---|---|
| **Next.js App Router** | `app/sitemap.ts` (`MetadataRoute.Sitemap` / `generateSitemaps`) or `app/sitemap.xml/route.ts` | Exclude `sitemap`, `sitemap-index`, `robots.txt`, and `.*\\..*` in `middleware.ts` (Next.js 15) or `proxy.ts` (Next.js 16+) `matcher`: `'/((?!api\|_next\|_vercel\|sitemap\|sitemap-index\|robots\\.txt\|.*\\..*).*)'` |
| **Next.js Pages Router** | `pages/sitemap.xml.ts` (`getServerSideProps` returning `text/xml` / `application/xml`) | Exclude `/sitemap*.xml` from custom redirects or i18n rewrites |
| **Nuxt / Nitro** | `server/routes/sitemap.xml.ts` or `@nuxtjs/sitemap` | Exclude `/^\/sitemap.*\.xml$/` in i18n config so catch-all `pages/[...slug].vue` does not intercept |
| **Astro / Static** | `@astrojs/sitemap` or `src/pages/sitemap-index.xml.ts` | Ensure static hosting rewrite/SPA fallback rules do not serve `index.html` for `*.xml` |

## 3. Diagnosing HTTP 200 Returning HTML Instead of XML

When `/sitemap.xml` returns `HTTP 200` with `Content-Type: text/html` (usually serving the homepage or an SPA shell), crawlers silently fail to parse it—worse than a visible 404.

**Common causes**:
- Catch-all routes (`pages/[...slug].vue`, Next.js `[[...slug]]`) matching before the sitemap handler
- i18n middleware or geo-redirect rules rewriting `/sitemap.xml` to `/{locale}/sitemap.xml`
- CDN/WAF challenges or edge rewrite rules serving HTML or stripping XML `Content-Type`

**Diagnostic commands**:

```bash
curl -I https://example.com/sitemap.xml
curl -A "Googlebot" -I https://example.com/sitemap.xml
curl -s https://example.com/sitemap.xml | head -5
```

**Expected output**: `HTTP/2 200`, `content-type: application/xml` (or `text/xml`), and opening `<?xml` / `<urlset` / `<sitemapindex>` element.

## 4. URL Eligibility Audit Checklist

For each sampled or listed `<loc>` URL (after normalizing host, casing, and trailing slash):
- Appears in **only one** sub-sitemap (no intra-file or cross-file duplicates)
- Returns **HTTP 200** on the first hop (no 301/302 chain, 404, or 5xx)
- Renders real page content (not an empty SPA shell or homepage fallback)
- Allows indexing (no `noindex` meta/header; not blocked by `robots.txt`)
- Matches self-canonical (or points solely to the chosen canonical URL)
- `<lastmod>` reflects real substantive edits only; omitted if unknown
