---
name: brand-visual-generator
description: Defines and audits visual identity specifications—color tokens, typography pairing, logo clearspace, contrast accessibility, dark/light surfaces, and asset handoff—across web and slide/doc touchpoints. For brand positioning and voice, use branding.
license: MIT
metadata:
  version: 2.0.0
---

# Brand Visual Identity

> Read .context/{project}.md first if present to align with project brand strategy, existing palette/font constraints, and target touchpoints.

## Scope and boundaries

| Concern | Owner | Notes |
| --- | --- | --- |
| Color tokens, typography, logo rules, light/dark surfaces, asset handoff | **brand-visual-generator** | Derives tokens from project context |
| Brand positioning, narrative, naming, verbal voice | **branding** / **rebranding-strategy** | Upstream strategy before visual rules |
| Logo rendering & hero/UI layout components | [Bricks](https://github.com/kostja94/bricks) (`logo-generator`, `hero-generator`) | Consumes tokens and clearspace rules |
| Media kit & brand guideline pages | [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`) | Hosts guidelines and downloadable marks |
| Browser & social preview assets | **favicon-generator**, **open-graph**, **twitter-cards** | Applies brand marks and surface tokens |

- **Boundaries**: Never invent fixed hex codes unless derived from project context or user-supplied assets; never cite unverified revenue/conversion benchmarks or fabricated claims/reviews; never push production theme edits, asset replacements, or paid creative spend without explicit approval.

## Token architecture and color surfaces

- **Three-tier tokens**: Separate `reference` (raw palette scale) from `semantic` roles (`surface`, `on-surface`, `primary`, `on-primary`, `accent`, `outline`, `error`) and `component` tokens (`button.primary.bg`). Store exchangeable specs in W3C DTCG 2025.10 `.tokens.json` (`$type`, `$value`, alias `{...}`).
- **Perceptual color & fallbacks**: Express scales in `oklch(L C H)` for uniform lightness steps and wide-gamut fidelity alongside sRGB/HEX fallbacks derived from existing brand colors.
- **Light/dark surfaces**: Declare `color-scheme: light dark` and map semantic tokens with CSS `light-dark()` (or DTCG Resolver sets). Pair every container surface with an explicit `on-*` foreground role and fixed-opacity state overlays (`hover`, `focus`, `pressed`) rather than ad-hoc color tweaks.

## Typography, logo clearspace, and accessibility

- **Typography pairing**: Assign distinct roles—`display` (headlines), `body` (sustained reading at `1.45–1.7` line-height and `60–75ch` Latin measure), and `utility` (tabular numbers, code, captions). Build scales with `rem`-based `clamp()` fluid bounds so `200%` browser zoom remains intact, and verify commercial font licensing and `woff2` subsetting.
- **Logo usage & clearspace**: Define proportional clearspace around the mark (e.g., `1x` cap-height or emblem unit), minimum legible digital (`px`) and print (`mm`) widths, and approved variants (full lockup, icon mark, monochrome light/dark). Prohibit stretching, unapproved recoloring, or drop-shadow filters.
- **WCAG 2.2 AA compliance**: Enforce `>= 4.5:1` contrast for normal text (`1.4.3`), `>= 3:1` for large text (`>= 24px` or `>= 18.66px` bold), and `>= 3:1` for UI borders, icons, and focus indicators (`1.4.11`). Pair color states with text or SVG icons (never raw emojis) and honor `prefers-reduced-motion`.

## Cross-touchpoint asset handoff

- **Web & design tooling**: Deliver a single source of truth containing DTCG `.tokens.json`, CSS custom properties (`:root`), and clean SVG marks/icons with explicit `viewBox` dimensions.
- **Slides & documents**: Map semantic palette roles (`surface`, `on-surface`, `primary`, `accent`) and display/body fonts to slide masters and document styles (Title, Heading 1–3, Body), specifying a deterministic chart accent sequence and a unified HEX/RGB/CMYK conversion table.

## Verification and deliverable

- **Checks**: Validate `.tokens.json` alias resolution and schema compliance; compute WCAG 2.2 AA contrast ratios for every light/dark `surface` + `on-*` pair; spot-check `200%` text zoom and `prefers-reduced-motion` behavior; audit SVG marks for `viewBox` and clearspace guides.
- **Deliverable**: Separate findings into **observed** (existing assets, measured contrast ratios, verified token files), **inferred** (role mappings or touchpoint gaps derived from project context), **proposed** (token specs, type scale, clearspace rules awaiting sign-off), and **unverified** (CMYK press proofs, third-party font license terms, or unrendered slide exports).

## Primary references

- [W3C Design Tokens Format Module 2025.10](https://www.designtokens.org/TR/2025.10/format/)
- [W3C Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/)
- [MDN CSS `oklch()` Color Value](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/oklch)
- [MDN CSS `light-dark()` Color Value](https://developer.mozilla.org/en-US/docs/Web/CSS/color_value/light-dark)

## Related Skills

- **branding**: Upstream brand strategy, positioning, and verbal identity before visual execution.
- **rebranding-strategy**: Phased visual identity and domain migration planning during brand refreshes.
- **favicon-generator**: Browser icons and web manifest assets derived from the primary brand mark.
- **visual-content**: Campaign and editorial graphics aligned with the color and typography tokens.
- [Bricks](https://github.com/kostja94/bricks) (`logo-generator`): Component-level logo rendering using defined clearspace and surface variants.
- [Pagina](https://github.com/kostja94/pagina) (`media-kit-page-generator`): Media kit page hosting brand guidelines and downloadable vector assets.
