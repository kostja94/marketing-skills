---
name: visual-content
description: Plan cross-channel visual systems—UI annotations, comparison diagrams, carousels, aspect ratios, and safe zones—for web, social, and email. For web image SEO, use image-optimization; for link-preview rendering, use Social Cards Skills.
metadata:
  version: 2.0.0
---

# Visual Content

> Read root `{project}.md` first if present to align with brand palette, typography, product UI conventions, and channel priorities.

## Scope and boundaries

| Concern | Primary Owner |
|---------|---------------|
| Cross-channel visual systems, UI annotations, comparison diagrams, carousels, ratios, safe zones | **visual-content** |
| Web image SEO (`alt` optimization, WebP/AVIF, `srcset`, LCP, lazy loading) | **image-optimization** |
| Link-preview HTML meta tags (`og:image`, `twitter:image`) | **open-graph**, **twitter-cards** |
| Programmatic link-preview card image rendering (1200x630 / 1200x675) | [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`og-image-generator`, `twitter-card-image-generator`) |
| Page hero, carousel, grid, and comparison table UI components | [Bricks](https://github.com/kostja94/bricks) (`hero-generator`, `carousel`, `comparison-table-generator`, `grid`) |
| Brand palette, typography, and visual identity tokens | **brand-visual-generator** |

- Never cite unverified static engagement lifts, click multipliers, or pricing estimates as guarantees.
- Never fabricate product screenshots, synthetic performance numbers, customer logos, or review graphics.
- Never overwrite production CMS/CDN assets or publish live paid-spend creatives without explicit authorization.

## Cross-Channel Visual System and Repurposing

Design one master source at the highest needed resolution with layered vector/text sources, then export channel-specific crops around a centered focal area.

- **Annotated UI screenshots**: Capture at 2x DPI, redact sensitive data, limit callouts to 1-3 numbered focal markers, and keep explanatory copy in surrounding text rather than dense embedded paragraphs.
- **Comparison diagrams and infographics**: Structure into scannable 2-4 column matrices or directional flows with clear legends; slice multi-panel diagrams into sequential carousel frames for social feeds.
- **Social carousels**: Lead with a high-contrast hook slide, limit each frame to one core point, and close with an explicit next-step frame.
- **Email graphics**: Keep inline assets lightweight and avoid placing essential offer copy solely inside images where clients block image loading by default.

## 2025-2026 Aspect Ratios and Safe Zones

| Channel / Format | Ratio & Target Size | Safe-Zone Guidance |
|------------------|---------------------|--------------------|
| **Meta / Instagram Feed** | `4:5` (1080x1350; 1440x1800 ads) or `1:1` (1080x1080) | Center critical text and logos inside both the `4:5` feed frame and `3:4` (`1012x1350`) Instagram profile grid safe zones (do not rely on legacy `1:1` grid crops alone). |
| **Stories / Reels (`9:16`)** | `9:16` (1080x1920) | Reserve ~250px top, ~640px bottom, and ~65px sides clear of overlays, captions, and CTAs. |
| **LinkedIn Feed & Carousels** | `1.91:1` (1200x627), `1:1` (1200x1200), `4:5` (1080x1350) | Use `1:1` or `4:5` PDF document slides for carousels; keep banner text inside the center 60%. |
| **Pinterest Pins** | `2:3` (1000x1500) standard; `9:16` (1080x1920) video | Avoid exceeding `1:2.1` height cutoff; leave ~270px top and ~790px bottom clear on `9:16`. |
| **X & Open Graph Previews** | `16:9` (1200x675) / `2:1` (1200x600); OG `1.91:1` (1200x630) | Center key labels inside an inner margin to survive mobile feed rounding and edge crops. |

## Accessibility and Provenance Compliance

- **WCAG 2.2 visual standards**: Maintain >= 4.5:1 contrast for normal text and >= 3:1 for large text (18pt or 14pt bold) per SC 1.4.3, >= 3:1 for essential icons and UI borders per SC 1.4.11, prefer live HTML text over images of text on web pages per SC 1.4.5, and specify `alt` text for informative assets (`alt=""` for decorative graphics) per SC 1.1.1.
- **AI provenance and disclosure**: Preserve C2PA Content Credentials (`digitalSourceType` and edit assertions) rather than stripping provenance metadata on AI-generated or AI-edited photorealistic visuals, and apply required platform disclosures (such as Meta AI Info labels) to comply with platform distribution rules and applicable transparency mandates.

## Verification and deliverable

- Inspect exported dimensions, aspect ratio, file size, contrast ratios, and safe-zone overlays across mobile and desktop crops:
  `python -c "from PIL import Image; im=Image.open('asset.png'); print(im.size, im.format)"`
- Report deliverables clearly separated into **observed** (inspected asset dimensions, contrast checks, and rendered crops), **inferred** (repurposing suitability across channels), **proposed** (new diagrams, annotations, or crop templates), and **unverified** (live feed CTR or post-publish rendering not yet tested).

## Primary references

- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- [C2PA Content Credentials](https://c2pa.org/)
- [Google Search Central: Image Best Practices](https://developers.google.com/search/docs/appearance/google-images)
- [The Open Graph Protocol](https://ogp.me/)
- [Meta for Developers: Sharing for Webmasters](https://developers.facebook.com/docs/sharing/webmasters/)

## Related Skills

- **image-optimization**: Technical web image SEO, compression, responsive `srcset`, and LCP delivery.
- **brand-visual-generator**: Brand palette, typography, and visual style tokens.
- **open-graph**: HTML Open Graph meta tags for link sharing previews.
- **twitter-cards**: X card metadata tags and fallback configuration.
- **linkedin-posts**, **pinterest-posts**: Channel-specific post formatting and distribution.
- [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`og-image-generator`, `twitter-card-image-generator`): Programmatic link-preview image rendering.
