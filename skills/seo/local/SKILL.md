---
name: local-seo
description: Audits and optimizes local search visibility, Google Business Profile compliance, NAP consistency, reviews, and citations. For LocalBusiness JSON-LD use schema-markup; for location pages use programmatic-seo; for SaaS directories use directory-submission.
metadata:
  version: 2.0.0
---

# Local SEO

> Read root `{project}.md` first if present to align with business model (storefront vs. service-area), locations, service categories, and official NAP records.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Google Business Profile hygiene, NAP parity, reviews, local citations | **local-seo** |
| `LocalBusiness` JSON-LD implementation and validation | **schema-markup** |
| Organization identity, `sameAs`, and brand Knowledge Panel alignment | **entity-seo** |
| Multi-city or multi-location landing page architecture and QA | **programmatic-seo** |
| Software/SaaS launch and tool directory submissions | **directory-submission** |
| Multi-language / multi-region SEO coordination | **localization-strategy** |

Never stuff keywords or cities into the Google Business Profile name (high risk of profile suspension), never register P.O. boxes or unstaffed virtual offices as physical storefronts, never solicit fake or incentivized reviews, and never edit live profiles without explicit approval.

## Inputs and local ranking pillars

Confirm business setup—**Storefront** (customers visit in person), **Service-Area Business (SAB)** (staff travel to customers; hide street address and specify service areas), or **Hybrid**—plus single-location vs. multi-location scope.

Google Maps and Local Pack rank profiles around three official pillars:
- **Relevance**: Complete profile categories, services, website landing-page copy, and local attributes matching search intent.
- **Distance**: Verified physical location or defined service area relative to the query's location.
- **Prominence**: Real-world brand recognition, authentic review volume/frequency/sentiment, local authoritative backlinks, and consistent citations.

## Google Business Profile hygiene, NAP, and reviews

- **GBP compliance**: Use the exact real-world legal or DBA business name, choose the most specific primary category plus truthful secondary categories, keep standard and holiday hours, photos, services, and website UTM links current, and complete official verification.
- **NAP & on-site parity**: Keep Name, Address, and Phone formatting identical across the website footer/contact/location pages, **`LocalBusiness`** JSON-LD (**schema-markup**), and external listings (e.g., avoid conflicting `Street` vs. `St.` variations where avoidable).
- **Reviews governance**: Request authentic reviews steadily without review gating or compensation, and respond promptly and professionally to both positive and negative feedback.

## Citation audit and prioritized directories

Audit and correct inaccurate, outdated, or duplicate listings **before** adding new directories. Prioritize authoritative local ecosystems first—**Google Business Profile**, **Apple Business Connect** (Apple Maps), **Bing Places**, core consumer/social directories (Yelp, Facebook, Nextdoor where relevant), and trusted vertical/regional directories—rather than low-quality bulk directory spam.

## Verification and deliverable

Inspect GBP verification/suspension status, on-site NAP vs. `LocalBusiness` JSON-LD parity, and top citation accuracy. Deliver findings separated into **observed** profile/NAP defects, **inferred** local-pack ranking gaps, **proposed** prioritized fixes, and **unverified** third-party or multi-location records.

## Primary references

- [Google Business Profile Help — Tips to improve your local ranking on Google](https://support.google.com/business/answer/7091)
- [Google Business Profile Help — Guidelines for representing your business on Google](https://support.google.com/business/answer/3038177)
- [Google Search Central — LocalBusiness structured data](https://developers.google.com/search/docs/appearance/structured-data/local-business)
- [Apple Business Connect](https://businessconnect.apple.com/)

## Related Skills

- **schema-markup** — `LocalBusiness` JSON-LD markup and validation
- **entity-seo** — brand entity consistency and external corroboration
- **programmatic-seo** — scaled location/city landing page templates
- **directory-submission** — SaaS and software launch directories
- **localization-strategy** — multilingual regional alignment
