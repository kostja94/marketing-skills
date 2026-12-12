---
name: linkedin-ads
description: Plans, audits, and optimizes LinkedIn Ads for B2B lead generation and ABM using Thought Leader Ads, Lead Gen Forms, Matched Audiences, Insight Tag, and Conversions API. For organic posts use linkedin-posts; for channel mix use paid-ads-strategy.
metadata:
  version: 2.0.0
---

# LinkedIn Ads

> Read root `{project}.md` first if present to align with ICP, ACV/LTV economics, CRM pipeline stages, official LinkedIn Page, and compliance constraints.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Campaign Manager setup, B2B targeting, formats, Insight Tag + CAPI, bidding | **linkedin-ads** |
| Organic LinkedIn post structure, carousels, and voice | **linkedin-posts** |
| Cross-channel budget allocation and funnel role | **paid-ads-strategy** |
| Dedicated post-click landing pages for website conversion flows | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| Cross-channel attribution, UTMs, and ROAS measurement | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

Never quote static third-party CPC/CTR benchmarks as expected performance, never run misleading employment/income claims or violate special ad category policies, and never alter live campaign budgets/bids or upload unconsented customer PII lists without explicit approval.

## Inputs, readiness, and campaign architecture

Confirm a Marketing Solutions ad account (separate from Talent Solutions hiring products), linked Company Page, billing setup, and review lead time (build 1–2 days before launch).

Organize cleanly across `Campaign Group -> Campaign (Objective; Accelerate vs. Classic) -> Ads` (LinkedIn's 3-level Campaign Manager hierarchy) with standardized naming (`LI_[Objective]_[Audience]_[Offer]_[Date]`) and objective-based pricing. Confirm daily vs. 7-day budget pacing rules in Campaign Manager. Campaigns enforce a hard minimum of **`300` matched members** after mandatory location filters—upload oversized ABM contact/company lists to absorb match-rate loss.

## Core B2B formats and Lead Gen workflows

- **Thought Leader Ads**: Amplify qualified organic posts or videos from founders, executives, or creators (with explicit author sponsorship approval) to build feed credibility without corporate banner blindness. Respect format exclusions: you cannot edit the author's organic copy or attach custom CTA buttons to standard single-image/video Thought Leader Ads, documents/carousels/polls/multi-image posts are ineligible, DMA-region author restrictions limit availability, standard Thought Leader Ads do not attach native Lead Gen Forms directly (unlike Sponsored Content or eligible native Article formats), and LinkedIn Audience Network (LAN) should normally be excluded to preserve feed context.
- **Sponsored Content**: Run Single Image, Video, Carousel, Document Ads (gated decks/PDFs), Event, and Newsletter ads; keep the opening two lines crisp before fold truncation (**linkedin-posts**).
- **Lead Gen Forms**: Use native profile pre-fill with minimal custom fields, wire direct CRM/SDR sync, and optimize against downstream **SQL** / pipeline quality rather than raw lead volume.
- **Inbox & secondary formats**: Reserve Sponsored Messaging (`Message Ads` / `Conversation Ads`) for tightly segmented offers; check live creative specs in the official LinkedIn Ads Guide before production.

## Targeting controls, Insight Tag + CAPI, and waste guards

Combine ICP facets (job title, function, seniority, company size/industry) with **Matched Audiences** (first-party ABM lists and site retargeting) plus existing-customer exclusions. Do not build around deprecated Lookalike workflows—use first-party lists and current platform targeting/predictive controls visible in Campaign Manager.

For strict ABM or high-intent B2B acquisition, explicitly audit and usually **disable Audience Expansion and LinkedIn Audience Network (LAN)** so budget remains inside your target accounts on the LinkedIn feed. Pair browser **Insight Tag** tracking with server-side **Conversions API (CAPI)** (feeding back CRM SQL and offline conversions) alongside structured UTMs and user consent compliance.

## Verification and deliverable

Pre-launch gate: verify `300+` targetable members, customer exclusions, Expansion/LAN toggle settings, Insight Tag + CAPI event firing, CRM Lead Gen routing, UTMs, and ad-to-landing-page promise parity. Deliver findings separated into **observed** account/tracking states, **inferred** spend leakage or funnel gaps, **proposed** structure/creative/tracking changes, and **unverified** live auction or CRM conversion data.

## Primary references

- [LinkedIn Marketing Solutions — Ads Guide](https://business.linkedin.com/advertise/ads/ads-guide)
- [LinkedIn Marketing Solutions — Targeting & audience size practices](https://www.linkedin.com/help/lms/answer/a423690)
- [LinkedIn Marketing Solutions — Conversion tracking & Conversions API](https://www.linkedin.com/help/lms/answer/a420536)
- [LinkedIn Marketing Solutions — LinkedIn Audience Network](https://www.linkedin.com/help/lms/answer/a423409)
- [LinkedIn Marketing Solutions — Pricing & auction overview](https://business.linkedin.com/advertise/ads/pricing)

## Related Skills

- **linkedin-posts** — organic feed voice, hooks, and carousel standards
- **paid-ads-strategy** — cross-platform B2B budget allocation and testing plan
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) — post-click web conversion landing pages
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) — attribution, UTMs, and pipeline ROAS
