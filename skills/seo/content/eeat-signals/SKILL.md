---
name: eeat-signals
description: Evaluates and plans verifiable E-E-A-T trust, experience, and authorship signals for YMYL and competitive content. Use when auditing credibility, author attribution, citations, or review authenticity. For JSON-LD implementation, use schema-markup.
metadata:
  version: 2.0.0
---

# E-E-A-T Signals

> Read root `{project}.md` first if present to align with brand credentials, real author rosters, editorial policies, and YMYL compliance constraints.

E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) reflects how Google's Search Quality Rater Guidelines evaluate content reliability—not a single algorithmic score, with **Trustworthiness** as the core anchor and stricter expectations for **YMYL** (health, finance, legal, safety, and civic/societal) topics.

## Scope and boundaries

| Concern | Owner |
|---|---|
| E-E-A-T gap audits, YMYL risk framing, first-hand proof, and editorial attribution | **eeat-signals** |
| `Article`, `ProfilePage`, and `Person` JSON-LD syntax and validation | **schema-markup** |
| Cross-site entity disambiguation and `sameAs` graph alignment | **entity-seo** |
| Article drafting, inline citation formatting, and primary-source selection | **article-content**, **research-sources** |
| Author page templates, disclosure pages, and testimonial UI blocks | [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`, `disclosure-page-generator`), [Bricks](https://github.com/kostja94/bricks) (`testimonials-generator`) |

- **Negative boundaries**: Never invent author bios, credentials, headshots, test results, or reviews; never promise ranking or AI-citation lifts from unverified third-party benchmarks; never modify live CMS/production pages or run paid-promotion spend without explicit approval.

## Core E-E-A-T framework and YMYL tiers

| Pillar | What evaluators verify | Verifiable site-level proof |
|---|---|---|
| **Experience** | Direct, real-world product use or subject participation | Dated test logs, original photos/screenshots, quantified measurements, limitations |
| **Expertise** | Topic-relevant skill, training, or credentials | Accurate bylines, domain qualifications, editorial/medical/legal review notes |
| **Authoritativeness** | Independent recognition by peers and primary institutions | Verifiable `sameAs` profiles, academic/industry citations, earned digital PR |
| **Trustworthiness** | Transparency, accuracy, and user-safe disclosures | Primary-source citations, clear ownership/contact info, HTTPS, honest disclosures |

- Apply elevated **YMYL** scrutiny whenever inaccuracies could harm health, financial stability, legal standing, safety, or civic trust: require qualified human review, primary institutional citations, visible publication/review dates aligned with `WebPage.lastReviewed` / `Article.dateModified` JSON-LD (**schema-markup**), and removal of speculative claims.

## Verifiable experience and compliance rules

- **Eliminate experience theater**: Do not use "I tested" framing on rewritten spec sheets or aggregated affiliate summaries; document sample size, test duration, failure cases, and original media to avoid low-effort and scaled content abuse signals.
- **Keep AI-assisted workflows accountable**: Require human fact-checking against primary sources, preserve real editorial ownership, and disclose methodology where appropriate—never list an AI system as a human `Person` author.
- **Enforce review and endorsement compliance (FTC 16 CFR Part 465)**: Prohibit fabricated or AI-generated consumer testimonials, undisclosed insider/employee reviews, conditioned incentives, or suppression of legitimate negative feedback.

## Author attribution and ProfilePage alignment

- **Separate editorial roles**: Distinguish `Written by`, `Reviewed by`, `Fact-checked by`, and corporate `Organization` authorship; keep one shared author record projected consistently across post meta, author bio boxes, and author profile pages.
- **Ensure mobile discoverability**: If desktop templates place author details in a sidebar, render an accessible author block inside the main content column on small viewports.
- **Align visible UI with structured data**: Keep `author.name` strictly to the person's name (no honorifics or job titles), link `author.url` to the dedicated `/author/{slug}` page, and map `ProfilePage.mainEntity` -> `Person` (`jobTitle`, `worksFor`, `knowsAbout`, verifiable `sameAs`) via **schema-markup**.

## Verification and deliverable

1. Inspect rendered article and author pages on desktop and mobile to confirm visible bylines, role labels, disclosures, and bio links match the underlying author record without empty placeholders.
2. Verify that every external `sameAs` profile and inline citation resolves to a credible primary source, and validate `Article`/`ProfilePage`/`Person`/`WebPage` JSON-LD using both **Schema Markup Validator** (`https://validator.schema.org`) and **Google Rich Results Test** (`https://search.google.com/test/rich-results`) so non-rich properties like `lastReviewed` and author entity links are checked.
3. Structure the audit or implementation report into four explicit sections:
   - **Observed**: Live pages, bylines, citations, disclosures, and markup actually inspected.
   - **Inferred**: E-E-A-T gaps, role ambiguities, or YMYL exposure deduced from observed structure.
   - **Proposed**: Prioritized attribution, first-hand evidence, policy disclosure, and schema tasks.
   - **Unverified**: Unconfirmed author credentials, offline test logs, or external authority claims requiring stakeholder confirmation.

## Primary references

- [Creating Helpful, Reliable, People-First Content (Google Search Central)](https://developers.google.com/search/docs/fundamentals/creating-helpful-content)
- [ProfilePage Structured Data (Google Search Central)](https://developers.google.com/search/docs/appearance/structured-data/profile-page)
- [Write High-Quality Reviews (Google Search Central)](https://developers.google.com/search/docs/specialty/ecommerce/write-high-quality-reviews)
- [Spam Policies for Google Web Search (Google Search Central)](https://developers.google.com/search/docs/essentials/spam-policies)
- [Use of Consumer Reviews and Testimonials Rule, 16 CFR Part 465 (FTC)](https://www.ecfr.gov/current/title-16/part-465)

## Related Skills

- **schema-markup**: Implement and validate `Article`, `ProfilePage`, and `Person` JSON-LD
- **entity-seo**: Disambiguate author, reviewer, and `Organization` entities across `sameAs` graphs
- **article-content**: Format body copy, inline citations, and reference sections
- **content-optimization**: Strengthen original media, information gain, and non-template depth
- [Pagina](https://github.com/kostja94/pagina) (`article-page-generator`, `customer-stories-page-generator`): Author page and case-study layouts
- [Bricks](https://github.com/kostja94/bricks) (`testimonials-generator`): Policy-compliant customer quote components
