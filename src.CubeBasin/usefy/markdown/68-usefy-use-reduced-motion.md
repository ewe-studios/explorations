# @usefy/use-reduced-motion

A React hook for the user's reduced-motion preference (prefers-reduced-motion)

Source `usefy/packages/hooks/use-reduced-motion/package.json:1`. This page covers `packages/hooks/use-reduced-motion` at `aad13425f300`.

## Where the code lives

`packages/hooks/use-reduced-motion/src/index.ts`, `packages/hooks/use-reduced-motion/tsup.config.ts`, `packages/hooks/use-reduced-motion/vitest.setup.ts`, `packages/hooks/use-reduced-motion/vitest.config.ts`, `packages/hooks/use-reduced-motion/src/useReducedMotion.ts`.

Selected declarations and module names in source order include `UseReducedMotionOptions`, `useReducedMotion`.


```mermaid
flowchart TD
    N0["usefy source tree"] --> N1["packages/hooks/use-reduced-motion"] --> N2["package.json"] --> N3["@usefy/use-reduced-motion"]
```

## Dependency boundary

Other manifests here that declare this name include `@usefy/storybook`, `@usefy/web`, `@usefy/confetti`, `@usefy/hooks`, `@usefy/qr-scanner`, `@usefy/spotlight-tour`.



```mermaid
flowchart TD
    N0["@usefy/storybook"] --> N1["@usefy/use-reduced-motion"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [usefy / @usefy/confetti](05-usefy-confetti.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/hooks](07-usefy-hooks.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/qr-scanner](12-usefy-qr-scanner.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/spotlight-tour](15-usefy-spotlight-tour.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/storybook](03-usefy-storybook.md) · `dependencies` · `workspace:*`
- [usefy / @usefy/web](04-usefy-web.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 10 tracked paths outside nested package directories. The index found declarations in 2. The following files have the most matches. Counts include fields and test helpers.

- `packages/hooks/use-reduced-motion/src/useReducedMotion.ts` · 6 matches
- `packages/hooks/use-reduced-motion/src/useReducedMotion.test.ts` · 2 matches

## Read the implementation

Source `usefy/packages/hooks/use-reduced-motion/tsup.config.ts:1`

```ts
import { defineConfig } from "tsup";

export default defineConfig({
  entry: ["src/index.ts"],
```

Source `usefy/packages/hooks/use-reduced-motion/vitest.setup.ts:1`

```ts
import { expect, afterEach } from "vitest";
import { cleanup } from "@testing-library/react";
import * as matchers from "@testing-library/jest-dom/matchers";
```

Source `usefy/packages/hooks/use-reduced-motion/vitest.config.ts:1`

```ts
import { defineConfig } from "vitest/config";

export default defineConfig({
  test: {
```

## Verification

Start with `packages/hooks/use-reduced-motion/src/useReducedMotion.test.ts`.

Declared script names include `build`, `dev`, `test`, `test:watch`, `typecheck`, `clean`.

**Change impact.** Check the contract in `@usefy/storybook` when changing `@usefy/use-reduced-motion`. A package test can pass while its caller still expects the earlier interface.

## Continue

[usefy](00-overview.md) · [Local index](README.md) · [Next chapter](69-usefy-use-resize-observer.md)
