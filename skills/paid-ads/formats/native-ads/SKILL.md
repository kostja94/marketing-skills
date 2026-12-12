---
name: native-ads
description: Plans and optimizes native ad campaigns on content-recommendation networks like Taboola and Outbrain. Use for advertorial bridge pages, creative matrices, site-ID blocklisting, placement bidding, and FTC/ASA disclosure compliance.
metadata:
  version: 2.0.0
---

# Native ads

Content-recommendation native networks (such as Taboola and Teads, which Outbrain acquired and unified under the Teads brand in 2025) reach readers in an informational mindset rather than active shopping mode, requiring editorial creative matrices, compliant bridge pages, and strict publisher site-ID governance.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Native network setup, creative matrices, bridge/advertorial mechanics, site-ID blocklisting, placement bidding, disclosure compliance | **native-ads** |
| Cross-channel budget allocation and paid channel mix | **paid-ads-strategy** |
| Standard programmatic/banner display formats | **display-ads** |
| Headline hooks, angles, and advertorial copy craft | **copywriting** |
| Static visual asset production | **visual-content** |
| Dedicated bridge/advertorial and landing page construction | [Pagina](https://github.com/kostja94/pagina) |
| Conversion tracking, UTM attribution, and ROAS reporting | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`) |

Never modify live campaign budgets, bids, or publisher blocklists without authorization. Separate *observed network data* from *proposed changes*.

## Inputs and funnel fit

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project facts and record unknowns (target CPA/ROAS, target geos—especially US FTC vs. UK ASA/CMA—and whether a compliant editorial bridge page already exists).

Avoid hardcoding fixed CPC/CPM benchmarks or CTR promises; size daily test budgets from target CPA (e.g., around ~10× target CPA where feasible so conversion bidding exits learning).

## Creative matrix and advertorial bridge pages

- **Creative matrix**: pair 3–4 distinct headline angles (utility, curiosity gap, or case-study framing—headlines drive most click variance) × 3–4 clean editorial-style images. Avoid heavy text overlays, misleading clickbait, fake countdown urgency, or hard-sell display banners.
- **Bridge / advertorial pages**: cold native traffic sent directly to a rigid checkout or hard-sell page typically spikes bounce and risks network rejection. Route clicks to a transparent pre-sell advertorial, review, or case study that immediately validates and fulfills the headline hook above the fold before transitioning naturally to the offer CTA.

## Site-ID governance, placement bidding, and tracking

- **Learning protection**: start with conversion-focused automated bidding where tracking volume supports it and avoid aggressive bid or budget edits during the initial learning window (first few days or ~30–50 conversions). Do not block publisher sites on Day 1.
- **Publisher site-ID blocklisting and bid-by-placement**: audit performance by publisher Site ID. Down-bid or block Site IDs once spend reaches **2.5×–3× target CPA with zero conversions**, proactively exclude verified low-intent inventory (such as casual puzzle or kids' gaming placements), and raise site-level bid modifiers on consistently profitable publishers.
- **Tracking**: pair the ad network's pixel with server-to-server conversion postback and consistent UTMs (`utm_source`, `utm_medium=native`, `utm_campaign`, `utm_content`, plus publisher/site-ID macros) persisted to CRM/analytics.

## Compliance gate (FTC and UK ASA/CMA)

- **US (FTC Section 5 & Endorsement Guides)**: place clear and conspicuous upfront disclosure before engagement using unambiguous terms (`"Ad"`, `"#ad"`, `"Paid Advertisement"`, `"Sponsored by [Brand]"`—avoid vague labels like `"Collab"` or `"Partner"`).
- **UK (ASA CAP Code & CMA DMCC Act)**: apply the stricter rule—place unambiguous **`"Ad"`** or **`"#ad"`** at the very start before any fold or "read more" (standalone `"Sponsored"` is typically insufficient); ensure advertorial pages are visually distinguishable from independent journalism.
- Include accessible legal footer links (Privacy Policy, Terms, Contact, and applicable claim disclaimers) on every advertorial page, and enforce vertical-specific restrictions (health, finance, supplements).

## Pre-launch gate and deliverable

- **Pre-launch gate**: compliant disclosure placed above the fold for the strictest target market, legal footer links live, pixel/S2S conversion and Site-ID UTM macros verified, 3–4 × 3–4 creative matrix prepared, bridge page matches headline hook, and 2.5×–3× CPA Site-ID stop-loss rules defined.
- **Deliverable**: report scope and jurisdiction rules, creative angle matrix, bridge page outline, disclosure and legal checklist, site-ID blocklist/bid-modifier governance rules, and tracking spec (*observed* vs. *proposed*).

## Primary references

- [FTC: Native Advertising — A Guide for Businesses](https://www.ftc.gov/business-guidance/resources/native-advertising-guide-businesses)
- [FTC: Endorsement Guides](https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews)
- [UK ASA: Recognising Ads and Advertisement Features (CAP Code)](https://www.asa.org.uk/advice-online/recognising-ads-advertisement-features.html)

## Related Skills

- **paid-ads-strategy**: Cross-channel budget allocation and paid funnel mix
- **display-ads**: Standard display banner and programmatic formats
- **copywriting**: Native headline angles and advertorial storytelling
- **visual-content**: Editorial-style image selection and creative production
