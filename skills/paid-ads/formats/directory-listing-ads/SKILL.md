---
name: directory-listing-ads
description: Plans and audits paid placements on software marketplaces (G2, Capterra, Shopify App Store, Product Hunt), covering category bidding, review parity, and CAC economics. Use for sponsored directory ads; for organic listings, use directory-submission.
metadata:
  version: 2.0.0
---

# Paid Ads: Directory and Marketplace Listings

> Read `.context/{project}.md` first if present to align with target ICP, approved marketplaces, CAC guardrails, and active offer constraints.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Organic profile setup and asset submission | **directory-submission** |
| Cross-channel paid budget and channel mix | **paid-ads-strategy** |
| Organic Product Hunt launch execution | **product-hunt-launch** |
| Dedicated post-click landing pages | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| UTM attribution and funnel event tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

Negative boundaries:
- Never treat third-party CPC averages, CTRs, or install-rate figures as guaranteed benchmarks; calibrate bids against observed baseline listing conversion.
- Never fabricate reviews, ratings, user counts, customer claims, or manipulated rankings to boost ad eligibility or click-through rate.
- Never modify live billing methods, raise production spend caps, or launch paid campaigns without explicit budget approval.

## Marketplace models and platform mechanics

| Platform | Paid Surface & Model | Key 2025-2026 Platform Constraint |
|----------|----------------------|----------------------------------|
| **G2** | Sponsored Profiles, G2 Ads / Clicks (CPC or contract), Buyer Intent audiences | Sponsored Profiles add custom CTAs and suppress competitor ads on your profile; Buyer Intent distinguishes `profile`, `category`, `compare`, and `ad` signals |
| **Capterra / Gartner Digital Markets** | Shared CPC auction across Capterra, GetApp, and Software Advice | Automated monthly pacing can distribute broad clicks across sister sites; review contract notice windows and click-dispute deadlines |
| **Shopify App Store** | First-price CPC auction in Search, Category, and Homepage (`Sponsored` badge) | App, placement, and plan-based targeting are immutable after campaign creation; duplicate into a new campaign to change them |
| **Product Hunt** | Self-serve leaderboard display and managed newsletter sponsorships (`PROMOTED` badge) | Paid promotion cannot buy organic 24-hour launch ranking; Momentum/Premium tiers require an active product page |
| **AWS Marketplace & Chrome Web Store** | No native self-serve search ad auction | Use AMMP promotional media, AWS GTM/MDF co-marketing, or CWS Established Publisher compliance (CWS retired the manual Featured badge) |

## Category bidding, review parity, and compliance

- **Listing readiness first**: Confirm organic category mapping, pricing clarity, screenshots, and video walkthroughs via **directory-submission** before buying traffic; paid clicks amplify listing friction.
- **Keyword and placement segmentation**: Isolate high-intent category terms from competitor-comparison and brand-defense campaigns so automated pacing cannot starve bottom-of-funnel queries.
- **Review-rating parity**: Ensure star ratings, review recency, and feature claims on the target listing match ad creative and post-click landing pages; if a marketplace gates ad eligibility or quality score on recent verified reviews, earn organic reviews first.
- **Disclosure and anti-manipulation compliance**: Under FTC `16 CFR Part 465` and marketplace vendor terms, never buy fake reviews, use insider reviews as ordinary feedback, condition incentives on positive sentiment, or obscure `Sponsored` / `PROMOTED` badges.

## CAC and trial-to-paid unit economics

- **Baseline before scaling**: Measure organic listing `Impression -> Visit -> Signup/Install -> Activated Trial -> Paid` conversion before layering paid CPC, so ad spend targets categories with proven downstream retention.
- **Marginal CAC formula**: Evaluate each marketplace and keyword tier on `Marginal CAC = Ad Spend / Attributed Paid Conversions` against target payback windows, not raw CPC or click volume.
- **Attribution and billing reconciliation**: Enforce consistent UTMs (`utm_source`, `utm_medium=cpc`, `utm_campaign`, `utm_term`) across listing CTAs, preserve parameters through app-install OAuth redirects, and reconcile platform invalid-click credits or reprocessing adjustments against CRM revenue.

## Verification and deliverable

1. Confirm target marketplace supports native paid placements (vs. external co-marketing or organic-only store surfaces).
2. Audit listing parity: pricing tiers, current review recency, compliance disclosures, and active `Sponsored`/`PROMOTED` badge rendering.
3. Verify UTM persistence from marketplace ad click through signup/install and billing conversion events.
4. Confirm campaign targeting immutability rules, pacing settings, and hard spend caps before activating spend.
5. Structure the final plan or audit explicitly separating **observed** account/listing metrics, **inferred** bottlenecks, **proposed** bid/creative changes, and **unverified** assumptions (such as unvalidated category CPCs or payback rates).

## Primary references

- [G2 Ads & Clicks Documentation](https://documentation.g2.com/docs/g2-ads-clicks)
- [G2 Buyer Intent Documentation](https://documentation.g2.com/docs/buyer-intent)
- [Shopify App Store Marketing & Ads](https://shopify.dev/docs/apps/launch/marketing)
- [Advertise on Product Hunt](https://www.producthunt.com/advertising)
- [FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465)](https://www.ftc.gov/legal-library/browse/rules/trade-regulation-rule-on-the-use-of-consumer-reviews-testimonials)

## Related Skills

- **directory-submission**: Organic marketplace listing prep, category fit, and asset requirements before buying ads
- **paid-ads-strategy**: Cross-channel paid media architecture and budget allocation
- **product-hunt-launch**: Organic Product Hunt launch playbook separate from paid placements
- **conversion-optimization**: Improving listing-to-trial and trial-to-paid conversion prior to scaling bids
- [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`): Marketplace referral UTM taxonomy and multi-touch attribution
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`): Dedicated post-click comparison and offer landing pages
