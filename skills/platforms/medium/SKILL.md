---
name: medium-posts
description: Guides writing, syndicating, and distributing posts on Medium, covering canonical links, publications, topics, and Boost criteria. Use for Medium stories, cross-posting, or AI disclosure. For non-Medium third-party authority plays, use parasite-seo.
metadata:
  version: 2.0.0
---

# Platforms: Medium

> Read `.context/{project}.md` first if present to align with brand voice, owned blog URLs, target topics, and publication partnerships.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Medium publications, topics, Boost criteria, canonical import | `medium-posts` (this skill) |
| Non-Medium third-party domain authority & multi-platform syndication | **parasite-seo** |
| Owned-domain `rel="canonical"` architecture & duplicate consolidation | **canonical-tag** |
| Long-form editorial drafting & content structure | **article-content** |
| Owned article page templates prior to syndication | [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`) |
| AI search citation & generative visibility strategy | **generative-engine-optimization** |

Negative boundaries:
- Never cite static traffic lifts, ranking timelines, Boost acceptance rates, or Partner Program payout benchmarks as guarantees.
- Never fabricate author credentials, first-hand experiences, product reviews, or reader testimonials.
- Never publish live stories, overwrite canonical URLs on published posts, or toggle monetization/paywall settings without explicit approval.

## Canonical Syndication and Anti-Cannibalization

- **Publish on the owned site first:** Let search engines crawl and index the canonical article on your primary domain before cross-posting to Medium so the owned URL retains search equity and avoids SEO self-competition.
- **Official import workflow:** Use `Stories > Import a story` to ingest the owned URL; Medium automatically extracts text, backdates the publish timestamp, and injects `<link rel="canonical">` pointing to the origin URL.
- **Manual fallback:** If pasting a draft manually, open `More settings > Advanced Settings`, enable *This story was originally published elsewhere*, paste the clean origin URL (no UTM parameters), and click *Save canonical link*.
- **Boundary vs parasite-seo:** Use canonicalized `medium-posts` syndication when protecting owned-domain rankings; reserve **parasite-seo** for intentional net-new, non-canonicalized plays targeting third-party SERPs.

## Distribution Tiers, Publications, and Boost Eligibility

- **Three distribution tiers:** *Network* (followers and publication subscribers), *General* (topic-matched feeds across up to 5 assigned topics), and *Boost* (human-curated placement across Medium's homepage, app, and email digests).
- **Publication workflow:** Submit drafts to active niche publications whose editors participate in Boost nomination. Editors nominate eligible pieces, while Medium's internal curation team makes the final Boost decision; no publication auto-boosts.
- **Quality & disqualifiers:** Curators prioritize original insight, credible first-hand experience, editorial polish, and reader enrichment. Clickbait headlines, affiliate-heavy promo posts, and Medium-meta earnings content are capped at Network distribution or excluded.

## AI Disclosure, Paywall Rules, and API Status

- **AI compliance:** Fully or primarily AI-generated writing cannot be paywalled in the Partner Program and faces Network-only limits if undisclosed. Disclose AI-assisted editing/outlining clearly and caption any AI-generated images.
- **API deprecation:** Medium's official REST API (`api.medium.com/v1` / `Medium/medium-api-docs`) is archived and unsupported, with browser OAuth closed to new integrations. Use the web editor, official Import tool, or RSS workflows instead of building production automation against deprecated endpoints.

## Verification and deliverable

Verification steps before or immediately after publishing:
1. Inspect the published Medium page HTML source (`view-source:`) and verify `<link rel="canonical" href="...">` matches the exact owned origin URL.
2. Confirm up to 5 accurate topic tags, explicit AI disclosures (if applicable), and publication submission rules are satisfied.

Structure final outputs into four explicit buckets:
- **Observed:** Confirmed canonical tag target in HTML source, active topics, publication rules, and current policy requirements.
- **Inferred:** Audience fit, topic alignment, and likely distribution tier based on draft originality and editorial depth.
- **Proposed:** Publishing sequence (owned site first, then Import), target publications, headline/subtitle options, and non-intrusive CTA placement.
- **Unverified:** Post-publish search rankings, Boost selection outcome, referral clicks, or Partner Program revenue until measured live.

## Primary references

- [Set a canonical link (Medium Help Center)](https://help.medium.com/hc/en-us/articles/360033930293-Set-a-canonical-link)
- [Importing a post to Medium (Medium Help Center)](https://help.medium.com/hc/en-us/articles/360054829614-Importing-a-post-to-Medium)
- [Medium's Distribution Guidelines: Boost, General, and Network (Medium Help Center)](https://help.medium.com/hc/en-us/articles/360006362473-Medium-s-Distribution-Guidelines-How-curators-review-stories-for-Boost-General-and-Network-Distribution)
- [Artificial Intelligence (AI) content policy (Medium Help Center)](https://help.medium.com/hc/en-us/articles/16790074212759-Artificial-Intelligence-AI-content-policy)
- [Medium API Documentation — Archived/Unsupported Notice (GitHub)](https://github.com/Medium/medium-api-docs)

## Related Skills

- **parasite-seo**: Non-Medium third-party authority plays and multi-platform syndication strategy.
- **canonical-tag**: Technical canonical tag configuration and signal consolidation on the owned domain.
- **article-content**: Structuring and writing original long-form editorial articles.
- [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`): Owned-site article page structure prior to Medium syndication.
- **link-building**: Off-site authority acquisition and editorial backlink workflows.
- **generative-engine-optimization**: Optimizing owned and syndicated content for AI search citations.
