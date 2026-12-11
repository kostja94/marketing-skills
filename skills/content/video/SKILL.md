---
name: video-marketing
description: Plans multi-format video content strategy, scripting, short-form hooks, long-to-short repurposing, and caption accessibility. Use youtube-seo for YouTube metadata, tiktok-captions for TikTok SEO, or video-optimization for site embeds.
metadata:
  version: 2.0.0
---

# Video Marketing

> Read `.context/{project}.md` first if present to align with brand positioning, target audience, product claims, compliance rules, and active video channels.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Multi-format video strategy, scripting, hooks, repurposing, caption accessibility | **video-marketing** |
| YouTube channel metadata, CTR packaging, chapters, Shorts funnels | **youtube-seo** |
| TikTok organic scripts, 3-layer search captions, 9:16 safe zones | **tiktok-captions** |
| Website video Watch Pages, `VideoObject` schema, video sitemaps | **video-optimization** |
| Paid video creative testing, bidding, and ad placements | **youtube-ads**, **tiktok-ads** |
| Cross-channel video traffic and conversion attribution | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`) |

- Never cite unverified static engagement uplifts, retention percentages, or production pricing estimates as guarantees.
- Never fabricate testimonials, customer reviews, product capabilities, or undisclosed paid or synthetic endorsements.
- Never publish directly to live social accounts, mutate production video assets, or commit ad spend without explicit user approval.

## Format Strategy: Short-Form Hooks vs. Deep Demos & Webinars

Select the video format by buyer stage and information density rather than forcing one edit across every channel:

| Format | Primary goal | Opening window | Core structure | Primary channels |
| --- | --- | --- | --- | --- |
| Short-form clip (`9:16` / `1:1`) | Top-of-funnel discovery, single takeaway | `0-3s` visual + verbal hook | Hook -> Context -> Proof/Payoff -> Next-step CTA | TikTok, Reels, YouTube Shorts |
| Product demo / explainer | Feature evaluation, objection handling | `0-15s` outcome promise | Problem -> Live walkthrough -> Differentiator -> CTA | YouTube long-form, product pages |
| Webinar / workshop | Authority building, multi-stakeholder education | `0-60s` agenda + stakes | Stakes -> Modular chapters -> Live Q&A -> Resource CTA | Live stream + on-demand replay |

- Keep short-form clips focused on one concrete problem or payoff; YouTube Shorts supports vertical and square uploads up to 3 minutes, while feed-first platforms favor tighter pacing when the takeaway is simple.
- Use long-form demos and webinars where buyers need workflow proof, pricing context, or technical depth before converting.

## Narrative Scripting & Long-to-Short Repurposing

- **Short-form scripting (`0-3s` hook)**: Open with a specific visual state change or concrete claim (story-driven, contrarian, question, or result-focused) and skip channel intros. Pair PAS (Problem-Agitate-Solve) or Hook-Value-CTA with clean `9:16` framing so captions and focal subjects stay inside platform UI safe zones.
- **Long-form scripting (`0-30s` hook)**: Confirm the title promise immediately, preview the core deliverable in the opening 30 seconds, and organize the body into self-contained modular sections so timestamps map cleanly to chapters for **youtube-seo** and Key Moments for **video-optimization**.
- **Long-to-short repurposing pipeline**: Design webinars, interviews, and demos with clean isolated vocal audio and centered subject framing so discrete 20-60s insights stand alone without missing context. Export clean masters without cross-platform watermarks and re-time on-screen hooks rather than uploading raw horizontal crops.

## Caption Accessibility & 2025-2026 Disclosure Compliance

- **WCAG 2.2 captioning and alternatives**: Provide accurate synchronized closed captions (`.srt`/`.vtt` or proofread platform tracks capturing dialogue, speaker changes, and meaningful sound cues) for prerecorded video (Level A) and live streams or webinars (Level AA). Add audio description or a descriptive transcript when on-screen actions or charts carry essential meaning (Level A/AA).
- **Synthetic and altered media labels**: Disclose realistic AI-generated or meaningfully altered people, voices, places, or events using native platform controls (YouTube Studio altered/synthetic content settings; TikTok AI-generated content toggles and C2PA metadata). Routine edits such as color grading, noise cleanup, script brainstorming, and clearly stylized animation do not require realistic-media labels.
- **Commercial and FTC endorsements**: For paid sponsorships, affiliate links, gifted products, or employee endorsements, place clear, plain-language disclosures (`Ad`, `Paid partnership`, `Sponsored`) inside the video itself—both verbally and as readable on-screen text—alongside native platform branded-content toggles rather than relying on buried captions or vague abbreviations.

## Verification and deliverable

Before finalizing a video plan or script, check: (1) format-to-funnel alignment, (2) 2-3 hook variants matching the `0-3s` or `0-30s` opening window, (3) clean clip boundaries for long-to-short repurposing, (4) verified caption/transcript parity and safe-zone legibility, and (5) explicit commercial and synthetic-media disclosure flags. Separate final reporting into **observed** (existing channel assets, scripts, platform specs), **inferred** (retention risks, repurposing gaps), **proposed** (format mix, scripts, hooks, compliance edits), and **unverified** (post-publish watch time, completion rate, and conversion lift).

## Primary references

- [YouTube Help: Get started creating YouTube Shorts](https://support.google.com/youtube/answer/10059070)
- [YouTube Help: Disclosing use of altered or synthetic content](https://support.google.com/youtube/answer/14328491)
- [W3C WCAG 2.2: Guideline 1.2 Time-based Media](https://www.w3.org/TR/WCAG22/#time-based-media)
- [W3C WAI: Making Audio and Video Media Accessible](https://www.w3.org/WAI/media/av/)
- [FTC: Disclosures 101 for Social Media Influencers](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers)

## Related Skills

- **youtube-seo**: YouTube titles, thumbnails, descriptions, chapters, and Shorts-to-long-form funnels
- **tiktok-captions**: TikTok organic scripts, 3-layer search captions, and `9:16` safe zones
- **video-optimization**: Website video Watch Pages, `VideoObject` schema, and video sitemaps
- **content-marketing**: Cross-channel editorial planning, distribution, and content repurposing
- **podcast-marketing**: Audio-first episodes and video-podcast repurposing workflows
- **influencer-marketing**: Creator briefs, UGC sourcing, and endorsement compliance
