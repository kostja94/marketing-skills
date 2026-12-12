---
name: open-graph
description: "Audits and implements Open Graph metadata (og:title, og:type, og:image, og:url, og:description) for social link previews on Facebook, LinkedIn, and messaging apps. For full metadata lifecycle use page-metadata; for X cards use twitter-cards."
metadata:
  version: 2.0.0
---

# SEO On-Page: Open Graph

Owns Open Graph writing and implementation rules for social previews. **page-metadata** owns the full-page lifecycle and release verification.

## Scope and essential tags

Every shareable page requires the 4 **Open Graph Protocol required** properties (`og:title`, `og:type`, `og:image`, `og:url`), plus practically essential `og:description`:

```html
<meta property="og:title" content="Your Page Title">
<meta property="og:type" content="website">
<meta property="og:image" content="https://yourdomain.com/image.png">
<meta property="og:url" content="https://yourdomain.com/page">
<meta property="og:description" content="Your description">
```

| Tag | Requirement | Guideline |
|-----|-------------|-----------|
| **og:title** | Spec required | Concise and useful in a sharing context; same page identity as SEO title |
| **og:type** | Spec required | Core OGP types: `website`, `article`, `video.other` (`video.movie`, `video.episode`, `video.tv_show`), `profile` (`product` is a platform commerce extension) |
| **og:image** | Spec required | Absolute HTTPS URL; representative of the page; include dimensions when known |
| **og:url** | Spec required | Stable public page identity matching the canonical URL |
| **og:description** | Recommended | Accurate social summary; may differ from meta description without changing page identity |

## Recommended Additional Tags

| Tag | Purpose |
|-----|---------|
| **og:site_name** | Website name; displayed separately from title |
| **og:image:width** / **og:image:height** | Image dimensions (e.g., `1200x630` px) |
| **og:image:alt** | Alt text for accessibility |
| **og:locale** | Language/territory (e.g., `en_US`); for multilingual sites |

## Image Best Practices

| Item | Guideline |
|------|-----------|
| **Size** | Use a high-resolution image and verify the target platforms' current requirements; 1200×630 is a common cross-platform starting point |
| **Format** | Use a platform-supported web image format and verify the deployed response |
| **URL** | Absolute URL with `` `https://` ``; no relative paths |
| **Unique** | One unique image per page when possible |

## Common Mistakes

- Using relative image URLs instead of absolute https://
- Images too small or wrong aspect ratio
- Empty or placeholder values
- Missing og:url (canonical)
- Reusing a generic logo or unrelated image when a representative page image is available
- Copying SEO title/description mechanically when the share context needs different wording

## Implementation

### Next.js (App Router)

```tsx
export const metadata = {
  openGraph: {
    title: '...',
    description: '...',
    url: 'https://example.com/page',
    siteName: 'Example',
    images: [{ url: 'https://example.com/og.jpg', width: 1200, height: 630, alt: '...' }],
    locale: 'en_US',
    type: 'website',
  },
};
```

### HTML (generic)

```html
<meta property="og:title" content="Your Title">
<meta property="og:description" content="Your description">
<meta property="og:image" content="https://example.com/og.jpg">
<meta property="og:url" content="https://example.com/page">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Your Site">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Alt text">
```

## Testing

- **Facebook**: [Sharing Debugger](https://developers.facebook.com/tools/debug/)
- **LinkedIn**: [Post Inspector](https://www.linkedin.com/post-inspector/)

Preview services cache metadata. Test the deployed absolute URL and refresh the cache when supported. Also inspect the raw initial HTML; a client-only tag insertion may not be available to every scraper.

## Consistency boundary

Open Graph and SEO metadata may use different copy because search and social feeds are different contexts. They must still identify the same page, describe the same product or content, and avoid unsupported claims. Do not require string equality.

## Related Skills

- [Bricks](https://github.com/kostja94/bricks) (`social-share-generator`): Share buttons use OG tags for rich previews when users share; OG must be set for share buttons to show proper cards
- [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`): Use og:type `article` for article/post pages; article-specific tags (published_time, author)
- **page-metadata**: Full lifecycle, source-of-truth implementation, and production validation
- **title-tag**, **meta-description**: Search copy; may differ while preserving page identity
- **twitter-cards**: Twitter uses OG as fallback; add Twitter-specific tags for best results
- **canonical-tag**: og:url should match canonical URL
- [og-image-generator](https://github.com/kostja94/social-cards-skills/tree/main/og-image-generator) *(companion repo: `social-cards-skills`)*: Programmatic OG image generation — 6 visual styles (Terminal/CLI, Magazine Editorial, Swiss Minimal, Pixel Retro, Brutalist, Newspaper), Satori+resvg, Puppeteer, and AI image workflows. This skill covers how to SET the image tag; the companion skill covers how to CREATE the image.
