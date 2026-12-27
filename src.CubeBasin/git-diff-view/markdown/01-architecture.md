# git-diff-view source map

The diff viewer provides a possible review surface for model changes. It has no role in executing a query.

Source `/Volumes/MacSSD/GitSources/src.Cloudflare/src.Basin/git-diff-view`

Remote `git@github.com:MrWangJustToDo/git-diff-view.git`

Revision `052e94147a043daa33e662cb52b681b7431853b3` · 0.0.1 · TypeScript, JavaScript, Svelte, Vue

Repository owner `MrWangJustToDo` · License record `LICENSE`

## Package boundaries

- [git-diff-view](02-git-diff-view.md) — `package.json`
- [@git-diff-view/angular](03-git-diff-view-angular.md) — `packages/angular/package.json`
- [@git-diff-view/cli](04-git-diff-view-cli.md) — `packages/cli/package.json`
- [@git-diff-view/core](05-git-diff-view-core.md) — `packages/core/package.json`
- [@git-diff-view/dom](06-git-diff-view-dom.md) — `packages/dom/package.json`
- [@git-diff-view/file](07-git-diff-view-file.md) — `packages/file/package.json`
- [@git-diff-view/lezer](08-git-diff-view-lezer.md) — `packages/lezer/package.json`
- [@git-diff-view/lowlight](09-git-diff-view-lowlight.md) — `packages/lowlight/package.json`
- [@git-diff-view/lynx](10-git-diff-view-lynx.md) — `packages/lynx/package.json`
- [@git-diff-view/react](11-git-diff-view-react.md) — `packages/react/package.json`
- [@git-diff-view/shiki](12-git-diff-view-shiki.md) — `packages/shiki/package.json`
- [@git-diff-view/solid](13-git-diff-view-solid.md) — `packages/solid/package.json`
- [@git-diff-view/svelte](14-git-diff-view-svelte.md) — `packages/svelte/package.json`
- [@git-diff-view/utils](15-git-diff-view-utils.md) — `packages/utils/package.json`
- [@git-diff-view/vue](16-git-diff-view-vue.md) — `packages/vue/package.json`
- [lynx-example](17-lynx-example.md) — `ui/lynx-example/package.json`
- [next-app-example](18-next-app-example.md) — `ui/next-app-example/package.json`
- [next-page-example](19-next-page-example.md) — `ui/next-page-example/package.json`
- [react-example](20-react-example.md) — `ui/react-example/package.json`
- [solid-example](21-solid-example.md) — `ui/solid-example/package.json`
- [vue-example](22-vue-example.md) — `ui/vue-example/package.json`
- [vue-ssr-example](23-vue-ssr-example.md) — `ui/vue-ssr-example/package.json`

The inventory uses tracked files at the recorded revision. It counts 599 paths. A nested package owns its own subtree. Workspace manifests and test consumers have their own entries.


```mermaid
flowchart TD
    N0["git-diff-view"] --> N1["package.json"] --> N2["git-diff-view"]
```

## Largest source directories

| Directory | Tracked paths |
|---|---|
| `packages/` | 391 |
| `ui/` | 162 |
| `.cursor/` | 8 |
| `openspec/` | 6 |
| `scripts/` | 6 |
| `.github/` | 1 |

## Verification targets

Test paths include `packages/cli/test/code.mjs`, `packages/cli/test/file.mjs`, `packages/cli/test/index.mjs`, `packages/cli/test/scroll/README.md`, `packages/cli/test/scroll/codeview-interactive.mjs`, `packages/cli/test/scroll/codeview-layout.test.mjs`.

```mermaid
flowchart TD
    N0["Read source excerpts"] --> N1["packages/core/src/index.ts:1"]
    N0 --> N2["packages/core/src/diff-file.ts:23"]
    N0 --> N3["packages/core/src/diff-file.ts:94"]
```

## Entry points

Source `git-diff-view/packages/core/src/index.ts:1`

```ts
export * from "./parse";
export * from "./file";
export * from "./diff-file";
```

Source `git-diff-view/packages/core/src/diff-file.ts:23`

```ts
export interface SplitLineItem {
  lineNumber?: number;
  value?: string;
```

Source `git-diff-view/packages/core/src/diff-file.ts:94`

```ts
export class DiffFile {
  #oldFileResult?: File | null;
```

## Continue

[First package](02-git-diff-view.md) · [All repositories](../../README.md) · [drizzle-cube](../../drizzle-cube/markdown/00-overview.md) · [Product design](../../markdown/00-overview.md)
