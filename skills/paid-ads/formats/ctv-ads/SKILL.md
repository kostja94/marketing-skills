---
name: ctv-ads
description: Plans and verifies Connected TV (CTV) campaigns across YouTube CTV and DSPs when targeting streaming TV screens, covering household frequency caps, VAST 4.x/OM SDK, QR codes, and geo-lift. For cross-channel paid mix, use paid-ads-strategy.
metadata:
  version: 2.0.0
---

# Connected TV (CTV) Advertising

> Read root `{project}.md` first if present to align with campaign goals, target geos, brand safety rules, and measurement setup.

## Scope and boundaries

| Concern | Primary owner |
| --- | --- |
| Cross-channel paid mix and budget split | **paid-ads-strategy** |
| YouTube in-stream, Shorts, and Demand Gen setup | **youtube-ads** |
| Video scripting, hooks, and asset production | **video-marketing** |
| Mobile post-scan landing pages | [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`) |
| QR/vanity-URL UTM and conversion telemetry | [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`) |

- Do not cite static completion rates, CPMs, or lift percentages as guaranteed outcomes; pull live account reporting instead.
- Do not fabricate brand-lift claims, viewer reviews, or attribution figures.
- Do not modify live DSP insertion orders, Google Ads budgets, or production VAST tags without explicit approval.

## Buying architecture and creative specs

- **Buying paths**: Coordinate programmatic DSP buys (DV360, streaming DSPs) with YouTube CTV (YouTube Select/Reservation, Demand Gen, Performance Max opted into TV screens) and direct publisher deals.
- **Co-viewing calibration**: Account for multi-viewer households via Google's co-viewing reach model (`Unique Users`, `Total Co-view Impressions`, `Lifted Users (Co-viewed)`); do not compare 2026+ co-viewed reach and frequency 1:1 against legacy single-device baselines.
- **Household frequency capping**: Apply unified frequency caps at the campaign or insertion-order level across YouTube and partner CTV apps to curb cross-app overexposure; verify pacing behavior where automated campaign types restrict manual caps.
- **Creative and QR overlays**: Deliver 16:9 HD/4K mezzanine masters mixed for sound-on living-room playback with titles inside TV safe zones. On eligible YouTube CTV formats, QR codes and "send to phone" prompts appear after 5 seconds on non-skippable Select/Reservation ads or immediately on Demand Gen/PMax skippable and Shorts CTV placements (not supported on YouTube TV/Google TV interface inventory).

## VAST 4.x, SSAI, and OM SDK verification

- **VAST 4.2/4.3 for SSAI**: Supply high-bitrate `<Mezzanine>` files so Server-Side Ad Insertion (SSAI) stitchers can transcode per device profile, and pass `[SERVERSIDE]` macros for stream-stitched traffic routing and invalid-traffic (IVT) filtering.
- **No VPAID on CTV**: VPAID was deprecated in VAST 4.1 in favor of OM SDK/SIMID (and removed cleanly in VAST 4.3) and is incompatible with locked-down CTV operating systems; reject VPAID tags and use SIMID only where interactive player layers are explicitly supported.
- **OM SDK verification**: Require IAB Tech Lab Open Measurement (OM) SDK (`apiFramework="omid"`) via `<AdVerifications>` nodes so viewability, quartile progress, and device attestation signals bridge SSAI boundaries securely across standard, pause, menu, and overlay formats.

## Measurement, attribution, and compliance

- **Look beyond click CTR**: Living-room TVs lack standard web click paths; evaluate QR scan volume, branded-search lift, and geo-matched site traffic alongside reach and completed views.
- **Geo-incrementality and MMM**: Use holdback, go-dark, or heavy-up geographic experiments (e.g., Meridian GeoX or platform geo-based conversion lift) to measure incremental ROAS and calibrate Marketing Mix Models.
- **Deprecations and compliance**: Audit DV360 APIs and Structured Data Files (SDFs) to remove deprecated third-party brand-lift vendor assignments (such as legacy Nielsen fields) and retired max-CPV schemas. Enforce household privacy/consent flags, clear QR/offer disclosures, and children's-content exclusions.

## Verification and deliverable

- **Pre-flight checks**:
  1. Inspect VAST XML for `version="4.2"` or `"4.3"`, `<Mezzanine>`, `<AdVerifications>` (`apiFramework="omid"`), and zero VPAID media files.
  2. Test QR/vanity destination URLs with `curl -sI "<landing-url>"` to confirm `200 OK` and intact `utm_medium=ctv` / `utm_source=<platform>` parameters on a mobile-ready page.
  3. Confirm TV-screen device targeting, cross-app frequency caps, and updated SDF/API schemas prior to launch.
- **Reporting format**: Separate all findings into **observed** (inspected VAST XML, HTTP headers, live platform settings), **inferred** (co-view reach adjustments, geo-lift counterfactuals), **proposed** (cap, bid, or geo-cell changes awaiting approval), and **unverified** (missing OM SDK attestation or unmeasured markets).

## Primary references

- [Display & Video 360 Help](https://support.google.com/displayvideo/)
- [Display & Video 360: Connected TV reporting and targeting](https://support.google.com/displayvideo/answer/9059464)
- [IAB Tech Lab: VAST 4.3 Specification](https://iabtechlab.com/wp-content/uploads/2022/09/VAST_4.3.pdf)
- [IAB Tech Lab: Open Measurement SDK Standards](https://iabtechlab.com/standards/open-measurement-sdk/)
- [Google Developers: Meridian GeoX Incrementality](https://developers.google.com/meridian/geox)

## Related Skills

- **paid-ads-strategy**: Cross-channel paid mix, budget allocation, and format selection
- **youtube-ads**: In-stream, Shorts, and Demand Gen campaign setup on YouTube
- **video-marketing**: Video creative scripting, hooks, and production strategy
- **conversion-optimization**: Post-scan mobile landing experience and funnel conversion
- [Open Analytics](https://github.com/kostja94/open-analytics) (`analytics-tracking`, `traffic-analysis`): UTM attribution and conversion tracking for QR/URL landings
- [Pagina](https://github.com/kostja94/pagina) (`landing-page-generator`): Dedicated mobile landing pages for CTV QR and vanity URLs
