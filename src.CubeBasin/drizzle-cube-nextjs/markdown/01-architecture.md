# drizzle-cube-nextjs source map

Next.js routes cube traffic through a catch-all file. The filesystem owns the version prefix. The route code handles the remaining segments.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/drizzle-cube-nextjs`

Remote `git@github.com:cliftonc/drizzle-cube-nextjs.git`

Revision `4593e38e9f4c166d4bf76f27a4a8a6652add83cc` · 1.0.0 · TypeScript, JavaScript

Repository owner `cliftonc` · License record `No top-level license located`

## Package boundaries

- [drizzle-cube-nextjs-example](02-drizzle-cube-nextjs-example.md) — `package.json`

The inventory uses tracked files at the recorded revision. It counts 36 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["drizzle-cube-nextjs"] --> N1["package.json"] --> N2["drizzle-cube-nextjs-example"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `drizzle/` | 7 |
| `app/` | 6 |
| `scripts/` | 3 |
| `components/` | 2 |
| `lib/` | 2 |
| `.github/` | 1 |

## Verification targets

The inventory found no separate test path by naming convention. Check inline tests and use the overview scenario.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["app/api/cubejs-api/v1/[...path]/route.ts:13"]
    N0 --> N2["app/api/cubejs-api/v1/[...path]/route.ts:21"]
    N0 --> N3["app/api/cubejs-api/v1/[...path]/route.ts:36"]
```

## Entry points

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:13`

```ts
const extractSecurityContext = async () => {
  return {
    organisationId: 1,
```

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:21`

```ts
const handlers = createCubeHandlers({
  cubes: allCubes,
  drizzle: db as never, // Type assertion to handle version compatibility
```

Source `drizzle-cube-nextjs/app/api/cubejs-api/v1/[...path]/route.ts:36`

```ts
async function routeHandler(request: NextRequest, { params }: { params: Promise<{ path: string[] }> }) {
  const { path: pathArray } = await params
  const path = pathArray.join('/')
```

## Continue

[First package](02-drizzle-cube-nextjs-example.md) · [All repositories](../../README.md) · [drizzle-cube-express](../../drizzle-cube-express/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
