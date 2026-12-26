---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/leo
repository: git@github.com:cliftonc/leo
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript
---
# leo — Connect search impressions to visits

Leo queries Google Search Console and manages search operations. Its analytical rows can inform an acquisition report.

[All repositories](../README.md) · [rocketflare-www](../rocketflare-www/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

querySearchAnalytics takes authorization, a site address and date options. The options allow dimensions, row limits and a starting row. The command interface also manages sitemaps. Those actions do not represent product visits.

```mermaid
flowchart TD
    N0["Site and dates"] --> N1["Search Console"] --> N2["Analytics rows"]
```

## What to check in a product

**Key insight.** Aggregate search clicks and product landings separately by canonical page and day. Join the aggregates only after checking date conventions. Joining one page count to every session repeats the count. Divide total clicks by total impressions for a combined rate.

```mermaid
flowchart TD
    N0["Proposed landing page key"] --> N1["Daily page totals"] --> N2["Conversion comparison"]
```

## Source evidence

Source `leo/src/analytics.ts:11`

```ts

export interface AnalyticsOptions {
  startDate: string
  endDate: string
  dimensions?: string[]
  rowLimit?: number
```

Source `leo/src/analytics.ts:20`

```ts
export async function querySearchAnalytics(
  auth: Auth.OAuth2Client,
  siteUrl: string,
  options: AnalyticsOptions
): Promise<SearchAnalyticsRow[]> {
  const searchconsole = google.searchconsole({ version: 'v1', auth })
```

Source `leo/src/cli.ts:100`

```ts
  .command('sitemap <domain>')
  .description('Fetch and display sitemap URLs for a domain')
  .action(async (domain: string) => {
    const spinner = ora(`Fetching sitemap for ${domain}...`).start()
    try {
      // Try with auth (to use GSC-registered sitemaps) then fall back
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/leo`

Remote `git@github.com:cliftonc/leo`

Revision `df566472a86edc540405243cc1bbac566bb584ed` · 1.1.5 · TypeScript

Repository owner `cliftonc` · License record `No top-level license located`
