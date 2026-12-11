---
name: reddit-posts
description: Drafts organic Reddit posts, comments, and launch stories following subreddit rules, affiliation disclosure, and community norms. Use for r/ copy, karma-building, or AMAs. For paid ads use reddit-ads; for non-Reddit forums use community-forum.
metadata:
  version: 2.0.0
---

# Platforms: Reddit Posts

> Read `.context/{project}.md` first if present to align with brand voice, target communities, approved disclosure wording, and product claims.

## Scope and boundaries

| Concern | Owner | Boundary / Rule |
|---|---|---|
| Organic posts, comments, AMAs, karma prep | **reddit-posts** | Community-first copy; disclose affiliation transparently |
| Paid promoted posts, targeting, ad spend | **reddit-ads** | Never propose or trigger live ad spend from this skill |
| Non-Reddit forums (HN, Discourse, Blind, SO) | **community-forum** | Platform-specific norms stay outside this skill |
| Referral attribution & traffic measurement | [Open Analytics](https://github.com/kostja94/open-analytics) | Defer UTM/event instrumentation to analytics tooling |

Do not cite unverified static benchmarks (e.g., guaranteed karma thresholds, upvote ratios, or traffic lifts), fabricate user reviews or stealth accounts (astroturfing), or execute automated posting/account actions without explicit user approval.

## Subreddit vetting and account trust

1. **Vet each community before drafting**: Read the subreddit sidebar, wiki, pinned threads, and recent top posts. Confirm whether self-promotion is banned, limited to specific flair/days, or restricted to weekly megathreads.
2. **Respect account readiness**: New or low-history accounts often trigger subreddit Crowd Control, reputation filters, or moderator removals. Build legitimate comment history by answering questions without links before submitting original threads.
3. **Choose the right identity**: Individual founder or practitioner accounts often earn stronger discussion trust than brand-handle accounts, whereas official brand accounts (including verified profiles via Reddit Pro) suit AMAs and support replies. Neither Reddit Pro nor verification exempts an account from subreddit rules.
4. **Match title and format rules**: Follow required bracket tags (such as `[Discussion]` or `[Feedback]`), select mandatory flair, and avoid clickbait, all-caps, or cross-posting identical copy across communities.

## Storytelling, copy, and disclosure

- **Non-promotional case and launch stories**: Lead with the problem, constraints, concrete lessons, or trade-offs rather than feature lists. Present failures, limitations, and alternatives honestly so readers can evaluate fit without hype.
- **Disclose material connections upfront**: Under FTC Endorsement Guides (16 CFR Part 255) and Reddit transparency expectations, clearly state founder, employee, sponsor, or affiliate relationships in every relevant post or comment—never bury disclosures or imply third-party neutrality.
- **Structure for scannable discussion**: Use concise Markdown (short paragraphs, bullet lists, clear headings) and close with an open, specific question for community critique.
- **Commit to post-publish dialogue**: Stay active in comments to answer technical or critical questions directly; drop-and-run link posting is routinely flagged as spam.

## Compliance and platform signals (2025-2026)

- **Sitewide anti-spam and integrity**: Reddit prohibits repetitive unsolicited links, automated mass posting, ban evasion, and vote manipulation (never ask for upvotes or coordinate voting across accounts).
- **Engagement quality over raw reach**: Early constructive discussion and positive upvote-to-downvote ratio sustain thread visibility far better than external link clicks alone; hostile or defensive replies accelerate downvotes and moderator locks.
- **Secondary search and AI discovery**: Well-received Reddit threads frequently surface in search engines and AI answers, making accurate, non-spammy community participation a durable reputation asset. Use Reddit Pro Trends or manual subreddit searches to listen to recurring pain points before writing.

## Verification and deliverable

Before handing off Reddit copy, run these checks against the target subreddit and user context:
1. Verify subreddit rules, required flair, title syntax, and self-promotion window against the live community sidebar.
2. Confirm explicit affiliation disclosure appears clearly in both post body and any product-mentioning comment drafts.
3. Separate final deliverable reporting into:
   - **Observed**: Subreddit rules, post formats, flair options, or existing threads directly verified in current session inputs.
   - **Inferred**: Tone, framing, or timing recommendations derived from observed community norms.
   - **Proposed**: Publish-ready title, flair suggestion, post/comment copy, and follow-up reply angles.
   - **Unverified**: Live moderator acceptance, AutoModerator filter thresholds, and expected organic reach or conversion outcomes.

## Primary references

- [Reddit Policies Hub](https://www.redditinc.com/policies)
- [Reddit Help: Public Content Policy](https://support.reddithelp.com/hc/en-us/articles/360043513151-Public-Content-Policy)
- [Reddit Help: What constitutes spam? Am I a spammer?](https://support.reddithelp.com/hc/en-us/articles/360043504051-What-constitutes-spam-Am-I-a-spammer)
- [Reddit Help: Reddiquette](https://support.reddithelp.com/hc/en-us/articles/205926439-Reddiquette)
- [FTC: Disclosures 101 for Social Media Influencers](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers)

## Related Skills

- **reddit-ads**: Paid Reddit Promoted Posts, subreddit targeting, and campaign spend management
- **community-forum**: Organic participation across Hacker News, Discourse, Stack Overflow, and other forums
- **indie-hacker-strategy**: Early-user acquisition, transparent founder storytelling, and launch feedback loops
- **cold-start-strategy**: Initial traction channels and community seeding for new products
- **parasite-seo**: High-authority third-party platform visibility in search results
