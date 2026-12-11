---
name: link-building
description: Plans white-hat link acquisition via digital PR, original data, linkable tools, and broken-link reclamation under Google link spam rules. Use for backlink growth; use backlink-analysis for profile audits or parasite-seo for host-domain ranking.
metadata:
  version: 2.0.0
---

# Off-Page SEO: Link Building

> Read `.context/{project}.md` first if present to align with brand positioning, target audience, verified proof points, and existing linkable assets.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| White-hat backlink acquisition & outreach | **link-building** | Earns editorial links pointing to owned pages |
| Backlink profile, toxicity & gap audit | **backlink-analysis** | Audits existing links before outreach starts |
| Ranking content on third-party hosts | **parasite-seo** | Host-domain distribution; never confuse with owned-site links |
| Product directories & roundup listings | **directory-submission** | Handles structured directory submissions |
| Building tools, press or media-kit pages | [Pagina](https://github.com/kostja94/pagina) (`tools-page-generator`, `media-kit-page-generator`) | Generates the on-site asset pages to promote |

- Never fabricate outreach reply rates, link-velocity guarantees, cost-per-link prices, or unverified domain metrics.
- Never invent customer reviews, testimonials, survey statistics, or fake journalist credentials.
- Never initiate paid link purchases, automated outreach blasts, or live PR/ad spend without explicit user approval.

## White-hat acquisition workflows

Prioritize editorial utility so publishers link because your asset improves their coverage:

1. **Original research and primary data**: Publish reproducible benchmarks, anonymized product telemetry, or industry surveys with clear methodology and citable charts; pitch journalists and newsletters covering those metrics.
2. **Digital PR and journalist requests**: Respond quickly to verified journalist queries with concise, attributed expert commentary and supporting data; pair with **public-relations** and **eeat-signals** for author credibility.
3. **Linkable tools and calculators**: Build free utilities, templates, or interactive calculators (hosted on owned URLs built via [Pagina](https://github.com/kostja94/pagina) (`tools-page-generator`)) that solve a narrow recurring problem and earn resource-page citations.
4. **Broken-link reclamation**: Identify dead outbound URLs (404/gone) on relevant resource pages or competitor citations, verify a genuinely matching replacement on your domain, and notify the editor concisely.
5. **Unlinked mention reclamation**: Monitor brand, product, and study citations via **brand-monitoring** and politely request a link where the context already references your work.

## Google Link Spam and disclosure compliance

- **Zero link schemes**: Buying or selling links that pass ranking signals, excessive reciprocal link exchanges, automated directory blasts, and doorway/PBN placements violate Google Search Spam Policies. Algorithmic spam systems (such as SpamBrain) neutralize unnatural links, and severe violations trigger Search Console manual actions.
- **Keep owned links distinct from site reputation abuse**: Publishing third-party promotional pages on another site to exploit host authority falls under **parasite-seo** and Google's site reputation abuse policy; white-hat link building earns editorial citations back to your own domain.
- **Qualify non-editorial outbound relationships**: When co-marketing, sponsoring, or accepting user submissions, ensure partners apply `rel="sponsored"` for paid/affiliate placements, `rel="ugc"` for forums/comments, and `rel="nofollow"` when not vouching (combined tokens like `rel="ugc nofollow"` are valid; Google treats these as hints).
- **FTC material-connection disclosures**: Under FTC Endorsement Guides, any paid placement, affiliate link, PR gift/seeding, or compensated review requires a clear, conspicuous disclosure placed near the claim or link—never buried in a footer.
- **Crawlable target links**: Confirm target editorial links use standard `<a href="...">` elements with descriptive, natural anchor text rather than JavaScript-only click handlers or over-optimized exact-match keywords.

## Prospect evaluation and outreach discipline

| Signal | Accept | Reject |
|--------|--------|--------|
| Topical relevance | Audience overlaps your problem space | Off-topic link farms or general spam blogs |
| Placement context | Editorial body copy on an indexed page | Sitewide footers, sidebars, or orphan author bios |
| Anchor text mix | Brand, URL, and natural descriptive phrases | Repetitive exact-match commercial keywords |
| Outreach workflow | Personalized value pitch + max 1-2 polite follow-ups | Unsolicited mass templates or deceptive claims |

## Verification and deliverable

- Confirm each promoted asset returns HTTP `200`, is indexable (`curl -I <url>`), and passes **seo-audit** basics before outreach begins.
- Verify any sponsored, affiliate, or co-marketed partner links render expected `rel` attributes (`sponsored`/`ugc`/`nofollow`) and visible FTC disclosures.
- Track campaign outcomes in Search Console (`Manual actions` and `Links` reports) and referral analytics via [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`).
- Structure every deliverable into four explicit sections: **observed** (verified live URLs, HTTP status, existing referring domains, tool output), **inferred** (topical fit, estimated editorial angle), **proposed** (prioritized asset ideas, target publication types, tailored pitch drafts), and **unverified** (unconfirmed editor contacts, pending replies, unmeasured traffic impact).

## Primary references

- [Google Search Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Qualify Your Outbound Links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Google SEO Link Best Practices](https://developers.google.com/search/docs/crawling-indexing/links-crawlable)
- [FTC's Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)

## Related Skills

- **backlink-analysis**: Audit existing backlink profile, anchor distribution, and competitor link gaps first.
- **parasite-seo**: Evaluate or manage third-party host-domain distribution separately from owned-site link acquisition.
- **directory-submission**: Submit products to curated SaaS/AI directories and launch roundups.
- **public-relations**: Coordinate press outreach and media relationships that drive editorial citations.
- **eeat-signals**: Strengthen author credentials and original-source trust signals on linkable assets.
- [Pagina](https://github.com/kostja94/pagina) (`tools-page-generator`, `press-coverage-page-generator`): Build linkable tool and press-coverage pages.
