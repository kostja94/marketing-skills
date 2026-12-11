---
name: directory-submission
description: Plans and drafts tailored software, SaaS, and AI directory submissions with canonical consistency and UTM attribution. Use when listing on launch sites, review platforms, or niche catalogs. For Product Hunt launch-day tactics, use product-hunt-launch.
metadata:
  version: 2.0.0
---

# Directory Submission

> Read .context/{project}.md first if present to align with canonical product positioning, voice, URLs, and brand truth.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Directory tiering, submission copy, asset prep, and UTM specs | **directory-submission** (this skill) |
| Product Hunt launch-day sequencing and community activation | **product-hunt-launch** |
| Paid sponsorships, featured slots, and directory PPC | **directory-listing-ads** |
| Editorial outreach, guest links, and PR backlinks | **link-building** |
| Media kits, logos, and downloadable press assets | [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`) |
| Referral attribution and UTM conversion tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

- Never invent traffic, conversion, DA/DR, or pricing benchmarks as guarantees; mark unverified platform fees or review timelines explicitly.
- Never fabricate customer reviews, testimonials, or unverified product claims, and never gate or condition review incentives on positive sentiment.
- Never submit live forms, verify vendor accounts, or commit paid listing spend without explicit user approval.

## Directory tiering and platform fit

Prioritize editorial quality, buyer intent, and topical fit over bulk volume; never pay for automated link-farm blasts.

| Tier | Platform examples | Fit and submission gate |
|------|-------------------|-------------------------|
| Flagship launch & AI catalogs | Product Hunt, DevHunt, AI tool directories | New launches, OSS/dev tools (GitHub-verified), or AI utilities; prepare icon, screenshots, and task taxonomy |
| Category review & app marketplaces | G2, Capterra, GetApp, Software Advice (`my.G2`); Shopify App Store, Chrome Web Store | B2B SaaS or ecosystem apps; requires corporate domain verification, accurate pricing/features, and strict store compliance |
| Niche vertical catalogs & roundups | Industry directories, curated Awesome lists, comparison hubs | High-intent vertical discovery; tailor pitch to category rubric and editorial standards |

## Canonical consistency and tailored copy

Lock canonical identity facts across every listing, while adapting angle and length per directory to avoid duplicate thin descriptions:
- **Canonical anchors (keep identical):** Official brand/product name, canonical root or landing URL (no redirect chains), legal company/NAP details where applicable, pricing model truth, and required policy URLs (privacy, terms).
- **Platform-tailored tiers:** Draft distinct versions from `.context/{project}.md` or verified product docs—one-liner (`<=60` chars), short summary (`150-300` chars), long description (`400-600` chars), honest pros/cons, and category-matched tags—shifting emphasis between technical specs, workflow outcomes, and competitor differentiation.

## Spam policies, review compliance, and attribution

- **Search spam compliance:** Avoid paid link schemes, doorway/scaled directory networks, and reciprocal link farms. Any paid placement or sponsored directory link must use `rel="sponsored"` or `rel="nofollow"` per Google Search policies.
- **Review integrity (FTC 16 CFR Part 465 & G2/Capterra):** Never cherry-pick happy users (review gating), suppress negative feedback, or tie incentives to positive ratings; invite a representative user sample with neutral wording and disclose incentives transparently.
- **Referral attribution:** Append distinct UTM parameters per listing (e.g., `?utm_source=<directory>&utm_medium=referral` for organic listings vs. `utm_medium=paid` for sponsorships) and track approvals, live URLs, and update dates in a submission log.

## Verification and deliverable

1. Verify every target URL resolves with HTTP 200 and no redirect chain (e.g., `curl -sI <url> | head -n 5`), and confirm `privacy`/`terms` links are live before submitting.
2. Cross-check all drafted names, pricing tiers, and feature claims against `.context/{project}.md` or live product docs, and confirm UTM parameters separate organic referrals from paid placements.
3. Deliver a prioritized tier list, tailored copy variants per platform, readiness checklist, and UTM table separated clearly into **observed** (verified URLs/docs/live listings), **inferred** (category fit), **proposed** (copy and submission plan), and **unverified** (current listing fees, review turnaround, or traffic impact).

## Primary references

- [Google Search Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Qualify Outbound Links to Google](https://developers.google.com/search/docs/appearance/qualify-outbound-links)
- [FTC Rule on the Use of Consumer Reviews and Testimonials (16 CFR Part 465)](https://www.ftc.gov/legal-library/browse/rules/rulemaking-use-consumer-reviews-testimonials)
- [G2 Community Guidelines](https://legal.g2.com/community-guidelines)
- [Shopify App Store Requirements](https://shopify.dev/docs/apps/launch/shopify-app-store/app-store-requirements)

## Related Skills

- **product-hunt-launch**: Launch-day sequencing, first comment, and maker activation
- **directory-listing-ads**: Sponsored slots, featured placements, and directory CPC campaigns
- **cold-start-strategy**: Multi-channel 0-to-1 launch planning across directories and communities
- **link-building**: Editorial outreach, resource roundups, and off-page authority
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`): UTM tagging and referral conversion attribution
- [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`): Press kits, brand assets, and launch screenshots
