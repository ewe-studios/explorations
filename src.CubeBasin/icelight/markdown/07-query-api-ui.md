# query-api-ui

Builds the browser application. The query editor posts text to /query and reads table metadata separately from the cube builder.

Source `icelight/workers/query-api/ui/package.json:1`. This page covers `workers/query-api/ui` at `901cfdc5e6c8`.

## Keep the browser and Worker contracts aligned

The browser loads server configuration before showing the token input. The query client and cube provider wrap the routed pages. The provider reads its token at module initialization. The raw editor reads the saved token when executing a request. A token change needs to refresh both paths.

Source `icelight/workers/query-api/ui/src/App.tsx:55`

```tsx
    <QueryClientProvider client={queryClient}>
      <CubeProvider
        apiOptions={cubeApiOptions}
        features={cubeFeatures}
        token={cubeToken}
        enableBatching={false}
```

The query page can list tables by namespace and fetch a schema by table. The editor expects structured data and scan metadata. A product that removes the raw endpoint should also remove these controls. Keep the analysis builder connected to the semantic routes.

Source `icelight/workers/query-api/ui/src/api/query.ts:103`

```ts
async function fetchTables(namespace: string): Promise<TableInfo[]> {
  const response = await fetch(`/tables/${namespace}`, {
    headers: getAuthHeaders(),
  });

  if (!response.ok) {
```

[Worked example](../../markdown/12-dashboard.md)

## Where the code lives

`workers/query-api/ui/src/main.tsx`, `workers/query-api/ui/vite.config.ts`, `workers/query-api/ui/postcss.config.js`, `workers/query-api/ui/tailwind.config.js`, `workers/query-api/ui/src/App.tsx`, `workers/query-api/ui/src/api/auth.ts`.

Selected declarations and module names in source order include `App`, `API_TOKEN_STORAGE_KEY`, `getApiToken`, `apiFetch`, `ServerConfig`, `fetchServerConfig`, `QueryResult`, `useExecuteQuery`, `TableInfo`, `ColumnInfo`, `useTables`, `useTableSchema`.


```mermaid
flowchart TD
    N0["icelight source tree"] --> N1["workers/query-api/ui"] --> N2["package.json"] --> N3["query-api-ui"]
```

## Dependency boundary

Declared dependencies include `@nivo/heatmap`, `@rudderstack/analytics-js`, `@tanstack/react-query`, `d3`, `drizzle-cube`, `modern-screenshot`, `prismjs`, `react`, `react-dom`, `react-grid-layout`, `react-is`, `recharts`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["query-api-ui"] --> N1["@nivo/heatmap"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [drizzle-cube / drizzle-cube](../../drizzle-cube/markdown/02-drizzle-cube.md) · `dependencies` · `^0.10.1`

## Source coverage

This directory contains 44 tracked paths outside nested package directories. The index found declarations in 21. The following files have the most matches. Counts include fields and test helpers.

- `workers/query-api/ui/src/types/dashboard.ts` · 29 matches
- `workers/query-api/ui/src/components/EventButtons.tsx` · 27 matches
- `workers/query-api/ui/src/api/query.ts` · 27 matches
- `workers/query-api/ui/src/pages/HomePage.tsx` · 22 matches

## Read the implementation

Source `icelight/workers/query-api/ui/src/main.tsx:1`

```tsx
import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import App from './App.tsx';
```

Source `icelight/workers/query-api/ui/vite.config.ts:1`

```ts
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

export default defineConfig({
```

Source `icelight/workers/query-api/ui/postcss.config.js:1`

```js
export default {
  plugins: {
    '@tailwindcss/postcss': {},
  },
```

## Verification

Declared script names include `dev`, `build`, `preview`.

**Integration check.** Resolve `@nivo/heatmap` in the environment that builds `query-api-ui`. Record the version before comparing results across deployments.

## Continue

[icelight](00-overview.md) · [Local index](README.md) · [Next chapter](08-delivery.md)
