---
name: product-hunt-launch
description: Plans and executes compliant Product Hunt launches, covering asset specs, maker comments, launch-day triage, and badge capture. Use when preparing or running a PH submission. For multi-directory listings beyond PH, use directory-submission.
metadata:
  version: 2.0.0
---

# Product Hunt Launch

> Read .context/{project}.md first if present to align with project positioning, audience, launch timing, and conversion goals.

## Scope and boundaries

| Concern | Owner | Boundary |
|---------|-------|----------|
| PH readiness, listing copy, maker comment, launch-day triage, badges | **product-hunt-launch** | PH is a single-day discovery spike, not a sustained acquisition channel |
| Multi-platform software directories and listing copy beyond PH | **directory-submission** | Use for G2, Capterra, TAAFT, and curated lists |
| Broader zero-to-one launch sequencing across channels | **cold-start-strategy** | Use for channel selection outside PH |
| Post-click signup flow and activation | **conversion-optimization** | Use for landing page and onboarding changes |
| Standalone waitlist pages and launch press kits | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`, `media-kit-page-generator`) | External repo owns page generation |
| UTM attribution and referral funnel tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) | External repo owns analytics setup |

- Never fabricate upvote counts, placement guarantees, traffic lifts, or user reviews; never publish or mutate live submissions, ads, or production pages without explicit user approval.

## Pre-launch readiness and 2025-2026 changes

- **Teaser deprecation**: Product Hunt retired Ship earlier and discontinued **Coming Soon** teaser pages in August 2025; scheduled launches stay hidden until live, while draft submissions can create a forum thread for pre-launch updates. Capture pre-launch emails on an owned waitlist page via [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) instead of relying on platform teaser notifications.
- **Account and scheduling**: Self-hunting from a personal, verified account is standard; company or brand accounts cannot post or comment. Launches go live at 12:01 AM Pacific Time for 24 hours; schedule at least 48 hours ahead for curation review, picking a day when makers can actively engage.

| Listing field | Requirement and guidance |
|---------------|--------------------------|
| **Launch name** | Up to 40 characters; product name only, without taglines or emojis |
| **Tagline** | Up to 60 characters; plain benefit statement, avoiding hype claims (`#1`, `best`) |
| **Description** | Up to 500 characters; problem solved and core value |
| **Logo and gallery** | Clean JPG/GIF logo plus 1270x760 px screenshots showing product in use (3+ visuals and a <2-minute demo video or walkthrough recommended) |
| **Metadata** | Relevant launch tags, co-makers, and clear pricing tier disclosure |

## Maker comment and compliant outreach

- **Pinned maker comment**: Publish immediately at launch covering who you are, the origin problem, 2-3 core capabilities in plain language, target audience, and an open feedback question.
- **Anti-manipulation rules**: Never ask or incentivize users to upvote (`Please upvote us`), join upvote-exchange pods, or trigger new-account vote bursts. Product Hunt weights account credibility and genuine engagement over raw vote counts and filters or penalizes coordinated voting. Invite supporters to test the product and share honest feedback.

## Launch-day triage and post-launch capture

- **Launch-day triage**: Monitor comments throughout the 24-hour Pacific window, answer questions substantively rather than posting generic thanks, log feature requests, and fix broken onboarding or links immediately.
- **Post-launch conversion and badges**: Generate **Featured** or **Top Post** HTML embeds directly from the live post's **Embed** menu (Light, Neutral, or Dark theme), follow up with launch signups, and track referral conversion with UTM parameters via [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`).
- **API and relaunches**: Read posts, makers, and comments programmatically via the GraphQL API v2 (`https://api.producthunt.com/v2/api/graphql`) using OAuth 2.0 or a Developer Token. Only relaunch after a major product redesign or pivot and an extended cooldown.

## Verification and deliverable

1. Verify listing field character limits (`name` <= 40, `tagline` <= 60, `description` <= 500), gallery readability at 1270x760 px, and active personal maker account access.
2. Audit the maker comment and all outreach messages to confirm zero upvote solicitation, zero fabricated claims, and working UTM destination links.
3. Separate final launch-plan reporting into **observed** (live URLs, verified asset dimensions, official PH guidelines), **inferred** (audience fit, launch-day timing trade-offs), **proposed** (tagline options, maker comment draft, triage checklist), and **unverified** (leaderboard rank, weighted vote impact, conversion rate).

## Primary references

- [Product Hunt Help Center](https://help.producthunt.com/)
- [Product Hunt Launch Guide](https://help.producthunt.com/en/collections/331393-launch-guide)
- [Product Hunt Launch Submission](https://www.producthunt.com/launch)
- [Product Hunt GraphQL API v2 Docs](https://api.producthunt.com/v2/docs)
- [Product Hunt Terms of Service](https://www.producthunt.com/terms)

## Related Skills

- **directory-submission**: Multi-platform directory submissions and paste-ready copy outside Product Hunt
- **cold-start-strategy**: Broader early-traction sequencing across channels
- **indie-hacker-strategy**: Community-led launches and early adopter feedback loops
- **conversion-optimization**: Post-launch landing page activation and signup conversion
- [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`): Launch press kits, screenshots, and waitlist pages
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`): UTM tagging and Product Hunt referral attribution
