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

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [usefy / @usefy/confetti](05-usefy-confetti.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/diff-viewer](06-usefy-diff-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/json-viewer](08-usefy-json-viewer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/memory-monitor](09-usefy-memory-monitor.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/network-indicator](10-usefy-network-indicator.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-code](11-usefy-qr-code.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/scroll-progress](13-usefy-scroll-progress.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/signature-pad](14-usefy-signature-pad.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-copy-to-clipboard](22-usefy-use-copy-to-clipboard.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-dark-mode](24-usefy-use-dark-mode.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-hover](36-usefy-use-hover.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-intersection-observer](40-usefy-use-intersection-observer.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-interval](41-usefy-use-interval.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-merged-refs](54-usefy-use-merged-refs.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-reduced-motion](68-usefy-use-reduced-motion.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/use-toggle](83-usefy-use-toggle.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/virtual-keyboard](16-usefy-virtual-keyboard.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 69 tracked paths outside nested package directories. The index found declarations in 58. The following files have the most matches. Counts include fields and test helpers.

- `apps/web/src/data/types.ts` · 22 matches
- `apps/web/scripts/build-registry.mjs` · 20 matches
- `apps/web/src/components/product/product-card.tsx` · 16 matches
- `apps/web/src/components/hero/hero-switcher.tsx` · 14 matches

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
