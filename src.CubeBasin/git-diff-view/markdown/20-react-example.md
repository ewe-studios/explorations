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
