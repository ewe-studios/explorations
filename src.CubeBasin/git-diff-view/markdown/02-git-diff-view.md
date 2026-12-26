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
