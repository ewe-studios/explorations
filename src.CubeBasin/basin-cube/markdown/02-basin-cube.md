# basin-cube

The Worker answers live booking questions. Its separate deployment tasks can provision Icelight. The application registers only Bookings. A single request cannot ask this application to join Events.

Source `basin-cube/workers/app/package.json:1`. This page covers `workers/app` at `48126c22445c`.

## Switch organizations in the demo

The application stores the chosen organization in React state. It passes the value twice. The provider key forces a fresh component instance. The header tells the backend which sample organization to use. Removing the key can leave old results on screen. Removing the header selects the default organization.

Source `basin-cube/workers/app/ui/src/App.tsx:23`

```tsx
      {/* key: a new provider per organisation, so no cached results leak across tenants */}
      <CubeProvider key={org} apiOptions={{ apiUrl: '/cubejs-api/v1', headers: { 'x-organisation-id': org } }} features={features}>
        <main>
          <AnalysisBuilder maxHeight="calc(100vh - 72px)" />
        </main>
      </CubeProvider>
```

## Separate provisioning from execution

The deployment task derives the resource names and checks which resources already exist. After attempting creation, it reads inventory again. It stops if required resources remain missing or the catalog lookup fails. This second read supplies physical identifiers that the Worker setup needs.

Source `basin-cube/mise-tasks/icelight/.deploy.mts:36`

```mts
// Re-read, as his launch does, to get the IDs of what exists now.
const resources = await checkExistingResources(config)
const missing = Object.entries(getResourcesNeeded(resources))
  .filter(([name, needed]) => name.startsWith('needs') && needed)
  .map(([name]) => name.slice('needs'.length))
if (missing.length) fail(`still missing after creating: ${missing.join(', ')}`)
```

The ingest setup receives the stream identifier. Query setup receives the warehouse name, cache identifiers and dashboard database. Neither step adds an Events cube to the Bookings application. Treat the resulting endpoints as separate deployment outputs.

Source `basin-cube/mise-tasks/icelight/.deploy.mts:51`

```mts
console.log('== query API Worker')
const query = await setupQueryApi(projectName, catalog.warehouseName, {
  kvCacheId: resources.kvCache.id,
  kvCachePreviewId: resources.kvCache.previewId,
  d1DatabaseId: resources.d1Database.id,
  d1DatabaseName: config.d1DatabaseName,
```

[Worked example](../../markdown/08-live-history.md)

## Where the code lives

`workers/app/src/app.ts`, `workers/app/src/worker.ts`, `workers/app/ui/src/main.tsx`, `workers/app/vite.config.ts`, `workers/app/src/cubes.ts`, `workers/app/src/schema.ts`.

Selected declarations and module names in source order include `ORG_HEADER`, `DEFAULT_ORG`, `createApp`, `bookingsCube`, `bookings`, `schema`, `App`.


```mermaid
flowchart TD
    N0["basin-cube source tree"] --> N1["workers/app"] --> N2["package.json"] --> N3["basin-cube"]
```

## Dependency boundary

Declared dependencies include `@nivo/heatmap`, `drizzle-cube`, `drizzle-orm`, `hono`, `react`, `react-dom`, `react-grid-layout`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["basin-cube"] --> N1["@nivo/heatmap"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `0.12.2`

## Source coverage

This directory contains 15 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `workers/app/test/checks.ts` · 12 matches
- `workers/app/ui/src/App.tsx` · 3 matches
- `workers/app/src/app.ts` · 3 matches
- `workers/app/src/worker.ts` · 2 matches

## Read the implementation

Source `basin-cube/workers/app/src/app.ts:2`

```ts
import { drizzle, type AnyD1Database } from 'drizzle-orm/d1'
import { createCubeApp } from 'drizzle-cube/adapters/hono'
import { schema } from './schema'
import { bookingsCube } from './cubes'
```

Source `basin-cube/workers/app/src/worker.ts:3`

```ts
import type { AnyD1Database } from 'drizzle-orm/d1'
import { createApp } from './app'

type Env = { DB: AnyD1Database }
```

Source `basin-cube/workers/app/ui/src/main.tsx:1`

```tsx
import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import 'drizzle-cube/client/styles.css'
import './app.css'
```

## Verification

Start with `workers/app/test/checks.ts`.

**Integration check.** Resolve `@nivo/heatmap` in the environment that builds `basin-cube`. Record the version before comparing results across deployments.

## Continue

[basin-cube](00-overview.md) · [Local index](README.md) · [Next chapter](03-request.md)
