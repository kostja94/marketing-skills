---
name: entity-seo
description: Audits and strengthens brand, product, and author entity recognition via Entity Home alignment, reciprocal sameAs corroboration, and Knowledge Panel hygiene. For JSON-LD code use schema-markup; for multi-domain brands use multi-domain-brand-seo.
metadata:
  version: 2.0.0
---

# Entity SEO

> Read root `{project}.md` first if present to align with canonical brand name, product lines, key authors, official profiles, and domain architecture.

## Scope and boundaries

| Concern | Owner |
| --- | --- |
| Entity Home, cross-source disambiguation, reciprocal `sameAs` plan, Knowledge Panel hygiene | **entity-seo** |
| JSON-LD implementation, `@id` constants, `Organization`/`Person` schema validation | **schema-markup** |
| Author credentials, first-hand proof, editorial citations, YMYL signals | **eeat-signals** |
| Multi-domain Hub-Spoke identity, `subOrganization`, brand portfolio structure | **multi-domain-brand-seo** |
| SERP Knowledge Panel presence & zero-click evaluation | **serp-features** |
| AI Overviews and LLM brand citation strategy | **generative-engine-optimization** |
| Physical/service-area business profiles & NAP consistency | **local-seo** |

Never guarantee Knowledge Panel creation, and never fabricate credentials or push promotional entries to Wikipedia or Wikidata that violate notability and verifiability policies.

## Inputs and entity inventory

Catalog the **brand**, **core products**, and **key authors/executives**: record each entity's canonical name, official root domain, logo URL, concise category definition, and active third-party profiles. Flag name collisions, legacy brand names, abbreviated aliases, and conflicting descriptions across site copy and directories.

## Entity Home, cross-source corroboration, and schema alignment

- **Entity Home**: Designate an authoritative on-site reference (homepage plus dedicated About and Author pages) with clear, self-contained prose defining who the entity is, what category it operates in, and how products and authors connect—avoiding alias drift across templates.
- **Reciprocal `sameAs` corroboration**: Link stable site-wide `Organization` and `Person` `@id` nodes to verified external profiles (LinkedIn, Crunchbase, GitHub, YouTube, and eligible **Wikidata** entries) via `sameAs`, and confirm those external profiles point back to the exact same canonical root domain and name. Hand JSON-LD syntax, `@id` placement, and build verification to **schema-markup** (do not emit legacy `SearchAction` expecting discontinued sitelinks features).
- **Wikidata and Wikipedia hygiene**: Create or update entries only when supported by independent, reliable third-party sources and strict neutrality; never treat open knowledge bases as promotional link directories.

## Knowledge Panel hygiene and multi-domain brands

- **Verification path**: Google generates Knowledge Panels automatically from cross-source Knowledge Graph consensus. Once a panel exists, official representatives claim it through Google's **Get verified** flow to suggest factual updates; for physical or service-area local businesses, manage listings through **Google Business Profile** (**local-seo**).
- **Multi-domain brands**: Align canonical brand naming, Entity Home ownership, and `subOrganization` / bidirectional `sameAs` links across domains via **multi-domain-brand-seo**.

## Deliverable

Deliver an audit separating **observed** identity inconsistencies across site and profiles, **inferred** disambiguation risks, **proposed** Entity Home and reciprocal `sameAs` fixes, and **unverified** Knowledge Graph or external profile claims.

## Primary references

- [Google Support — About Knowledge Panels](https://support.google.com/knowledgepanel/answer/9163198)
- [Google Support — Update your Google Knowledge Panel](https://support.google.com/knowledgepanel/answer/7534842)
- [Google Search Central — Organization structured data](https://developers.google.com/search/docs/appearance/structured-data/organization)
- [Google Search Central — ProfilePage structured data](https://developers.google.com/search/docs/appearance/structured-data/profile-page)
- [Wikidata — Notability policy](https://www.wikidata.org/wiki/Wikidata:Notability)

## Related Skills

- **schema-markup** — `Organization`, `Person`, `ProfilePage`, and `@id` graph implementation
- **eeat-signals** — author bios, credentials, and verifiable editorial citations
- **multi-domain-brand-seo** — multi-domain brand identity and Hub-Spoke consistency
- **serp-features** — Knowledge Panel context within the broader SERP
- **generative-engine-optimization** — entity clarity for AI Overviews and LLM citations
- **local-seo** — Google Business Profile and local entity signals
