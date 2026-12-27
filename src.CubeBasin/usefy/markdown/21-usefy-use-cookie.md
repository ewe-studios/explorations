# @usefy/use-cookie

A React hook for reading and writing browser cookies as React state, SSR-aware

Source `usefy/packages/hooks/use-cookie/package.json:1`. This page covers `packages/hooks/use-cookie` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-cookie/src/index.ts`, `packages/hooks/use-cookie/tsup.config.ts`, `packages/hooks/use-cookie/vitest.setup.ts`, `packages/hooks/use-cookie/vitest.config.ts`, `packages/hooks/use-cookie/src/store.ts`, `packages/hooks/use-cookie/src/utils.ts`.

Selected declarations and module names in source order include `subscribe`, `notifyListeners`, `getListenerCount`, `clearAllListeners`, `SameSite`, `CookieAttributes`, `isDocumentAvailable`, `defaultSerializer`, `defaultDeserializer`, `parseCookie`, `readRawCookie`, `buildCookieString`, `buildRemovalCookieString`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-cookie"] --> N2["package.json"] --> N3["@usefy/use-cookie"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/hooks`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-cookie"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 12 tracked paths outside nested package directories. The index found declarations in 4. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-cookie/src/utils.ts` · 16 matches
- `packages/hooks/use-cookie/src/useCookie.ts` · 9 matches
- `packages/hooks/use-cookie/src/store.ts` · 5 matches
- `packages/hooks/use-cookie/src/useCookie.test.ts` · 1 matches

## Read the implementation

Source `usefy/packages/hooks/use-cookie/src/index.ts:1`

```ts
export {
  useCookie,
  type UseCookieOptions,
  type UseCookieReturn,
```

Source `usefy/packages/hooks/use-cookie/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-cookie/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

## Verification

Start with `packages/hooks/use-cookie/src/useCookie.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-cookie`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](22-usefy-use-copy-to-clipboard.md)
