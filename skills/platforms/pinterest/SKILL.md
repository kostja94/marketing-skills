---
name: pinterest-posts
description: "Creates and optimizes organic Pinterest Pins, board taxonomy, Rich Pin metadata readiness, and seasonal schedules for visual search. For asset specs use visual-content; for paid Promoted Pins and channel mix use paid-ads-strategy or display-ads."
metadata:
  version: 2.0.0
---

# Pinterest Posts

> Read root `{project}.md` first if present to align with brand voice, target audience, product catalog, and claimed domain metadata.

## Scope and boundaries

| Concern | Owner | Notes |
|---|---|---|
| Organic Pin copy, keywords, board taxonomy | **pinterest-posts** | Titles, descriptions, alt text, board/section mapping, seasonal timing |
| Visual asset design and cross-channel specs | **visual-content** | Multi-platform sizing, layout templates, asset production |
| HTML `og:` and structured data for Rich Pins | **open-graph**, **schema-markup** | Page-level Product, Recipe, and Article metadata tags |
| Paid Promoted Pins, shopping campaigns & cross-channel ad mix | **paid-ads-strategy**, **display-ads** | Ad spend, bidding, targeting, and campaign budgets |
| OG link-preview images (`1200x630`) | [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`og-image-generator`) | Standard link cards (separate from `2:3` vertical Pin creatives) |
| Pin traffic attribution and analytics | [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) | Referral measurement and conversion tracking |

- Never invent conversion lifts, CTR percentages, CPC figures, or unverified third-party benchmarks as guarantees.
- Never fabricate customer reviews, testimonials, product claims, or misleading synthetic product visuals.
- Never publish live Pins, modify boards via API, or alter paid campaign budgets without explicit user approval.

## Visual search, Pin copy, and board taxonomy

Pinterest operates as a visual search engine where long-tail queries, image semantics, and board context drive distribution:
- **Pin title**: Up to 100 characters; front-load the primary search phrase in the first 40 characters so mobile grid feeds do not truncate the core topic.
- **Pin description**: Write natural, descriptive copy (up to 500-800 characters depending on surface) combining the primary long-tail keyword, 2-3 related terms, and a clear action prompt; avoid hashtag stuffing.
- **Alt text**: Provide concise descriptive alt text aligned with both the visible image subject and target search intent.
- **Board taxonomy**: Map each Pin to tightly themed, keyword-named boards and board sections (`/boards/{board_id}/sections`). The first board where a Pin is saved establishes strong topical context; avoid catch-all boards.

## Creative formats, Rich Pins, and seasonal cadence

- **Formats and safe zones**: Default to vertical `2:3` (`1000x1500` px, JPEG or PNG) for standard image Pins; overly tall ratios risk feed cropping. For Video and multi-page Pin formats (which absorbed legacy Idea Pins), use `9:16` (`1080x1920` px) or `2:3` MP4/MOV/M4V and keep titles, logos, and CTAs clear of top/bottom UI overlays.
- **Fresh Pin discipline**: Prioritize new creative + URL combinations and steady publishing cadences over bulk-repinning identical URLs/images, which can trigger spam filtering.
- **Rich Pins**: Product, Recipe, and Article Rich Pins sync automatically from a claimed domain via **open-graph** and **schema-markup** `<head>` tags. The legacy manual Rich Pin Validator workflow is deprecated; for dynamic e-commerce inventory feeds, pair domain markup with Catalogs API feeds (`/v5/catalogs`).
- **Seasonal lead times**: Users plan events and purchases 30-90 days ahead. Publish seasonal Pins ahead of peak demand and validate timing windows with Pinterest Trends and Pinterest Predicts rather than fixed rules of thumb.

## API v5 automation and 2025-2026 compliance

- **Pinterest API v5**: Organic publishing uses `POST /v5/pins` and `/v5/boards` with OAuth 2.0 scopes (`pins:read`, `pins:write`, `boards:read`, `boards:write`). New apps start in Trial Access (sandboxed visibility) until approved for Standard Access, and newer apps face stricter pinner data access scoping (`PINNER_DATA_ACCESS_DENIED` on unauthorized third-party pinner endpoints). Separate ad-only creatives onto protected ad-only boards.
- **AI-modified disclosures**: Pinterest detects generative/edited media via C2PA/IPTC metadata and classifiers, applying an `AI modified` label. Disclose synthetic media accurately via the native toggle, and never use photorealistic AI edits to misrepresent real product performance or appearance.
- **Paid partnerships and affiliates**: Sponsored or gifted Pins must use Pinterest's native Paid Partnership approval tag plus clear upfront commercial disclosure (`#ad` or equivalent) meeting FTC and EEA rules. Affiliate links must follow platform moderation and direct-destination rules.

## Verification and deliverable

Before finalizing a Pin plan or API payload:
1. Check title length (`<= 100` chars, primary keyword within first 40 chars), description readability, alt text, and target board/section specificity.
2. Confirm creative aspect ratio (`2:3` image or `9:16`/`2:3` video), safe-zone clearance, and whether Rich Pin markup (`og:` / JSON-LD) exists on the destination URL.
3. Verify disclosure flags (Paid Partnership tag, affiliate disclosure, AI-modified declaration) before any live publish.

Present outputs clearly separated into: **observed** (existing site metadata, creative specs, or account/board structure inspected), **inferred** (search intent and board-fit conclusions), **proposed** (Pin titles, descriptions, alt text, board mapping, and seasonal schedule), and **unverified** (untested Trend search volumes, uninspected landing-page markup, or pending API/access approvals).

## Primary references

- [Pinterest Business Hub](https://business.pinterest.com/)
- [Pinterest API v5 Documentation](https://developers.pinterest.com/docs/api/v5/)
- [Pinterest Help Center](https://help.pinterest.com/)
- [Pinterest Predicts](https://www.pinterestpredicts.com/)

## Related Skills

- **visual-content**: Cross-channel creative sizing and visual asset production
- **open-graph**: Website `og:` metadata tags required for Rich Pin syncing
- **schema-markup**: Structured JSON-LD Product, Recipe, and Article data for Rich Pins
- **keyword-research**: Search demand discovery to feed Pin titles and board taxonomy
- **paid-ads-strategy**, **display-ads**: Cross-channel paid strategy, Promoted Pins, and shopping campaigns
- [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`og-image-generator`): `1200x630` link-preview card generation
