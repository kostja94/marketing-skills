---
name: distribution-channels
description: Triages owned, earned, paid, and marketplace distribution channels by product ACV and buying cycle, and builds repeatable distribution loops. Use when selecting or sequencing channels; use integrated-marketing for cross-channel campaign orchestration.
metadata:
  version: 2.0.0
---

# Channels: Distribution Channels

> Read `.context/{project}.md` first if present to align with target ICP, ACV tier, existing channel baselines, and compliance constraints.

## Scope and boundaries

| Concern | Owner | Boundary / Routing |
|---|---|---|
| Channel triage & loop design | **distribution-channels** | Prioritizes channels by ACV, buying cycle, and product surface |
| Cross-channel campaign mix | **integrated-marketing** | Owns unified launch calendars and multi-channel execution |
| Go-to-market sequencing | **gtm-strategy** / **cold-start-strategy** | Owns launch thesis, early traction wedges, and ICP entry |
| Curated lists & directories | **directory-submission** | Owns Product Hunt, G2, and directory profile submissions |
| Paid media & bid execution | **paid-ads-strategy** | Owns ad account setup, budgets, and channel-specific bidding |
| Funnel analytics & landing pages | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) / [Pagina](https://github.com/kostja94/pagina) (`integrations-page-generator`) | Companion repos own site telemetry and marketplace/integration landing pages |

- Never cite unverified ROI percentages, CAC/CPC estimates, or market-size figures as guarantees; mark external assumptions as **unverified**.
- Never fabricate reviews, testimonials, or social-proof metrics, and never execute live ad spend, marketplace billing changes, or production tags without explicit user authorization.

## Channel Triage by ACV and Buying Cycle

| ACV & Buying Motion | Buying Cycle | Primary Channel Mix | Cadence & Conversion Mechanism |
|---|---|---|---|
| Self-serve / PLG (low ACV) | Hours to days | Product-led viral loops, **seo-strategy**, **community-forum**, browser/plugin stores | Weekly content/template drops; frictionless trial or freemium install |
| Prosumer / SMB (mid ACV) | Days to weeks | **content-marketing**, **email-marketing**, **reddit-posts**, **linkedin-posts**, vertical app stores | Bi-weekly educational assets; comparison pages and trial-to-paid nurture |
| Mid-market / Hybrid | Weeks to months | **youtube-seo**, **podcast-marketing**, **partner/integration ecosystems**, targeted **linkedin-ads** | Monthly webinars/case studies; multi-stakeholder demos and security packs |
| Enterprise / Cloud (high ACV) | Months to quarters | Cloud marketplaces (AWS, Azure, GCP), **public-relations**, **employee-generated-content**, co-sell | Quarterly executive briefs; private offers and committed cloud-spend drawdown |

## Owned, Earned, Paid, and Shared Loops

1. **Owned channels** (**content-marketing**, **email-marketing**, **github**): Compound long-term equity without platform gatekeepers; treat owned docs, changelogs, and newsletters as the canonical destination.
2. **Earned channels** (**public-relations**, **community-forum**, **influencer-marketing**, **referral-program**): Build third-party credibility through authentic participation; respect forum rules and avoid drop-and-run link spam.
3. **Paid channels** (**paid-ads-strategy**, **google-ads**, **linkedin-ads**, **reddit-ads**): Accelerate validated messages only after landing conversion and unit economics are verified on owned surfaces.
4. **Shared & Marketplace storefronts**: Map product surface to storefront procurement rules—design/collab (Figma, Canva), browser (Chrome Web Store, Firefox), vertical SaaS (Shopify, Slack, Salesforce), mobile (App Store, Google Play), and cloud (AWS, Azure, GCP)—and align in-app vs. marketplace entitlement verification early.

## Attribution, Tagging, and Compliance Guardrails

- **UTM hygiene**: Standardize lowercase `utm_source`, `utm_medium`, and `utm_campaign` (plus optional `utm_content` and `utm_term`) across non-auto-tagged links to prevent GA4 channel fragmentation.
- **Reporting scope awareness**: In GA4, selectable attribution models (such as Data-driven attribution) apply to event-scoped key-event reports, whereas standard user- and session-scoped Traffic Acquisition tables rely on paid and organic last-click; reconcile trends rather than expecting exact 1:1 daily parity across ad platforms, Search Console, and analytics.
- **Disclosures & review authenticity**: Under FTC Endorsement Guides (16 CFR Part 255) and the Final Rule on Consumer Reviews and Testimonials (16 CFR Part 465), disclose material connections clearly and proximately, and prohibit paid-for-sentiment reviews, undisclosed insider reviews, review suppression, or fake engagement indicators.

## Verification and deliverable

1. Confirm each recommended channel pairs an explicit ICP trigger, a conversion destination, and a measurable tagging scheme (`utm_*` or marketplace referral tracking).
2. Verify all routed skill references belong to active specialists or companion repos, and check every factual claim against session inputs or official docs.
3. Present the final plan separated clearly into:
   - **Observed**: Facts taken directly from `.context/{project}.md`, existing channel metrics, or read files.
   - **Inferred**: Channel fit and cadence deduced from product type, ACV, and buying motion.
   - **Proposed**: Prioritized channel roadmap, loop design, and UTM/compliance checklist.
   - **Unverified**: Any external conversion benchmark, marketplace fee assumption, or unmeasured channel baseline requiring validation.

## Primary references

- [FTC Rulemaking: Consumer Reviews and Testimonials (16 CFR Part 465)](https://www.ftc.gov/legal-library/browse/rules/rulemaking-use-consumer-reviews-testimonials)
- [eCFR: 16 CFR Part 465](https://www.ecfr.gov/current/title-16/part-465)
- [GA4 Help: Traffic-source dimensions and manual tagging](https://support.google.com/analytics/answer/15567068)
- [AWS Marketplace User Guide](https://docs.aws.amazon.com/marketplace/latest/userguide)
- [Chrome Web Store Developer Documentation](https://developer.chrome.com/docs/webstore)

## Related Skills

- **integrated-marketing**: Unified cross-channel campaign orchestration and sequencing
- **gtm-strategy**: Launch positioning, ICP wedges, and market-entry sequencing
- **cold-start-strategy**: Zero-to-one traction loops before repeatable channels scale
- **directory-submission**: Curated software directories and launch aggregators
- **paid-ads-strategy**: Paid acquisition channel selection, bidding, and budget allocation
- [Pagina](https://github.com/kostja94/pagina) (`integrations-page-generator`): Dedicated integration and marketplace landing page content
