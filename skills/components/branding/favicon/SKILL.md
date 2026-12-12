---
name: favicon-generator
description: Generates and audits multi-platform favicons, touch icons, and web manifest icons. Use when implementing browser tab, iOS home screen, PWA, or Google Search icons. For brand mark creation, use brand-visual-generator; for logo components, use Bricks.
metadata:
  version: 2.0.0
---

# Favicon Generator

> Read root `{project}.md` first if present to align with active brand visual guidelines, framework routing, and domain architecture.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Multi-platform tab, iOS touch, PWA manifest, and SERP icon setup | `favicon-generator` (this skill) |
| Core brand mark design, palette, and typography rules | **brand-visual-generator** |
| Reusable UI logo components and layout primitives | [Bricks](https://github.com/kostja94/bricks) (`logo-generator`) |
| Social link preview cards (OG / X) | **open-graph**, **twitter-cards** |
| Crawl permissions and homepage URL indexing | **robots-txt**, **indexing** |

Do not invent static CTR/ranking benchmarks, fabricate audit results or user claims, or push live DNS, CDN, or production repository mutations without explicit user approval.

## Minimal multi-platform icon stack

Ship a lean, standards-compliant set instead of legacy multi-dozen PNG bundles:

| Asset | Spec | Purpose |
|-------|------|---------|
| `icon.svg` | Square vector, embedded `@media (prefers-color-scheme: dark)` CSS | Crisp scaling across modern desktop tabs |
| `favicon.ico` | Multi-resolution 16x16, 32x32, and 48x48 (or 32x32+48x48) | Legacy desktop fallback |
| `apple-touch-icon.png` | 180x180 PNG, opaque background, sharp corners | iOS/iPadOS Home Screen (OS masks corners) |
| `icon-192.png` / `icon-512.png` | Square PNGs (`"purpose": "any"`) in `site.webmanifest` | Android/Chrome/PWA install surfaces |
| `icon-maskable-512.png` | 512x512 opaque PNG (`"purpose": "maskable"`), logo in center 80% | Adaptive OS icon masks without clipping |

HTML `<head>` reference markup (declare `sizes="32x32"` on the `.ico` link so Chromium prefers `icon.svg`):

```html
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/icon-96.png" type="image/png" sizes="96x96">
<link rel="icon" href="/icon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
```

In Next.js App Router, place `favicon.ico` at `app/favicon.ico` and `icon.svg` / `apple-icon.png` / `manifest.ts` inside `app/` so metadata routes emit tags automatically.

## Google Search SERP favicon rules

- **Placement and scope**: Declare `<link rel="icon">` (or `shortcut icon` / `apple-touch-icon`) in the **homepage** `<head>`. One favicon applies per hostname (`news.example.com` can differ from `example.com`; `/blog` cannot).
- **Dimensions and formats**: Square `1:1` aspect ratio, minimum `8x8`px, and `>48x48`px raster recommended (e.g., `96x96` PNG or multi-size ICO). **Google Search does not support SVG** for SERP favicons—always expose a raster `<link rel="icon">` alongside `icon.svg` for browser tabs. Supported raster formats include ICO, PNG, GIF, JPEG, BMP, PPM, and TIFF.
- **Crawlability and stability**: Both `Googlebot` (homepage) and `Googlebot-Image` (icon file or CDN URL) must be unblocked in `robots.txt` and require no auth. Keep the icon URL stable and appropriate; meeting guidelines confers eligibility, not guaranteed SERP display.

## Verification and deliverable

Run targeted local checks before handoff:
1. Verify `<head>` emits `icon.svg`, `favicon.ico`, `apple-touch-icon`, and `manifest` links, and confirm HTTP `200` with matching `Content-Type` (`image/svg+xml`, `image/x-icon`, `image/png`, `application/manifest+json`) via `curl -I`.
2. Inspect `site.webmanifest` in Chrome DevTools (`Application > Manifest`) for separate `"any"` and `"maskable"` entries, test SVG `prefers-color-scheme: dark` contrast, and check `robots.txt` + URL Inspection for crawlability.

Structure every audit or implementation report into four distinct sections: **observed** (inspected files, headers, and manifest output), **inferred** (likely browser/SERP rendering behavior from config), **proposed** (exact tag, asset, or manifest edits), and **unverified** (live Google SERP re-crawl timing or uninspected production CDN headers).

## Primary references

- [Google Search Central: Define a favicon](https://developers.google.com/search/docs/appearance/favicon-in-search)
- [MDN: Web App Manifest icons](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons)
- [web.dev: Adaptive icon support with maskable icons](https://web.dev/articles/maskable-icon)
- [Next.js: App Icons file conventions](https://nextjs.org/docs/app/api-reference/file-conventions/metadata/app-icons)

## Related Skills

- **brand-visual-generator**: Define source logo mark and light/dark color tokens before exporting icons
- **serp-features**: Audit broader SERP presentation alongside site favicons
- **robots-txt**: Ensure `Googlebot` and `Googlebot-Image` can crawl homepage and icon paths
- **indexing**: Request homepage re-indexing after stable favicon updates
- **open-graph**: Configure social share preview images separately from tab and PWA icons
- [Bricks](https://github.com/kostja94/bricks) (`logo-generator`): Build reusable UI logo components matching the icon mark
