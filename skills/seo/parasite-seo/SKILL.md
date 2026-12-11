---
name: parasite-seo
description: Evaluates and plans third-party hosted publishing where pages rank or earn citations on external host domains, while avoiding Google Site Reputation Abuse. For earning backlinks to your own domain, use link-building.
metadata:
  version: 2.0.0
---

# Parasite SEO and third-party hosted visibility

Third-party hosted visibility evaluates when publishing on an external host domain can safely earn search rankings or AI citations for the host URL itself—strictly as a supplement to, never a substitute for, building owned-domain authority.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Site Reputation Abuse / separate-section risk, host durability, compliant third-party surface selection | **parasite-seo** |
| Earning inbound backlinks, outreach, guest-posting-for-links, Digital PR, referring-domain growth | **link-building** |
| Auditing existing inbound link profiles and anchor distributions | **backlink-analysis** |
| Platform-specific publishing execution | **github**, **linkedin-posts**, **youtube-seo**, **reddit-posts**, **medium-posts** |
| Community participation and broader non-search distribution mix | **community-forum**, **distribution-channels** |

Do not handle backlink outreach or link-acquisition campaigns here; route owned-domain link building to **link-building**. Never recommend multi-tier link schemes, link buying, rented spam directories, or stealth manipulation of public share URLs or AI wikis, and never promise page-one rankings within days.

## Policy reality and host durability

- **Google Site Reputation Abuse**: publishing third-party pages on a host domain to exploit the host's ranking signals violates Google spam policy **regardless of first-party involvement or editorial oversight**. Manual actions suppress violating sections (outside the EEA; inside the EEA, enforcement separates affected sections so they rank independently on their own merits).
- **Independent section evaluation**: apart from spam penalties, Google's ranking systems algorithmically isolate sections that are independent or starkly different from a host's main content as standalone sites—stripping site-wide authority inheritance without issuing a manual action notice.
- **Short-window hosts and AI citation volatility**: public AI chat/notebook share URLs and speculative AI wikis (such as Grokipedia, which suffered steep visibility losses) behave as temporary inventory that hosts frequently `noindex`, gate, or shut down, or that collapses in core updates. In AI search, **citation does not equal recommendation**: self-promotional third-party listicles often lose AI citations when Google visibility drops and frequently get cited while competitors are recommended.
- **Structural host risks**: default `nofollow`/`ugc` outbound links, abrupt account bans or paywalls, loss of brand control, and zero compounding equity on your own domain.

## Inputs and compliant host selection

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project material and record unknowns (target audience, B2B/dev/consumer model, owned-site baseline, and whether the goal is host-URL visibility vs. owned-domain backlinks—if backlinks are the goal, stop and route to **link-building**).

Favor **compliant first-party presence under owned brand or creator identities** over rented/parasitic directories:

| Platform | Best fit | Execution skill & guardrails |
|---|---|---|
| **GitHub** | Open-source tooling, technical docs, releases, awesome-list contributions | **github**; genuine code/docs utility only |
| **YouTube** | Product demos, tutorials, visual comparisons | **youtube-seo**; video search and AI discovery |
| **LinkedIn Articles** | B2B thought leadership under verified company/founder profiles | **linkedin-posts**; follow platform and editorial standards |
| **Reddit & vertical communities** | Authentic discussions, benchmarks, and problem-solving | **reddit-posts**, **community-forum**; obey sub rules and disclose affiliations |
| **Medium / syndication** | Long-form essays or cross-posted guides | **medium-posts**; set `canonical` to owned original when republishing and account for paywall/crawler limits |

Keep core commercial and comparison pages canonical on your own domain, disclose commercial relationships clearly, and never treat external host URLs as owned-domain competitive baselines.

## Deliverable

Report scope, policy and durability verdict (Site Reputation Abuse, separate-section, and short-window host risk check), explicit boundary routing (confirming owned-domain link goals route to **link-building**), recommended compliant host platforms with native formats, owned-site conversion/canonical flow, and platform lock-in mitigations (*observed* vs. *proposed*).

## Primary references

- [Google Search Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies)
- [Google: Updating Site Reputation Abuse Policy](https://developers.google.com/search/blog/2024/11/site-reputation-abuse)
- [Google: Site Reputation Policy EEA Update](https://developers.google.com/search/blog/2026/08/update-site-reputation-policy)
- [Google: Qualifying Outbound Links](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)

## Related Skills

- **link-building**: Acquiring inbound backlinks and referring domains for your own site
- **github**: Technical repos, documentation, releases, and Pages visibility
- **linkedin-posts**: LinkedIn Articles and B2B profile publishing
- **youtube-seo**: Video search optimization and channel discovery
- **reddit-posts**: Authentic community participation without promotional spam
- **medium-posts**: Syndication, canonical links, and Medium distribution
