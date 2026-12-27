# basin-cube source map

The Worker answers live booking questions. Its separate deployment tasks can provision Icelight. The application registers only Bookings. A single request cannot ask this application to join Events.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/basin-cube`

Remote `git@github.com:joeblew999/basin-cube.git`

Revision `48126c22445ce7b3a4fbe64ca52fb2952b53d827` · use revision for version · TypeScript

Repository owner `joeblew999` · License record `No top-level license located`

## Package boundaries

- [basin-cube](02-basin-cube.md) — `workers/app/package.json`

The inventory uses tracked files at the recorded revision. It counts 67 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["basin-cube"] --> N1["workers/app/package.json"] --> N2["basin-cube"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `mise-tasks/` | 32 |
| `workers/` | 15 |
| `docs/` | 12 |
| `.github/` | 1 |

## Verification targets

Test paths include `workers/app/test/checks.ts`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["workers/app/src/app.ts:7"]
    N0 --> N2["workers/app/src/cubes.ts:6"]
    N0 --> N3["workers/app/test/checks.ts:39"]
```

## Entry points

Source `basin-cube/workers/app/src/app.ts:7`

```ts
export const ORG_HEADER = 'x-organisation-id'
export const DEFAULT_ORG = 'remy'
```

Source `basin-cube/workers/app/src/cubes.ts:6`

```ts
export const bookingsCube = defineCube('Bookings', {
  sql: (ctx) => ({ from: bookings, where: eq(bookings.orgId, ctx.securityContext.orgId as string) }),
  measures: {
```

Source `basin-cube/workers/app/test/checks.ts:39`

```ts
  console.log(`${ok ? 'PASS' : 'FAIL'}  ${label}  [HTTP ${res.status}]`)
  console.log('      ', JSON.stringify(rows ?? body).slice(0, 300))
}
```

## Continue

[First package](02-basin-cube.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
