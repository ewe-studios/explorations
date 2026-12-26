# @usefy/web

usefy landing site — introduces every @usefy package with scannable, SEO-first docs

Source `usefy/apps/web/package.json:1`. This page covers `apps/web` at `aad13425f300`.

## Where the code lives

`apps/web/next.config.mjs`, `apps/web/postcss.config.mjs`, `apps/web/scripts/build-registry.mjs`, `apps/web/src/lib/cn.ts`, `apps/web/src/lib/site.ts`, `apps/web/src/app/page.tsx`.

Selected declarations and module names in source order include `cn`, `site`, `Site`, `metadata`, `HomePage`, `robots`, `PackageEntry`, `CategoryId`, `CategoryMeta`, `viewport`, `RootLayout`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["apps/web"] --> N2["package.json"] --> N3["@usefy/web"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@usefy/confetti`, `@usefy/diff-viewer`, `@usefy/json-viewer`, `@usefy/memory-monitor`, `@usefy/network-indicator`, `@usefy/qr-code`, `@usefy/qr-scanner`, `@usefy/scroll-progress`, `@usefy/signature-pad`, `@usefy/spotlight-tour`, `@usefy/virtual-keyboard`, `@usefy/use-copy-to-clipboard`, `@usefy/use-dark-mode`, `@usefy/use-hover`, `@usefy/use-intersection-observer`, `@usefy/use-interval`, `@usefy/use-merged-refs`, `@usefy/use-reduced-motion`, `@usefy/use-toggle`.

Declared dependencies include `@usefy/confetti`, `@usefy/diff-viewer`, `@usefy/json-viewer`, `@usefy/memory-monitor`, `@usefy/network-indicator`, `@usefy/qr-code`, `@usefy/qr-scanner`, `@usefy/scroll-progress`, `@usefy/signature-pad`, `@usefy/spotlight-tour`, `@usefy/virtual-keyboard`, `@usefy/use-copy-to-clipboard`, `@usefy/use-dark-mode`, `@usefy/use-hover`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@usefy/web"] --> N1["@usefy/confetti"]
```

## Read the implementation

Source `usefy/apps/web/next.config.mjs:2`

```mjs
const nextConfig = {
  reactStrictMode: true,
  poweredByHeader: false,
  // Workspace hook packages ship built dist, but transpiling keeps HMR/source
```

Source `usefy/apps/web/postcss.config.mjs:1`

```mjs
const config = {
  plugins: {
    "@tailwindcss/postcss": {},
  },
```

Source `usefy/apps/web/scripts/build-registry.mjs:13`

```mjs
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
```

## Verification

Declared script names include `build:registry`, `predev`, `dev`, `prebuild`, `build`, `start`, `typecheck`, `clean`.

**Integration check.** Resolve `@usefy/confetti` in the environment that builds `@usefy/web`. Record the version before comparing results across deployments.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](05-usefy-confetti.md)
