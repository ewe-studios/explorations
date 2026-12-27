# vue-example

Demonstrates the viewer in the vue example application.

Source `git-diff-view/ui/vue-example/package.json:1`. This page covers `ui/vue-example` at `052e94147a04`.

## Where the code lives

`ui/vue-example/src/main.ts`, `ui/vue-example/src/worker.ts`, `ui/vue-example/vite.config.ts`, `ui/vue-example/postcss.config.js`, `ui/vue-example/tailwind.config.js`, `ui/vue-example/src/App.vue`.

Selected declarations and module names in source order include `MessageData`, `a`, `b`, `c`, `d`, `e`, `f`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/vue-example"] --> N2["package.json"] --> N3["vue-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/vue`.

Declared dependencies include `@git-diff-view/vue`, `vue`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["vue-example"] --> N1["@git-diff-view/vue"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/vue](16-git-diff-view-vue.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 17 tracked paths outside nested package directories. The index found declarations in 3. The following files have the most matches. Counts include fields and test helpers.

- `ui/vue-example/src/worker.ts` · 6 matches
- `ui/vue-example/src/data.ts` · 6 matches
- `ui/vue-example/src/App.vue` · 2 matches

## Read the implementation

Source `git-diff-view/ui/vue-example/src/main.ts:1`

```ts
import { createApp } from "vue";

import "@git-diff-view/vue/styles/diff-view.css";
import "./style.css";
```

Source `git-diff-view/ui/vue-example/src/worker.ts:1`

```ts
import { DiffFile } from "@git-diff-view/core";

import type { DiffViewProps } from "@git-diff-view/vue";
```

Source `git-diff-view/ui/vue-example/vite.config.ts:1`

```ts
import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";

// https://vitejs.dev/config/
```

## Verification

Declared script names include `dev`, `build`, `preview`.

**Integration check.** Resolve `@git-diff-view/vue` in the environment that builds `vue-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](23-vue-ssr-example.md)
