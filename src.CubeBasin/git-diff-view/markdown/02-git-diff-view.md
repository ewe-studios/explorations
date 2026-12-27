# git-diff-view

The diff viewer provides a possible review surface for model changes. It has no role in executing a query.

Source `git-diff-view/package.json:1`. This page covers `.` at `052e94147a04`.

## Where the code lives

`eslint.config.mjs`, `scripts/dev.ts`, `scripts/build.ts`, `scripts/utils.ts`, `scripts/release.ts`, `scripts/check-expand-clamp.ts`.

Selected declarations and module names in source order include `copyDir`, `externalCorePackage`, `external`, `copyCss`, `clean`, `clear`, `buildType`, `buildCss`, `preSvelte`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["Root"] --> N2["package.json"] --> N3["git-diff-view"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["git-diff-view"] --> N1["Selected code"] --> N2["eslint.config.mjs"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/cli](04-git-diff-view-cli.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/core](05-git-diff-view-core.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/file](07-git-diff-view-file.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/lezer](08-git-diff-view-lezer.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/lynx](10-git-diff-view-lynx.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/react](11-git-diff-view-react.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/shiki](12-git-diff-view-shiki.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/solid](13-git-diff-view-solid.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/svelte](14-git-diff-view-svelte.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/utils](15-git-diff-view-utils.md) · `devDependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/vue](16-git-diff-view-vue.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 47 tracked paths outside nested package directories. The index found declarations in 6. The following files have the most matches. Counts include fields and test helpers.

- `scripts/check-zero-context.ts` · 32 matches
- `scripts/build.ts` · 13 matches
- `scripts/check-expand-clamp.ts` · 10 matches
- `scripts/utils.ts` · 9 matches

## Read the implementation

Source `git-diff-view/eslint.config.mjs:1`

```mjs
import solidPlugin from "eslint-plugin-solid/configs/typescript";
import globals from "globals";
import baseLint from "project-tool/baseLint";
import reactLint from "project-tool/reactLint";
```

Source `git-diff-view/scripts/dev.ts:1`

```ts
import { rollupWatch } from "project-tool/rollup";
import alias from "@rollup/plugin-alias";

const external = (id: string) =>
```

Source `git-diff-view/scripts/build.ts:1`

```ts
import { spawn } from "node:child_process";
import { rollupBuild } from "project-tool/rollup";
import { buildCss, buildType, copyCss, externalCorePackage, preSvelte, external } from "./utils";
```

## Verification

Declared script names include `dev:packages`, `build:packages`, `start:release`, `dev:react`, `dev:react:official`, `dev:vue`, `dev:vue-ssr`, `dev:next-page`, `dev:next-app`, `dev:solid`, `dev:svelte`, `dev:cli`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](03-git-diff-view-angular.md)
