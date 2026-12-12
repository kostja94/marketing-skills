---
name: google-ads
description: Audits, structures, and optimizes Google Ads across Search, Performance Max, Display, and YouTube. Use for campaign setup, RSAs, negatives, bidding, Consent Mode v2, and paid-organic audits. For channel mix use paid-ads-strategy.
metadata:
  version: 2.0.0
---

# Google Ads

Google Ads excels at capturing existing high-intent demand; performance depends on clean conversion signals, search-term hygiene, and ad-to-landing-page alignment.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Google Ads account architecture, Search/RSA/PMax execution, negatives, bidding, consent gates, paid-organic check | **google-ads** |
| Cross-channel budget allocation, channel mix, unit economics | **paid-ads-strategy** |
| Keyword discovery, clustering, and intent mapping | **keyword-research** |
| Dedicated Display and YouTube creative/format depth | **display-ads**, **youtube-ads** |
| Dedicated landing and competitor comparison page construction | **Pagina** |
| Conversion tracking setup, GA4/GSC reconciliation, ROAS reporting | **Open Analytics** (`analytics-tracking`, `traffic-analysis`, `google-search-console`) |

Never modify live budgets, bids, negatives, or conversion settings without authorization. Separate *observed account data*, *inferred hypotheses*, and *proposed changes*.

## Inputs and execution mode

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project facts and record unknowns (target CPA/ROAS or break-even gross margin, sales cycle, monthly conversion volume, target geos/EEA compliance).

- **Demand / PMF validation (small budget)**: run **Exact and Phrase Match Search only**. Do not run Performance Max on small validation budgets—it disperses spend across low-intent Display/YouTube inventory without search-term control. Size test spend from expected CPC and directional click volume (e.g., enough budget for ~100–200 high-intent clicks) rather than an arbitrary fixed dollar figure; evaluate CTR, qualified engagement, and signup/demo intent.
- **Conversion scaling (validated PMF)**: optimize toward verified Primary revenue or pipeline conversions aligned with unit economics and dedicated full-funnel landing pages.

## Campaign architecture, keywords, and RSAs

- **Intent isolation**: separate **Brand Search**, **Non-Brand Search**, **Competitor Search** (optional; separate budget and higher CPA expectation; send traffic to a dedicated comparison page via **Pagina**, not a generic blog post—competitor brand terms may be bid as keywords, not used in ad copy without permission), **Retargeting**, and **Performance Max** (complement to Search, not replacement).
- **Naming**: `GOOG_[Type]_[Intent/Audience]_[Offer]_[Geo]`.
- **Keyword and negative governance**: exclude brand terms from non-brand campaigns; mine the Search Terms report weekly; adopt Broad Match only alongside strong conversion tracking and active negative hygiene. Add genuine support/existing-customer negatives (`login`, `sign in`, `support`, `help center`, `status`, `docs`, `careers`)—**never add `pricing` as a negative keyword**, as pricing queries carry high bottom-of-funnel commercial intent.
- **Responsive Search Ads (RSAs)**: supply distinct, non-redundant headlines and descriptions spanning query intent, value proposition, proof, and CTA. Pin sparingly (only for mandatory compliance or critical positioning) so Google can optimize combinations, and keep ad claims aligned with landing-page H1 and offer.

## Performance Max (PMax) and bidding

- **PMax setup and controls**: allow ~4–6 weeks for ramp-up; organize asset groups by audience/intent with diverse text, image, and video assets plus first-party audience signals (Customer Match, remarketing).
- **Brand Exclusions, negatives, and Search Themes**: use **Brand Exclusions** (account or campaign level) rather than manual negative lists to catch brand misspellings and variants cleanly. Apply native **campaign-level negative keywords** and shared negative lists (covering Search and Shopping inventory) from the **PMax Search Terms Report** without over-restricting discovery. Add **Search Themes** (up to 50 per asset group, kept broad and distinct) as positive discovery signals for intent not obvious from feeds or landing pages—not hard targeting limits.
- **Weekly PMax health check**: flag brand terms >30% of conversions (missing Brand Exclusions), unexpected geo spend, any single placement >15% of spend, or "Low" asset ratings.
- **Bidding**: optimize solely on **Primary** business conversions (never pageviews or weak micro-events). Use Manual CPC or Maximize Clicks with CPC caps when monthly conversions per campaign are low (<30/month); move to Target CPA or Target ROAS only with sufficient, clean volume (typically ≥30 verified conversions in 30 days) and margin-grounded targets.

## Tracking, consent, and paid-organic check

- **Conversion and UTM governance**: enable auto-tagging (`gclid`) alongside consistent `utm_source`, `utm_medium`, `utm_campaign`, and `utm_content`; persist `first_touch_utm_*` to user/CRM records at signup rather than relying on cookies alone. Configure **Enhanced Conversions** (hashed first-party data) and **Offline Conversion Imports** for B2B CRM pipeline milestones.
- **Google Consent Mode v2**: mandatory for EEA, UK, and Switzerland remarketing and modeled measurement. Prefer **Advanced Consent Mode** (cookieless pings enabling conversion modeling) over Basic where legally approved; set all four signals (`ad_storage`, `analytics_storage`, `ad_user_data`, `ad_personalization`) to `denied` by default in `<head>` *before* Google tags or GTM load. Verify in **Google Tag Assistant** and Google Ads **Conversion Diagnostics**.
- **Paid-organic cannibalization**: cross-check Search Console organic rankings against Google Ads Search Terms; where organic already holds top uncontested positions, run a controlled holdout or pause test rather than assuming permanent spend or blindly cutting brand defense.

## Pre-launch gate and deliverable

- **Pre-launch gate**: verified test conversion (Primary vs. Secondary separated), Consent Mode v2 default-before-tag verified (where applicable), `gclid` + UTM persistence verified, Brand Exclusions and negative lists applied (without excluding `pricing`), fast mobile-ready landing page matching ad copy, and realistic budget/bidding mode.
- **Deliverable**: report scope and business constraints, campaign/ad-group structure, keyword and negative keyword plan, RSA/asset structure, tracking and consent checklist, and explicit review/kill/scale criteria (separating *observed* vs. *proposed*).

## Primary references

- [Google Ads Help: Responsive Search Ads](https://support.google.com/google-ads/answer/7684791)
- [Google Ads Help: Performance Max](https://support.google.com/google-ads/answer/10724817)
- [Google Ads Help: About Performance Max campaigns](https://support.google.com/google-ads/answer/10724817)
- [Google Ads API: Performance Max assets & brand guidelines](https://developers.google.com/google-ads/api/docs/performance-max/assets)
- [Google Ads Help: Consent Mode](https://support.google.com/google-ads/answer/10000067)
- [Google Ads Help: Enhanced Conversions](https://support.google.com/google-ads/answer/9888656)

## Related Skills

- **paid-ads-strategy**: Cross-channel budget allocation, channel mix, and unit economics
- **keyword-research**: Keyword discovery, clustering, and intent mapping
- **pmf-strategy**: PMF validation framework before scaling acquisition
- **display-ads**: Display network creative, targeting, and placement controls
- **youtube-ads**: Video ad formats, hooks, and YouTube targeting
