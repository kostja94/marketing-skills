---
name: influencer-marketing
description: Plans, vets, briefs, and audits creator partnerships with compliant #ad disclosures and paid whitelisting rights. Use for influencer campaigns, seeding, or sponsored posts; use creator-program for ongoing co-creation or affiliate-marketing for pure CPS.
metadata:
  version: 2.0.0
---

# Influencer Marketing

> Read `.context/{project}.md` first if present to align with brand positioning, target audience, approved product claims, and active paid channels.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Paid sponsorships, product seeding, vetting, briefs, and whitelisting terms | **influencer-marketing** |
| Ongoing curated creator communities and co-creation incentives | **creator-program** |
| Pure commission tracking, referral links, and CPS payout tiers | **affiliate-marketing** |
| Internal employee and founder-led social content | **employee-generated-content** |
| Paid campaign execution for Partnership Ads, Spark Ads, and sponsorships | **meta-ads**, **tiktok-ads**, **youtube-ads** |
| Landing pages, disclosure pages, and attribution tracking setup | [Pagina](https://github.com/kostja94/pagina) (`affiliate-page-generator`, `disclosure-page-generator`), [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

Do not cite unverified pricing bands, ROI multipliers, or conversion percentages as guarantees; do not instruct creators to publish unsubstantiated claims, fabricated screenshots, or undisclosed incentivized reviews; and do not commit live ad spend, creator payouts, or contract terms without explicit human approval.

## Creator Sourcing and Vetting

- Match platform to buyer intent (YouTube for deep tutorials and reviews, TikTok and Reels for short-form discovery, LinkedIn for B2B workflows) rather than defaulting to every channel at once.
- Audit the creator's last 10-20 non-pinned posts before shortlisting: verify view-to-follower consistency, genuine buyer questions vs. bot or engagement-pod comments, audience geo/language overlap, and prior ad-disclosure hygiene.
- Start with a small validation cohort and issue per-creator UTMs, unique links, or promo codes before first outreach so attribution does not lag behind launch.

## Briefing, Usage Rights, and Whitelisting

- **Brief with constraints, not scripts**: specify the target viewer, 1-2 concrete problem hooks, required product demonstration moments, prohibited claims, and disclosure rules while leaving delivery and pacing in the creator's native voice.
- **Unbundle fees from amplification rights**: separate the content creation fee from organic repost rights, paid whitelisting/allowlisting rights, license duration, territories, and category exclusivity in the initial agreement—waiting until a post outperforms creates avoidable renegotiation delays.
- **Amplify proven organic winners**: boost validated creator posts via Meta Partnership Ads (Partner Permissions / Partnership Ad Codes) or TikTok Spark Ads (Item Authorization Codes via TikTok One) so paid media preserves the creator's handle and accumulated engagement.

## FTC, ASA, and Platform Disclosure Compliance

- **Material connection trigger**: any payment, free or loaned product, affiliate link, discount code, or commercial tie requires clear disclosure under FTC Endorsement Guides (16 CFR Part 255) and UK ASA CAP Code / DMCC Act rules; brands, agencies, and creators share compliance liability.
- **Upfront and multimodal placement**: require unmistakable terms (`#ad`, `Ad`, `Advertisement`, or `Paid partnership with [Brand]`) before any "more" fold in captions and in **both spoken audio and persistent on-screen text** across videos, Stories, Shorts, and livestreams (repeated periodically).
- **Prohibited shortcuts and platform toggles**: reject bio-only disclosures, buried tags, or ambiguous shorthand (`#sp`, `#spon`, `#collab`, `#gifted`, `#affiliate`, `#ambassador`, or bare `@brand` tags). Require native toggles (TikTok Commercial Content Disclosure, Meta Paid Partnership, YouTube Studio Paid Promotion) alongside explicit text/spoken labels.
- **Dual compensation and truth-in-endorsement**: when pairing flat fees with affiliate commissions, disclose both relationships; require genuine first-hand product use and reject stock-footage impersonation or synthetic claims.

## Verification and deliverable

- **Pre-launch and live checks**: verify UTM/code resolution and legal claim sign-off before outreach; after publish, inspect live URLs to confirm `#ad` appears above the fold, spoken/on-screen disclosures appear at video start, native platform toggles are active, and whitelisting codes validate in ad manager.
- **Deliverable format**: separate outputs into **observed** (live post URLs, verified ad-code status, UTM/analytics events, signed contract clauses), **inferred** (audience-fit and engagement-authenticity assessments), **proposed** (shortlist, constraint brief, deal structure), and **unverified** (unconfirmed creator demographics, pending legal reviews, or external benchmarks).

## Primary references

- [FTC — Disclosures 101 for Social Media Influencers](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers)
- [FTC — Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- [ASA & CMA — Influencers' Guide to Making Clear That Ads Are Ads](https://www.asa.org.uk/advice-and-resources/resource-library/influencers-guide-to-making-clear-that-ads-are-ads.html)
- [Meta Marketing API — Partnership Ads](https://developers.facebook.com/docs/marketing-api/partnership-ads)
- [TikTok API for Business — TikTok One & Spark Ads](https://business-api.tiktok.com)

## Related Skills

- **creator-program**: Ongoing curated creator communities and co-creation incentives
- **affiliate-marketing**: Pure commission tracking, attribution links, and payout structures
- **employee-generated-content**: Internal team or founder content vs. external creators
- **meta-ads**: Paid campaign setup and targeting for Meta Partnership Ads
- **tiktok-ads**: Paid amplification workflows for TikTok Spark Ads
- [Pagina](https://github.com/kostja94/pagina) (`affiliate-page-generator`, `disclosure-page-generator`): Creator landing and disclosure pages
