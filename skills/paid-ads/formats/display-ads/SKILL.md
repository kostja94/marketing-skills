---
name: display-ads
description: Guides Google Display Network and Demand Gen execution, covering responsive display specs, placement/app/MFA exclusions, frequency capping, and view-through attribution. Use when building or auditing display campaigns; for channel mix, use paid-ads-strategy.
metadata:
  version: 2.0.0
---

# Paid Ads: Display & Demand Gen

> Read `.context/{project}.md` first if present to align with brand guidelines, conversion definitions, and account safety rules.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Display & Demand Gen visual specs, exclusions, frequency caps, VTC hygiene | **display-ads** |
| Cross-channel budget allocation and funnel role | **paid-ads-strategy** |
| Google Ads account structure, Search, and Performance Max | **google-ads** |
| Video-first YouTube and streaming placements | **youtube-ads** / **ctv-ads** |
| Post-click landing page builds | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| UTM governance and GA4 conversion tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

- Do not cite static third-party CPM, CTR, or ROAS benchmarks as performance guarantees.
- Do not fabricate ad claims, customer testimonials, or unverified compliance assertions.
- Do not mutate live spend, bids, budgets, or account-wide exclusions without explicit operator approval.

## Responsive Display and Demand Gen visual specs

- **Responsive Display Ads (GDN)**: Upload up to 15 images (`1200x628` landscape `1.91:1`, min `600x314`; `1200x1200` square `1:1`, min `300x300`), up to 5 logos (`1200x1200` `1:1` or `1200x300` `4:1`), up to 5 short headlines (`<= 30` chars), 1 long headline (`<= 90` chars), up to 5 descriptions (`<= 90` chars), and business name (`<= 25` chars).
- **Demand Gen visual & channel controls**: Support `1.91:1` (`1200x628`), `1:1` (`1200x1200`), `4:5` (`960x1200`), and `9:16` (`1080x1920`) images plus `1:1` logos (`>= 144x144`, `<= 150 KB`). Headlines allow `<= 40` chars, but at least one headline must be `<= 30` chars for Google Display Network eligibility; use ad-group channel controls to explicitly include or exclude GDN alongside YouTube, Discover, and Gmail.
- **Creative file hygiene**: Keep images `<= 5 MB` (JPG/PNG; non-animated GIF for RDA), avoid embedded fake CTA buttons, heavy text overlays, or collages, and supply transparent-background logos where supported.

## Placement, mobile-app, and MFA exclusions

- **Account-level controls**: Apply **Content suitability** settings (inventory type, sensitive content, excluded content labels) and account-level placement exclusion lists so brand-safety rules enforce uniformly across Display, Demand Gen, and Performance Max.
- **Mobile-app and low-quality inventory**: Exclude mobile app categories or `mobileapp::` placement IDs when in-app clicks show accidental traffic; audit *"Where ads showed"* placement reports on a recurring schedule to block Made-for-Advertising (MFA) domains and non-converting publisher inventory.
- **Disclosure compliance**: Verify regulated-category, synthetic/AI-altered media, and advertiser-identity verification requirements in Google Ads before publishing creatives.

## Frequency capping and attribution hygiene

- **Frequency capping**: Standard Display campaigns support viewable-impression frequency caps at campaign, ad-group, or ad level; Demand Gen campaigns do not expose manual frequency caps and rely on automated cross-surface pacing.
- **View-through vs. click attribution**: View-Through Conversions (VTCs) count impressions without clicks within the configured window and report in *View-through conv.* and *All conv.* (excluded from *Conversions* in standard Display, though Demand Gen and App bidding may incorporate view signals). Because Demand Gen display viewability definitions can broaden qualifying impressions, evaluate click-through conversions and incremental lift separately from VTCs.
- **Tagging**: Enforce consistent `utm_medium=display` (or `paid_social` / channel-aligned) parameters via [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) so GA4 reconciles cleanly with auto-tagging.

## Verification and deliverable

1. Validate asset ratios, pixel dimensions, file sizes, and `<= 30`-char headline coverage for Display eligibility.
2. Inspect Demand Gen ad-group channel selections, account-level Content Suitability filters, and placement/mobile-app/MFA exclusion lists.
3. Confirm frequency cap settings (Display) and separate click-through vs. view-through conversion columns in reporting.
4. Structure final recommendations under **observed**, **inferred**, **proposed**, and **unverified** sections so live account changes require explicit approval.

## Primary references

- [Create a responsive display ad](https://support.google.com/google-ads/answer/7005917)
- [Demand Gen campaigns specs and format requirements](https://support.google.com/google-ads/answer/13676244)
- [Use frequency capping](https://support.google.com/google-ads/answer/9257039)
- [About content suitability](https://support.google.com/google-ads/answer/13105740)
- [About view-through conversions](https://support.google.com/google-ads/answer/41021)

## Related Skills

- **paid-ads-strategy**: Channel mix, funnel stage selection, and cross-platform budget allocation
- **google-ads**: Account architecture, Search, Shopping, and Performance Max execution
- **youtube-ads**: Video-first campaign specs and YouTube in-stream or Shorts buying
- **native-ads**: Editorial feed and native placements beyond Google Display
- [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`): UTM taxonomy and GA4 display attribution
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`): Dedicated post-click landing pages
