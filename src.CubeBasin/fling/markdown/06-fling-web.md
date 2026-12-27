# @fling/web

Presents the Fling web application and site previews.

Source `fling/apps/web/package.json:1`. This page covers `apps/web` at `22f3b9d0bb80`.

## Where the code lives

`apps/web/src/main.tsx`, `apps/web/vite.config.ts`, `apps/web/postcss.config.js`, `apps/web/vite.404.config.ts`, `apps/web/vite.review-shell.config.ts`, `apps/web/src/App.tsx`.

Selected declarations and module names in source order include `App`, `isFlingPage`, `captureThumbnail`, `ApiKey`, `ApiError`, `isUnauthorized`, `errorMessage`, `request`, `api`, `requestSignInLink`, `loginUrl`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["apps/web"] --> N2["package.json"] --> N3["@fling/web"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@fling/doc`, `@fling/shared`.

Declared dependencies include `@fling/doc`, `@fling/shared`, `@fontsource/inter`, `@heroicons/react`, `@rjsf/core`, `@rjsf/daisyui`, `@rjsf/utils`, `@rjsf/validator-ajv8`, `@tanstack/react-query`, `ajv`, `marked`, `modern-screenshot`, `react`, `react-dom`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/web"] --> N1["@fling/doc"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [fling / @fling/doc](08-fling-doc.md) · `dependencies` · `workspace:*`
- [fling / @fling/shared](10-fling-shared.md) · `dependencies` · `workspace:*`

### Manifests that reference this package

- [fling / @fling/platform-cloudflare](13-fling-platform-cloudflare.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 240 tracked paths outside nested package directories. The index found declarations in 172. The following files have the most matches. Counts include fields and test helpers.

- `apps/web/src/review-shell-main.ts` · 112 matches
- `apps/web/src/lib/review.ts` · 77 matches
- `apps/web/src/hooks/queries.ts` · 70 matches
- `apps/web/src/lib/site-data.ts` · 58 matches

## Read the implementation

Source `fling/apps/web/src/main.tsx:1`

```tsx
import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
// Inter, self-hosted, carries all UI.
```

Source `fling/apps/web/vite.config.ts:1`

```ts
import { createReadStream, existsSync } from 'node:fs'
import { fileURLToPath } from 'node:url'
import react from '@vitejs/plugin-react'
import { defineConfig, type Plugin } from 'vite'
```

Source `fling/apps/web/postcss.config.js:1`

```js
export default {
  plugins: {
    '@tailwindcss/postcss': {},
    autoprefixer: {},
```

## Verification

Start with `apps/web/tests/admin.test.ts`, `apps/web/tests/api.test.ts`, `apps/web/tests/archive-policy.test.ts`, `apps/web/tests/arrival.test.ts`.

Declared script names include `dev`, `build`, `typecheck`, `test`.

**Integration check.** Resolve `@fling/doc` in the environment that builds `@fling/web`. Record the version before comparing results across deployments.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](07-fling-conformance.md)
