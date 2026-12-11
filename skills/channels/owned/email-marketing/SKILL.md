---
name: email-marketing
description: Audits, designs, and implements lifecycle email, newsletters, deliverability (SPF/DKIM/DMARC), and cold-email compliance boundaries. For signup forms use Bricks; for email attribution use Open Analytics.
metadata:
  version: 2.0.0
---

# Email marketing

Owned lifecycle email, newsletters, and outbound deliverability depend on strict consent boundaries, domain isolation, bulk-sender authentication, and post-MPP conversion measurement.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Lifecycle sequences, newsletter/EDM architecture, domain isolation, SPF/DKIM/DMARC, compliance, list hygiene, post-MPP KPIs | **email-marketing** |
| Content repurposing mix and blog article selection for distribution | **content-marketing**, **content-strategy** |
| Subject lines, hooks, and email body copywriting | **copywriting** |
| Newsletter signup form UI components | **Bricks** |
| Email source attribution, UTM reporting, and GA4 reconciliation | **Open Analytics** (`analytics-tracking`, `traffic-analysis`) |

Never trigger live sends to production lists, recommend purchasing or scraping lists for bulk marketing, or alter production DNS records without authorization. Separate *observed DNS/ESP metrics* from *proposed changes*.

## Inputs and three-track domain/consent isolation

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project facts and record unknowns (target jurisdictions: US, EU/UK, Canada; business model; list size and current ESP/DNS setup; opt-in lifecycle/newsletter vs. cold B2B outbound).

Never mix sending tracks on the same domain or consent pool:

| Track | Sending domain | Consent & infra rule |
|---|---|---|
| **Transactional** (receipts, resets, security alerts) | Root domain or `notify.` | Dedicated transactional ESP/pool; exempt from marketing unsubscribe headers; never mix with promos |
| **Opt-in Marketing / EDM / Newsletter** | Dedicated subdomain (`mail.`, `news.`) | Explicit opt-in tracked (`consent_source`, `consent_date`, `marketing_opt_in`, `locale`); Double Opt-in recommended in GDPR markets |
| **Cold Outbound** (B2B prospecting where lawful) | Isolated **secondary domains** (e.g., `trybrand.com`) | Never send from root or marketing subdomain; warm up 3–4 weeks, cap ~30–50/mailbox/day, validate contacts (`<2%` hard bounce) |

## Legal compliance and bulk-sender authentication gates

- **Jurisdictional law boundaries**:
  - **CAN-SPAM (US)**: opt-out model; requires accurate sender headers, valid physical postal address, and clear un-gated opt-out honored within 10 business days (inbox bulk-sender rules require 48-hour one-click processing).
  - **GDPR & PECR (EU / UK)**: opt-in required for B2C and heavily restricted for B2B (many member states require prior consent or strict Legitimate Interest Assessment); capture verifiable, unbundled consent and honor objection/erasure rights.
  - **CASL (Canada)**: strict opt-in (express consent or verifiable existing business relationship) before sending commercial electronic messages.
- **Bulk-sender enforcement (Gmail, Yahoo, Microsoft Outlook/Hotmail/Live)**: mandatory at 5,000+ consumer messages/day (Gmail counts across the apex domain including subdomains):
  - **SPF + DKIM + DMARC** configured and aligned with the `From:` header domain (advance DMARC from `p=none` with `rua` monitoring to `p=quarantine`/`p=reject`; stay within SPF's 10 DNS-lookup limit);
  - **RFC 8058 One-Click Unsubscribe** (`List-Unsubscribe` + `List-Unsubscribe-Post: List-Unsubscribe=One-Click`) on all marketing/newsletter mail, processed automatically within 48 hours without login walls;
  - **Spam complaint rate**: hard ceiling `<0.30%`, operational target `<0.10%`; valid Forward and Reverse DNS (FCrDNS) and TLS encryption (STARTTLS/MTA-STS); monitor via **Google Postmaster Tools** and **Microsoft SNDS** (optional BIMI once DMARC is enforced).

## Lifecycle architecture, list hygiene, and post-MPP measurement

- **Lifecycle and content mix**: prioritize behavior-triggered sequences (Onboarding driving first activation, feature adoption, win-back) alongside regular high-value Newsletters and targeted announcements/campaigns. Coordinate with in-app messaging to avoid double-notifying users, and pair ToFu/MoFu/retention articles to drive owned engagement alongside SEO.
- **List hygiene and sunset policy**: suppress hard bounces and spam complaints immediately; run periodic re-engagement and sunset chronically inactive contacts before domain reputation drops.
- **Post-Apple MPP measurement**: Apple Mail Privacy Protection pre-fetches tracking pixels and permanently inflates open rates. Never treat open rate as a primary KPI or sole sunset trigger—evaluate opt-in campaigns by **CTR/CTOR, site activation, conversions, and attributed revenue** (`utm_medium=email&utm_campaign={sequence}_{step}`), and evaluate cold outbound by **reply rate and qualified meeting/conversion rate**.

## Pre-send gate and deliverable

- **Pre-send gate**: domain track isolated, SPF/DKIM/DMARC aligned and verified, RFC 8058 one-click headers + physical address present (marketing), jurisdictional consent verified, UTM tagging tested, bounce/complaint monitors active.
- **Deliverable**: report scope and jurisdictions, three-track domain/ESP isolation plan, DNS authentication and compliance checklist, lifecycle/cadence map, list-hygiene/sunset rules, and post-MPP KPIs (*observed* vs. *proposed*).

## Primary references

- [Google: Email sender guidelines](https://support.google.com/mail/answer/81126)
- [Yahoo: Sender Best Practices](https://senders.yahooinc.com/)
- [Microsoft: Strengthening email ecosystem for high-volume senders](https://techcommunity.microsoft.com/blog/microsoftdefenderforoffice365blog/strengthening-email-ecosystem-outlook%E2%80%99s-new-requirements-for-high%E2%80%90volume-senders/4399730)
- [FTC: CAN-SPAM Act Compliance Guide](https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business)
- [RFC 8058: Signaling One-Click Functionality for List Email Headers](https://datatracker.ietf.org/doc/html/rfc8058)

## Related Skills

- **content-marketing**: Cross-channel content mix and repurposing into email
- **content-strategy**: Article selection and cluster priorities for newsletter delivery
- **copywriting**: Subject lines, hooks, and conversion-oriented email copy
- **retention-strategy**: Lifecycle retention diagnostics, win-back, and dunning coordination
- **integrated-marketing**: Coordinating owned email with paid and community campaigns
