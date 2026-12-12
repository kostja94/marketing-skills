---
name: referral-program
description: Designs two-sided customer referral loops, incentive unit economics, attribution links, and fraud guardrails. Use for refer-a-friend flows, aha-moment triggers, and deep links. For creator commissions, use affiliate-marketing; for page copy, use Pagina.
metadata:
  version: 2.0.0
---

# Referral Program

> Read root `{project}.md` first if present to align with product unit economics, billing model, and regional compliance rules.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Customer referral loops, aha-moment triggers, reward unit economics, deep-link attribution, anti-fraud | **referral-program** |
| External publisher/partner commission programs | **affiliate-marketing** |
| Discount sizing, promo margin guardrails, and expiry rules | **discount-marketing-strategy** |
| Lifecycle trigger emails and post-activation invite sequences | **email-marketing** |
| Referral landing pages and share UI widgets | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`), [Bricks](https://github.com/kostja94/bricks) (`social-share-generator`) |
| Referral UTM taxonomy and cohort attribution dashboards | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

- Do not cite static third-party conversion lifts, CAC reductions, or fixed reward amounts as guarantees; derive thresholds from root `{project}.md` or live cohort data.
- Do not fabricate user reviews, social proof, or unverified outcome claims inside referral share copy.
- Do not mutate production billing coupons, live credit ledgers, or payout webhooks without explicit user approval.

## Loop architecture and unit economics

- **Trigger at the aha-moment**: Prompt sharing immediately after a verified value milestone (first successful workflow output, high NPS score, or post-purchase activation) rather than gating onboarding behind pre-value invite walls.
- **Incentive design**: Prefer two-sided rewards tied to core product value (account credits, usage grants, or subscription time) over raw cash to protect margins and self-select high-intent users.
- **Unit economics guardrail**: Size rewards so `(referrer_reward + referee_discount + estimated_fraud_leakage)` stays below target blended CAC and preserves positive payback against referred-cohort LTV.
- **Payout gating and billing primitives**: Issue referee discounts via first-time-customer Promotion Codes, and release referrer rewards (negative Customer Balance adjustments or expiring Billing Credit Grants) only after qualifying payment events (`invoice.payment_succeeded`) clear refund windows; void pending credits on refunds or chargebacks.

## Deep linking and attribution (2025-2026)

- **Firebase Dynamic Links replacement**: Firebase Dynamic Links shut down on August 25, 2025 (`*.page.link` URLs return 404). Route referrals through first-party HTTPS URLs using **iOS Universal Links** (`/.well-known/apple-app-site-association` + Associated Domains) and **Android App Links** (`/.well-known/assetlinks.json` + `android:autoVerify="true"`).
- **Mobile deferred attribution**: On Android, fetch deterministic referrer strings plus click and install-begin timestamps via the **Google Play Install Referrer API** (`InstallReferrerClient`). On iOS, account for low ATT opt-in rates by pairing **Apple AdAttributionKit** with first-party domain context or an attribution SDK when cross-store deferred routing is needed.
- **Web and cross-device fallback**: Pair persistent URL parameters and server-side first-touch attribution windows with memorable referral codes (`FRIEND20`) for offline or cross-device redemption.

## Anti-fraud guardrails and FTC compliance

- **Self-referral and abuse checks**: Block normalized email aliases (`+` tags), shared payment fingerprints, overlapping IP/device velocity spikes, and disposable email domains; enforce per-user reward caps and cooldowns.
- **FTC & UK ASA/CMA disclosure (16 CFR Part 255 & CAP Code)**: Referral incentives create a material connection. Any public share, social post, or pre-populated invite template must include clear, conspicuous disclosure upfront before truncation (e.g., `"#Ad"`, `"Ad"`, `"#PaidPartner"`, or `"I earn credit if you sign up"`—never ambiguous labels like `"Partner"` or `"Collab"` alone) and deliver disclosures both visually and audibly in video.
- **Brand oversight and privacy**: Document disclosure obligations in program terms, spot-check public advocate channels, avoid automated messaging to non-opted-in contacts, and gate cash payouts on regional tax and privacy compliance.

## Verification and deliverable

1. **Deep-link endpoints**: Confirm `/.well-known/apple-app-site-association` and `/.well-known/assetlinks.json` serve HTTP 200 JSON without redirects, and verify Android App Links via `adb shell pm get-app-links <package>`.
2. **Billing and fraud dry run**: Test promo redemption (`first_time_transaction`), webhook idempotency, refund clawbacks, and self-referral blocks in sandbox/test mode before live launch.
3. **Compliance check**: Inspect default share templates on mobile and desktop viewports to verify disclosure text is visible without expanding "more" toggles.
4. **Structured output**: Report findings and plans in four explicit buckets—**observed** (verified configs, endpoints, and cohort inputs), **inferred** (modeled K-factor `invites * conversion_rate` or breakage), **proposed** (reward rules, triggers, and rollout steps), and **unverified** (untested deferred-link match rates or legal/tax sign-offs).

## Primary references

- [FTC's Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
- [Firebase Dynamic Links Deprecation FAQ](https://firebase.google.com/support/dynamic-links-faq)
- [Android Play Install Referrer Library](https://developer.android.com/google/play/installreferrer/library.html)
- [Apple Supporting Associated Domains](https://developer.apple.com/documentation/xcode/supporting-associated-domains)
- [Stripe Billing Credits & Customer Balance](https://docs.stripe.com/billing/subscriptions/usage-based/billing-credits)

## Related Skills

- **affiliate-marketing**: External publisher and creator commission programs vs. customer referral loops
- **discount-marketing-strategy**: Promo code rules, margin caps, and incentive sizing
- **email-marketing**: Behavior-triggered referral invites and lifecycle follow-ups
- **retention-strategy**: Post-aha-moment activation and expansion loops
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`): Dedicated referral landing page and program FAQ copy
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`): Referral UTM taxonomy and cohort attribution tracking
