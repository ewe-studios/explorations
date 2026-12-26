---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-try-site
repository: git@github.com:cliftonc/drizzle-cube-try-site.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# drizzle-cube-try-site — Operate a demonstration site

The try site combines a hosted query builder with saved analysis and notebook routes. It demonstrates how many services surround a chart.

[All repositories](../README.md) · [drizby](../drizby/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

Database creation distinguishes Neon addresses. The extractor selects a sample identity even when authentication fails. Separate middleware handles saved pages, notebooks and agent routes. The fallback makes shared sample data easy to explore.

```mermaid
flowchart TD
    N0["Database address"] --> N1["Connection selection"] --> N2["Demo app"]
```

## What to check in a product

**Key insight.** Use synthetic data in this environment. Before importing customer data, remove every fallback and retest an invalid token across all route groups. A working query builder gives no evidence of private notebook storage.

```mermaid
flowchart TD
    N0["Visitor"] --> N1["Demo identity"] --> N2["Shared example data"]
```

## Source evidence

Source `drizzle-cube-try-site/app.ts:54`

```ts
function isNeonUrl(url: string): boolean {
  return url.includes('.neon.tech') || url.includes('neon.database')
}

// Create database connection factory
function createDatabase(databaseUrl: string) {
```

Source `drizzle-cube-try-site/app.ts:77`

```ts
async function extractSecurityContext(c: any): Promise<SecurityContext> {
  // Example: Extract from JWT token or session
  const authHeader = c.req.header('Authorization')

  // For development/demo purposes, allow requests without auth
  if (!authHeader) {
```

Source `drizzle-cube-try-site/app.ts:252`

```ts
app.use('/api/analytics-pages/*', async (c, next) => {
  c.set('db', db as DrizzleDatabase)
  // PDF export configuration (from .env for Node.js)
  c.set('cfAccountId', getEnvVar('CLOUDFLARE_ACCOUNT_ID'))
  c.set('cfApiToken', getEnvVar('CF_BROWSER_RENDERING_TOKEN'))
  c.set('publicUrl', getEnvVar('PUBLIC_URL'))
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-try-site`

Remote `git@github.com:cliftonc/drizzle-cube-try-site.git`

Revision `fdef08265361d012b2e5eac9aaea042bb427ef21` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`
