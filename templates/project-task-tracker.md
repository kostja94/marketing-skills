# Project Task Tracker

> Copy to `.cursor/project-task-tracker.md` or `.claude/project-task-tracker.md`. Track marketing & SEO tasks when skills are installed. The agent reads this to understand what's done and what's next.

**Last updated**: [YYYY-MM-DD] — Update after each task; stale progress misguides the agent.

---

## Related Documents

Link to root `{project}.md` and task-relevant modules. Replace placeholders with your actual paths.

**Related**: [{project}.md] | task-relevant Contextus modules

---

## Progress Summary

| Status | Count | Share |
|--------|-------|-------|
| **Pending / In Progress** | [N] | [X%] |
| **Done** | [N] | [X%] |
| **Total** | [N] | — |

**Progress**: [X] / [N] completed

---

## Legend

| Status | Meaning |
|--------|---------|
| **Pending** | Not started; needs work |
| **In Progress** | Currently working on it |
| **Done** | Completed |

| Priority | Meaning |
|----------|---------|
| **P0** | Blocker — fix first (e.g. crawlability, indexing) |
| **P1** | High — core SEO/marketing; do soon |
| **P2** | Medium — important but not urgent |
| **P3** | Low — nice to have |

**Workflow order**: Technical SEO → On-Page → Content → Off-Page. Fix foundation before optimizing pages. See **seo-strategy** for full workflow, prioritization, and Product-Led SEO.

---

## 1. Technical SEO (Foundation)

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| robots.txt | robots-txt | Pending | P0 | | |
| sitemap.xml | xml-sitemap | Pending | P0 | | |
| Canonical URLs | canonical-tag | Pending | P1 | | |
| Indexing (noindex, GSC) | indexing | Pending | P1 | | |
| IndexNow (Bing) | indexnow | Pending | P2 | | |
| Crawlability (redirects, links, orphans) | site-crawlability | Pending | P0 | | |
| Hreflang / multi-language | page-metadata | Pending | P2 | | |

---

## 2. On-Page SEO

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Title tag | title-tag | Pending | P1 | | |
| Meta description | meta-description | Pending | P1 | | |
| Hreflang, meta robots, viewport | page-metadata | Pending | P1 | | |
| Open Graph | open-graph | Pending | P2 | | |
| Twitter Cards | twitter-cards | Pending | P2 | | |
| Schema / structured data | schema-markup | Pending | P1 | | |
| Internal linking | internal-links | Pending | P1 | | |
| URL structure | url-structure | Pending | P2 | | |
| Heading structure (H1–H6) | heading-structure | Pending | P1 | | |
| Image optimization (alt, WebP, LCP) | image-optimization | Pending | P1 | | |
| Featured Snippet / Position Zero | featured-snippet | Pending | P2 | | |
| SERP features (PAA, zero-click) | serp-features | Pending | P2 | | |

---

## 3. Content SEO

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Keyword research | keyword-research | Pending | P1 | | |
| Content strategy (clusters, pillar) | content-strategy | Pending | P2 | | |
| Content optimization (intent, information gain, formatting) | content-optimization | Pending | P2 | | |
| E-E-A-T signals | eeat-signals | Pending | P2 | | |
| Competitor research | competitor-research | Pending | P2 | | |
| Programmatic SEO (template + data pages) | programmatic-seo | Pending | P2 | | |

---

## 4. Off-Page SEO

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Link building | link-building | Pending | P2 | | |
| Backlink analysis | backlink-analysis | Pending | P2 | | |

---

## 5. Pages (Maintained in Pagina)

