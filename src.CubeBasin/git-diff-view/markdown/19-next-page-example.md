# next-page-example

Demonstrates the viewer in the next page example application.

Source `git-diff-view/ui/next-page-example/package.json:1`. This page covers `ui/next-page-example` at `052e94147a04`.

## Where the code lives

`ui/next-page-example/src/pages/index.tsx`, `ui/next-page-example/next.config.ts`, `ui/next-page-example/postcss.config.mjs`, `ui/next-page-example/tailwind.config.ts`, `ui/next-page-example/src/pages/Test.tsx`, `ui/next-page-example/src/pages/_app.tsx`.

Selected declarations and module names in source order include `Home`, `Test`, `getServerSideProps`, `App`, `Document`, `handler`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/next-page-example"] --> N2["package.json"] --> N3["next-page-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/react`.

Declared dependencies include `@git-diff-view/react`, `react`, `react-dom`, `next`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["next-page-example"] --> N1["@git-diff-view/react"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/react](11-git-diff-view-react.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 21 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `ui/next-page-example/src/pages/Test.tsx` · 4 matches
- `ui/next-page-example/src/pages/index.tsx` · 3 matches
- `ui/next-page-example/src/pages/api/hello.ts` · 3 matches
- `ui/next-page-example/src/pages/_document.tsx` · 1 matches

## Read the implementation

Source `git-diff-view/ui/next-page-example/src/pages/index.tsx:1`

```tsx
import localFont from "next/font/local";
import Image from "next/image";

const geistSans = localFont({
```

Source `git-diff-view/ui/next-page-example/next.config.ts:1`

```ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
```

Source `git-diff-view/ui/next-page-example/postcss.config.mjs:2`

```mjs
const config = {
  plugins: {
    tailwindcss: {},
  },
```

## Verification

Declared script names include `dev`, `build`, `start`, `lint`.

**Integration check.** Resolve `@git-diff-view/react` in the environment that builds `next-page-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](20-react-example.md)
