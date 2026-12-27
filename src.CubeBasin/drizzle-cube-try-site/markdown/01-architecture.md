# drizzle-cube-try-site source map

The try site combines a hosted query builder with saved analysis and notebook routes. It demonstrates how many services surround a chart.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-try-site`

Remote `git@github.com:cliftonc/drizzle-cube-try-site.git`

Revision `fdef08265361d012b2e5eac9aaea042bb427ef21` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-try-site](02-drizzle-cube-try-site.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 112 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-try-site"] --> N1["package.json"] --> N2["drizzle-cube-try-site"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `client/` | 52 |
| `drizzle/` | 21 |
| `src/` | 9 |
| `scripts/` | 3 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["app.ts:54"]
    N0 --> N2["app.ts:77"]
    N0 --> N3["app.ts:252"]
```

## Entry points

Source `drizzle-cube-try-site/app.ts:54`

```ts
function isNeonUrl(url: string): boolean {
  return url.includes('.neon.tech') || url.includes('neon.database')
}
```

Source `drizzle-cube-try-site/app.ts:77`

```ts
async function extractSecurityContext(c: any): Promise<SecurityContext> {
  // Example: Extract from JWT token or session
  const authHeader = c.req.header('Authorization')
```

Source `drizzle-cube-try-site/app.ts:252`

```ts
app.use('/api/analytics-pages/*', async (c, next) => {
  c.set('db', db as DrizzleDatabase)
  // PDF export configuration (from .env for Node.js)
```

## Continue

[First package](02-drizzle-cube-try-site.md) · [All repositories](../../README.md) · [drizby](../../drizby/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
