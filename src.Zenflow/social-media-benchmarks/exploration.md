---
location: /Volumes/MacSSD/GitSources/src.Zernio/social-media-benchmarks
repository: git@github.com:zernio-dev/social-media-benchmarks.git
explored_at: 2026-12-26T15:56:32+00:00
revision: 124b0f199ac09b6fb56970da5533bddf9e4cd631
language: JSON and CSV
---

# social-media-benchmarks · Read the denominator before comparing results

The benchmark repository publishes a dated data set. It supplies context for analysis outside the message runtime. The edition inside the data identifies August through October 2026.

```mermaid
flowchart TD
    N0_0["Edition"] --> N0_1["Definitions"] --> N0_2["Measure"] --> N0_3["Comparison"]
```

## Trace the boundary

The first Instagram Video row reports 55.9 in share_of_posts_pct. This is a proportion of posts by format. It cannot tell you what percentage of people replied. The engagement definition uses views and a measurement interval. Customer share has another denominator.

`social-media-benchmarks/data/2026-q3/benchmarks.json:1`

```json
{
  "edition": "August to October 2026",
  "posts_analyzed": "11.5M",
  "source": "https://zernio.com/social-report",
  "license": "CC-BY-4.0",
  "definitions": {
    "share": "Share of customers posting on each platform on a typical day.",
    "engagement": "Likes, comments, shares and saves as a % of views, 2 weeks after posting. Typical is the median customer.",
    "pairs": "Of customers on 2+ platforms, the share who post to both.",
```


`social-media-benchmarks/data/2026-q3/formats.csv:1`

```csv
platform,breakdown,format,share_of_posts_pct
Instagram,format,Video,55.9
Instagram,format,Single image,29.7
Instagram,format,Carousel,14.1
Instagram,post_type,Reels,57.8
```


```mermaid
flowchart TD
    N0_0["Format rows"] --> N0_1["Share of posts"]
    N1_0["Weekday and hour"] --> N1_1["Views index"]
```

## What to check

**Key insight** A views index of 109 and a format share of 55.9 measure different things. Keep the column names and edition with any comparison. The folder name alone gives an incomplete account of the period.

`social-media-benchmarks/data/2026-q3/best_time_heatmap.csv:1`

```csv
platform,weekday,block_start_hour,views_index
Instagram,Mon,0,109
Instagram,Mon,3,96
Instagram,Mon,6,102
Instagram,Mon,9,100
```


## Reading order

- [Read the denominator before comparing results](markdown/00-overview.md)

[Repository index](markdown/README.md) · [All repositories](../README.md)

## Source snapshot

`124b0f199ac09b6fb56970da5533bddf9e4cd631` · JSON and CSV · Creative Commons Attribution 4.0 International

The source contains 16 tracked files. Paths below are relative to `/Volumes/MacSSD/GitSources/src.Zernio/social-media-benchmarks`.
