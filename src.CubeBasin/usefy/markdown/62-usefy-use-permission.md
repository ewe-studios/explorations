# @usefy/use-permission

A React hook for reading Permissions API status with live updates, SSR-safe and typed

Source `usefy/packages/hooks/use-permission/package.json:1`. This page covers `packages/hooks/use-permission` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-permission/src/index.ts`, `packages/hooks/use-permission/tsup.config.ts`, `packages/hooks/use-permission/vitest.setup.ts`, `packages/hooks/use-permission/vitest.config.ts`, `packages/hooks/use-permission/src/types.ts`, `packages/hooks/use-permission/src/utils.ts`.

Selected declarations and module names in source order include `UsePermissionStatus`, `UsePermissionDescriptor`, `UsePermissionReturn`, `isPermissionsSupported`, `serializeDescriptor`, `usePermission`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-permission"] --> N2["package.json"] --> N3["@usefy/use-permission"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-permission"]
```

## Read the implementation

Source `usefy/packages/hooks/use-permission/src/index.ts:1`

```ts
export { usePermission } from "./usePermission";
export { isPermissionsSupported, serializeDescriptor } from "./utils";
export type {
  UsePermissionStatus,
```

Source `usefy/packages/hooks/use-permission/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-permission/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-permission/src/usePermission.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-permission`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](63-usefy-use-polling.md)
