---
name: creative-pretesting
description: Pre-tests ad creatives, landing page heroes, and email variants before spending media budget using blind pairwise evaluation, live holdout splits, and optional MCP pre-flight scoring. Use when selecting which paid social or display variants to launch first; for channel mix, use paid-ads-strategy.
metadata:
  version: 1.0.0
---

# Paid Ads: Creative Pre-Testing

> Read root `{project}.md` first if present to align with brand guidelines, ICP positioning, and compliance rules.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Pre-launch creative selection, blind pairwise screening, and split-test readiness | **creative-pretesting** |
| Cross-channel budget allocation and funnel role | **paid-ads-strategy** |
| Meta Ads campaign setup, targeting, and Advantage+ structure | **meta-ads** |
| Google Display Network and Demand Gen specs | **display-ads** |
| Post-click landing page builds | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |

- Do not claim pre-launch screening replaces live randomized A/B tests or conversion tracking.
- Do not compare exact or near-identical duplicates against each other; deduplicate creatives before ranking.
- Do not guarantee CTR, CPA, or ROAS lift from pre-launch evaluations; treat pre-tests as a launch-priority filter.

## Pre-launch screening workflow

### 1. Prepare clean, distinct variants

- Gather 2 to 5 candidate creatives targeting the same audience, offer, and placement (`1:1`, `4:5`, or `9:16` static/video).
- Remove exact pixel duplicates and strip internal labels (`winner_v2.png`, `control.png`) before blind review so evaluators judge only what buyers see.
- Capture a one-line target audience description and the destination landing page URL so reviewers share product context.

### 2. Run blind order-swapped pairwise checks

- Present each pair side by side in both orders (`A` then `B`, and `B` then `A`) to cancel position bias.
- Count a pair as a clear winner only when repeated checks agree across both orders; treat split results as a tie and plan to test both live.
- You can run this manually with a small human panel, via a DIY order-swapped prompt in your agent, or with an optional read-only MCP server such as [Preflight](https://preflight.tech/mcp) (`decide` for blind ranking, `evolve` for bounded copy rewrites, `report` for grading past runs against real CTR/CPA).

### 3. Respect known accuracy boundaries

- **Strongest signal:** visually distinct static paid-social creatives (different hooks, layouts, or proof points) and landing-page/UX screenshot pairs.
- **Weakest signal:** minor two-word copy tweaks on identical templates, search text ads (close to coin flip), or unproven formats where cheap live clicks settle the question faster.

### 4. Close the loop with live results

- Launch the top-ranked creative alongside a clean control or 50/50 split when budget allows.
- After enough impressions/conversions accumulate, compare live CTR/CPA against the pre-launch ranking so future iterations calibrate on real account outcomes.

## Verification and deliverable

- Output a ranked shortlist with explicit `observed` (supplied creative elements and audience context), `inferred` (pre-launch winner rationale), `proposed` (concrete creative edits for losing variants), and `unverified` (live CTR/CPA pending launch) sections.
- Confirm every candidate creative has been checked for duplicate files and compliance claims before spend is committed.

## Primary references

- [Meta Business Help Center: About A/B Testing](https://www.facebook.com/business/help/1738164643098669)
- [Preflight MCP Documentation & Public Benchmarks](https://preflight.tech/mcp)

## Related skills

- **paid-ads-strategy**
- **meta-ads**
- **display-ads**
