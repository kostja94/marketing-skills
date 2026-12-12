---
name: indexnow
description: Configures IndexNow URL notifications for Bing, Yandex, Naver, and Seznam via /{key}.txt verification and GET/POST batches. Use when setting up IndexNow, syncing CI/CD deploys, or debugging 403/422 errors; use xml-sitemap for sitemap SSOT.
metadata:
  version: 2.0.0
---

# SEO Technical: IndexNow

> Read root `{project}.md` first if present to align with canonical domain, URL SSOT, and deployment targets.

## Scope and boundaries

| Concern | Owner | Notes |
|---------|-------|-------|
| Key file, GET/POST submit, 200-429 fixes | **indexnow** | Protocol setup and delta sync |
| Canonical URL SSOT and sitemap generation | **xml-sitemap** | Shared URL config source |
| Google indexing and broad crawl strategy | **indexing** | Google does not use IndexNow |
| Search Console and indexing telemetry | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`, `seo-monitoring`) | Companion tracking repo |

Negative boundaries: Do not fabricate crawl-speed uplifts, indexing percentages, or third-party benchmarks; do not claim Google supports IndexNow; do not trigger live production broadcasts or modify CDN/WAF/secret configs without explicit approval.

## Protocol and Engine Coverage

- **Supported engines**: Microsoft Bing (and Bing-syndicated surfaces / Copilot grounding), Yandex, Naver, Seznam.cz, and Yep. Submitting to `https://api.indexnow.org/indexnow` (or `https://www.bing.com/indexnow`) propagates updates across participating engines.
- **Google exclusion**: Google does not participate in IndexNow; handle Google discovery via **xml-sitemap** and **indexing**.
- **API key rules & `keyLocation` scoping**: 8-128 characters matching `[a-zA-Z0-9-]`. Store outside git (e.g., `INDEXNOW_KEY` env secret) and serve as plain UTF-8 text (exact key only, no HTML, BOM, or whitespace) at `https://{host}/{key}.txt` or a custom `keyLocation`. A root key file covers all paths on that host; a subdirectory `keyLocation` (e.g., `https://{host}/blog/{key}.txt`) authorizes submissions **only for URLs under that path prefix** (`/blog/...`).

## Submission Architecture and SSOT Sync

1. **Single URL (`GET`)**: Request `https://api.indexnow.org/indexnow?url={encoded_url}&key={key}&keyLocation={encoded_key_url}` for targeted page creation, major updates, or deletions (`404`/`410`).
2. **Batch (`POST`)**: Send `Content-Type: application/json; charset=utf-8` with `{"host", "key", "keyLocation", "urlList": [...]}` capped at **<= 10,000 URLs per request**. Chunk larger sets and separate apex vs. subdomain hosts into distinct payloads.
3. **SSOT diff sync (including deletions)**: Derive live URLs from the same canonical configuration driving **xml-sitemap**—never maintain a separate hardcoded URL list. Compute a release diff against the previous deploy so CI/CD notifies IndexNow for newly added/updated canonical `200` URLs **and deleted/retired (`404`/`410`) URLs**, skipping trivial cosmetic edits to avoid rate limits.

## Status Codes and Troubleshooting

| Code | Meaning | Resolution |
|------|---------|------------|
| `200` | OK | URL(s) accepted and key verified |
| `202` | Accepted | Queued; key check pending (verify `/{key}.txt` reachability and key propagation) |
| `400` | Bad Request | Fix malformed JSON, missing `host`/`key`/`urlList`, or encoding |
| `403` | Forbidden | Key invalid: ensure `/{key}.txt` returns `200` with exact key and no WAF/CDN block or redirect |
| `422` | Unprocessable Entity | Ensure `host`, `keyLocation`, and all `urlList` items share exact host/scope and valid key format |
| `429` | Too Many Requests | Back off exponentially and consolidate submissions into `<= 10,000`-URL batches |

## Verification and deliverable

- Confirm key file returns HTTP `200` directly without redirects and exact plain-text body: `curl -fsS https://{host}/{key}.txt` (avoid `-L` so silent redirects do not hide invalid key hosting).
- Validate host parity across `host`, `keyLocation`, `urlList`, and **xml-sitemap** canonicals before running CI/CD deploy hooks.
- Check Bing Webmaster Tools IndexNow logs for `200`/`202` acceptance and source attribution.
- Present results separated into **observed** (HTTP status, key file response, verified logs), **inferred** (root cause from config/logs), **proposed** (script or CI/CD edits), and **unverified** (pending propagation or downstream crawl timing).

## Primary references

- [IndexNow Protocol Documentation](https://www.indexnow.org/documentation)
- [Bing IndexNow Get Started](https://www.bing.com/indexnow/getstarted)
- [Bing Webmaster Tools: IndexNow](https://www.bing.com/webmasters/indexnow)
- [Bing Webmaster Blog: AI Performance Public Preview](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview)

## Related Skills

- **xml-sitemap** — Canonical URL SSOT shared with IndexNow submissions
- **indexing** — Multi-engine crawl strategy and Google Search Console workflows
- **robots-txt** — Verify crawler and `/{key}.txt` access rules
- **canonical-tag** — Keep submitted URLs aligned with canonical targets
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`, `seo-monitoring`) — Search Console and indexing monitoring
