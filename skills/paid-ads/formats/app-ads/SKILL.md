---
name: app-ads
description: Plans, structures, and audits mobile app campaigns across Apple Ads, Google App Campaigns (ACi/ACe/ACpre), MMPs, SKAdNetwork/AdAttributionKit, store creative parity, and deep links. Use for UA or re-engagement; use paid-ads-strategy for channel mix.
metadata:
  version: 2.0.0
---

# Paid Ads: App Ads

> Read root `{project}.md` first if present to align with target app stores, MMP/SDK instrumentation, attribution priorities, and live spend guardrails.

Plans and audits mobile user acquisition (UA), pre-registration, and re-engagement campaigns where the conversion occurs inside an app store or mobile app rather than a standalone web checkout.

## Scope and boundaries

| Concern | Primary owner |
| --- | --- |
| Apple Ads, Google App Campaigns (ACi/ACe/ACpre), MMP/SKAN/AAK, deep links | **app-ads** (this skill) |
| Cross-channel paid budget split and web vs. app funnel mix | **paid-ads-strategy** |
| Store-page ASO, metadata, and organic distribution channels | **distribution-channels** |
| Web Search, Meta, or TikTok campaign execution outside app stores | **google-ads**, **meta-ads**, **tiktok-ads** |
| In-app event telemetry and cross-channel UTM/funnel reporting | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`) |

- Never fabricate CPI, CPA, ROAS, or conversion-rate benchmarks as guaranteed outcomes; treat historical or third-party figures as unverified until measured in the account.
- Never invent app reviews, ratings, user quotes, or compliance claims.
- Never mutate live ad accounts, budgets, bids, SKAN schemas, or production `assetlinks.json` / `apple-app-site-association` files without explicit user approval.

## Platform architecture: Apple Ads and Google App Campaigns

- **Apple Ads (formerly Apple Search Ads)**: Separate brand, competitor, category, and discovery campaigns across App Store search results, Search tab, Today tab, product pages, and eligible Apple placements. Use Exact Match for core intent, Search Match or Broad Match for discovery with negative-keyword promotion rules, and link keyword themes to App Store Custom Product Pages (CPPs).
- **Google App Campaigns (`MULTI_CHANNEL`)**:
  - **ACi (`APP_CAMPAIGN`)**: Automates delivery across Search, Play, YouTube, Discover, and Display for installs (`tCPI`), in-app actions (`tCPA`), or value (`tROAS`). Supply diverse text, image, HTML5, and multi-orientation video assets; maintain platform bid-to-budget headroom (for example 10x target CPI or 15x target CPA) so learning stabilizes.
  - **ACe (`APP_CAMPAIGN_FOR_ENGAGEMENT`)**: Re-engages existing users. Requires an install base threshold (50,000+ installs), remarketing audience lists, Firebase or approved App Attribution Partner (AAP) conversion tracking, and working deep links; ACe does not rely on SKAdNetwork.
  - **ACpre (`APP_CAMPAIGN_FOR_PRE_REGISTRATION`)**: Android/Google Play only. Requires uploading an APK/app bundle to a Play Console track, launching in targeted countries within 90 days, and setting `tCPpre` budgets (around 50x target pre-registration bid).

## Attribution, iOS privacy, and deep linking

- **iOS privacy and attribution**: Enforce App Tracking Transparency (ATT) consent before reading IDFA and declare ad/analytics SDK domains in App Privacy Manifests. Configure **SKAdNetwork 4** (64 conversion values `0-63`, coarse values, 3 postback windows, crowd anonymity tiers) and plan migration/interoperability with **AdAttributionKit** (overlapping re-engagement conversion tags, cooldowns, country storefront geo data, and alternative marketplace support).
- **Android attribution**: Capture deterministic install context via the **Google Play Install Referrer API** alongside your MMP/SDK event pipeline (Google retired Privacy Sandbox on Android—including Attribution Reporting and SDK Runtime—in October 2025; do not design measurement roadmaps around Android Privacy Sandbox APIs).
- **MMP governance and Web-to-App**: Use an MMP (AppsFlyer, Adjust, Branch) or Firebase to unify SKAN/AAK schemas, deduplicate network claims, and keep platform attribution windows (for example 7-day click vs. SKAN postbacks) separate in reporting. If routing paid clicks to web landing pages before app handoff to preserve UTM/click-ID (`gclid`, `fbclid`) signals and server-side Conversions API reporting, execute web checkout in the system browser, preserve App Store/Play Billing parity where required, and never treat missing UTM parameters as organic traffic.
- **Deep linking**: Configure iOS Universal Links (`apple-app-site-association`) and Android App Links / Dynamic App Links (`assetlinks.json` supporting server-side path and exclusion rules), plus deferred deep linking through the MMP or Play Install Referrer for post-install routing.

## Store-listing creative parity and pre-launch checks

- Align ad headlines, video hooks, and value propositions with App Store **Custom Product Pages** (`ppid`) and Google Play **Custom Store Listings** so post-click store visuals match the ad creative.
- Verify creative specs across portrait, landscape, and square placements before upload, and exclude converted or subscribed cohorts from acquisition and re-engagement ad sets.

## Verification and deliverable

Run deterministic read-only checks before recommending launch:
```bash
curl -fsSLI "https://<domain>/.well-known/apple-app-site-association"
curl -fsSL "https://<domain>/.well-known/assetlinks.json" | python -m json.tool
```
Confirm SKAN/AAK conversion-value mappings, MMP postback endpoints, Play Install Referrer integration, and UTM query templates on any web-to-app URLs.

Present deliverables separated into:
- **Observed**: Verified store listings, deep-link JSON responses, SDK/MMP configurations, and account settings actually inspected.
- **Inferred**: Bottlenecks or structural gaps deduced from asset mix, attribution windows, or funnel drop-off.
- **Proposed**: Draft campaign structures, CPP/CSL parity matrices, SKAN/AAK mapping tables, and test plans awaiting approval.
- **Unverified**: Any CPI/CPA/ROAS expectations, ATT opt-in rates, or uninspected ad account / console metrics.

## Primary references

- [Apple Ads Help — Create Ad Variations](https://ads.apple.com/help/ads/0077-create-ad-variations)
- [Apple Developer — AdAttributionKit](https://developer.apple.com/documentation/adattributionkit)
- [Apple Developer — Custom Product Pages](https://developer.apple.com/app-store/custom-product-pages/)
- [Google Ads API — App Campaigns](https://developers.google.com/google-ads/api/docs/app-campaigns)
- [Android Developers — App Links](https://developer.android.com/training/app-links)

## Related Skills

- **paid-ads-strategy**: Cross-channel budget allocation and web vs. app funnel selection
- **distribution-channels**: App Store / Play Store listing optimization (ASO) and organic distribution
- **google-ads**: Broader Google Search, Performance Max, and YouTube campaigns
- **meta-ads**: Paid social app install and Conversions API execution on Meta
- **tiktok-ads**: Short-form video user acquisition and creative testing on TikTok
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`): In-app event instrumentation and UTM attribution
