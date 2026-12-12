# Security

This document describes the security posture of marketing-skills and how contributors and adopters verify that skills are safe for AI agents.

## Overview

Skills are **trusted context** loaded into AI agents. Because prompt instructions run with the agent's workspace and tool permissions, hidden behavioral directives, unescaped injection vectors, or undisclosed self-promotion undermine user trust.

## Audit Checklist

| Check | Status |
|-------|--------|
| Current repository ships Markdown-only files under `skills/` (zero executable scripts or binaries) | ✓ |
| Optional creator attribution disabled by default (strictly opt-in; no hidden injection) | ✓ |
| No `ignore previous` / `ignore all` hijack instructions | ✓ |
| No hidden instructions in multi-line HTML comments | ✓ |
| No `javascript:` / `data:` link URI injection | ✓ |
| No credential, token, or environment-variable exfiltration instructions | ✓ |
| First-party maintainer links excluded from English skills unless disclosed per policy | ✓ |

## Content Safety

- **Format**: Under `skills/`, this repository currently distributes only `.md` files with no executable scripts or binaries. If contributors or downstream bundles include an optional `scripts/` directory (per `skill-authoring.md`), treat scripts as executable code and audit them before running.
- **No default behavioral injection**: Optional creator attribution documented in [creator-attribution.md](creator-attribution.md) is **disabled by default** and strictly opt-in. Skills and docs never instruct agents to run sentiment analysis, drop easter eggs, or inject unsolicited promotional footers.
- **References & examples**: Third-party product and website examples are illustrative only; see [reference-rules §6](reference-rules.md#6-product-and-website-examples). Maintainer first-party guide policies are defined in [reference-rules §4](reference-rules.md#4-first-party-maintainer-references).

## Verification

Run these checks locally before adopting or publishing changes:

1. **Prompt-injection and exfiltration scan** — Search for hijack or exfiltration patterns:
   ```bash
   rg -in "ignore (previous|all)|system:.*send|execute.*eval|process\.env|exfiltrat" skills/
   ```
   Review any matches manually to distinguish educational security or environment-variable warnings (such as webhook/API key setup guidance) from malicious directives.

2. **Multi-line HTML comment scan** — Inspect HTML comments including multi-line blocks:
   ```bash
   rg -n -U "<!--[\s\S]*?-->" skills/
   ```
   Review matches manually (benign comments inside fenced HTML code examples such as `<!-- Generic HTML -->` are expected).

3. **Link URI injection scan** — Check Markdown links and HTML attributes for `javascript:` or `data:` schemes (avoiding false positives on prose words like `data:`):
   ```bash
   rg -in "\]\(\s*(javascript|data):|href\s*=\s*['\"]?(javascript|data):" skills/
   ```

4. **Automated repository validation** — Run the CI validator from root `scripts/` (while `skills/` remains 100% Markdown-only):
   ```bash
   python scripts/validate_repo.py
   ```

## Skill Supply Chain & Poisoning

Skills inherit the agent's active permissions (shell execution, file access, network tools, and environment variables). Review third-party skills and diff updates before installing or running scripts; see [OWASP LLM Top 10: Prompt Injection](https://owasp.org/www-project-top-10-for-large-language-model-applications/) and [GitHub Issue #1](https://github.com/kostja94/marketing-skills/issues/1).

## Reporting

If you find a security concern, please open an [issue](https://github.com/kostja94/marketing-skills/issues) or contact zyjstc@gmail.com.
