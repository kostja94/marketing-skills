---
name: linkedin-posts
description: Creates and optimizes organic LinkedIn posts, PDF document carousels, and profile-vs-page strategies for B2B reach. Use when drafting LinkedIn copy, hooks, or carousel outlines. For paid campaigns or Thought Leader Ads, use linkedin-ads.
metadata:
  version: 2.0.0
---

# LinkedIn Posts

> Read `.context/{project}.md` first if present to align with brand voice, compliance rules, and active B2B goals.

## Scope and boundaries

| Concern | Owner | Notes |
| --- | --- | --- |
| Organic LinkedIn posts, hooks, carousels, Articles | **linkedin-posts** | Copy structure, dwell-time design, surface routing |
| Paid promotion and Thought Leader Ads | **linkedin-ads** | Budgeted campaigns, targeting, ad formats |
| Coordinated staff commentary programs | **employee-generated-content** | Enablement kits and practitioner voices |
| External link card previews (`og:*` tags) | **open-graph** | Destination metadata before sharing URLs |
| Cross-channel visual and slide design | **visual-content** | Asset production; [Social Cards Skills](https://github.com/kostja94/social-cards-skills) for share cards |
| Post-level attribution and traffic measurement | [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) | Downstream conversion and referral tracking |

**Negative boundaries:** Never cite static unverified reach/engagement percentages or price benchmarks as guarantees, never fabricate customer quotes, metrics, or endorsements, and never publish live posts or trigger external automation tools without explicit user approval.

## Organic Reach, Dwell Time, and Anti-Bait Compliance

- **Dwell time and depth:** LinkedIn's feed blends 1st-degree connections, follows, and interest-matched out-of-network distribution using semantic relevance and behavioral signals. Expanding "See more," swiping through slides, and reading substantive replies indicate positive dwell; rapid scroll-past acts as a negative signal.
- **Anti-bait compliance:** LinkedIn Professional Community Policies prohibit engagement bait (comment-gating like "Comment GUIDE," forced reaction polls, tagging non-relevant members, and coordinated engagement pods or unauthorized automation). End posts with genuine, open-ended practitioner questions and reply promptly to real comments.
- **External-link nuance:** LinkedIn does not enforce a blanket ban on URLs in post bodies, but outbound links pull attention off-platform and can compress in-feed dwell time. If the click is primary, state the payoff clearly before the URL and verify destination **open-graph** tags; if in-feed reach and discussion are primary, deliver the full insight natively and place optional reference links in the first comment or profile Featured section—then compare results in [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`).

## Formats, Document Carousels, and Copy Specs

- **Plain text and hooks:** Standard posts cap at `3,000` characters, truncating behind "See more" around `140–210` characters depending on viewport. Lead with a concrete result, trade-off, or specific tension—never generic greetings or hashtag walls.
- **Document carousels (PDF):** Upload multi-page PDFs (LinkedIn Documents API / composer supports PDF, PPT, PPTX, DOC, DOCX up to `100 MB` and `300` pages) in a `4:5` portrait aspect ratio (`1080x1350`) for mobile feed legibility. Structure `5–12` concise slides: Slide 1 hook, one idea per body slide, concise recap, and a clear non-bait CTA.
- **Articles and Newsletters:** Public Articles and Newsletters are indexable by search engines and AI systems, whereas short feed posts remain login-gated. Use Articles for durable reference depth, not as a substitute for feed cadence.
- **API publishing (2025–2026):** Programmatic integrations should target the LinkedIn Posts API and Documents API (which replace the deprecated `ugcPosts` and Shares APIs) using required `Linkedin-Version: {YYYYMM}` and `X-Restli-Protocol-Version: 2.0.0` headers.

## Founder Profile vs. Company Page Synergy

- **Split by trust contract:** Company Pages carry verifiable organizational records—product releases, approved customer proof, hiring waves, and policy updates. Personal profiles (founders, product leads, engineers) carry situated judgment, trade-off analysis, and direct comment debate.
- **Staggered amplification:** Publish the canonical milestone on the Company Page first, then stagger **employee-generated-content** perspectives with distinct role-specific takeaways rather than identical copy-paste reshares. When an organic founder post resonates and needs paid scale, hand off to **linkedin-ads** for Thought Leader Ad amplification.

## Verification and deliverable

Before finalizing copy or carousel briefs, verify constraints (e.g., `python -c "hook='...'; body='...'; print(len(hook), len(body))"` to confirm hook `<= 210` chars and body `<= 3000` chars), confirm PDF exports stay under `100 MB` and `300` pages with readable mobile typography, and audit for engagement-bait phrasing or unverified claims. Deliver the hook, full post copy with character count, slide-by-slide outline (if carousel), and surface recommendation (Profile vs. Page), separating findings into **observed**, **inferred**, **proposed**, and **unverified**.

## Primary references

- [Get started with posting on LinkedIn](https://www.linkedin.com/help/linkedin/answer/a518996)
- [How the LinkedIn Feed ranks content](https://www.linkedin.com/help/linkedin/answer/a9554004)
- [Upload and share documents on LinkedIn](https://www.linkedin.com/help/linkedin/answer/a518909)
- [LinkedIn Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies)
- [LinkedIn Posts API (Microsoft Learn)](https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/posts-api)

## Related Skills

- **linkedin-ads**: Paid LinkedIn campaigns, sponsored content, and Thought Leader Ads
- **employee-generated-content**: Coordinated practitioner and leadership commentary
- **open-graph**: Link preview metadata for external URLs shared in posts
- **entity-seo**: Cross-platform person and organization `sameAs` consistency
- **visual-content**: Carousel and feed visual asset direction
- [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`): Post-level referral and conversion tracking
