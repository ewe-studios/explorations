# usefy

A collection of useful React hooks - Monorepo

Source `usefy/package.json:1`. This page covers `.` at `aad13425f300`.

## Where the code lives

`vitest.setup.ts`, `vitest.config.ts`, `lint-staged.config.js`, `vitest.packages.config.ts`, `tools/agent-config/skill-hash.mjs`, `tools/agent-config/hash-vendored-skills.mjs`.

Selected declarations and module names in source order include `skillFiles`, `hashSkillDir`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["Root"] --> N2["package.json"] --> N3["usefy"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["usefy"] --> N1["Selected code"] --> N2["vitest.setup.ts"]
```

## Read the implementation

Source `usefy/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/vitest.config.ts:1`

```ts
import path from "node:path";
import { fileURLToPath } from "node:url";
import { defineConfig } from "vitest/config";
import { storybookTest } from "@storybook/addon-vitest/vitest-plugin";
```

Source `usefy/vitest.packages.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `tools/agent-config/agent-citations.test.ts`, `tools/agent-config/vendored-skills.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:coverage`, `test:ui`, `test:ui:coverage`, `typecheck`, `storybook`, `build-storybook`, `clean`, `prepare`, `changeset`.

**Scope check.** Use `package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](03-usefy-storybook.md)
