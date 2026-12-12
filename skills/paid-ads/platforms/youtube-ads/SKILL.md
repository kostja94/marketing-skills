---
name: youtube-ads
description: Plans and audits YouTube Ads across In-Stream, In-Feed, Bumper, Shorts, and Demand Gen. Use when configuring video formats, ABCD creative, Enhanced Conversions, or placement exclusions. For Search or PMax use google-ads; for organic use youtube-seo.
metadata:
  version: 2.0.0
---

# Paid Ads: YouTube Ads

> Read root `{project}.md` first if present to align with campaign goals, conversion definitions, brand suitability tiers, and approved budgets before proposing YouTube Ads changes.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Video formats, Demand Gen, ABCD creative, suitability exclusions | **youtube-ads** |
| Google Search, Display, Shopping, and Performance Max | **google-ads** |
| Organic channel growth, video metadata, and search ranking | **youtube-seo** |
| Cross-channel budget allocation and paid media mix | **paid-ads-strategy** |
| Post-click destination pages and conversion UX | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| Sitewide analytics, UTM reconciliation, and attribution | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

- Do not cite static third-party CPM/CPV/ROAS benchmarks or fabricated lift numbers as expected results.
- Do not fabricate testimonials, ad-compliance approvals, or synthetic performance metrics.
- Do not mutate live Google Ads campaigns, budgets, bids, or billing settings without explicit user authorization and dry-run review.

## Campaign architecture and ad formats

- **Demand Gen (successor to Video Action Campaigns):** Legacy Video Action Campaigns (VAC) ceased new creation in April 2025, began auto-upgrading in July 2025, and completed forced migration by April 2026 (incompatible campaigns migrated paused). Build conversion-driven video under **Demand Gen**, pairing video and image/carousel assets across YouTube (including Shorts), Discover, and Gmail. Use Demand Gen's ad-group level channel controls when isolating **YouTube Shorts** (or In-Stream, In-Feed, Discover, and Gmail) into separate creative and bidding cells, and verify that legacy shared budgets, lead-form assets, and new-customer goals carried over if auditing a migrated campaign.
- **Format selection by objective:**
  - **Skippable In-Stream:** 12s+ video skippable after 5s; use for broad reach, consideration, or View-to-action setups with strong 5s hooks.
  - **Non-Skippable In-Stream:** Up to 15s (or 20s in select markets) non-skippable; use when guaranteed full-message delivery justifies higher CPM friction.
  - **Bumper:** 6s or shorter, non-skippable; use for high-frequency brand recall and sequential retargeting reinforcement.
  - **In-Feed Video:** Thumbnail plus headline/description on YouTube Search, Home, and Watch Next; use for active-intent discovery without interrupting playback.
  - **YouTube Shorts Ads:** Native `9:16` vertical video (up to 3 minutes total, with the first 60s playing natively in the swipe feed); avoid horizontal padding and place key visual cues inside mobile safe zones.

## ABCD creative and compliance

- Apply Google's **ABCD** structure across aspect ratios (`16:9` horizontal, `9:16` vertical, `1:1` square):
  - **Attention:** Hook within the first 2–3s on Shorts and before the 5s skip threshold on In-Stream using motion, tight framing, and audio cues.
  - **Branding:** Introduce brand marks, product-in-use, or sonic cues early and naturally rather than hiding logos until an end card.
  - **Connection:** Anchor on relatable user problems, clear demonstrations, or human emotion instead of feature lists alone.
  - **Direction:** Pair spoken audio CTAs with high-contrast visual end cards and deep-linked landing URLs.
- **Compliance and disclosures:** Verify destination pages match ad claims, enforce YouTube/Google Ads policies for regulated verticals (finance, healthcare, political), and disclose realistic altered or synthetic media when required by YouTube creator/advertiser rules.

## Measurement and brand suitability

- **Enhanced Conversions and Data Manager API (CAPI):** Configure **Google Consent Mode v2** (`ad_user_data`, `ad_personalization`) and CMP gating (EEA/GDPR/state privacy compliance) alongside unified **Enhanced Conversions** (combining Web and Leads) using SHA-256 hashed first-party identifiers (email, phone, address), Google tag / server-side GTM, and session attributes for cookieless resilience. For offline CRM milestones and server-side event ingestion, integrate via the **Google Data Manager API** (`events:ingest`) rather than legacy click-conversion upload endpoints, validating row-level diagnostics before enabling Smart Bidding optimization.
- **Brand suitability and placement exclusions:** Manage risk centrally in the Google Ads **Content Suitability** center using **Expanded**, **Standard** (default), or **Limited** inventory modes plus sensitive-category exclusions. Apply account-level placement exclusion lists (frequently refreshed) to block Made-for-Advertising (MFA) inventory, low-quality mobile apps, and irrelevant children's channels that generate accidental Shorts/mobile taps.

## Verification and deliverable

1. Inspect campaign/asset readiness via Google Ads UI exports or GAQL queries (`google-ads` CLI / API) before launch: confirm Demand Gen migration status, `9:16` + `16:9` asset coverage, Enhanced Conversions tag/API diagnostics, and Content Suitability inventory tier.
2. Deliver a structured plan or audit separating findings into **observed** (confirmed in account exports, tags, or root `{project}.md`), **inferred** (derived from asset specs or funnel structure), **proposed** (format mix, ABCD edits, exclusion updates), and **unverified** (metrics, CPA/ROAS targets, or tracking signals pending live data).

## Primary references

- [Google Ads Help: About Demand Gen campaigns](https://support.google.com/google-ads/answer/13695777)
- [Google Ads Help: About video ad formats](https://support.google.com/google-ads/answer/2375464)
- [Google Ads Help: About content exclusions for Video campaigns](https://support.google.com/google-ads/answer/7515513)
- [Google Developers: Data Manager API](https://developers.google.com/data-manager/api)
- [Google Ads API: Enhanced Conversions](https://developers.google.com/google-ads/api/docs/conversions/enhanced-conversions)

## Related Skills

- **google-ads**: Search, Display, Shopping, Performance Max, and account-wide Google Ads governance
- **youtube-seo**: Organic YouTube channel optimization, titles, chapters, and search discoverability
- **video-marketing**: Cross-channel video scripting, hook design, and production planning
- **ctv-ads**: Connected TV and living-room streaming video buying outside standard YouTube feeds
- **paid-ads-strategy**: Channel selection, funnel budgeting, and cross-platform paid media architecture
