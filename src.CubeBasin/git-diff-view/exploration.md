---
location: /Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/git-diff-view
repository: git@github.com:MrWangJustToDo/git-diff-view.git
explored_at: 2026-12-26T16:02:59+00:00
language: JavaScript, TypeScript, Svelte, Vue
---
# git-diff-view — Review semantic model changes

The diff viewer provides a possible review surface for model changes. It has no role in executing a query.

[All repositories](../README.md) · [drizzle-cube](../drizzle-cube/markdown/00-overview.md) · [Product design](../markdown/00-overview.md)

## Execution boundary

The core exports parsing, file utilities and selection support. DiffFile represents file changes. Separate line types support split and unified displays. Framework packages can present the same underlying comparison.

```mermaid
flowchart TD
    N0["Patch"] --> N1["Core parser"] --> N2["DiffFile"]
```

## What to check in a product

**Key insight.** Compare two versions of a measure that differ by one predicate. Show the source diff alongside fixture totals. A readable patch cannot establish whether a tenant predicate survived compilation.

```mermaid
flowchart TD
    N0["Line model"] --> N1["Split or unified view"] --> N2["Reviewer"]
```

## Source evidence

Source `git-diff-view/packages/core/src/index.ts:1`

```ts
export * from "./parse";
export * from "./file";
export * from "./diff-file";
export * from "./escape-html";
export * from "./diff-file-utils";
export * from "./multiSelect";
```

Source `git-diff-view/packages/core/src/diff-file.ts:23`

```ts
export interface SplitLineItem {
  lineNumber?: number;
  value?: string;
  diff?: DiffLineItem;
  isHidden?: boolean;
  _isHidden?: boolean;
```

Source `git-diff-view/packages/core/src/diff-file.ts:94`

```ts
export class DiffFile {
  #oldFileResult?: File | null;

  #newFileResult?: File | null;

  #diffListResults?: IRawDiff[];
```

## Continue

[Architecture and packages](markdown/01-architecture.md) · [Local index](markdown/README.md)

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/git-diff-view`

Remote `git@github.com:MrWangJustToDo/git-diff-view.git`

Revision `052e94147a043daa33e662cb52b681b7431853b3` · 0.0.1 · TypeScript, JavaScript, Svelte, Vue

Repository owner `MrWangJustToDo` · License record `LICENSE`
