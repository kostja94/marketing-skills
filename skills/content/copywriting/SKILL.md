---
name: copywriting
description: Writes conversion-focused short-form copy (headlines, value propositions, CTAs, ads, emails) aligned with brand voice and verified proof. Use for persuasive messaging; use article-content for long-form guides or Pagina for page layouts.
metadata:
  version: 2.0.0
---

# Content: Copywriting

> Read root `{project}.md` first if present to align with project brand voice, ICP, positioning, and approved proof points before drafting copy.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Short-form conversion copy (headlines, value props, CTAs, objection handling) | **copywriting** |
| Long-form articles, guides, and editorial bodies | **article-content** |
| Brand voice, tone rules, and positioning guidelines | **branding** |
| Landing page structures and multi-section page specs | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| Hero, CTA, and testimonial UI component templates | [Bricks](https://github.com/kostja94/bricks) (`hero-generator`, `cta-generator`, `testimonials-generator`) |
| Paid campaign structure, bidding, and live ad budgets | **paid-ads-strategy**, **google-ads**, **meta-ads** |
| Funnel telemetry and experiment tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`) |

- **No fabricated claims or urgency**: Never invent conversion lift benchmarks, pricing discounts, countdown timers, scarcity counts, or customer reviews.
- **No unauthorized live mutations**: Never publish CMS updates, push production copy changes, or launch/modify live paid spend without explicit user approval.

## Value Proposition and Above-the-Fold Hierarchy

- **Answer four questions immediately**: Above-the-fold copy must clarify what the offer is, who it is for, the core outcome it delivers, and the next action.
- **Lead with the inverted pyramid**: Place the primary value proposition and takeaway in the headline and subhead so scanners grasp the point before scrolling, avoiding vague slogans or "false floor" hero gaps.
- **Maintain ad-to-page message match**: Mirror the exact promise, offer terms, and audience qualifier from the referring ad or email in the landing hero to prevent bounce and policy disapprovals.
- **Draft scannable micro-structure**: Keep hero subheads concise, pair one core benefit per bullet, and isolate a single primary CTA from secondary navigation links.

## Persuasion Frameworks and Proof-Led Objection Handling

| Framework | Structure | Best For |
|---|---|---|
| **PAS** | Problem -> Agitation -> Solution | Pain-led landing heroes, direct-response emails |
| **AIDA** | Attention -> Interest -> Desire -> Action | Narrative ads, launch emails, social hooks |
| **BAB** | Before -> After -> Bridge | Transformation blocks, customer proof snippets |
| **FAB** | Features -> Advantages -> Benefits | Product comparisons, capability sections |

- **Proof over hype**: Replace unsubstantiated superlatives ("best-in-class", "guaranteed overnight") with concrete product mechanics, documented capabilities, and user-approved customer outcomes.
- **Address friction at decision points**: Proactively resolve top objections (onboarding effort, billing/cancellation terms, security, compatibility) adjacent to the CTA without hiding mandatory fees or renewal conditions.

## Accessible CTAs and Compliance Guardrails

- **Descriptive, accessible CTAs (WCAG 2.2)**: Use specific action-plus-outcome labels ("Start Free Trial", "Get Your Audit Checklist") instead of generic "Submit" or "Click Here" (SC 2.4.4, SC 2.4.6), and ensure visible button text matches the accessible name (SC 2.5.3).
- **Consumer reviews and endorsements (FTC 16 CFR Parts 465 & 255)**: Never generate fake or AI-invented testimonials, condition incentives on positive sentiment, omit insider/material connection disclosures, or suppress negative feedback; disclose typical results alongside atypical case outcomes.
- **Platform editorial and pricing truthfulness**: Follow standard grammar, capitalization, and punctuation (avoiding gimmicky symbols or all-caps), state business names accurately, and disclose subscription or renewal terms upfront.

## Verification and deliverable

- **Pre-delivery checks**: Confirm alignment with root `{project}.md`, trace every statistic, quote, or deadline to a verified source, check ad-to-page message match, verify CTA specificity/WCAG label clarity, and strip unverified percentages or artificial urgency.
- **Structured output**: Deliver selected framework rationale, 2-3 headline/subhead options, objection-aware body structure, and primary/secondary CTA variants, separating facts into **observed** (provided brand docs, verified metrics), **inferred** (audience pain or objection hypotheses), **proposed** (copy variants and A/B test hypotheses), and **unverified** (claims or proof needing owner confirmation).

## Primary references

- [FTC Rule on the Use of Consumer Reviews and Testimonials (16 CFR Part 465)](https://www.ecfr.gov/current/title-16/part-465)
- [FTC Business Guidance: Endorsements, Influencers, and Reviews](https://www.ftc.gov/business-guidance/)
- [W3C WCAG 2.2 Understanding SC 2.4.4: Link Purpose (In Context)](https://www.w3.org/WAI/WCAG22/Understanding/link-purpose-in-context)
- [Google Ads Editorial Standards Policy](https://support.google.com/adspolicy/answer/6021546)
- [Nielsen Norman Group: How Users Read on the Web](https://www.nngroup.com/articles/how-users-read-on-the-web/)

## Related Skills

- **article-content**: Long-form editorial bodies, guides, and information-gain strategy
- **branding**: Brand voice, tone rules, and positioning architecture
- **conversion-optimization**: Funnel friction audits, A/B test prioritization, and UX experimentation
- **paid-ads-strategy**: Channel-specific ad copy adaptation and message-match workflows
- **email-marketing**: Lifecycle email sequences, subject lines, and preheader copy
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) and [Bricks](https://github.com/kostja94/bricks) (`hero-generator`, `cta-generator`): Page templates and modular UI copy components
