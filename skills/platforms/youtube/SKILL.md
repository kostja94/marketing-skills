---
name: youtube-seo
description: Optimizes YouTube titles, thumbnails, descriptions, chapters, and Shorts funnels for Search and Suggested discovery. Use for channel metadata, CTR packaging, and retention hooks; use video-optimization for site embeds or youtube-ads for paid campaigns.
metadata:
  version: 2.0.0
---

# YouTube SEO

> Read root `{project}.md` first if present to align with channel positioning, target queries, audience persona, and disclosure policies before drafting metadata.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| YouTube Search & Suggested metadata, CTR packaging, 30s hooks, chapters, Shorts funnels | **youtube-seo** |
| Website-embedded video SEO, `VideoObject` schema, and video sitemaps | **video-optimization** |
| YouTube paid video campaigns, bidding, and In-Stream, In-Feed, Shorts, and Demand Gen creatives | **youtube-ads** |
| Full scriptwriting, narrative pacing, and multi-channel video distribution | **video-marketing** |
| AI Overviews and cross-platform LLM citation optimization | **generative-engine-optimization** |
| Cross-channel traffic attribution and analytics instrumentation | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`) |

- Never cite unverified static lift percentages, CTR/RPM benchmarks, or pricing estimates as guarantees.
- Never fabricate viewer claims, social proof, or undisclosed paid-promotion/AI-content statements.
- Never mutate live YouTube Studio metadata, thumbnails, or Data API resources without explicit user confirmation.

## CTR packaging and first-30s retention

- **Title and thumbnail pairing**: Build a clear curiosity gap without clickbait; keep the primary query in the first 50-60 characters (Studio limit: 100 chars) and use high-contrast custom thumbnails that complement rather than repeat the title text verbatim.
- **Native A/B testing**: For eligible long-form and post-Premiere videos (requires Advanced Features on desktop), run YouTube Studio's A/B testing (`Test & Compare`) with up to 3 thumbnails, titles, or paired combinations; YouTube picks winners by **watch time share** per impression rather than raw CTR, penalizing misleading hooks.
- **First-30s retention hook**: Confirm the title/thumbnail promise visually and verbally within the opening seconds, state the core outcome or stakes immediately, and remove prolonged branded intros.

## Description architecture, chapters, and Search/GEO indexing

- **Above-the-fold summary**: Put the primary query, core outcome, and key entity names in the first 2-3 lines (~150-160 characters) before mobile truncation; total description limit is 5,000 characters.
- **Manual chapters**: Start at `0:00`, include at least 3 ascending timestamps (`MM:SS` or `HH:MM:SS`) spaced >= 10 seconds apart, one per line, using query-aligned labels; manual chapters override auto-chapters and power Google Key Moments and AI passage retrieval. Place any `Correction:` block after the chapter list.
- **Captions, tags, and API quotas**: Upload or proofread closed captions so spoken terms index accurately for YouTube Search and AI grounding; keep tags concise and consistent. When automating via YouTube Data API v3, note that `search.list` and `videos.insert` use separate daily call budgets from the default 10,000-unit pool (`videos.update` and `thumbnails.set` cost 50 units each).

## Shorts vs. long-form funnel and 2025-2026 compliance

- **Shorts-to-long-form funnel**: Use vertical/square Shorts (supported up to 3 minutes) for top-of-funnel discovery and fast topic validation, then route interested viewers via the Shorts **Related Video** link, pinned comments, and series framing to long-form videos for depth, watch time, and Search/GEO authority.
- **Format constraints**: Native title/thumbnail A/B testing and chapter Key Moments target long-form videos, and Shorts over 1 minute with Content ID music claims face stricter blocking outside the Shorts Audio Library.
- **Mandatory disclosures**: Disclose realistic altered or synthetically generated media (cloned voices, face swaps, synthetic real-world events) in YouTube Studio—automated systems and C2PA signals can also apply prominent player or Shorts overlays—and set Paid Promotion and Made for Kids (COPPA) flags accurately.

## Verification and deliverable

- Check title length (<= 100 chars, front-loaded for ~60-char mobile display), opening description (~160 chars), chapter syntax (`0:00` start, >= 3 lines, >= 10s intervals), caption track status, and required compliance flags before publishing.
- Separate all audit findings and recommendations into **observed** (current Studio/API metadata, retention curve, caption state), **inferred** (packaging or drop-off hypotheses), **proposed** (title/thumbnail pairs, opening hook edits, chaptered descriptions, Shorts links), and **unverified** (projected CTR, watch-time lift, or search volume lacking live channel/tool data).

## Primary references

- [YouTube Help: Video Chapters](https://support.google.com/youtube/answer/9884579)
- [YouTube Help: A/B test titles & thumbnails](https://support.google.com/youtube/answer/13861714)
- [YouTube Help: Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491)
- [YouTube Help: Get started creating YouTube Shorts](https://support.google.com/youtube/answer/10059070)
- [YouTube Data API: Quota Calculator](https://developers.google.com/youtube/v3/determine_quota_cost)

## Related Skills

- **video-optimization**: Website-embedded video SEO, `VideoObject` schema, and video sitemaps
- **youtube-ads**: Paid YouTube campaigns, bidding, and In-Stream, In-Feed, Shorts, and Demand Gen formats
- **video-marketing**: Full video script structure, narrative pacing, and distribution planning
- **generative-engine-optimization**: Optimizing video transcripts and entities for AI Overview citations
- **keyword-research**: Discovering search demand and query intent for video topics
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`): Cross-channel attribution and telemetry
