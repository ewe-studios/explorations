# @git-diff-view/utils

@git-diff-view/utils

Source `git-diff-view/packages/utils/package.json:1`. This page covers `packages/utils` at `052e94147a04`.

## Where the code lives

`packages/utils/src/index.ts`, `packages/utils/src/utils.ts`, `packages/utils/src/dom.ts`, `packages/utils/src/size.ts`, `packages/utils/src/color.ts`, `packages/utils/src/symbol.ts`.

Selected declarations and module names in source order include `memoFunc`, `removeAllSelection`, `syncScroll`, `getElementRoot`, `getDiffIdFromElement`, `diffFontSizeName`, `diffAsideWidthName`, `SPLIT_NUM_PAD_START`, `SPLIT_NUM_PAD_END`, `SPLIT_NUM_PAD_TOTAL`, `UNIFIED_NUM_PAD_EDGE`, `UNIFIED_NUM_PAD_MID`, `getSplitAsideWidth`, `getUnifiedAsideHalfWidth`, `unifiedAsideColumnWidthCss`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["packages/utils"] --> N2["package.json"] --> N3["@git-diff-view/utils"]
```

## Dependency boundary

This manifest lists no direct runtime dependencies in the main dependencies field. Check workspace settings and build inputs before treating it as standalone.


```mermaid
flowchart TD
    N0["@git-diff-view/utils"] --> N1["Selected code"] --> N2["index.ts"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Manifests that reference this package

- [git-diff-view / git-diff-view](02-git-diff-view.md) · `devDependencies` · `workspace:*`

## Source coverage

This directory contains 13 tracked paths outside nested package directories. The index found declarations in 8. The following files have the most matches. Counts include fields and test helpers.

- `packages/utils/src/color.ts` · 22 matches
- `packages/utils/src/highlightAST.ts` · 15 matches
- `packages/utils/index.d.ts` · 14 matches
- `packages/utils/src/textMeasure.ts` · 10 matches

## Read the implementation

Source `git-diff-view/packages/utils/src/index.ts:1`

```ts
export * from "./textMeasure";
export * from "./color";
export * from "./dom";
export * from "./size";
```

Source `git-diff-view/packages/utils/src/utils.ts:2`

```ts
export const memoFunc = <T extends Function>(func: T): T => {
  const cache: Record<string, string> = {};
  return ((key: string) => {
    if (cache[key]) {
```

Source `git-diff-view/packages/utils/src/dom.ts:1`

```ts
export const removeAllSelection = () => {
  window.getSelection()?.removeAllRanges();
};
```

## Verification

Declared script names include `gen:type`.

**Scope check.** Use `packages/utils/package.json` to identify the build unit. Its presence alone does not show that the deployed application includes it.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](16-git-diff-view-vue.md)
