---
name: creator-program
description: Plans and operates ongoing ambassador and UGC creator cohorts, including recruiting, tiered retainers vs. performance bounties, content QA, Spark Ads/Partnership Ads whitelisting, and matrix testing. For one-off influencer buys, use influencer-marketing.
metadata:
  version: 2.0.0
---

# Creator Program

> Read root `{project}.md` first if present to align with product positioning, legal terms, approved creative claims, and channel constraints.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| Ongoing UGC & ambassador cohorts | **creator-program** | No one-off paid KOL sponsorships or pure commission networks |
| One-off paid influencer campaigns | **influencer-marketing** | External talent media buys outside cohort governance |
| Commission links & payout tiers | **affiliate-marketing** | Separate terms and attribution when layered onto creators |
| Paid ad bidding & budget scaling | **tiktok-ads** / **meta-ads** | Never modify live ad spend or publish ads without explicit approval |
| Signup pages & analytics tooling | [Pagina](https://github.com/kostja94/pagina) / [Open Analytics](https://github.com/kostja94/open-analytics) | UI pages (`landing-page-generator`) and attribution tracking (`analytics-tracking`) live outside this skill |

Explicit prohibitions: never cite unverified industry conversion rates, ROI multiples, or creator pricing benchmarks as guarantees; never fabricate product results, reviews, screenshots, or synthetic endorsements; never mutate production portals, contracts, or live ad accounts without operator sign-off.

## Cohort recruiting, tiers, and compensation

1. **Curated cohort intake**: Screen applicants on actual product comprehension, hook execution, and audience fit rather than follower count alone; onboard cohorts in controlled batches before scaling headcount.
2. **Tiered incentives by commitment**:
   - **Access & credits tier**: Product seats, usage credits, early beta access, and official channel spotlights for emerging creators producing tutorials and workflows.
   - **Base retainer + deliverable tier**: Predictable monthly fee for a defined cadence of raw UGC assets, hooks, and variant cuts.
   - **Performance bounty tier**: Incremental bonuses tied to verified qualified views, signups, or conversions, layered only with clear anti-fraud caps and settlement SLAs.
3. **Contractual separation**: Price content production separately from paid-usage/whitelisting rights, specifying duration, territories, exclusivity, and renewal terms before posting.

## Content QA, disclosure, and compliance

- **Truthful endorsement baseline (16 CFR Part 255)**: Creators must reflect genuine product experience; brands remain liable for unsubstantiated claims, atypical results without typical-outcome context, and manipulated reviews.
- **Clear and conspicuous disclosures**: Require plain-language upfront disclosure (`"#Ad"`, `"Ad"`, or spoken/on-screen equivalents placed before any fold or "read more"—satisfying both UK ASA/CMA CAP Code and FTC 16 CFR Part 255; avoid vague labels like `"Partner"` or `"Collab"` alone, and avoid standalone `"Sponsored"` in UK-targeted posts) both visually and audibly in video. When a creator receives both a fee and affiliate commission, disclose both material connections.
- **Platform & synthetic checks**: Enforce native commercial-content toggles (TikTok Commercial Content Disclosure, YouTube Paid Promotion checkbox) and label AI-generated or synthetic avatar segments where applicable. Reject stock footage misrepresented as personal use or fabricated UI proof.

## Whitelisting and creative matrix testing

1. **TikTok Spark Ads workflow**: Require creators to enable Ad Authorization on a Business/Creator account and share a post-level Spark Ads code for the contracted window (platform options: 7, 30, 60, or 365 days). Note that captions lock and posts cannot be set private or deleted while active in a campaign.
2. **Meta Partnership Ads workflow**: Use either post-level Partnership Ad codes or account-level permissions via Meta Creator Marketing Hub (`instagram_branded_content_ads_brand` scope for Marketing API `AdCreative` with `source_instagram_media_id` and `sponsor_id`). Platform permission grants technical delivery only and does not replace a signed rights agreement.
3. **Matrix testing cadence**: Validate organic hook retention first, then test winning creator cuts across a structured hook × angle × CTA matrix in paid social rather than guessing creative winners upfront.

## Verification and deliverable

- Confirm every brief includes: cohort tiering rules, itemized compensation/rights terms, mandatory disclosure language, whitelisting authorization steps, and QA rejection criteria.
- Validate any referenced tracking URLs, Spark/Partnership ad IDs, or API fields against live platform documentation or dry-run read checks before campaign launch.
- Structure final deliverables into four explicit buckets: **observed** (verified repo context, contracts, or platform outputs), **inferred** (cohort sizing or creative hypotheses derived from observed data), **proposed** (briefs, compensation models, and test matrices), and **unverified** (assumptions requiring legal review or live test validation).

## Primary references

- [FTC Endorsement Guides (16 CFR Part 255)](https://www.ecfr.gov/current/title-16/chapter-I/subchapter-B/part-255)
- [FTC Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- [TikTok Business Help Center: About Spark Ads](https://ads.tiktok.com/help/article/spark-ads)
- [Meta Marketing API: Partnership Ads](https://developers.facebook.com/docs/marketing-apis/ads-api/guides/partnership-ads)
- [YouTube Help: Paid product placements, sponsorships and endorsements](https://support.google.com/youtube/answer/154235)

## Related Skills

- **influencer-marketing**: One-off sponsored creator activations and talent campaign management.
- **affiliate-marketing**: Commission-only partner links, attribution windows, and payout structures.
- **employee-generated-content**: Internal employee advocacy workflows vs. external creator cohorts.
- **tiktok-ads** / **meta-ads**: Paid media buying, audience targeting, and budget scaling for whitelisted posts.
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`, `disclosure-page-generator`): Creator program application pages and legal disclosure templates.
