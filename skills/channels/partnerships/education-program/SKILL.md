---
name: education-program
description: Designs student, educator, and campus growth programs covering eligibility verification, abuse controls, classroom adoption, and graduation conversion. Use for .edu, SheerID, or UNiDAYS flows. For general promo guardrails, use discount-marketing-strategy.
metadata:
  version: 2.0.0
---

# Channels: Education Program

> Read `.context/{project}.md` first if present to align with product ICP, pricing model, billing stack, and data-privacy posture before designing an education program.

## Scope and boundaries

| Concern | Owner | Boundary |
|---|---|---|
| Eligibility, verification & campus GTM | **education-program** | No static unverified conversion/retention percentages or fabricated testimonials |
| Promo unit economics & margin caps | **discount-marketing-strategy** | Do not mutate live Stripe/billing coupons or paid ad spend without approval |
| Tier architecture & base rates | **pricing-strategy** | Never invent compliance certifications ("FERPA-certified" / "COPPA-certified") |
| Signup, pricing & banner pages | [Pagina](https://github.com/kostja94/pagina) (`pricing-page-generator`), [Bricks](https://github.com/kostja94/bricks) (`top-banner-generator`) | Keep standalone `/student-discount` pages only when persona pages do not duplicate intent |
| Cohort telemetry & funnel tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) | Strip third-party ad pixels from authenticated student/classroom portals |

## Verification Architecture and Abuse Controls

Select the verification tier matching target geography, margin sensitivity, and user friction:
- **Academic domain check (`.edu` / institution allowlists):** Lowest friction for instant signup discounts, but misses international students, alumni-retained domains, and community colleges without `.edu` mail; block disposable mailers and require domain verification before provisioning.
- **SheerID REST API v2:** Initiate sessions via `POST /rest/v2/verification` with Bearer token auth (`services.sheerid.com/rest/v2/`), submit attributes to `collectStudentInfo`, and handle state transitions (`success`, `docUpload` via single-use asset token, or `pending` manual review). Set HTTP timeouts to at least 11 seconds for upstream registrar checks and validate against Test Mode programs before launch.
- **UNiDAYS Partner Integration:** Use `CodelessUrlVerifier` (`ud_s` student ID, `ud_t` timestamp, `ud_h` Base64 HMAC hash) for verified referral traffic and Direct Tracking APIs to attribute basket totals and new-customer flags.
- **Abuse prevention:** Enforce one active student benefit per verified identity, cap seat/API quotas on free academic tiers, require annual re-verification (or term-dated enrollment proof such as student ID, transcript, or enrollment letter), and revoke privileges cleanly upon failed renewal.

## Classroom, Hackathon, and Graduation Funnel

1. **Classroom & educator adoption:** Offer faculty/educator verification separately from student self-serve so instructors can provision time-boxed cohort workspaces or hackathon sandboxes without exposing personal billing credentials.
2. **Placement priority:** Surface the student offer at registration (P0 when verified at signup) and inside the pricing page Special Programs block (P1); avoid duplicating standalone `/student-discount` pages unless capturing dedicated search or paid acquisition intent.
3. **Graduation conversion:** Track academic-term expiration dates, trigger pre-graduation notices 30–60 days before eligibility lapses, and present an alumni step-down transition offer alongside workspace/data export options so users convert to standard **pricing-strategy** tiers rather than churning abruptly.

## Privacy and EdTech Compliance (2025–2026)

- **FTC Amended COPPA Rule (enforceable April 22, 2026):** For users under 13, bundle-free separate verifiable parental consent is required before any third-party sharing or secondary marketing; behavioral advertising is prohibited, biometric identifiers (voiceprints, face geometry) fall under personal information, and written data retention/deletion schedules are mandatory. School consent applies strictly to core educational delivery—never AI model training or commercial profiling.
- **FERPA & tracking hygiene:** Operating under the FERPA "school official" exception prohibits using education records for commercial marketing. Audit authenticated student portals and LMS embeds to ensure Meta/Google ad pixels and session-replay widgets do not leak PII or URLs.
- **Honest compliance claims:** Neither the FTC nor the U.S. Department of Education grants official "COPPA-certified" or "FERPA-certified" seals; document binding Data Processing Agreements (DPAs) and actual technical controls instead.

## Verification and deliverable

Validate every proposed program before rollout:
1. Run verification smoke tests against SheerID Test Mode or UNiDAYS sandbox endpoints (`curl` / backend test suite) confirming `success`, `docUpload`, rejection, and HMAC signature-tampering cases.
2. Inspect authenticated student routes in browser DevTools or tag audits to confirm zero third-party ad-tech pixels fire on underage or classroom pages.
3. Deliver a concise program spec separating **observed** (existing pricing, auth, and tracking setup), **inferred** (ICP/campus fit), **proposed** (verification flow, abuse rules, graduation sequence), and **unverified** (legal DPA review, live conversion lift, and margin impact pending telemetry).

## Primary references

- [SheerID REST API v2 Documentation](https://developer.sheerid.com/docs/rest-api)
- [UNiDAYS Official Node SDK (Codeless & Direct Tracking)](https://github.com/MyUNiDAYS/unidays-node)
- [GitHub Education Student Application & Proof Requirements](https://docs.github.com/en/education/explore-the-benefits-of-teaching-and-learning-with-github-education/use-github-education-as-a-student/apply-to-github-education-as-a-student)
- [FTC Children's Privacy (COPPA) Compliance Hub](https://www.ftc.gov/business-guidance/privacy-security/childrens-privacy)
- [U.S. Department of Education FERPA Student Privacy Portal](https://studentprivacy.ed.gov/)

## Related Skills

- **discount-marketing-strategy**: Promotional guardrails, margin thresholds, and campaign rules
- **pricing-strategy**: Base tier structure and post-graduation full-price conversion targets
- **retention-strategy**: Cohort lifecycle messaging and graduation step-down retention
- **growth-funnel**: Signup-to-activation funnel instrumentation for campus cohorts
- [Pagina](https://github.com/kostja94/pagina) (`pricing-page-generator`): Special programs block and student tier layout
- [Pagina](https://github.com/kostja94/pagina) (`signup-login-page-generator`): Registration-time verification and discount claim UI
