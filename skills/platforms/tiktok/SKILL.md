---
name: tiktok-captions
description: Creates TikTok video scripts, SEO captions, 9:16 safe-zone layouts, and organic-to-Spark-Ads hooks when optimizing For You discovery or search intent. For paid campaign budgets and ad bidding, use tiktok-ads.
metadata:
  version: 2.0.0
---

# TikTok Captions & Organic Video Optimization

> Read root `{project}.md` first if present to align with brand voice, product claims, target audience, and compliance boundaries.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| Organic scripts, hooks, SEO captions | **tiktok-captions** | No paid media buying or bid management |
| Paid campaign setup, targeting, Spark budget | **tiktok-ads** | Hand off once an organic post is ready to boost |
| Post-level traffic and conversion attribution | [Open Analytics](https://github.com/kostja94/open-analytics) (`open-analytics`) | Do not infer revenue from view counts alone |
| Cross-channel video strategy and repurposing | **video-marketing**, **video-optimization** | Keep TikTok-native 9:16 pacing and UI framing |

- Never invent static performance uplift percentages, engagement guarantees, or fabricated reviews and testimonials.
- Never publish directly to live accounts, commit ad spend, or alter production assets without explicit user approval.

## For You Signals & Three-Layer TikTok SEO

TikTok distributes content through topic classification, initial audience batch testing, engagement ranking, and search matching. Optimize for one primary discovery signal per video rather than chasing generic trends:

| Target signal | Best-fit format | Execution rule |
|---------------|-----------------|----------------|
| Completion & rewatch | Tight problem-to-payoff demo | Open the loop in 0-3s and close it cleanly without dead air |
| Saves | Tutorials, checklists, routines | Structure numbered, reusable steps worth bookmarking |
| Shares | Relatable moments, comparisons | Anchor on a specific viewer situation or POV worth forwarding |
| Search intent | "How to," "best," "review," "vs" | Align the exact query across caption, on-screen text, and audio |

- **Align all three indexed text layers**: TikTok reads written captions, on-screen text (OCR), and spoken audio (speech-to-text). Place the target query in the opening caption sentence (first ~150 characters before truncation), in a 0-3s on-screen title card, and spoken verbatim in the opening 0-10s.
- **Use native query sources**: Pull phrasing from TikTok search autocomplete, "Others searched for," Creator Search Insights, and TikTok Creative Center Keyword Insights. Keep hashtags to 2-5 topic-relevant tags and avoid generic filler like `#fyp`.

## 3-Second Hooks & 9:16 Safe Zones

- **Hook in 0-3 seconds**: Pair a visual pattern interrupt (before-state, product in use, or direct comparison) with a specific opening line in the first 5-7 words; skip slow greetings or channel intros.
- **Technical & readability specs**: Export vertical 9:16 (1080x1920 px recommended; minimum 540x960 px) as `.mp4` or `.mov` (up to 10 min organic limit; keep quick demos concise). Use high-contrast, edited auto-captions for sound-off viewers.
- **Respect UI safe zones**: Keep hooks, subtitles, and product overlays clear of the top search/navigation bar, the right-side engagement rail, the left edge margin, and the bottom caption/CTA/Shop-card region; longer captions (up to 4,000 characters) expand the bottom overlay area.

## Organic-to-Spark-Ads Testing & Compliance

- **Test organically before boosting**: Hold format and core message steady while testing one hook or payoff variant per post, then authorize winning organic posts for Spark Ads via video authorization codes (Spark Ads inherit the source caption and eligibility status).
- **Commercial content disclosures**: Enable TikTok's **Disclose commercial content** toggle (`Your Brand` for self-promotion or `Branded Content` for third-party partnerships, gifted items, or affiliate commissions) and add plain-language disclosure at the top of the caption or on screen (`#ad` alone does not trigger platform labels or satisfy FTC clear-and-conspicuous standards).
- **AI-generated content (AIGC) & API rules**: Enable the **AI-generated content** toggle whenever realistic visuals, scenes, or synthetic voices appear (TikTok also auto-labels C2PA Content Credentials). Publishing via the Content Posting API requires app audit for public visibility and prohibits unauthorized watermarks.

## Verification and deliverable

- **Pre-publish checks**: Confirm the primary keyword appears in the caption lead, 0-3s on-screen text, and spoken intro; inspect 9:16 framing in TikTok's native or Ads Manager preview tool; verify commercial and AIGC toggles match the asset.
- **Deliverable & reporting**: Output (1) 0-3s hook + beat-by-beat script, (2) SEO-frontloaded caption + 2-5 niche hashtags, (3) 9:16 safe-zone placement notes, and (4) disclosure checklist. Separate all analysis into **observed** (verified inputs/preview checks), **inferred** (signal or audience hypotheses), **proposed** (script/caption variants), and **unverified** (live post-publish performance).

## Primary references

- [TikTok Ads Help Center: Spark Ads](https://ads.tiktok.com/resources/help/article/spark-ads)
- [TikTok Ads Help Center: Auction In-Feed Ads & Video Specs](https://ads.tiktok.com/resources/help/article/tiktok-auction-in-feed-ads)
- [TikTok Creative Center](https://ads.tiktok.com/business/creativecenter)
- [TikTok Support: AI-Generated Content Disclosure](https://support.tiktok.com/en/using-tiktok/creating-videos/ai-generated-content)
- [TikTok Developers: Content Posting API](https://developers.tiktok.com/docs/en/content-posting-api-get-started)

## Related Skills

- **tiktok-ads**: Paid campaign structure, bidding, and Spark Ads scaling
- **video-marketing**: Cross-platform short-form video strategy and distribution
- **video-optimization**: Video encoding, thumbnails, and playback retention workflows
- **influencer-marketing**: Creator seeding, briefs, and Spark Ads whitelisting
- **copywriting**: Direct-response hook frameworks and conversion messaging
