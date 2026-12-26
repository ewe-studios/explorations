---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-nextjs
repository: git@github.com:cliftonc/drizzle-cube-nextjs.git
explored_at: 2026-12-26T16:02:59+00:00
language: TypeScript, JavaScript
---
# drizzle-cube-nextjs — Dispatch a catch-all route

Next.js routes cube traffic through a catch-all file. The filesystem owns the version prefix. The route code handles the remaining segments.

[All repositories](../README.md) · [drizzle-cube-express](../drizzle-cube-express/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The module constructs handlers once. routeHandler awaits the parameters and joins path segments. The extractor supplies fixed organization and user identifiers. Reuse the handlers only if the production extractor obtains fresh session state for every request.

```mermaid
flowchart TD
    N0["App Router"] --> N1["Path segments"] --> N2["Handler selection"]
```

## What to check in a product

**Key insight.** Probe meta and load independently. Test an unknown suffix and an unsupported method. A library upgrade can add an endpoint without adding a matching dispatch branch to this file.

```mermaid
flowchart TD
    N0["Shared handlers"] --> N1["Demo identity"] --> N2["Postgres"]
```

## Source evidence

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:13`

```ts
const extractSecurityContext = async () => {
  return {
    organisationId: 1,
    userId: 1
  }
}
```

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:21`

```ts
const handlers = createCubeHandlers({
  cubes: allCubes,
  drizzle: db as never, // Type assertion to handle version compatibility
  schema,
  extractSecurityContext,
  engineType: 'postgres',
```

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:36`

```ts
async function routeHandler(request: NextRequest, { params }: { params: Promise<{ path: string[] }> }) {
  const { path: pathArray } = await params
  const path = pathArray.join('/')

  // Handle different Cube.js API endpoints
  if (path === 'load') {
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-nextjs`

Remote `git@github.com:cliftonc/drizzle-cube-nextjs.git`

Revision `4593e38e9f4c166d4bf76f27a4a8a6652add83cc` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`
