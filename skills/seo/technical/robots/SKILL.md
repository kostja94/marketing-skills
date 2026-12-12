---
name: robots-txt
description: Audits, designs, and implements robots.txt for search engine and AI crawler access control. Use for Allow/Disallow rules, user-agent groups, Sitemap declarations, AI crawler policies, and crawl-block debugging. For page-level de-indexing use indexing.
metadata:
  version: 2.0.0
---

# robots.txt

## Scope and boundaries

`robots.txt` is an **advisory crawl-control declaration** (RFC 9309)—not authentication, secrecy, or reliable de-indexing. User-Agent strings can be spoofed; enforce access control with authentication or WAF/edge controls, not `Disallow:`.

| Concern | Owner |
|---|---|
| Path-level crawl rules, user-agent groups, `Sitemap:` declarations, AI crawler policy, live verification | **robots-txt** |
| Page-level `noindex`, `X-Robots-Tag` server headers, HTTP status codes, and de-indexing workflows | **indexing** |
| Sitemap XML architecture, URL eligibility, and delivery | **xml-sitemap** |
| `<meta name="robots">` template implementation | **page-metadata** |
| Crawl budget, URL explosion, and internal discovery | **site-crawlability** |
| Initial HTML vs. JS rendering availability for crawlers | **rendering-strategies** |
| Search Console crawl stats and robots reporting | **Open Analytics** (`google-search-console`) |

Never put secrets or sensitive paths in `robots.txt` (it is publicly readable), and do not modify production `robots.txt`, CDN managed rules, or WAF settings without authorization.

## Inputs and production audit

Read root `{project}.md` when present and load only relevant modules; otherwise use verified project material and record unknowns.

Separate **observed production `/robots.txt`**, **canonical source** (`public/robots.txt`, `app/robots.ts`, framework config, CDN/Cloudflare managed robots injection), and **proposed changes**. Never assume the repository file matches production.

Audit every active `(scheme, host, port)` separately (apex, `www`, `blog.`, `docs.`)—a root `robots.txt` never covers another subdomain or protocol.

## Protocol and matching rules

- **Location and format**: serve `/robots.txt` at the root of each `(scheme, host, port)` as UTF-8 `text/plain` returning HTTP 200.
- **Path syntax**: `Allow:` and `Disallow:` accept **root-relative paths** starting with `/` (never full URLs); `Sitemap:` accepts **absolute URLs** and may appear multiple times (e.g., separate main and blog sitemaps).
- **Matching and precedence**: path matching is **case-sensitive**; the **longest matching rule wins** (`Allow: /shop/shoes/` overrides `Disallow: /shop/`), and per RFC 9309, when an `Allow:` and `Disallow:` rule tie with equal matching path length, **`Allow:` wins**. `*` matches any character sequence (`Disallow: /tmp/*`) and `$` anchors URL end (`Allow: /news/*.html$`).
- **Group inheritance pitfall**: a specific `User-agent:` group (such as `User-agent: GPTBot`) **does not inherit rules from `User-agent: *`**. Repeat any shared `Disallow:`/`Allow:` rules inside specific groups when needed. Omitting a crawler token does not mean blocked—it falls back to `User-agent: *`.
- **Non-standard directives**: Googlebot ignores `Crawl-delay`.

## Crawl vs. index, assets, and AI crawlers

- **Mandatory de-indexing order**: never combine `Disallow:` with `noindex` to remove pages—blocking crawl prevents crawlers from reading `noindex`. Follow this sequence: (1) remove from sitemap and serve `noindex` (meta or `X-Robots-Tag`) → (2) confirm de-indexing in Search Console → (3) optionally add `Disallow:` only if crawl budget still requires it.
- **Assets and functional paths**: evaluate paths by actual rendering and business need rather than blocking `/api/`, `/search/`, or `/account/` mechanically. Never block CSS, JS, images, framework bundles (such as `/_next/`), or public data endpoints required to render public pages; protect private data with real authentication.
- **AI crawler separation**: distinguish **search/citation bots** (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`), **model-training bots/tokens** (`GPTBot`, `ClaudeBot`, `Google-Extended`, `Applebot-Extended`, `CCBot`), and **user-triggered fetchers** (`ChatGPT-User`, `Claude-User`, `Perplexity-User`). `Google-Extended` and `Applebot-Extended` are AI training tokens that do not block Google Search (`Googlebot`) or Apple Search (`Applebot`). Never rely solely on `robots.txt` for user-triggered fetchers—behavior varies by vendor and fetchers such as `ChatGPT-User` are not consistently constrained by `robots.txt`; enforce server-side authentication or WAF/edge rules where access restriction is mandatory. Load [directives and crawlers reference](references/directives-and-crawlers.md) for current token tables, optional directives (`Content-Signal`, `Clean-param`), and verification commands.

## Verification and deliverable

Fetch `/robots.txt` directly (`curl -I` and `curl -s`) to confirm HTTP 200, `Content-Type: text/plain`, no WAF 403/challenge or HTML fallback, valid group syntax, and live HTTP 200 targets for every declared `Sitemap:`. Test representative allowed and blocked URLs against group precedence rather than relying on deprecated UI testers, and account for crawler cache refresh after updates.

Report scope, observed per-host `/robots.txt` and CDN/source differences, rule conflicts or accidental blocks, recommended full `robots.txt` (or generator update), verification results (*observed* vs. *proposed* vs. *unverified*), and rollback notes.

## Primary references

- [RFC 9309: Robots Exclusion Protocol](https://datatracker.ietf.org/doc/html/rfc9309)
- [Google: Introduction to robots.txt](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google: robots.txt specification](https://developers.google.com/crawling/docs/robots-txt/robots-txt-spec)
- [Google: Common crawlers and Google-Extended](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)

## Related Skills

- **indexing**: Page-level `noindex` strategy, `X-Robots-Tag` headers, HTTP status codes, and indexing diagnosis
- **xml-sitemap**: Sitemap URLs and index architecture declared in `robots.txt`
- **page-metadata**: `<meta name="robots">` and head tag implementation
- **site-crawlability**: Crawl budget, parameter explosion, and discovery paths
- **rendering-strategies**: Initial HTML availability and JS rendering for crawlers
