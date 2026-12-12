---
name: public-relations
description: Plans digital PR, founder commentary, journalist pitches, embargoes, reactive quotes, and data studies for earned media and newsrooms. Use when planning announcements or media outreach. For on-site press or media-kit pages, use Pagina.
metadata:
  version: 2.0.0
---

# Public Relations

> Read root `{project}.md` first if present to align with brand positioning, approved spokespeople, verified proof points, and active launch goals.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Digital PR angles, pitches, embargoes, reactive quotes, data-study briefs | `public-relations` |
| Brand voice, narrative pillars, and executive messaging | **branding** |
| Post-coverage mention tracking and media monitoring | **brand-monitoring** |
| On-site media kit or press coverage pages | [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`, `press-coverage-page-generator`) |
| Press-room traffic and referral attribution | [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) |

Do not invent static pickup rates, wire pricing, or guaranteed backlink counts. Never fabricate customer quotes, survey numbers, or unverified third-party statistics, and never send live media outreach, wire distributions, or production newsroom edits without explicit user approval.

## Pitching, embargoes, and reactive commentary

- **Beat-first targeting**: Match one news angle to each journalist's recent coverage and audience instead of relying on mass press-release wire blasts for organic coverage or link equity.
- **Embargo etiquette**: Offer embargoed materials only after the reporter agrees to the terms, state the exact lift date, time, and UTC/local timezone upfront, and honor exclusives without parallel pitching.
- **Founder and reactive expert commentary**: Respond to breaking industry news with a direct, quotable 2-4 sentence perspective backed by first-hand operational facts or primary data rather than promotional product pitches.
- **Pitch structure**: Lead with the core news hook (Who, What, When, Where, Why) in under 75 words, add concise supporting context, include one non-repetitive executive quote, and close with direct contact details.

## Newsrooms and linkable data-study assets

- **Linkable data studies**: Publish original methodology, sample definitions, date ranges, and downloadable source tables so journalists can verify and cite findings independently.
- **Newsroom architecture**: Expose clear visible publication/update timestamps, named authors or media contacts, and persistent canonical URLs for announcements rather than PDF-only releases.
- **Structured data and discovery**: Use JSON-LD `NewsArticle` (or `Article`) for announcements and `Dataset` (`name`, `description`, `identifier`, `license`, `citation`) for primary research hubs; if operating a qualifying news section with a Google News sitemap, restrict entries to articles published within the last 48 hours and cap each sitemap file at 1,000 URLs.

## Disclosure and link compliance

- **FTC & UK ASA/CMA transparency (16 CFR Part 255 & CAP Code)**: Clearly label any paid placement, sponsored editorial, or affiliate/material connection upfront before engagement (`"Ad"`, `"#ad"`, `"Advertisement"`, or `"Sponsored"`—with UK ASA/CMA requiring an explicit upfront `"Ad"` / `"#ad"` before fold or "read more"); never disguise commercial promotions as independent reporting.
- **Google link spam compliance**: Earned editorial links require no `rel` attribute, while paid placements, advertorials, or compensated PR integrations must carry `rel="sponsored"` (or `rel="nofollow"`). Avoid anchor-text-stuffed press-release syndication or paid dofollow link schemes.

## Verification and deliverable

1. Verify every claim, date, spokesperson quote, and dataset methodology note against source materials or user-provided facts.
2. Check draft pitches and newsroom copy for clear embargo/release status, absence of promotional fluff, and proper disclosure/link attributes (`rel="sponsored"` on paid items).
3. Validate newsroom `NewsArticle` / `Dataset` JSON-LD and sitemap XML (if modified) against schema and crawler rules.
4. Present deliverables separated into **observed** (verified source facts and assets), **inferred** (beat fit and editorial angle framing), **proposed** (pitches, quotes, study briefs, outreach sequence), and **unverified** (missing metrics, unconfirmed spokespeople, or pending approvals).

## Primary references

- [Google Search Central — Spam policies (Link spam)](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google Search Central — Qualify outbound links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google Search Central — Article structured data](https://developers.google.com/search/docs/appearance/structured-data/article)
- [Google Search Central — Create a News Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/news-sitemap)
- [FTC — Native Advertising: A Guide for Businesses](https://www.ftc.gov/business-guidance/resources/native-advertising-guide-businesses)

## Related Skills

- [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`): Self-serve brand logos, bios, and press assets
- [Pagina](https://github.com/kostja94/pagina) (`press-coverage-page-generator`): On-site "As Seen In" and press coverage pages
- **branding**: Brand voice, narrative positioning, and spokesperson tone
- **brand-monitoring**: Earned media mention tracking and share-of-voice monitoring
- **product-launch**: Integrating PR timing into broader product GTM launches
- **link-building**: Earned authority workflows for linkable data studies and digital PR
