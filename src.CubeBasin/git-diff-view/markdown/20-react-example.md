# react-example

Demonstrates the viewer in the react example application.

Source `git-diff-view/ui/react-example/package.json:1`. This page covers `ui/react-example` at `052e94147a04`.

## Where the code lives

`ui/react-example/src/main.tsx`, `ui/react-example/src/worker.ts`, `ui/react-example/src/views/Main/index.tsx`, `ui/react-example/src/views/Worker/index.tsx`, `ui/react-example/src/components/icons/index.ts`, `ui/react-example/src/views/MultiSelect/index.tsx`.

Selected declarations and module names in source order include `MessageData`, `Main`, `WorkerExample`, `MultiSelectView`, `CodeEditorProps`, `CodeEditor`, `theme`, `parseHunk`, `generateDynamicHunks`, `Example`.


```mermaid
flowchart TD
    N0["git-diff-view source tree"] --> N1["ui/react-example"] --> N2["package.json"] --> N3["react-example"]
```

## Dependency boundary

Direct dependencies with matching names in this tree include `@git-diff-view/cli`, `@git-diff-view/file`, `@git-diff-view/lezer`, `@git-diff-view/react`, `@git-diff-view/shiki`, `@git-diff-view/vue`.

Declared dependencies include `@codesandbox/sandpack-react`, `@git-diff-view/cli`, `@git-diff-view/file`, `@git-diff-view/lezer`, `@git-diff-view/react`, `@git-diff-view/shiki`, `@git-diff-view/vue`, `@mantine/core`, `@mantine/hooks`, `@my-react/react`, `@my-react/react-dom`, `@my-react/react-terminal`, `@tabler/icons-react`, `lodash`. Check the resolved version in the consuming build. A matching package name can refer to a registry release.


```mermaid
flowchart TD
    N0["react-example"] --> N1["@codesandbox/sandpack-react"]
```

## Related package pages

These links match npm names across the collection. Check the requested version against the lockfile before using the linked source to explain a deployed build.

### Dependencies declared here

- [git-diff-view / @git-diff-view/cli](04-git-diff-view-cli.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/file](07-git-diff-view-file.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/lezer](08-git-diff-view-lezer.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/react](11-git-diff-view-react.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/shiki](12-git-diff-view-shiki.md) · `dependencies` · `workspace:*`
- [git-diff-view / @git-diff-view/vue](16-git-diff-view-vue.md) · `dependencies` · `workspace:*`

## Source coverage

This directory contains 63 tracked paths outside nested package directories. The index found declarations in 47. The following files have the most matches. Counts include fields and test helpers.

- `ui/react-example/src/hooks/useDiffConfig.ts` · 14 matches
- `ui/react-example/src/views/Main/RuntimeTabs.tsx` · 12 matches
- `ui/react-example/src/utils/hunk.ts` · 12 matches
- `ui/react-example/src/views/Main/ApiAndFaq.tsx` · 11 matches

## Read the implementation

Source `git-diff-view/ui/react-example/src/main.tsx:1`

```tsx
import { MantineProvider } from "@mantine/core";
import * as React from "react";
import * as ReactDOM from "react-dom/client";
```

Source `git-diff-view/ui/react-example/src/worker.ts:1`

```ts
import { DiffFile, highlighter as buildInHighlighter, setEnableFastDiffTemplate } from "@git-diff-view/core";
import { getDiffViewHighlighter } from "@git-diff-view/shiki";

import type { DiffViewProps } from "@git-diff-view/react";
```

Source `git-diff-view/ui/react-example/src/views/Main/index.tsx:1`

```tsx
import { MainContent } from "./MainContent";

export const Main = () => <MainContent />;
```

## Verification

Declared script names include `dev`, `build`, `lint`, `preview`.

**Integration check.** Resolve `@codesandbox/sandpack-react` in the environment that builds `react-example`. Record the version before comparing results across deployments.

## Continue

[git-diff-view](00-overview.md) · [Local index](README.md) · [Next chapter](21-solid-example.md)
