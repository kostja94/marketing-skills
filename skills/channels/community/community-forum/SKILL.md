---
name: community-forum
description: Plans authentic multi-forum launches and value-first technical engagement across Hacker News, Indie Hackers, Slack/Discord, and vertical forums. Use for Show HN framing, forum teardowns, and disclosure-compliant outreach; use reddit-posts for Reddit copy.
metadata:
  version: 2.0.0
---

# Community & Forum Engagement

> Read `.context/{project}.md` first if present to align with product positioning, target developer or niche communities, and brand disclosure rules; proceed with user-provided facts otherwise.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Show HN framing, Indie Hackers posts, Slack/Discord & vertical forums | **community-forum** |
| Reddit-specific copy, subreddit rules, and karma building | **reddit-posts** |
| Build-in-public narrative and indie founder GTM context | **indie-hacker-strategy** |
| Multi-channel cold start and Product Hunt launch sequencing | **cold-start-strategy**, **product-hunt-launch** |
| Community CTA banners, signup embeds, and forum traffic attribution | [Bricks](https://github.com/kostja94/bricks) (`top-banner-generator`, `newsletter-signup-generator`), [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) |

- **No unverified benchmarks**: Do not cite static conversion rates, LTV multipliers, or traffic guarantees as universal baselines.
- **No fabricated claims or astroturfing**: Never invent testimonials, synthetic upvotes, sockpuppet personas, or undisclosed sponsored posts.
- **No unauthorized live mutations**: Draft copy, schemas, and launch plans for review; never publish posts, invite spam, or modify production forum settings without explicit approval.

## Platform Playbooks

| Platform | Eligible Artifact & Framing | Execution Rules |
|---|---|---|
| **Hacker News (`Show HN`)** | Working product, open-source repo, or interactive demo anyone can test without a signup wall or waitlist | Prefix `Show HN:`; factual title without marketing hype; immediate founder comment covering architecture, trade-offs, and limitations; zero vote solicitation |
| **Indie Hackers** | Honest founder milestones, technical teardowns, and revenue/lesson retrospectives | Build standing via thoughtful comments before posting; weave product context naturally into the narrative rather than posting pure promotional billboards |
| **Slack & Discord** | Peer help, live office hours, bug triage, and opt-in release notes | Respect server solicitation bans; keep self-promotion strictly inside designated channels (`#introductions`, `#show-your-work`, `#feedback`); answer threads before sharing links |
| **Vertical & Dev Forums** | Reproducible solutions, benchmark methodology, and standalone Q&A answers | Tailor every post to local moderation norms; never cross-post identical copy across communities; make answers useful even if the reader never clicks through |

## Owned Forum Architecture & Chat Sync

Pair real-time chat with an owned asynchronous forum when support answers repeat:

- **Synchronous vs. searchable layer**: Keep Discord or Slack for live discussion, events, and triage; host long-lived guides, feature voting, and solved threads on an owned forum (e.g., Discourse on a `community.` subdomain).
- **Indexability & structured data**: Allow guest read access on public support/guide categories so search crawlers can index threads, expose XML sitemaps, and mark up threads with `DiscussionForumPosting` and `ProfilePage` schema (coordinate with **schema-markup**).
- **Chat-to-forum loop**: Summarize recurring chat questions weekly into canonical solved forum topics and link back to those URLs from pinned chat channel descriptions.

## Disclosure & Compliance

- **Material connection disclosure (16 CFR Part 255)**: Require employees, founders, advisors, and incentivized advocates to state their affiliation clearly in plain text inside every forum post or comment—do not rely on subtle profile bios or buried hashtags.
- **Consumer Reviews Rule (16 CFR Part 465)**: Prohibit buying, incentivizing, AI-generating, or suppressing reviews and testimonials, and never present brand-controlled sites or threads as independent community consensus.
- **Platform integrity**: Avoid upvote rings, coordinated comment brigades, and automated DM outreach; violations risk permanent domain bans on Hacker News and server removals on Slack/Discord.

## Verification and deliverable

Before publishing or recommending a community rollout, verify:
1. Live demo accessibility (`curl -IL <demo-url>` returns `200` with no forced signup/waitlist gate blocking Show HN evaluation).
2. Explicit affiliation disclosure present in every drafted founder, team, or advocate post.
3. Owned forum crawlability (if applicable): public categories readable without auth and `sitemap.xml` reachable.

Separate all outputs into **observed** (inspected URLs, rules, or existing community threads), **inferred** (audience fit or channel positioning derived from context), **proposed** (post drafts, engagement cadence, or schema changes), and **unverified** (post performance, moderation outcomes, or unmeasured conversion impact).

## Primary references

- [Hacker News Show HN Guidelines](https://news.ycombinator.com/showhn.html)
- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html)
- [Discord Community Guidelines](https://discord.com/guidelines)
- [FTC Consumer Reviews and Testimonials Rule (16 CFR Part 465)](https://www.ftc.gov/legal-library/browse/rules/consumer-reviews-testimonials-rule)
- [Google Search Central: Discussion Forum Structured Data](https://developers.google.com/search/docs/appearance/structured-data/discussion-forum)

## Related Skills

- **reddit-posts**: Subreddit-specific copy, rules, and comment engagement
- **indie-hacker-strategy**: Build-in-public narrative and early-user strategy
- **cold-start-strategy**: Sequencing communities, launches, and initial traction
- **open-source-strategy**: Contributor growth, GitHub Discussions, and dev ecosystems
- **localization-strategy**: Regional forum norms and localized community outreach
- [Bricks](https://github.com/kostja94/bricks) (`newsletter-signup-generator`): Community email capture and onboarding flows
