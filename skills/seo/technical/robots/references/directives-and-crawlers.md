# Crawler Tokens, Optional Directives, and Verification

Crawler tokens and compliance policies change frequently. Verify exact User-Agent strings and robots.txt behavior against each vendor's current official documentation before applying restrictions.

## 1. Search and AI Crawler Tokens

| Category | Token | Operator & Role | robots.txt Notes |
|---|---|---|---|
| **Search & Indexing** | `Googlebot` | Google Search | Primary search crawler; ignores `Crawl-delay` |
| **Search & Indexing** | `Bingbot` | Microsoft Bing Search | Supports `Crawl-delay` |
| **Search & Indexing** | `Applebot` | Apple Search / Siri / Spotlight | Search indexing; renders JS |
| **AI Search / Citation** | `OAI-SearchBot` | OpenAI ChatGPT Search | Follows `robots.txt`; separate from training |
| **AI Search / Citation** | `Claude-SearchBot` | Anthropic Claude Search | Follows `robots.txt` |
| **AI Search / Citation** | `PerplexityBot` | Perplexity Search index | Follows `robots.txt` |
| **AI Training** | `GPTBot` | OpenAI model training | Follows `robots.txt` |
| **AI Training** | `ClaudeBot` | Anthropic model training | Follows `robots.txt` |
| **AI Training** | `Google-Extended` | Google Gemini training/grounding | Robots-only product token (no separate HTTP UA); does not affect Google Search |
| **AI Training** | `Applebot-Extended` | Apple AI training | Controls Apple model training separately from `Applebot` |
| **AI Training** | `CCBot` | Common Crawl | Open web dataset crawler; follows `robots.txt` |
| **AI Training** | `Bytespider` | ByteDance | Follows `robots.txt` |
| **AI Training** | `Meta-ExternalAgent` | Meta | Model training and external retrieval; verify current vendor docs |
| **User-Triggered** | `ChatGPT-User` | OpenAI user-initiated browsing | Not controlled by `robots.txt`; use server-side/WAF rules if blocked |
| **User-Triggered** | `Claude-User` | Anthropic user-initiated browsing | Follows `robots.txt` per vendor docs |
| **User-Triggered** | `Perplexity-User` | Perplexity user-initiated browsing | Verify current vendor docs for exemption behavior |

Deprecated token note: Anthropic retired `anthropic-ai` in favor of `ClaudeBot`, `Claude-SearchBot`, and `Claude-User`; remove legacy `anthropic-ai` blocks.

## 2. Optional and Vendor-Specific Directives

- **`Content-Signal`** (emerging, non-RFC 9309): expresses AI usage preferences alongside standard crawl rules (e.g., `Content-Signal: ai-train=no, search=yes, ai-input=yes`). Treat as an optional preference signal, not a universally enforced standard.
- **`Clean-param`** (Yandex-specific): strips tracking parameters for Yandex crawlers, e.g.:
  ```text
  User-agent: Yandex
  Allow: /
  Clean-param: utm_source&utm_medium&utm_campaign&utm_term&utm_content&ref&fbclid&gclid
  ```
- **`Crawl-delay`**: non-standard extension ignored by Googlebot; respected selectively by Bing, Yandex, and some AI crawlers.

## 3. Minimal Baseline Template

Repeat shared `Disallow:` rules inside any specific `User-agent:` group because specific groups do not inherit from `User-agent: *`. (In Next.js App Router, generate dynamically via `app/robots.ts` or statically via `public/robots.txt`, ensuring `middleware.ts` / `proxy.ts` excludes `/robots.txt`.)

```text
# Allow search and AI citation bots; block private paths and training-only bots
User-agent: OAI-SearchBot
Allow: /
Disallow: /admin/

User-agent: Claude-SearchBot
Allow: /
Disallow: /admin/

User-agent: PerplexityBot
Allow: /
Disallow: /admin/

User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /

User-agent: *
Allow: /
Disallow: /admin/

Sitemap: https://example.com/sitemap.xml
```

## 4. Live Verification Commands

```bash
curl -I https://example.com/robots.txt                  # Expect HTTP 200 and text/plain
curl -s https://example.com/robots.txt                  # Inspect exact deployed rules and Sitemap URLs
curl -A "Googlebot" -I https://example.com/robots.txt   # Confirm CDN/WAF does not 403/challenge crawlers
curl -I https://example.com/sitemap.xml                 # Confirm declared Sitemap returns 200 XML
```
