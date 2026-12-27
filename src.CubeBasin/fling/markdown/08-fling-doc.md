# @fling/doc

Suggested edits on HTML sites: where a block sits in a published file, the splice that takes suggestions in, the rules that clean them, and the in-page editor. Consumed as TypeScript source.

Source `fling/packages/doc/package.json:1`. This page covers `packages/doc` at `22f3b9d0bb80`.

## Where the code lives

`packages/doc/src/html/index.ts`, `packages/doc/src/html/editor/index.ts`, `packages/doc/vitest.config.ts`, `packages/doc/src/html/clean.ts`, `packages/doc/src/html/source.ts`, `packages/doc/src/html/suggestion.ts`.

Selected declarations and module names in source order include `cleanCore`, `cleanSuggestion`, `Step`, `Chain`, `Kind`, `Range`, `chainKey`, `range`, `blockInFile`, `hash`, `Splice`, `Applied`, `isStale`, `applySuggestions`.


```mermaid
flowchart TD
    N0["fling source tree"] --> N1["packages/doc"] --> N2["package.json"] --> N3["@fling/doc"]
```

## Dependency boundary

Other manifests here that declare this name include `@fling/api`, `@fling/web`, `@fling/e2e`.

Declared dependencies include `dompurify`, `parse5`, `sanitize-html`, `zod`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["@fling/api"] --> N1["@fling/doc"] --> N2["dompurify"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [fling / @fling/api](04-fling-api.md) · `dependencies` · `workspace:*`
- [fling / @fling/e2e](09-fling-e2e.md) · `dependencies` · `workspace:*`
- [fling / @fling/web](06-fling-web.md) · `dependencies` · `workspace:*`
- [fling / @nearform/fling](05-nearform-fling.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 33 tracked paths outside nested package directories. The index found declarations in 23. The following files have the most matches. Counts include fields and test helpers.

- `packages/doc/src/html/editor/analyse.ts` · 36 matches
- `packages/doc/src/html/source.ts` · 34 matches
- `packages/doc/tests/browser/harness.ts` · 32 matches
- `packages/doc/src/html/editor/toolbar.ts` · 23 matches

## Read the implementation

Source `fling/packages/doc/src/html/index.ts:6`

```ts
export * from './clean.ts'
export * from './source.ts'
export * from './suggestion.ts'
```

Source `fling/packages/doc/src/html/editor/index.ts:6`

```ts
export {
  type Analysis,
  analyse,
  type Block,
```

Source `fling/packages/doc/vitest.config.ts:1`

```ts
import { playwright } from '@vitest/browser-playwright'
import { defineConfig } from 'vitest/config'
import { sharedTest } from '../../vitest.shared.ts'
```

## Verification

Start with `packages/doc/tests/browser/analyse.test.ts`, `packages/doc/tests/browser/harness.ts`, `packages/doc/tests/browser/overlay.test.ts`, `packages/doc/tests/browser/parity.test.ts`.

Declared script names include `typecheck`, `test`, `build`, `browsers`.

**Change impact.** Check the contract in `@fling/api` when changing `@fling/doc`. A package test can pass while its caller still expects the earlier interface.

## Continue

[fling](00-overview.md) · [Local index](README.md) · [Next chapter](09-fling-e2e.md)
