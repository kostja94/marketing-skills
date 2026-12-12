---
name: twitter-x-posts
description: Creates and optimizes organic X (Twitter) posts, threads, X Articles, and build-in-public updates. Use when drafting X copy or reply hooks for For You distribution; use paid-ads-strategy for paid X ads and twitter-cards for link card meta tags.
metadata:
  version: 2.0.0
---

# X (Twitter) Organic Posts & Growth

> Read root `{project}.md` first if present to align with brand voice, target audience, and product positioning.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| Organic X copy, threads, X Articles, build-in-public | **twitter-x-posts** (this skill) | Do not cite unverified static lift/CTR percentages or guaranteed reach numbers |
| Paid X campaigns and ad spend | **paid-ads-strategy** | Never trigger live ad spend, paid boosts, or unapproved production posts |
| Link preview meta tags and card images | **twitter-cards**, [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`twitter-card-image-generator`) | Never fabricate testimonials, reviews, or unverified product benchmarks |
| Analytics instrumentation and post tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) | External UTM/funnel tracking lives outside organic copy generation |

## Organic ranking signals and link placement

X's `For You` feed uses a multi-stage retrieval and transformer ranking pipeline (Phoenix / `xai-org/x-algorithm`) that predicts user action probabilities rather than relying on raw like counts alone.

- **Prioritize high-intent engagement**: Replies, back-and-forth author reply chains, mutual-follow conversations, reposts/quotes, profile follows, and share-link actions carry substantially higher positive signal than passive likes.
- **Optimize for dwell time and completion**: Native text that holds attention, structured threads, and long-form X Articles benefit from continuous reading and completion signals, whereas engagement bait ("RT if you agree") risks mutes, blocks, or "Not Interested" penalties that severely suppress reach.
- **Reward bookmark and share utility**: Actionable frameworks, teardown checklists, and reference artifacts drive saves and external shares; frame hooks around a concrete takeaway or open question.
- **Prevent external link suppression**: Unprompted outbound URLs in main posts often receive reduced out-of-network distribution. Keep the primary post self-contained (native context, screenshot, or clip) and place external URLs in a follow-up reply, bio, or native X Article when reach is the goal.

## Formats: posts, threads, X Articles, and build-in-public

- **Standard vs. long-form posts**: Standard posts cap at 280 characters (all URLs count as 23 characters via `t.co`); X Premium expands post capacity up to 25,000 characters. Front-load the hook in the first 1-2 lines before fold truncation.
- **Threads**: Use 3-6 connected posts (`1/N`) when breaking down workflows or teardowns. Lead with a standalone hook (avoid generic "A thread:" openers), keep each post scannable on one idea, and end with an open question or summary CTA.
- **X Articles**: Available to eligible X Premium / verified organization tiers for rich-formatted long-form publishing (headings, lists, inline images, and embedded videos/posts, up to 100,000 characters). Publish flagship essays natively on X to capture dwell time, then quote-post key excerpts into the feed.
- **Founder build-in-public**: Share real shipping changelogs, architectural trade-offs, customer problem discoveries, and honest lessons. Keep metrics grounded in **observed** first-party numbers and disclose product affiliation clearly.

## Media specs, API limits, and compliance

- **Native media**: Upload crisp 16:9 (`1200x675`) or `1:1` images (up to 4 images per post, max 5 MB each; GIFs up to 15 MB; avoid mixing images and video in one API post). Native video outperforms text-only posts when completion rate is high; keep clips focused and captioned for muted autoplay. Always populate descriptive alt text (up to 1,000 characters on X; keep concise `<= 420` chars when cross-posting).
- **X API v2 publishing**: Programmatic posting uses OAuth 2.0 user context (`tweet.write`, `media.write`) with chunked upload (`POST /2/media/upload` `INIT`/`APPEND`/`FINALIZE`, polling `STATUS` for video) followed by `POST /2/tweets`. Chain threads via `reply.in_reply_to_tweet_id` and respect pay-per-use credit pricing and rate limits.
- **Paid partnership disclosure**: Toggle X's native **Paid Partnership** content disclosure flag in the composer (or via `...` -> **Add content disclosure** post-publish) for any compensated, gifted, or affiliate promotion to satisfy FTC and X rules. Never use automated reply pods or spam workflows.

## Verification and deliverable

Before finalizing copy or scheduling payloads, run these checks:

1. Verify character counts (`<= 280` for standard posts, counting each URL as `23`), hook clarity, and absence of unprompted main-post outbound links unless explicitly requested.
2. Confirm media aspect ratios, file sizes (`<= 5 MB` images), alt text, and Paid Partnership disclosure status where commercial relationships apply.
3. Structure any review or strategy output into **observed** (exact post metrics, character counts, API responses), **inferred** (audience resonance hypotheses), **proposed** (copy variants, thread structure, reply-link placement), and **unverified** (production ranking weights or projected reach).

## Primary references

- [X Help Center: About X Articles](https://help.x.com/en/using-x/articles)
- [X Rules & Policies: Paid Partnerships Disclosure](https://help.x.com/en/rules-and-policies/paid-partnerships)
- [X API v2: Posts Reference](https://docs.x.com/x-api/posts)
- [xAI: X Feed Ranking Algorithm (`x-algorithm`)](https://github.com/xai-org/x-algorithm)

## Related Skills

- **paid-ads-strategy**: Paid X campaigns, audience targeting, and budget governance
- **twitter-cards**: Twitter Card and `twitter:image` tags for external link previews
- **indie-hacker-strategy**: Founder-led growth, build-in-public positioning, and early traction
- **employee-generated-content**: Personal-account distribution by engineers and team members
- **article-content**: Long-form source drafts repurposed into threads or native X Articles
- [Social Cards Skills](https://github.com/kostja94/social-cards-skills) (`twitter-card-image-generator`): Automated social preview card image rendering
