# Schema Type Mapping and Eligibility

Schema.org object semantics, platform display eligibility, and site implementation policy are separate decisions. Verify current Google rich-result eligibility in [Google Search Gallery](https://developers.google.com/search/docs/appearance/structured-data/search-gallery) before promising any SERP treatment.

## Page and Entity Type Mapping

| Page / Subject | Primary Schema Type(s) | Typical Supporting / Linked Properties |
|---|---|---|
| Site owner / brand | `Organization` | `@id`, `name`, `url` (root domain), `logo`, `sameAs`, `contactPoint` |
| Site identity | `WebSite` | `@id`, `url`, `name`, `inLanguage`, `publisher` (`@id`) |
| Standard / About page | `WebPage` / `AboutPage` | `@id`, `url`, `about` or `mainEntity` referencing `Organization` `@id` |
| Author / creator page | `ProfilePage` + `Person` | `ProfilePage.mainEntity` → `Person` `@id`, `worksFor`, `sameAs` |
| Navigation hierarchy | `BreadcrumbList` + `ListItem` | Sequential `position`, `name`, absolute HTTP 200 `item` URLs (omit non-URL tiers) |
| Blog post / guide / news | `BlogPosting` / `Article` / `NewsArticle` | `headline`, `datePublished`, `dateModified`, `author` (`@id`), `publisher` (`@id`), `mainEntityOfPage`, `inLanguage` |
| Blog index / category / archive | `CollectionPage` + `ItemList` | Never mark archive or index pages as a single `Article` |
| Glossary / term hub | `DefinedTermSet` + `DefinedTerm` | `name`, `description`, `url`, `inDefinedTermSet` |
| Video page or embedded primary video | `VideoObject` | `name`, `description`, `thumbnailUrl`, `uploadDate`, `contentUrl`/`embedUrl` |
| SaaS, web app, or tool | `SoftwareApplication` | `name`, `applicationCategory`, `operatingSystem`, `offers` (`Offer`/`AggregateOffer`), verified `aggregateRating` |
| E-commerce / physical product | `Product` + `Offer` | Verified `price`, `priceCurrency`, `availability`, `review`/`aggregateRating` |
| Local business / physical location | `LocalBusiness` | Verified `address`, `telephone`, `openingHoursSpecification`, `geo` |
| Event / webinar / conference | `Event` | `startDate` (ISO 8601 + timezone), `location` / `VirtualLocation`, `offers` |
| Job listing | `JobPosting` | `title`, `hiringOrganization`, `jobLocation`, `datePosted` |
| Course list carousel | `ItemList` + `Course` | Google Search Gallery supports Course List (`ItemList`), not standalone Course Info |
| Forum / community Q&A thread | `DiscussionForumPosting` / `QAPage` | User-generated posts or multi-answer community threads (`QAPage` ≠ `FAQPage`) |
| Recipe / dataset | `Recipe` / `Dataset` | Domain-specific properties matching visible page content |
| Publisher-maintained Q&A | `FAQPage` (`Question` + `Answer`) | Only when Q&A pairs are visible on the page (accordion/expanded DOM) |
| Step-by-step instructions | `HowTo` | Only when matching real visible steps; no Google rich result |

## Platform Eligibility and Deprecation Notes

- **FAQ rich results (`FAQPage`)**: Google restricted FAQ rich results in August 2023 and fully discontinued them on May 7, 2026 (removing the documentation in June 2026). `FAQPage` remains valid Schema.org semantics for publisher-maintained Q&A, but do not deploy it expecting Google rich results or AI citation lift. Existing accurate markup does not require urgent removal.
- **Sitelinks Search Box (`WebSite` + `SearchAction`)**: Google retired the Sitelinks Search Box feature on November 21, 2024. Use `WebSite` for site identity; retaining valid `SearchAction` neither re-enables the Google box nor requires emergency deletion, and omit `SearchAction` if the site has no real search endpoint.
- **June 2025–Jan 2026 retired rich results**: Google retired standalone **Course Info** (retaining only **Course List** carousels via `ItemList` + `Course`), plus Book Actions, Claim Review, Estimated Salary, Learning Video, Special Announcement, and Vehicle Listing rich results.
- **HowTo rich results (`HowTo`)**: Google deprecated HowTo rich results across all devices in September 2023. Do not claim `HowTo` markup improves Google rich results or LLM extraction (Google AI search docs require no special schema).
- **Article and Organization properties**: Google documents recommended properties rather than a universal required-field checklist (no fixed 110-character headline cap or mandatory `publisher.logo`). Populate accurate properties derived from page content, and verify feature-specific rules (such as Organization logo size ≥112×112 px when supplied) against current official docs.
- **SaaS vs. physical product**: prefer `SoftwareApplication` (with `Offer` or `AggregateOffer`) for SaaS and software tools rather than forcing `Product` defaults.
