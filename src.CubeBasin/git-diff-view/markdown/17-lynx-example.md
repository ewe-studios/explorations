# lynx-example

Demonstrates the viewer in the lynx example application.

Source `git-diff-view/ui/lynx-example/package.json:1`. This page covers `ui/lynx-example` at `052e94147a04`.

## Where the code lives

`ui/lynx-example/src/index.tsx`, `ui/lynx-example/lynx.config.ts`, `ui/lynx-example/tailwind.config.js`, `ui/lynx-example/src/App.tsx`, `ui/lynx-example/src/data.ts`.

Selected declarations and module names in source order include `App`, `a`, `b`, `c`, `d`, `e`, `f`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/lynx-example"] --> N2["package.json"] --> N3["lynx-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/lezer`, `@git-diff-view/lynx`.

Declared dependencies include `@git-diff-view/lezer`, `@git-diff-view/lynx`, `@lynx-js/react`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["lynx-example"] --> N1["@git-diff-view/lezer"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/lezer](08-git-diff-view-lezer.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/lynx](10-git-diff-view-lynx.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `ui/lynx-example/lynx.config.ts` · 7 matches
- `ui/lynx-example/src/data.ts` · 6 matches
- `ui/lynx-example/tailwind.config.js` · 1 matches
- `ui/lynx-example/src/App.tsx` · 1 matches

## Read the implementation

Source `git-diff-view/ui/lynx-example/src/index.tsx:1`

```tsx
import { root } from "@lynx-js/react";

import { App } from "./App";
```

Source `git-diff-view/ui/lynx-example/lynx.config.ts:1`

```ts
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
```

Source `git-diff-view/ui/lynx-example/tailwind.config.js:1`

```js
const { createLynxPreset } = require("@lynx-js/tailwind-preset");

/** @type {import('tailwindcss').Config} */
module.exports = {
```

## Verification

Declared script names include `dev`, `build`, `preview`.

**Integration check.** Resolve `@git-diff-view/lezer` in the environment that builds `lynx-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](18-next-app-example.md)
