---
name: meta-ads
description: Audits, structures, and optimizes Meta (Facebook and Instagram) Ads campaigns. Use for ODAX objectives, Advantage+ Sales or Leads, creative diversification, Pixel plus CAPI deduplication, EMQ, and compliance. For channel mix use paid-ads-strategy.
metadata:
  version: 2.0.0
---

# Meta Ads

Meta Ads excels at demand creation and creative-led acquisition; performance relies on consolidated learning volume, genuine creative diversification, and clean Pixel plus Conversions API signals.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Meta Ads account architecture, ODAX/Advantage+ setup, creative diversity, CAPI deduplication, EMQ, compliance | **meta-ads** |
| Cross-channel budget allocation, channel mix, unit economics | **paid-ads-strategy** |
| Ad copywriting frameworks and hook angles | **copywriting** |
| Static visual and short-form video execution | **visual-content**, **video-marketing** |
| Dedicated app install campaign specifics | **app-ads** |
| Dedicated paid landing page construction | **Pagina** |
| Conversion tracking, GA4 reconciliation, ROAS reporting | **Open Analytics** (`analytics-tracking`, `traffic-analysis`) |

Never modify live budgets, bids, audiences, or conversion configs without authorization. Separate *observed account data*, *inferred hypotheses*, and *proposed changes*.

## Inputs and ODAX objectives

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project facts and record unknowns (target CPA/ROAS or break-even margin, attribution window—never compare Meta-reported ROAS directly against other platforms without aligning windows—and Special Ad Category applicability).

Select from Meta's six **ODAX (Outcome-Driven Ad Experiences)** objectives: `Awareness`, `Traffic`, `Engagement`, `Leads`, `App Promotion`, or `Sales`.

## Account structure, Advantage+, and targeting

- **Consolidate for learning**: structure campaigns around one objective and consolidate ad sets so each reaches the learning threshold (~50+ conversion events per ad set per week); avoid fragmented micro-ad sets or frequent disruptive edits during learning.
- **Advantage+ and broad defaults**: prefer **Advantage+ Sales / Leads / App** setups, Advantage+ Placements, and broad targeting (or Advantage+ Audience) unless compliance or unit economics require tighter constraints.
- **Naming**: `META_[Objective]_[Audience]_[Offer]_[Geo]`.
- **Exclusions and lead quality**: intentionally exclude existing customers or recent converters (or apply existing-customer budget caps). For **Leads**, feed qualified CRM/offline conversions (SQLs or closed sales) back via CAPI so delivery optimizes for revenue quality rather than low-intent spam form fills.

## Creative diversification (Andromeda)

- **No legacy text-overlay cap**: Meta retired the `<20%` image text rule; do not enforce it as a hard limit—focus on mobile legibility and clarity instead.
- **Creative is the primary targeting lever**: under Meta's Andromeda retrieval system, near-duplicate variations (color swaps or minor headline tweaks) group together and cannibalize each other. Build true diversification across **distinct psychological concepts** (Problem-First, Social Proof/UGC, Founder/Authority, Product/Process Demo) × **native formats** (9:16 Reels/Stories video with a strong 0–3s hook, static images, carousels).
- **Enhancement audits and fatigue**: audit **Advantage+ Creative Enhancements** so automated overlays or crops do not obscure core visuals or claims; monitor frequency and refresh concepts before CPA degrades.

## Tracking, CAPI deduplication, EMQ, and compliance

- **Hybrid Pixel + CAPI with `event_id` deduplication**: run browser Pixel and server CAPI together, passing the exact same `event_id` and `event_name` within Meta's 48-hour deduplication window. Verify healthy deduplication in **Events Manager → Event Deduplication** to avoid double-counted conversions and inflated ROAS.
- **Event Match Quality (EMQ)**: target strong EMQ (aim for ~8.0+ on `Purchase` and `Lead`) by sending normalized **SHA-256 hashed** customer parameters (`em`, E.164 `ph`, `fn`, `ln`, `external_id`) alongside first-party `fbp` and `fbc` (parsed from `fbclid`), preferring a custom first-party subdomain for server-side tagging.
- **UTM governance and mobile trade-offs**: include consistent `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content`, persisting `first_touch_utm_*` to user/CRM records at signup. For iOS apps post-ATT, weigh SKAdNetwork/AEM signal constraints against Web-to-App landing funnels with full UTM + CAPI measurement.
- **Compliance**: declare **Special Ad Categories** (**Financial products and services**—covering credit, loans, banking, investments, and insurance as expanded in Jan 2025—plus **Employment**, **Housing**, and **Social issues, elections or politics**) whenever applicable and respect their targeting/data restrictions. Enforce **Health & Wellness** sensitive-category Pixel/CAPI data-source restrictions (which prohibit sharing protected health/medical event parameters), configure **Limited Data Use (LDU)** where required, and gate CAPI payloads behind CMP consent—server-side tracking does not exempt from GDPR, CCPA/CPRA, or state privacy laws.

## Pre-launch gate and deliverable

- **Pre-launch gate**: hybrid Pixel + CAPI verified with `event_id` deduplication, EMQ checked on primary conversion events, Special Ad Categories / LDU / CMP consent confirmed, UTM persistence verified, consolidated ODAX structure with exclusions set, and diversified creative matrix audited across placements.
- **Deliverable**: report scope and constraints, ODAX campaign/ad-set plan, creative diversification matrix (Concept × Format × Hypothesis), tracking/CAPI/EMQ and compliance checklist, and review/kill/refresh criteria (*observed* vs. *proposed*).

## Primary references

- [Meta: Conversions API](https://developers.facebook.com/docs/marketing-api/conversions-api)
- [Meta: Deduplicate Pixel and CAPI events](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events)
- [Meta: About Event Match Quality](https://www.facebook.com/business/help/765081237991954)
- [Meta: ODAX campaign objectives](https://www.facebook.com/business/help/1438417719786914)
- [Meta: Special Ad Categories](https://www.facebook.com/business/help/298000447747885)

## Related Skills

- **paid-ads-strategy**: Cross-channel budget allocation, channel mix, and unit economics
- **copywriting**: Ad messaging frameworks, hooks, and objection handling
- **visual-content**: Static ad visual production and layout
- **video-marketing**: Short-form video structure and hooks
- **app-ads**: App install campaign mechanics and SKAdNetwork trade-offs
