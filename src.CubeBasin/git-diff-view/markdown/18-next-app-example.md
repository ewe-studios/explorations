# next-app-example

Demonstrates the viewer in the next app example application.

Source `git-diff-view/ui/next-app-example/package.json:1`. This page covers `ui/next-app-example` at `052e94147a04`.

## Where the code lives

`ui/next-app-example/next.config.ts`, `ui/next-app-example/postcss.config.mjs`, `ui/next-app-example/tailwind.config.ts`, `ui/next-app-example/src/app/page.tsx`, `ui/next-app-example/src/app/layout.tsx`, `ui/next-app-example/src/app/Test/page.tsx`.

Selected declarations and module names in source order include `Home`, `metadata`, `RootLayout`, `Page`, `View`, `Layout`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/next-app-example"] --> N2["package.json"] --> N3["next-app-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/core`, `@git-diff-view/react`.

Declared dependencies include `@git-diff-view/core`, `@git-diff-view/react`, `react`, `react-dom`, `next`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["next-app-example"] --> N1["@git-diff-view/core"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/react](11-git-diff-view-react.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 21 tracked paths outside nested package directories. The index found declarations in 7. The following files have the most matches. Counts include fields and test helpers.

- `ui/next-app-example/src/app/layout.tsx` · 4 matches
- `ui/next-app-example/src/app/Test/page.tsx` · 3 matches
- `ui/next-app-example/src/app/page.tsx` · 1 matches
- `ui/next-app-example/src/app/Test/view.tsx` · 1 matches

## Read the implementation

Source `git-diff-view/ui/next-app-example/next.config.ts:1`

```ts
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  /* config options here */
```

Source `git-diff-view/ui/next-app-example/postcss.config.mjs:2`

```mjs
const config = {
  plugins: {
    tailwindcss: {},
  },
```

Source `git-diff-view/ui/next-app-example/tailwind.config.ts:1`

```ts
import type { Config } from "tailwindcss";

export default {
  content: [
```

## Verification

Declared script names include `dev`, `build`, `start`, `lint`.

**Integration check.** Resolve `@git-diff-view/core` in the environment that builds `next-app-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](19-next-page-example.md)
