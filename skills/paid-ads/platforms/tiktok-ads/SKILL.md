---
name: tiktok-ads
description: Plans and optimizes TikTok Ads using Spark Ads, Smart+, GMV Max, Commercial Music Library compliance, and Pixel + Events API deduplication. For organic posts use tiktok-captions; for channel mix use paid-ads-strategy; for creators use influencer-marketing.
metadata:
  version: 2.0.0
---

# TikTok Ads

> Read root `{project}.md` first if present to align with target markets, product trust tier, creative capacity, TikTok Shop status, and unit economics.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Campaign setup, Spark Ads, Smart+/GMV Max, targeting, Pixel + Events API | **tiktok-ads** |
| Organic TikTok hooks, captions, posting rhythm | **tiktok-captions** |
| Cross-channel budget allocation and funnel role | **paid-ads-strategy** |
| Creator sourcing, contracting, and matrix UGC operations | **influencer-marketing** |
| Dedicated post-click landing pages for website conversion flows | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| Cross-channel attribution, UTMs, and ROAS measurement | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

Never run unlicensed personal-account trending audio in paid ads (use Commercial Music Library tracks only), never boost creator posts without explicit authorization/whitelisting or omit Commercial Content Disclosure and required AIGC labels, and never change live budgets or bids without explicit approval.

## Inputs and campaign architecture

Confirm primary conversion goal (Web conversions, Lead Gen Forms, App installs, or TikTok Shop) and Business Center / Ads Manager readiness. Use **Manual Ad Groups** to isolate early creative/hook tests, and shift to **Smart+ Campaigns** (or **Product / LIVE GMV Max** for TikTok Shop) once conversion volume is stable. Respect the **Learning Phase**—avoid frequent large budget, bid, or targeting edits before conversion signals stabilize. For TikTok Shop **GMV Max**, evaluate true contribution margin (net of creator commissions, shipping subsidies, and return rates) rather than headline platform ROAS alone.

## Creative velocity, Spark Ads, and compliance

- **Organic-to-paid workflow**: Validate native hooks organically first, then amplify winning creator posts via **Spark Ads** (using creator-issued Video Authorization Codes / whitelisting) so engagement, comments, and followers accumulate on the original post.
- **Creative testing & trust tiers**: Produce 9:16 sound-on vertical video with captions and a **3-second hook variant matrix** to counter fast creative fatigue. Simple visual-demo items tolerate rapid hook variations, while higher-trust or higher-AOV categories depend on authentic human proof to lift post-click conversion.
- **Audio & disclosure compliance**: Clear all ad audio via the **Commercial Music Library (CML)**, enable TikTok's **Commercial Content Disclosure** on paid partnerships, and apply synthetic/AI-generated media labels where applicable.

## Targeting, placements, and Pixel + Events API

Start with broad algorithmic targeting (letting creative filter intent) alongside first-party Custom Audiences and retargeting. Explicitly audit **Global App Bundle (Pangle)** and **Search Ads Toggle** placement switches to prevent off-feed low-intent spend leakage, and declare TikTok **Special Ad Categories** (**Housing**, **Employment**, **Credit**) whenever applicable. Pair **TikTok Pixel** with server-side **Events API** passing a shared **`event_id`** for deduplication, enable **Pixel Consent Mode** and **Limited Data Use (LDU)** gated by CMP consent (GDPR/CCPA/state privacy compliance) before transmitting Advanced Matching (`ttclid` plus hashed identifiers), configure MMP/SKAN for app campaigns, and enforce consistent UTMs.

## Verification and deliverable

Pre-launch gate: confirm CML audio clearance, Spark Ads authorization codes and disclosures, Pixel + Events API deduplication in Test Events, Pangle/Search placement settings, and multiple 3-second hook variants. Deliver findings separated into **observed** account/tracking states, **inferred** fatigue or attribution gaps, **proposed** structure/creative/tracking fixes, and **unverified** live auction or Shop margin data.

## Primary references

- [TikTok Business Help Center: Spark Ads](https://ads.tiktok.com/help/article/spark-ads)
- [TikTok Business Help Center: Smart+ Campaigns](https://ads.tiktok.com/help/article/about-smart-plus-campaigns)
- [TikTok Business Help Center: Events API & Deduplication](https://ads.tiktok.com/help/article/events-api)
- [TikTok Business Help Center: Commercial Music Library](https://ads.tiktok.com/help/article/commercial-music-library)
- [TikTok Business Help Center: Commercial Content Disclosure](https://ads.tiktok.com/resources/help/article/about-the-content-disclosure-setting-for-creators)

## Related Skills

- **tiktok-captions** — organic TikTok content, hooks, and Spark Ads source posts
- **paid-ads-strategy** — cross-platform budget allocation and testing roadmap
- **creator-program** — ambassador sourcing, Spark Ads licensing terms, and disclosure governance
- **influencer-marketing** — creator campaign strategy, vetting, and partnership compliance
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) — post-click web conversion landing pages
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) — attribution, UTMs, and blended ROAS
