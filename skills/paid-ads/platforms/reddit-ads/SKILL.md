---
name: reddit-ads
description: Plans and audits Reddit Ads using Free-Form Ads, Conversation Placement, keyword and subreddit targeting, comment moderation, and Pixel plus CAPI deduplication. Use for paid Reddit campaigns and tracking. For organic Reddit threads, use reddit-posts.
metadata:
  version: 2.0.0
---

# Paid Ads: Reddit Ads

> Read root `{project}.md` first if present to align with project positioning, restricted verticals, approved target subreddits, and conversion events.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Paid campaign architecture, Free-Form Ads, Conversation Placement, Pixel + CAPI deduplication | **reddit-ads** |
| Cross-channel paid budget split and channel selection | **paid-ads-strategy** |
| Organic community posts, AMAs, and non-paid thread participation | **reddit-posts** |
| Paid landing page messaging and post-click conversion UX | **copywriting**, **conversion-optimization**, [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| Cross-channel attribution and web event instrumentation | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

Negative boundaries:
- Do not cite static CPC/CPM/CTR benchmarks, conversion lifts, or unverified minimums as guarantees.
- Do not fabricate testimonials, user reviews, endorsements, or bypass Reddit advertising policies, age gates, or special-vertical restrictions.
- Do not mutate live campaigns, budgets, ad statuses, or production tracking tags without explicit operator approval.

## Placements, Formats, and Targeting

- **Free-Form Ads**: Native long-form post ads supporting rich text (bold, bullets, blockquotes, spoilers), inline links, and mixed media (images, GIFs, video). Always upload a dedicated thumbnail (square, 4:3, or 16:9) because Free-Form Ads do not auto-generate feed/conversation previews.
- **Conversation Placement**: Renders ads inside active discussion pages—beneath the post and nested between comments—where high-intent readers evaluate solutions. This is comment-thread placement, **not** inbox DMs. Pair feed and conversation placements unless isolation testing requires splitting them.
- **Keyword + Subreddit Targeting**: Combine **contextual keyword targeting** in Conversation Placement (matching live discussion terms) with **behavioral keyword targeting** in Feed and curated subreddit lists. Layer negative keywords, community blocklists, and inventory exclusions to protect brand safety.
- **Policy & Vertical Guardrails**: Prohibited claims and banned categories apply across all keywords. Sensitive support communities (e.g., addiction, mental health, trauma support) are off-limits, and restricted verticals (finance/crypto, healthcare, alcohol, gambling, housing, employment) require required disclosures, certifications, or restricted audience settings.

## Comment Moderation SOP (On vs. Off)

New Reddit ads default to **comments off**. Keep comments off unless an administrator-role moderator is staffed to monitor the live thread.

1. **Pre-launch**: Only check **Allow comments on Reddit post** in the New Post editor when FAQ handling or community proof outweighs moderation overhead.
2. **Active moderation** (`Ads Dashboard -> More Options -> View Post -> Open URL`, requires business account administrator access):
   - Pin and **distinguish** one official reply at the top with clear product facts, disclosures, and support links.
   - Delete off-topic derailment or spam; approve false-positive removals where appropriate.
   - Use **Lock comments** immediately if off-brand hostility, misinformation, or unstaffed hours create risk; **Unlock comments** only when coverage resumes.

## Reddit Pixel and CAPI Deduplication

When running the browser-side Reddit Pixel alongside the server-side Conversions API (CAPI), deduplicate every shared conversion event:

- Pass the exact same unique string identifier as `conversionId` in the Pixel call and `metadata.conversion_id` in the CAPI JSON payload (e.g., unique order/transaction ID—never a static string).
- Enforce CMP consent gating (GDPR/CCPA/state privacy laws) and pass Reddit `data_processing_options` / **Limited Data Use (LDU)** flags where required before sending CAPI conversion payloads or hashed match keys.
- Ensure event type (and exact custom event name) matches across both paths and arrives within **48 hours**; Reddit evaluates deduplication **hourly**.
- When duplicates match, Reddit retains the event with richer metadata and match keys; on equal quality, the earliest received event wins.

## Verification and deliverable

- Confirm in Reddit Ads Manager / Events Manager that `conversionId` and `metadata.conversion_id` share identical non-empty per-event IDs, pixel + CAPI match keys align, comment toggle matches the moderation staffing decision, and restricted subreddits/disclosures are checked.
- Inspect local codebase Pixel/CAPI emitters (e.g., `rg -n "conversionId|conversion_id|rdt\("`) before proposing edits.
- Present every audit or campaign plan separated cleanly into **observed** (verified in files, Ads Manager, or tool output), **inferred** (derived from architecture or logs), **proposed** (recommended changes awaiting approval), and **unverified** (missing live data, placement splits, or policy approval status).

## Primary references

- [Reddit Business Help: Free-Form Ads](https://business.reddithelp.com/s/article/Free-form-Ads)
- [Reddit Business Help: Free-Form Ad Specifications](https://business.reddithelp.com/s/article/free-form-ad-specifications)
- [Reddit Business Help: Managing Ads with Comments On](https://business.reddithelp.com/s/article/Managing-ads-with-comments-on)
- [Reddit Business Help: Install the Reddit Pixel on Your Website](https://business.reddithelp.com/s/article/Install-the-Reddit-Pixel-on-your-website)
- [Reddit Business Help: Conversion Event Deduplication](https://business.reddithelp.com/s/article/event-deduplication)

## Related Skills

- **reddit-posts**: Organic subreddit participation and community-native copy alignment
- **paid-ads-strategy**: Channel selection, funnel fit, and budget allocation across paid platforms
- **copywriting**: Value-first headlines and rich-text narrative matching Reddit tone
- **conversion-optimization**: Post-click landing page alignment and friction reduction
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`): Dedicated landing pages for paid traffic
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`): Cross-channel conversion tracking setup
