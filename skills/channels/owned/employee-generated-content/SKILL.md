---
name: employee-generated-content
description: Plans and structures founder and employee-generated content (EGC) advocacy programs across LinkedIn and X, covering editorial enablement, proof banks, Thought Leader Ads, and disclosure compliance. For post-level LinkedIn copywriting, use linkedin-posts.
metadata:
  version: 2.0.0
---

# Employee-Generated Content (EGC)

> Read .context/{project}.md first if present to align with brand voice, product claims, compliance rules, and active channels.

## Scope and boundaries

| Concern | Owner | Notes |
|---------|-------|-------|
| Advocacy strategy, voice tiers, proof bank | **employee-generated-content** | Internal voices; distinct from paid external creators |
| LinkedIn or X post-level copy and hooks | **linkedin-posts** / **twitter-x-posts** | Individual post structure and cadence |
| Paid campaign setup and targeting | **linkedin-ads** | Campaign Manager budgets and audience lists |
| Link attribution and UTM analytics | [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`) | Tracking employee-shared destination links |

- Never invent engagement lifts, reach multipliers, conversion percentages, or pricing benchmarks as guaranteed outcomes.
- Never fabricate employee testimonials, product reviews, or customer endorsements, and never mandate identical copy-paste posting across employee accounts.
- Never publish to live personal profiles or mutate live ad spend in Campaign Manager without explicit author consent and stakeholder approval.

## Program architecture and enablement

1. **Separate voice tiers cleanly**:
   - **Signature Voices (1-3 leads)**: Founders or product-line leads handling major launches, technical direction, and transparent incident updates.
   - **Practitioners (5-20 builders)**: Engineers, PMs, DevRel, and solutions staff sharing real workflows, architecture lessons, and dogfooding notes.
   - **Voluntary Advocates**: Broad staff opting in to amplify milestones with personal commentary rather than mandated quotas.
2. **Replace copy-paste templates with a shared proof bank**:
   - Maintain a centralized proof bank of verified product facts, changelogs, redacted diagrams, and customer-safe metrics with multiple angle prompts instead of one-click identical scripts.
   - Run 15-minute practitioner interviews to extract raw stories and provide 2-3 tone-matched draft options while preserving each author's natural cadence.
3. **Define permissive guardrails**: Document what staff may share freely (public docs, workflow learnings, sanitized architecture) versus restricted items (unannounced pricing/roadmap, customer PII, unverified claims).

## Channel execution and amplification

- **LinkedIn organic & Company Page limits**: LinkedIn retired its native My Company tab, Employee Advocacy tab, and Curator admin role in late 2024 (migrating Curators to Analysts). Page admins can still trigger `Notify employees` (rate-limited) for key Company Page updates or rely on lightweight third-party workflows.
- **LinkedIn Thought Leader Ads**: Sponsor high-signal organic employee posts in Campaign Manager after requesting and receiving explicit member consent. Advertisers cannot add custom intro copy, headlines, or separate CTA buttons inside the ad unit, and multi-image, poll, document, or reshared posts are ineligible; place any tracked destination link directly inside the author's original post before promotion.
- **X (Twitter) practitioner cadence**: Treat X as a primary real-time surface for product demos, workflow threads, and incident transparency, paired with single-owner messaging during outages to avoid conflicting statements. Avoid coordinated copy-paste bursts or automated mass-amplification that violate X's platform manipulation rules.

## Disclosure compliance and measurement

- **Material connection disclosures**: Under FTC Endorsement Guides, employment is a material connection. Staff endorsing employer products on personal social accounts or third-party review sites must include clear, conspicuous in-post disclosures (such as naming their role or company); profile bios alone and ambiguous tags are insufficient.
- **Native commercial labels**: When posts involve compensated promotions or sponsored partnerships on X, enable X's native Paid Partnership disclosure where required alongside plain-language clarity.
- **Outcome measurement**: Track directional signals rather than vanity impressions alone—UTM-tagged referrals to docs or landing pages via [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`), branded search lift, qualified demo citations, and community thread references.

## Verification and deliverable

- Confirm every planned campaign step verifies: author consent recorded (for Thought Leader Ads), eligible post format selected, in-post employment disclosure present, and non-duplicate drafts across participants.
- When advising or auditing an EGC program, separate findings into **observed** (existing profiles, live posts, analytics), **inferred** (audience fit, channel gaps), **proposed** (tiering, proof bank workflow, ad amplification), and **unverified** (untested conversion lift or platform reach assumptions).

## Primary references

- [LinkedIn Marketing Solutions Help](https://www.linkedin.com/help/lms) — Thought Leader Ads eligibility, member approval workflow, and Campaign Manager creative constraints.
- [FTC Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) — Material connection disclosure rules for employees on personal accounts and review sites.
- [FTC Endorsements, Influencers, and Reviews Hub](https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews) — Regulatory framework for truthful endorsements and review compliance.
- [X Platform Manipulation and Spam Policy](https://help.x.com/en/rules-and-policies/platform-manipulation) — Rules against coordinated inauthentic amplification and artificial engagement.
- [X Paid Partnerships Policy](https://help.x.com/en/rules-and-policies/paid-partnerships) — Native commercial disclosure requirements on X.

## Related Skills

- **linkedin-posts**: Post-level hooks, formatting, and cadence for LinkedIn personal profiles.
- **twitter-x-posts**: Thread structure and native publishing practices on X.
- **linkedin-ads**: Campaign Manager setup, ICP targeting, and Thought Leader Ads budgeting.
- **creator-program**: External creator and ambassador pipelines distinct from internal employees.
- **integrated-marketing**: Aligning employee voices across owned, earned, and paid media.
- [Open Analytics](https://github.com/kostja94/open-analytics) (`traffic-analysis`): UTM tagging and attribution for employee-shared links.
