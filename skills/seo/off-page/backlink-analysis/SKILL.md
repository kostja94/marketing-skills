---
name: backlink-analysis
description: Audits backlink profiles, referring domain quality, anchor distribution, link velocity anomalies, competitor link gaps, and disavow eligibility for manual actions. Use when evaluating inbound links or spam risk. For link acquisition, use link-building.
metadata:
  version: 2.0.0
---

# Backlink Analysis

> Read root `{project}.md` first if present to align with target markets, canonical domains, branded terms, and risk posture.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Inbound link profile audit, spam triage, link-gap discovery, disavow drafting | **backlink-analysis** |
| Outreach, digital PR, and new link acquisition execution | **link-building** |
| Broad competitor positioning and SERP benchmarking | **competitor-research** |
| Outbound `rel="sponsored"`, `rel="ugc"`, and `rel="nofollow"` hygiene | **outbound-links** |
| GSC Links exports, Manual Actions checks, disavow uploads, KPI tracking | [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`, `seo-monitoring`) |

**Negative boundaries:** Do not treat third-party authority scores, static benchmarks, or link-pricing assumptions as guarantees. Do not fabricate outreach claims or review placements, and never upload disavow files or alter live Search Console, Bing Webmaster, or production link attributes without explicit owner approval.

## Profile Audit & Quality Signals

1. **Normalize data scope**: Confirm root domain vs. subdomain and canonical URL grouping (Google Search Console Links groups `http`/`https` and subdomains by root domain, while keeping distinct TLDs separate). Clearly label first-party exports (GSC External Links, Bing Webmaster `GetLinkCounts`) vs. third-party crawl exports.
2. **Assess link quality**: Prioritize editorial, topically relevant placements inside main content over sitewide footer, sidebar, or widget links. Evaluate unique referring domains rather than raw link counts.
3. **Inspect anchor distribution**: Compare branded, URL, and generic anchors against exact-match commercial keywords. Flag unnatural repetition tied to paid placements or low-quality guest-post networks.
4. **Detect velocity & spam anomalies**: Review sudden referring-domain spikes, automated blog/forum spam, and unqualified paid/exchange links that violate link spam policies (`rel="sponsored"`, `rel="ugc"`, or `rel="nofollow"` missing on commercial or user-submitted links).

## Competitor Link-Gap Triage

- Compare referring domains and top linked target URLs against direct search competitors (defer full competitor methodology to **competitor-research**).
- Filter gap domains by topical relevance, editorial context, and live HTTP `200` targets; pass vetted acquisition candidates to **link-building**.

## Conservative Disavow Policy

- **Default stance**: Google's automated systems (SpamBrain) neutralize most routine low-quality or spammy links without site penalties; Microsoft retired the Bing Webmaster Tools disavow tool and API in October 2023. Do not preemptively disavow ordinary scrapers or weak organic links—over-disavowing can discard valid equity.
- **Trigger criteria**: Prepare a Google disavow file only when **both** conditions hold: (1) a considerable volume of artificial or manipulative links exists and removal outreach cannot eliminate them, and (2) those links have caused or are likely to cause a GSC Manual Action.
- **Disavow `.txt` rules**: Plain text in UTF-8 or 7-bit ASCII; one exact URL (`http://` or `https://` required) or `domain:example.com` (bare hostname only—no scheme, no path, no spaces, and omit `www.` unless targeting that exact subdomain alone) per line; `#` comments for audit rationale; max 2,048 characters per URL, 100,000 lines, and 2 MB. Uploading replaces the previous disavow list entirely, and disavowed URLs continue appearing in the GSC Links report.

## Verification and deliverable

Run a local syntax/limit check on any staged disavow file before human review and upload:

```bash
python -c "import re; p='disavow.txt'; b=open(p,'rb').read(); lines=b.decode('utf-8').splitlines(); assert len(b)<=2*1024*1024 and len(lines)<=100000; dom=re.compile(r'^domain:[a-z0-9.-]+\.[a-z]{2,}$', re.I); url=re.compile(r'^https?://[^\s/$.?#].[^\s]*$', re.I); bad=[l for l in lines if l.strip() and not l.startswith('#') and (len(l)>2048 or not (dom.match(l) or url.match(l)))]; print('lines:', len(lines), 'bad:', bad)"
```

Structure the audit report into four explicit buckets:
- **Observed**: Verified GSC/Bing link exports, Manual Actions status, referring domain counts, anchor ratios, and live HTTP status checks.
- **Inferred**: Suspected link-scheme patterns, velocity anomaly explanations, or competitive gap hypotheses.
- **Proposed**: Link removal outreach queue, vetted acquisition targets for **link-building**, or a staged `disavow.txt` awaiting owner sign-off.
- **Unverified**: Third-party DR/DA scores, unexported crawl blind spots, or projected ranking recovery timelines.

## Primary references

- [Google Search Spam Policies (Link spam)](https://developers.google.com/search/docs/essentials/spam-policies)
- [Qualify Outbound Links to Google](https://developers.google.com/search/docs/crawling-indexing/qualify-outbound-links)
- [Disavow Links to Your Site (GSC Help)](https://support.google.com/webmasters/answer/2648487)
- [Links Report (GSC Help)](https://support.google.com/webmasters/answer/9049606)
- [Bing Webmaster API: GetLinkCounts](https://learn.microsoft.com/en-us/dotnet/api/microsoft.bing.webmaster.api.interfaces.iwebmasterapi.getlinkcounts)

## Related Skills

- **link-building**: Execute outreach and digital PR using vetted link-gap targets
- **competitor-research**: Run broader competitive positioning and backlink gap methodology
- **outbound-links**: Audit outbound `rel="sponsored"`, `rel="ugc"`, and `rel="nofollow"` attributes
- **domain-architecture**: Align root domain, subdomain, and ccTLD canonical link equity
- [Open Analytics](https://github.com/kostja94/open-analytics) (`google-search-console`): Export GSC Links, inspect Manual Actions, and upload disavow files
- [Open Analytics](https://github.com/kostja94/open-analytics) (`seo-monitoring`): Track ongoing referring-domain growth and referral ROI
