# JSON-LD Implementation Patterns

These snippets are illustrative representations, not mandatory field templates. Omit optional fields when real data is unavailable, and derive every value from the same canonical source that renders the visible page.

## 1. Shared Entity Constants and Core Graph (`Organization` + `WebSite`)

Keep `@id` values centralized so every template references the exact same entity URI. Ensure `Organization.url` points to the root site domain (not `/blog/`).

```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "Example",
      "url": "https://example.com",
      "logo": {
        "@type": "ImageObject",
        "url": "https://example.com/logo.png"
      },
      "sameAs": [
        "https://www.linkedin.com/company/example"
      ]
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com",
      "name": "Example",
      "inLanguage": "en-US",
      "publisher": { "@id": "https://example.com/#organization" }
    }
  ]
}
```

## 2. `BlogPosting` Linking Shared `@id`s

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "@id": "https://example.com/blog/example-post#article",
  "headline": "Example post title",
  "description": "Concise summary matching the article.",
  "image": "https://example.com/blog/example-post/cover.png",
  "datePublished": "2026-06-01T09:00:00Z",
  "dateModified": "2026-06-15T12:00:00Z",
  "inLanguage": "en-US",
  "author": { "@id": "https://example.com/author/jane-doe#person" },
  "publisher": { "@id": "https://example.com/#organization" },
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://example.com/blog/example-post"
  }
}
```

## 3. `ProfilePage` + `Person`

```json
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "@id": "https://example.com/author/jane-doe#profile",
  "url": "https://example.com/author/jane-doe",
  "mainEntity": {
    "@type": "Person",
    "@id": "https://example.com/author/jane-doe#person",
    "name": "Jane Doe",
    "url": "https://example.com/author/jane-doe",
    "worksFor": { "@id": "https://example.com/#organization" },
    "sameAs": ["https://www.linkedin.com/in/janedoe"]
  }
}
```

## 4. `BreadcrumbList`

Skip non-URL intermediate navigation labels (such as dropdown group headers with no landing page). Use absolute HTTP 200 URLs; the final item's `item` URL is optional per Google.

```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://example.com/" },
    { "@type": "ListItem", "position": 2, "name": "Guides", "item": "https://example.com/guides/" },
    { "@type": "ListItem", "position": 3, "name": "Current Guide", "item": "https://example.com/guides/current/" }
  ]
}
```

## 5. XSS-Safe Rendering (Next.js App Router and Generic HTML)

Always render JSON-LD inside `<script type="application/ld+json">` and escape `<` as `\u003c` so user/CMS strings cannot terminate the script tag. Never put JSON-LD in Next.js `metadata.other['script:ld+json']` (it outputs a `<meta>` tag ignored by crawlers).

```tsx
// Next.js App Router Server Component
export function JsonLd({ data }: { data: object | object[] | undefined }) {
  if (!data) return null;
  const items = (Array.isArray(data) ? data : [data]).filter(Boolean);
  if (items.length === 0) return null;

  return (
    <>
      {items.map((item, index) => (
        <script
          key={index}
          type="application/ld+json"
          dangerouslySetInnerHTML={{
            __html: JSON.stringify(item).replace(/</g, "\\u003c"),
          }}
        />
      ))}
    </>
  );
}
```

```html
<!-- Generic HTML -->
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "WebPage",
  "name": "..."
}
</script>
```

## 6. Build-Output / Initial-HTML Verification Pattern

When a build or preview server is available, verify serialized `<script type="application/ld+json">` blocks directly from the built HTML (not only React source):

```ts
// Extract all JSON-LD nodes from initial server HTML and assert cardinality + parity
const scripts = [...html.matchAll(/<script\b[^>]*type=["']application\/ld\+json["'][^>]*>([\s\S]*?)<\/script>/gi)];
const nodes = scripts.flatMap((m) => {
  const parsed = JSON.parse(m[1]!);
  return Array.isArray(parsed["@graph"]) ? parsed["@graph"] : Array.isArray(parsed) ? parsed : [parsed];
});
// Verify each expected @type appears once (no duplicate CMS/plugin injection) and matches source/DOM fields
```
