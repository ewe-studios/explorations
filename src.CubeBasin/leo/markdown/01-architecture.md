# leo source map

Leo queries Google Search Console and manages search operations. Its analytical rows can inform an acquisition report.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/leo`

Remote `git@github.com:cliftonc/leo`

Revision `df566472a86edc540405243cc1bbac566bb584ed` · 1.1.5 · TypeScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [@cliftonc/leo](02-cliftonc-leo.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 14 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["leo"] --> N1["package.json"] --> N2["@cliftonc/leo"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `src/` | 8 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["src/analytics.ts:11"]
    N0 --> N2["src/analytics.ts:20"]
    N0 --> N3["src/cli.ts:100"]
```

## Entry points

Source `leo/src/analytics.ts:11`

```ts

export interface AnalyticsOptions {
  startDate: string
```

Source `leo/src/analytics.ts:20`

```ts
export async function querySearchAnalytics(
  auth: Auth.OAuth2Client,
  siteUrl: string,
```

Source `leo/src/cli.ts:100`

```ts
  .command('sitemap <domain>')
  .description('Fetch and display sitemap URLs for a domain')
  .action(async (domain: string) => {
```

## Continue

[First package](02-cliftonc-leo.md) · [All repositories](../../README.md) · [rocketflare-www](../../rocketflare-www/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
