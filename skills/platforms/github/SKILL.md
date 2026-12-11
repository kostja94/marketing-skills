---
name: github
description: Guides GitHub repo SEO, first-screen README clarity, profile hubs, topics, releases, and awesome-list distribution. Use when optimizing public repos or GitHub discovery. For OSS business models, use open-source-strategy.
metadata:
  version: 2.0.0
---

# Platforms: GitHub

> Read .context/{project}.md first if present to align with repository positioning, canonical product URLs, and target developer audience.

## Scope and boundaries

| Concern | Owner |
|---|---|
| Repo metadata, About, Topics, Releases, README, Pages, and profile hubs | **github** (this skill) |
| OSS commercialization, licensing, and maintainer business models | **open-source-strategy** |
| Non-GitHub authority publishing or entity alignment | **parasite-seo** / **entity-seo** |
| Marketing/docs web pages or social card assets | [Pagina](https://github.com/kostja94/pagina) (`docs-page-generator`, `landing-page-generator`) / [Social Cards Skills](https://github.com/kostja94/social-cards-skills) |

Never cite unverified static benchmarks, star/ranking guarantees, or fabricated user/review claims. Never mutate live repository settings, publish releases, open PRs, or trigger paid promotions without explicit approval.

## Repository metadata, discovery, and releases

- **Name, About, and Website**: Use hyphenated, descriptive repository names. Keep About within 350 characters (front-load core value in the first ~120 characters) and set Website to one canonical docs or product URL.
- **Topics and search indexing**: Add up to 20 lowercase/hyphen/number topics (max 50 characters each; public even on private repos) balancing stack, task, and category; verify discoverability via `topic:<name>` and `in:name,description,topics`.
- **Social preview**: Upload a 1280x640 px (640x320 px min) PNG, JPG, or GIF under 1 MB in repository Settings; avoid baking volatile star counts into preview images.
- **Releases, citations, and funding**: Tag GitHub Releases with changelogs and packaged artifacts to signal active maintenance. Add `LICENSE`, `CONTRIBUTING.md`, `.github/FUNDING.yml` (Sponsors), and `CITATION.cff` (activates the sidebar "Cite this repository" APA/BibTeX widget).
- **Pages vs. Gists**: Publish multi-page static docs on GitHub Pages (`username.github.io` or project site); use Gists only for standalone reusable snippets linking back to canonical repositories.

## README first-screen clarity and profile hubs

- **10-second first screen**: Answer *what it is*, *who/what problem it solves*, *why trust it*, and *next step*. Lead H1 with product name + literal category (`# ToolName: Literal Category`), follow with one concrete positioning sentence, and reach a working install + first meaningful output early—not a clone-only stub.
- **Evidence and comparisons**: Back claims with repo-local tests, scripts, CI, or linked public deployments. Attribute maintainer or sibling-project metrics explicitly so they are never misread as repo adoption. Compare architecture and workflow fit honestly instead of unverified rankings, and summarize canonical docs rather than duplicating them.
- **Profile README (`username/username`)**: Treat as a 15-40 line public routing hub—H1 + role tagline, 3-5 maintained pinned repos (max 6 pins) with 1-2 line pitches, and deduplicated canonical links.
- **Multi-repo families**: Share naming and badge conventions across sibling repos, but tailor each H1, problem statement, examples, and section order to its distinct audience.

## Awesome lists and authentic developer distribution

- **Submitting to existing lists**: Read `contributing.md` first, match the exact entry format (`- [Name](URL) - Concise reason`), disclose affiliation transparently, and submit only mature, maintained projects.
- **Curated or non-code resource repos**: Deliver standalone value (templates, prompts, skills, or curated `awesome-*` indexes) without requiring a marketing-site visit. Publish explicit inclusion rules and license (e.g., CC0/MIT), include reputable third-party alternatives, and prune dead links regularly. Never disguise promos as neutral lists or split duplicate keyword repos.
- **ToS and quality signals**: Never buy stars, join star-exchange rings, or inflate metrics with shell accounts (violates GitHub Acceptable Use Policies). Track meaningful adoption via package downloads, dependents, clones, valid issues/PRs, and UTM-tagged doc referrals.

## Verification and deliverable

Validate locally before finalizing: run install/quickstart commands, check relative links and image paths, confirm About (`<=350` chars) and Topics (`<=20`, lowercase/hyphens), inspect `LICENSE`/`CONTRIBUTING.md`/`CITATION.cff`, and verify social preview dimensions (1280x640 px, `<1 MB`). Separate final reporting into:
- **Observed**: Verified repo files, tested commands, and live metadata read in session.
- **Inferred**: Audience-fit conclusions and discovery gaps derived from repo structure.
- **Proposed**: Prioritized README, metadata, release, and distribution edits awaiting approval.
- **Unverified**: Untested steps, unmeasured referral traffic, and external search/Trending outcomes.

## Primary references

- [Managing your profile README](https://docs.github.com/en/account-and-profile/setting-up-and-managing-your-github-profile/customizing-your-profile/managing-your-profile-readme)
- [Classifying your repository with topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)
- [Customizing your repository's social media preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
- [About CITATION files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies)

## Related Skills

- **open-source-strategy**: Open-source licensing, commercialization, and community-to-product conversion
- **generative-engine-optimization**: Structuring technical repositories and docs for AI citation
- **parasite-seo**: Leveraging high-authority third-party platforms alongside owned web properties
- **entity-seo**: Aligning organization, maintainer, and repository entity signals
- **directory-submission**: Evaluating and submitting to curated developer directories and lists
- **link-building**: Earning editorial developer references from technical resources and releases
