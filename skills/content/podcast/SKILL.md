---
name: podcast-marketing
description: Plans owned podcast launches, guest pitching tours, show-note SEO, transcripts, video clip repurposing, and listener attribution. Use for podcast growth, RSS distribution, or sponsorship compliance; for long-form companion articles, use article-content.
metadata:
  version: 2.0.0
---

# Podcast Marketing

> Read root `{project}.md` first if present to align with target listener personas, show goals, hosting stack, and compliance rules; do not invent a parallel context store.

## Scope and boundaries

| Concern | Owner |
|---------|-------|
| Owned show positioning, launch cadence, and guest pitching tours | **podcast-marketing** |
| Show-note structure, `<podcast:transcript>` RSS setup, and clip repurposing | **podcast-marketing** |
| Vanity-URL, promo-code, and survey attribution design | **podcast-marketing** |
| Long-form companion blog posts and editorial articles | **article-content** |
| `PodcastSeries` / `PodcastEpisode` JSON-LD implementation | **schema-markup** |
| Video production workflows, YouTube optimization, and PR outreach | **video-marketing**, **youtube-seo**, **public-relations** |
| Show landing/media-kit pages and web conversion/survey telemetry | [Pagina](https://github.com/kostja94/pagina), [Open Analytics](https://github.com/kostja94/open-analytics) |

Do not invent download, listener-share, or CPM/ROI benchmarks as guarantees, fabricate guest/listener reviews or unsubstantiated product claims, or mutate live RSS feeds, directory settings, or paid sponsorship spends without explicit user approval.

## Owned Show Launch vs. Guest Pitching Tour

Choose the motion that matches resources and timeline before producing assets:
- **Owned show launch**: Builds durable subscriber equity and first-party feed control; requires consistent episode packaging (premise, recurring segment structure, cover art, RSS host, and show-note hub) plus cross-promotion via feed swaps and trailer drops.
- **Guest pitching tour**: Captures existing niche audiences without production overhead; build a targeted show shortlist, pitch episode-specific angles tied to recent host topics (not generic bios), deliver concrete listener takeaways, and route listeners to one dedicated campaign URL on [Pagina](https://github.com/kostja94/pagina) (campaign landing pages).

## Show-Note SEO, Transcripts, and Multi-Platform Distribution

- **Web SEO and schema**: Publish crawlable show-note pages with episode summaries, named entities, timestamps, and `PodcastSeries` / `PodcastEpisode` markup (**schema-markup**). Keep concise episode copy aligned with **copywriting** and expand pillar topics via **article-content**.
- **RSS transcripts (`<podcast:transcript>`)**: Add `<podcast:transcript>` inside each RSS `<item>` using publicly reachable ASCII URLs; WebVTT (`text/vtt`) is preferred over SRT. In Apple Podcasts Connect, set **Display transcripts I provide** when supplying custom VTT files, and note that dynamically inserted ads can desync fixed timestamps. Verify each app's current listener vs. creator transcript features in official docs rather than assuming a directory lacks native support.
- **Video-podcast distribution**: YouTube RSS ingestion converts audio feeds into static-image videos, does not auto-sync post-publish RSS edits, and prohibits traditional embedded ad breaks in ingested feeds. Spotify for Creators native video stays on Spotify while outbound RSS carries audio only. Upload full video natively to YouTube Studio and Spotify for Creators, and repurpose vertical highlights with **video-marketing** and **youtube-seo**.

## Attribution, Measurement, and Sponsorship Compliance

- **Attribution stack**: Pair memorable vanity redirects (`domain.com/podcast`), episode or show-specific promo codes, and a mandatory post-purchase or signup survey ("How did you hear about us?") tracked in [Open Analytics](https://github.com/kostja94/open-analytics) (funnel and survey attribution). Keep RSS download/listen metrics strictly separate from self-reported survey share rather than merging them into one channel ranking.
- **FTC Endorsement Guides (16 CFR Part 255)**: Disclose material connections (paid host-read ads, gifted products, affiliate links/codes, equity) clearly and audibly *before or during* the spoken endorsement—show-note disclosures alone are insufficient. Carry unambiguous sponsorship disclosures onto clipped social videos, and ensure host claims remain honest and substantiated.

## Verification and deliverable

Before finalizing a plan or launch package, run concrete checks where applicable:
1. Inspect live RSS headers and `<podcast:transcript>` URLs (`curl -sIL <feed_or_vtt_url>`) to follow any CDN redirects and confirm final `200 OK` status plus valid `text/vtt` MIME delivery.
2. Validate `PodcastSeries` / `PodcastEpisode` JSON-LD on published show-note URLs and confirm transcript/video settings in Apple Podcasts Connect, Spotify for Creators, and YouTube Studio.
3. Audit sponsorship scripts and clip cuts for audible + visual 16 CFR Part 255 disclosures and live vanity-URL redirects.

Report findings and recommendations separated into **observed** (verified feed/page/platform state), **inferred** (audience/channel trade-offs), **proposed** (editable rollout plan), and **unverified** (platform behaviors or attribution baselines not yet tested).

## Primary references

- [Apple Podcasts: Transcripts on Apple Podcasts](https://podcasters.apple.com/support/5316-transcripts-on-apple-podcasts)
- [Spotify for Creators: Managing Episode Transcripts](https://support.spotify.com/us/creators/article/managing-episode-transcripts-on-spotify/)
- [Podcast Index: Podcast Namespace Specification](https://github.com/Podcastindex-org/podcast-namespace)
- [Schema.org: PodcastEpisode](https://schema.org/PodcastEpisode)
- [FTC: Endorsements, Influencers, and Reviews (16 CFR Part 255)](https://www.ftc.gov/business-guidance/advertising-marketing/endorsements-influencers-reviews)

## Related Skills

- **article-content**: Expanding episode insights into standalone SEO articles
- **schema-markup**: Implementing `PodcastSeries` and `PodcastEpisode` structured data
- **video-marketing**: Video-podcast production and short-form clip workflows
- **youtube-seo**: Optimizing native video-podcast episodes and Shorts on YouTube
- **public-relations**: Guest-tour media pitching and host outreach
- **copywriting**: Episode titles, hooks, show notes, and host-read CTA scripts