Add rows for pages that exist or need creation; compatibility entries route page construction to [Pagina](https://github.com/kostja94/pagina). See [skills-reference §Pages](https://github.com/kostja94/marketing-skills/blob/main/docs/skills-reference.md#pages--compatibility-entries) for full taxonomy.

**Brand**

| Page | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Homepage | homepage-generator | Pending | P1 | | |
| About | about-page-generator | Pending | P2 | | |
| Contact | contact-page-generator | Pending | P2 | | |

**SEO / Content**

| Page | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Features | features-page-generator | Pending | P1 | | |
| Tools (free utilities) | tools-page-generator | Pending | P2 | | |
| Blog | blog-page-generator | Pending | P2 | | |
| FAQ | faq-page-generator | Pending | P2 | | |
| Glossary | glossary-page-generator | Pending | P3 | | |
| Resources | resources-page-generator | Pending | P2 | | |
| API / Docs | api-page-generator, docs-page-generator | Pending | P2 | | |
| Template page | template-page-generator | Pending | P2 | | |

**Marketing**

| Page | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Pricing | pricing-page-generator | Pending | P1 | | |
| Use cases | use-cases-page-generator | Pending | P1 | | |
| Solutions | solutions-page-generator | Pending | P2 | | |
| Landing page | landing-page-generator | Pending | P1 | | |
| Customer stories | customer-stories-page-generator | Pending | P2 | | |
| Alternatives / Comparison | alternatives-page-generator | Pending | P2 | | |
| Migration | migration-page-generator | Pending | P2 | | |
| Download | download-page-generator | Pending | P2 | | |

**Legal**

| Page | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Privacy / Terms / Legal | privacy-page-generator, terms-page-generator | Pending | P1 | | |

**Utility**

| Page | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| 404 | 404-page-generator | Pending | P1 | | |
| Changelog / Status | changelog-page-generator, status-page-generator | Pending | P2 | | |

---

## 6. Components (Maintained in Bricks)

Compatibility entries below route UI component construction to [Bricks](https://github.com/kostja94/bricks); `brand-visual-generator`, `favicon-generator`, and `url-slug-generator` remain in Marketing Skills.

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Navigation | navigation-menu-generator | Pending | P1 | | |
| Breadcrumbs | breadcrumb-generator | Pending | P1 | | |
| Footer | footer-generator | Pending | P1 | | |
| Hero | hero-generator | Pending | P1 | | |
| CTAs | cta-generator | Pending | P1 | | |
| Top banner / Announcement bar | top-banner-generator | Pending | P2 | | |
| Sidebar | sidebar-generator | Pending | P2 | | |
| Popup / Modal | popup-generator | Pending | P2 | | |
| Table of contents | toc-generator | Pending | P2 | | |
| Social share | social-share-generator | Pending | P2 | | |
| Trust badges / Testimonials | trust-badges-generator, testimonials-generator | Pending | P2 | | |
| Newsletter signup | newsletter-signup-generator | Pending | P2 | | |

---

## 7. Channels & Platforms

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| Cold start (Product Hunt, AppSumo, directories) | cold-start-strategy | Pending | P2 | | |
| Distribution channels, marketplace listing | distribution-channels | Pending | P2 | | |
| Growth funnel (AARRR, acquisition flow) | growth-funnel | Pending | P2 | | |
| Research sources (market, competitor data) | research-sources | Pending | P2 | | |
| Parasite SEO (Medium, Reddit, GitHub) | parasite-seo, github | Pending | P2 | | |
| Directory submission (Taaft, Product Hunt) | directory-submission | Pending | P2 | | |
| Grokipedia / GEO (AI search) | grokipedia-recommendations, generative-engine-optimization | Pending | P2 | | |
| Affiliate / Influencer / Referral | affiliate-marketing | Pending | P2 | | |
| X / LinkedIn / Reddit / TikTok | twitter-x-posts, linkedin-posts, etc. | Pending | P2 | | |

---

## 8. Analytics (Maintained in Open Analytics)

Compatibility entries below route measurement and reporting workflows to [Open Analytics](https://github.com/kostja94/open-analytics).

| Task | Skill | Status | Priority | Notes | Updated |
|------|-------|--------|----------|-------|---------|
| GA4 / event tracking | analytics-tracking | Pending | P1 | | |
| Search Console setup | google-search-console | Pending | P1 | | |
| AI traffic tracking | ai-traffic-tracking | Pending | P2 | | |

---

## Task Details (Optional)

Expand complex tasks here. Reference `{project}.md` and its task-relevant modules for specifics.

### Task: [Task name]

**Problem**: [What's wrong or missing]
**Goal**: [Desired outcome]
**Actions**: [Steps; link to features/keywords docs]
**Reference**: [Related skill or doc]

---

## Page Scope (Optional)

List key pages for your site. Helps the agent understand boundaries.

| Type | Paths |
|------|-------|
| Homepage | / |
| Feature pages | /[feature-1], /[feature-2], … |
| Use cases | /use-cases/[persona], … |
| Comparison | /comparison/[slug], … |
| Other | /blog, /download, … |

---

## Optional: ICE Score (Advanced)

For nuanced prioritization, use **Impact (1–10) × Confidence (1–10) × Ease (1–10)**. Higher = do first.

| Task | Impact | Confidence | Ease | ICE | Notes |
|------|--------|------------|------|-----|-------|
| *Example* | 8 | 7 | 9 | 504 | High impact, easy win |
| | | | | | |

---

## Quick Reference

| Section | When to tackle |
|---------|----------------|
| 1. Technical SEO | First — fix crawlability, indexing, sitemap |
| 2–4. On-Page, Content, Off-Page | After technical foundation |
| 5. Pages | Per page type; prioritize high-traffic pages |
| 6. Components | With page work |
| 7. Channels | When ready for distribution |
| 8. Analytics | Early — need data to measure |

**Tip**: Delete rows for skills you didn't install. Add custom tasks (e.g. "Migrate to new CMS") as needed. Use Task Details and Page Scope for project-specific context. The agent uses this file to avoid redundant work and suggest next steps.
