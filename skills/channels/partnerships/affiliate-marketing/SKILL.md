---
name: affiliate-marketing
description: Designs SaaS and ecommerce affiliate programs, covering commissions, S2S tracking, brand-bidding guards, partner activation, and FTC disclosures. Use for paid-on-conversion partner channels; for user referrals, use referral-program.
metadata:
  version: 2.0.0
---

# Affiliate Marketing

> Read .context/{project}.md first if present to align with product unit economics, billing stack, target partner personas, and paid-search brand rules.

## Scope and boundaries

| Concern | Owner | Boundary |
|---|---|---|
| Program economics, S2S tracking, and partner ops | **affiliate-marketing** | Designs commission rules, attribution, and partner governance |
| Signup, terms, and disclosure pages | [Pagina](https://github.com/kostja94/pagina) (`affiliate-page-generator`, `disclosure-page-generator`) | Owns page structure and legal/disclosure templates |
| Conversion events and attribution telemetry | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) | Owns event instrumentation, UTMs, and postback pipelines |
| Paid-search brand bidding enforcement | **paid-ads-strategy**, **brand-monitoring** | Owns search auction monitoring and trademark complaints |
| Customer invites and creator seeding | **referral-program**, **creator-program**, **influencer-marketing** | Owns user-credit loops, gifted access, and flat-fee sponsorships |

Do not cite static industry ROI multiples, conversion percentages, or payout benchmarks as guarantees; derive commission ceilings from verified gross margin, payment fees, and refund rates. Do not fabricate partner reviews, manipulate ratings, or modify live billing, ad-bid, or payout settings without explicit user authorization.

## Program architecture and attribution

- **Commission structure**: Default to CPS on net collected revenue (excluding taxes, refunds, and chargebacks) for SaaS and ecommerce. Pair recurring SaaS commissions with a clear payout cap or duration and a refund-window clawback; use CPL only for qualified, fraud-screened sales pipelines.
- **First-party and S2S attribution**: Although Chrome retained third-party cookies under user choice and retired the Privacy Sandbox Attribution Reporting API in late 2025, Safari ITP, link-tracking protection, and ad blockers continue to degrade client-side pixels. Capture a first-party `click_id` at landing, persist it on the backend/checkout session, and fire authenticated server-to-server (S2S) postbacks from Stripe, Paddle, or ecommerce order webhooks via [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`).
- **Attribution policy**: Document attribution precedence (first-click vs. last-click), attribution window duration, coupon-code override rules, and billing-platform sync behavior before onboarding partners.

## Partner recruitment and activation

- **Dedicated onboarding hub**: Publish transparent program terms, payout cadence, cookie/S2S window, and application flow via [Pagina](https://github.com/kostja94/pagina) (`affiliate-page-generator`), linked from the site footer.
- **Curated partner sourcing**: Prioritize high-intent reviewers, comparison publishers, niche newsletters, YouTube educators, and implementation agencies identified via competitor backlinks and category search rankings rather than open, auto-approved coupon networks.
- **Activation kit**: Supply verified product screenshots, positioning briefs, comparison guardrails, unique tracking links or assigned promo codes (coordinated with **discount-marketing-strategy**), and a fast-response partner contact.

## Fraud, brand-bidding, and compliance

- **Paid-search brand bidding guards**: Google Ads permits bidding on trademarked terms as keywords globally and only restricts confusing ad text upon a formal complaint. Explicitly prohibit bidding on brand terms, product names, and misspellings in affiliate terms, require exact/phrase negative keywords, and audit SERPs via **brand-monitoring**.
- **Fraud and coupon hygiene**: Disable auto-approval, block self-referrals (matching IP, billing email, or payment fingerprint), withhold commissions until the refund window clears, and restrict public coupon extensions from overwriting organic checkout sessions.
- **Regulatory and SEO compliance**: Require clear, conspicuous, and proximate material-connection disclosures prior to affiliate links and both visually and audibly in video per FTC 16 CFR Part 255 (and prohibit incentivized or fake reviews per 16 CFR Part 465). Mark outbound affiliate links `rel="sponsored"` per Google Search Central, and never submit affiliate redirect feeds to Google Merchant Center.

## Verification and deliverable

1. Verify program terms explicitly cover commission base, clawback window, S2S/cookie window, prohibited brand keywords, and FTC disclosure duties.
2. Validate end-to-end test conversion (`click_id` capture -> checkout metadata -> S2S postback/webhook -> pending commission -> refund clawback) in staging before launch.
3. Inspect sample partner placements for `rel="sponsored"`, proximate FTC disclosures, and absence of unauthorized brand-bidding ads.
4. Present the deliverable separated into **observed** (current billing, tracking, and search findings), **inferred** (margin-constrained commission and channel fit), **proposed** (program architecture, ToS guards, and recruitment plan), and **unverified** (partner conversion rates or LTV lift awaiting live cohort data).

## Primary references

- [FTC Endorsement Guides (16 CFR Part 255)](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255)
- [FTC's Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- [Google Search Central: Qualify Outbound Links (`rel="sponsored"`)](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google Ads Policies: Trademarks](https://support.google.com/adspolicy/answer/6118)
- [Privacy Sandbox News and Updates](https://privacysandbox.com/news)

## Related Skills

- **referral-program**: Customer-to-customer invite credits vs. third-party cash commissions
- **paid-ads-strategy**: Paid-search auction strategy and brand-bidding governance
- **discount-marketing-strategy**: Unique partner promo codes and margin-safe discounting
- **influencer-marketing**: Flat-fee or hybrid creator campaigns paired with tracking links
- **brand-monitoring**: Ongoing surveillance for unauthorized brand-term ads and claim misuse
- [Pagina](https://github.com/kostja94/pagina) (`affiliate-page-generator`): Dedicated affiliate signup and terms landing page
